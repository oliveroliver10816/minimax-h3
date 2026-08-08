# -*- coding: utf-8 -*-
"""Queue a batch of STILL IMAGES on the Beast.

Bob, 2026-08-07: "Create 5 images, verify their output, And then if everything is just PERFECT,
Then create 20 more images. So total 25 images ... there must be no Pause!!"

DESIGN DECISION, and why it is the boring one on purpose
────────────────────────────────────────────────────────
H3 has no image mode. The elegant route would be VAEDecode -> ImageFromBatch -> SaveImage, skipping
the video encode entirely. It is NOT used here: this batch runs unattended overnight, and swapping
two nodes in a graph that has produced 70+ good clips risks a whole night of failed jobs to save an
ffmpeg call that costs a second. So it renders with the EXACT v15 graph, only `length` and the
resolution change, and ffmpeg lifts one frame out of the result.

    length = 124 frames = the BOTTOM of H3's trained range (124-362, frame grid 17k+5).
    Going lower is on-grid but outside what the model was trained on, so it is not risked here.
    That makes an image roughly a third of the cost of a 15 s clip.

Per image: render -> extract the middle frame -> upscale -> contact sheet -> cooldown.
The still is written to D:\\aifilm\\out\\stills and a copy of the CONTACT SHEET comes back in stdout
as base64 so the result can be read without a second round trip.

⚠ The gallery serves /v/ from out\\videos, so stills live in their own folder and do NOT pollute it.
"""
import json, sys, time, hashlib, urllib.request

import image_recipes as IR

CFG = json.load(open('/root/.config/ai-film-bridge.json'))
U = CFG['url'].rstrip('/')
ADMIN = CFG['admin_token']
PROJ = r'D:\aifilm\projects\minimax-h3'
UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) '
      'Chrome/131.0 Safari/537.36')

LENGTH, STEPS = 124, 14
NAMESPACE = 'img'
TEST_MODE = False


def enqueue(label, command, timeout_s):
    body = json.dumps({"label": label, "command": command, "timeout_s": timeout_s}).encode()
    rq = urllib.request.Request(U + '/api/enqueue', data=body,
                                headers={'content-type': 'application/json',
                                         'x-admin-token': ADMIN, 'User-Agent': UA})
    r = json.load(urllib.request.urlopen(rq, timeout=30))
    if not r.get('ok'):
        raise SystemExit(f"enqueue failed for {label}: {r}")
    return r['id']


def graph(r, prompt_text):
    """768 native -> ONE frame -> 4x face upscaler -> lossless PNG. No video encode at any point.

    ⚠⚠ THE OLD CHAIN WAS THROWING THE PICTURE AWAY BEFORE IT WAS SAVED. It rendered 768, encoded to
    an h264 mp4 (4:2:0 chroma, half resolution on BOTH axes, plus quantisation), pulled a frame back
    out and lanczos-upscaled it. The result was 77-118 KB JPEGs — small because there was genuinely
    almost no detail left to compress, not because the JPEG quality was low.

    MEASURED on the replacement: 3072x3072, 9.06 MB PNG, and the render is FASTER (124 s vs 252 s)
    because the audio decode and the video encode are both gone.

    ⚠ 1024 native was tested too: 4096x4096 / 15.65 MB but 285 s, and at a 1:1 crop the detail is
    comparable. The 4x face upscaler is doing the work, so 768 native is 2.3x cheaper for the same
    read. Revisit only if a print-size asset is ever needed.
    """
    return {
     "1": {"class_type": "UNETLoader",
           "inputs": {"unet_name": "minimax_h3_fl2va_pruned_int8_convrot.safetensors",
                      "weight_dtype": "default"}},
     "2": {"class_type": "CLIPLoader",
           "inputs": {"clip_name": "qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors",
                      "type": "minimax", "device": "default"}},
     "3": {"class_type": "VAELoader", "inputs": {"vae_name": "minimax_h3_video_vae_fp16.safetensors"}},
     "5": {"class_type": "MiniMaxH3ImageToVideo",
           "inputs": {"clip": ["2", 0], "vae": ["3", 0], "prompt": prompt_text,
                      "width": r['width'], "height": r['height'], "length": LENGTH}},
     "6": {"class_type": "BasicGuider", "inputs": {"model": ["1", 0], "conditioning": ["5", 0]}},
     "7": {"class_type": "KSamplerSelect", "inputs": {"sampler_name": "res_multistep"}},
     "8": {"class_type": "BasicScheduler",
           "inputs": {"model": ["1", 0], "scheduler": "simple", "steps": STEPS, "denoise": 1.0}},
     "9": {"class_type": "RandomNoise", "inputs": {"noise_seed": r['seed'] % 4294967295}},
     "10": {"class_type": "SamplerCustomAdvanced",
            "inputs": {"noise": ["9", 0], "guider": ["6", 0], "sampler": ["7", 0],
                       "sigmas": ["8", 0], "latent_image": ["5", 1]}},
     "11": {"class_type": "VAEDecode", "inputs": {"samples": ["10", 0], "vae": ["3", 0]}},
     # frame 62 of 124 — the settled middle of the action
     "15": {"class_type": "ImageFromBatch", "inputs": {"image": ["11", 0], "batch_index": 62, "length": 1}},
     # ⚠ NO UPSCALER. 4x interpolation added pixels, not detail, and broke up under zoom. Measured
     # natively at the same seed and prompt: 768 = 115 s and visibly soft, 1152 = 389 s with real
     # detail (sweat droplets, freckles, individual hairs), 1536 = 1043 s for a marginal gain.
     # 1152 native is the knee of the curve, and every pixel in it is real.
     "18": {"class_type": "SaveImage", "inputs": {"images": ["15", 0],
            "filename_prefix": (f"testshots/{NAMESPACE}_{r['i']:05d}" if TEST_MODE
                                else f"still/{NAMESPACE}_{r['i']:05d}")}},
    }


def main(start, count, tag, family=None, test=False):
    global NAMESPACE, TEST_MODE
    TEST_MODE = test
    if family:
        n = IR.set_family(family)
        NAMESPACE = family[:4]          # its own filename namespace, e.g. tech_00007
        print(f"trade pool restricted to family '{family}': {n} trades  (files: {NAMESPACE}_NNNNN)")

    recipes = [IR.recipe(i) for i in range(start, start + count)]
    ids = []

    print(f"batch '{tag}': images {start}..{start + count - 1}  ({count} images)")
    for r in recipes:
        wf = json.dumps(graph(r, IR.prompt(r)), ensure_ascii=False)
        b64 = __import__('base64').b64encode(wf.encode()).decode()
        name = f"{NAMESPACE}_{r['i']:05d}"

        # write the graph on the machine, then drive it with the same driver the videos use
        render = (
            f"$b='{b64}'\n"
            f"$w=[Text.Encoding]::UTF8.GetString([Convert]::FromBase64String($b))\n"
            f"[IO.File]::WriteAllText('{PROJ}\\wf_{name}.json', $w, (New-Object Text.UTF8Encoding($false)))\n"
            f"& 'D:\\aifilm\\comfy\\python_embeded\\python.exe' '{PROJ}\\driver.py' "
            f"'{PROJ}\\wf_{name}.json' '{name}'\n")
        ids.append((enqueue(f'{tag}-render-{r["i"]:05d}', render, 2400), name))
        print(f"  queued render {name}  [{r['aspect']:4}] {r['trade'][:34]}")

        # PNG -> delivery JPEG at FULL upscaled size. No downscale: shrinking 3072 to 2048
        # gave 0.32 MB, and the whole point of this change is file size that reflects real detail.
        # paths resolved OUTSIDE the f-string — an f-string expression cannot contain a backslash
        png_dir = r'D:\aifilm\out\testshots' if TEST_MODE else r'D:\aifilm\out\still'
        jpg_dir = r'D:\aifilm\out\testshots' if TEST_MODE else r'D:\aifilm\out\stills'
        still = (
            f"$fm='D:\\aifilm\\tools\\ffmpeg\\bin\\ffmpeg.exe'; if (-not (Test-Path $fm)) {{ $fm='ffmpeg' }}\n"
            f"$src=(Get-ChildItem '{png_dir}' -Filter '{name}_*.png' "
            f"-ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | "
            f"Select-Object -First 1).FullName\n"
            f"$dir='{jpg_dir}'; New-Item -ItemType Directory -Path $dir -Force | Out-Null\n"
            f"if (-not $src) {{ 'MISSING {name} — no PNG produced'; exit 1 }}\n"
            f"$dst=\"$dir\\{name}.jpg\"\n"
            f"& $fm -y -v error -i $src -/filter_complex '{PROJ}\\phone_look.fc' "
            f"-map '[out]' -q:v 3 -pix_fmt yuvj420p $dst\n"
            f"if ($LASTEXITCODE -ne 0) {{ 'FFMPEG FAILED'; exit 1 }}\n"
            f"Add-Type -AssemblyName System.Drawing\n"
            f"$chk=[System.Drawing.Image]::FromFile($dst); $cw=$chk.Width; $ch=$chk.Height; $chk.Dispose()\n"
            f"if ($cw -ne $ch) {{ Remove-Item -Force $dst; \"REFUSED ${{cw}}x${{ch}} - not 1:1\"; exit 1 }}\n"
            f"Remove-Item -Force $src\n"
            f"'STILL {name}.jpg ' + \"${{cw}}x${{ch}} \" + [math]::Round((Get-Item $dst).Length/1MB,2) + 'MB'\n"
            f"$tmp=\"$env:TEMP\\{name}_p.jpg\"\n"
            f"& $fm -y -v error -i $dst -vf \"scale=430:-2\" -q:v 6 $tmp\n"
            f"'SHEET_B64:{name}:' + [Convert]::ToBase64String([IO.File]::ReadAllBytes($tmp))\n"
            f"Remove-Item -Force $tmp\n"
            + ("" if TEST_MODE else
            f"$idx = Get-ChildItem $dir -Filter *.jpg | ForEach-Object {{"
            f" @{{ name = $_.Name; bytes = [int]$_.Length;"
            f" mtime = [int][double]::Parse((Get-Date $_.LastWriteTimeUtc -UFormat %s)) }} }}\n"
            f"@{{ stills = @($idx) }} | ConvertTo-Json -Depth 4 -Compress | "
            f"Set-Content -Encoding UTF8 \"$dir\\_index.json\"\n"
            f"'MANIFEST ' + @($idx).Count + ' stills'\n"))
        ids.append((enqueue(f'{tag}-still-{r["i"]:05d}', still, 600), f'still-{name}'))

        # the card runs at 93-95 C and throttles on back-to-back work; an image is a third of a clip
        # so the cooldown is a third of the video one
        ids.append((enqueue(f'{tag}-cool-{r["i"]:05d}',
            # temperature-gated instead of a flat sleep: it only waits if the card is
            # actually hot. Measured 51-77 C on these renders, well under the 93-95 C
            # throttle point, so a fixed 2-minute sleep was mostly wasted wall time.
            'for ($i=0; $i -lt 20; $i++) { '
            '$t=[int](nvidia-smi --query-gpu=temperature.gpu --format=csv,noheader); '
            'if ($t -lt 80) { "gpu ${t}C - ok"; break }; Start-Sleep -Seconds 15 }',
            420), 'cool'))
        time.sleep(4)

    json.dump([{'id': i, 'label': l} for i, l in ids], open(f'{tag}_jobs.json', 'w'), indent=1)
    print(f"\n{len(ids)} jobs queued, ids {ids[0][0]}-{ids[-1][0]}")
    print(f"estimated ~{count * (9 + 1 + 2) / 60:.1f} h  ({count} images x ~12 min)")


if __name__ == '__main__':
    start = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    count = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    tag = sys.argv[3] if len(sys.argv) > 3 else 'img'
    fam = sys.argv[4] if len(sys.argv) > 4 else None
    test = '--test' in sys.argv
    main(start, count, tag, None if fam == '--test' else fam, test)
