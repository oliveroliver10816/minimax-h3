# -*- coding: utf-8 -*-
"""Queue the v13 batch on the Blackwell box through ai-film-bridge.

Per scene: render -> QA contact sheet -> 6-minute cooldown.

The QA sheet after EVERY render (not just the first) is the change from v11. It costs a couple of
seconds of ffmpeg and it means a defect that lands at frame one is visible without a second round
trip — which is how the v11 batch was stopped after two clips instead of ten. One 6x5 sheet at
fps=2 came back at 80-116 KB of base64 on v11, comfortably inside the 180,000-char stdout cap.

The cooldown is not optional: the card pins at 93-95 C and throttles 2,835 -> 1,612 MHz on
back-to-back renders, so the clip after a hot one is both slower and softer.

There are no orphans to sweep this time — the v12 processing job already took demo-sledge and
trench-dig into the library as 0051 and 0052.
"""
import json, base64, time, urllib.request

CFG = json.load(open('/root/.config/ai-film-bridge.json'))
U = CFG['url'].rstrip('/')
ADMIN = CFG['admin_token']
AGENT_TOKEN = CFG['agent_token']
AGENT = 'desktop-sflr7d9-4b9f'
PROJ = r'D:\aifilm\projects\minimax-h3'

ROLE = {
 'furniture-strip': 'H3_RESTORER',   'machine-polish': 'H3_DETAILER',  'forge-hammer': 'H3_SMITH',
 'window-squeegee': 'H3_WINDOW',     'demo-sledge': 'H3_DEMO',         'headlight-restore': 'H3_LENS',
 'pressure-wash': 'H3_WASHER',       'pipe-solder': 'H3_PLUMBER',      'wallpaper-strip': 'H3_STRIPPER',
 'shoe-shine': 'H3_BOOTMAKER',
}
# ⚠ EMPTY ON PURPOSE. The v12 processing job already swept the two orphaned v11 masters into the
# library as H3_DEMO_0051 and H3_GROUNDWORK_0052 and DELETED the masters. Re-listing them here would
# make this job look for files that no longer exist.
ORPHANS = []

# ⚠ Cloudflare 403s the default `Python-urllib/3.x` User-Agent on this worker. Same token, same
# endpoint, same second: curl -> 200, urllib -> 403. It is not auth and not SSL. Send a browser UA.
UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) '
      'Chrome/131.0 Safari/537.36')


def enqueue(label, command, timeout_s):
    body = json.dumps({"label": label, "command": command, "timeout_s": timeout_s}).encode()
    rq = urllib.request.Request(U + '/api/enqueue', data=body,
                                headers={'content-type': 'application/json',
                                         'x-admin-token': ADMIN, 'User-Agent': UA})
    r = json.load(urllib.request.urlopen(rq, timeout=30))
    if not r.get('ok'):
        raise SystemExit(f"enqueue failed for {label}: {r}")
    return r['id']


index = json.load(open('v13_index.json'))
assert len(index) == 10, index
ids = []

ids.append((enqueue('v13-precheck',
    "nvidia-smi --query-gpu=name,temperature.gpu,utilization.gpu,memory.used,memory.total "
    "--format=csv,noheader\n"
    "(Get-PSDrive D).Free/1GB\n"
    "(Invoke-WebRequest -UseBasicParsing http://127.0.0.1:8188/system_stats).StatusCode\n"
    "(Get-ChildItem 'D:\\aifilm\\out\\videos' -Filter *.mp4).Count\n"
    "(Get-ChildItem 'D:\\aifilm\\out\\video' -Filter *.mp4).Count", 300), 'v13-precheck'))
print("  queued precheck")
time.sleep(7)

for item in index:
    key = item['key']
    b64 = base64.b64encode(open(item['wf'], 'rb').read()).decode()
    cmd = (
        f"\n$env:AFS_TOKEN='{AGENT_TOKEN}'; $env:AFS_URL='{U}'; $env:AFS_AGENT='{AGENT}'\n"
        f"$w=[Text.Encoding]::UTF8.GetString([Convert]::FromBase64String('{b64}'))\n"
        f"[IO.File]::WriteAllText('{PROJ}\\wf_v13_{key}.json', $w, (New-Object Text.UTF8Encoding($false)))\n"
        f"& 'D:\\aifilm\\comfy\\python_embeded\\python.exe' -s '{PROJ}\\driver.py' "
        f"'{PROJ}\\wf_v13_{key}.json' '{key}'\n"
        f'"driver exit: $LASTEXITCODE"\n'
    )
    ids.append((enqueue(f'v13-{key}', cmd, 3600), f'v13-{key}'))
    print(f"  queued render   {key}")
    time.sleep(7)          # workers.dev throttles rapid calls from this IP with error code 1042

    qa = (
        "$fm='D:\\aifilm\\tools\\ffmpeg\\bin\\ffmpeg.exe'; if (-not (Test-Path $fm)) { $fm='ffmpeg' }\n"
        f"$p='D:\\aifilm\\out\\video\\v13_{key}_00001_.mp4'\n"
        'if (-not (Test-Path $p)) { "MISSING MASTER"; exit 0 }\n'
        '"SIZE " + (Get-Item $p).Length\n'
        "$t='D:\\aifilm\\projects\\minimax-h3\\qa.jpg'\n"
        "& $fm -y -v error -i $p -vf 'fps=2,scale=148:-1,tile=6x5' -frames:v 1 -q:v 20 $t\n"
        f'"SHEET_B64:{key}:" + [Convert]::ToBase64String([IO.File]::ReadAllBytes($t))\n'
        "Remove-Item $t"
    )
    ids.append((enqueue(f'qa13-{key}', qa, 300), f'qa13-{key}'))
    print(f"  queued QA sheet {key}")
    time.sleep(7)

    ids.append((enqueue(f'cool-{key}', '"cooldown 6 min"\nforeach ($i in 1..6) { Start-Sleep -Seconds 60 }',
                        900), f'cool-{key}'))
    print(f"  queued cooldown {key}")
    time.sleep(7)

pairs = ', '.join([f"@('v13_{i['key']}','{ROLE[i['key']]}')" for i in index]
                  + [f"@('{m}','{r}')" for m, r in ORPHANS])
process = f"""
$fm='D:\\aifilm\\tools\\ffmpeg\\bin\\ffmpeg.exe'; if (-not (Test-Path $fm)) {{ $fm='ffmpeg' }}
$out='D:\\aifilm\\out\\video'; $vid='D:\\aifilm\\out\\videos'
$max=0
Get-ChildItem $vid -Filter *.mp4 | ForEach-Object {{ if ($_.BaseName -match '_(\\d{{4}})$') {{ if ([int]$matches[1] -gt $max) {{ $max=[int]$matches[1] }} }} }}
"continuing from $max"
foreach ($pair in @({pairs})) {{
  $src="$out\\$($pair[0])_00001_.mp4"
  if (-not (Test-Path $src)) {{ "MISSING $($pair[0])"; continue }}
  $max=$max+1
  $dst=$vid + "\\" + $pair[1] + "_" + ("{{0:D4}}" -f $max) + ".mp4"
  & $fm -y -v error -i $src -vf "crop=756:1344:6:0,scale=1080:1920:flags=lanczos" -af "loudnorm=I=-14:TP=-1.5" -ar 48000 -c:v libx264 -crf 18 -preset fast -c:a aac -b:a 192k $dst
  if ($LASTEXITCODE -eq 0) {{ Remove-Item -Force $src; "OK  " + (Split-Path $dst -Leaf) }} else {{ "FAIL $($pair[0])" }}
}}
"leftover masters: " + (Get-ChildItem $out -Filter *.mp4 -ErrorAction SilentlyContinue).Count
$th='D:\\aifilm\\out\\thumbs'; New-Item -ItemType Directory -Path $th -Force | Out-Null
$tm=0
Get-ChildItem $vid -Filter *.mp4 | ForEach-Object {{
  $d = Join-Path $th ($_.BaseName + '.jpg')
  if (-not (Test-Path $d)) {{
    & $fm -y -v error -ss 5 -i $_.FullName -frames:v 1 -vf "scale=540:-2" -q:v 4 $d
    if ($LASTEXITCODE -eq 0) {{ $tm++ }}
  }}
}}
"thumbs made=$tm"
"""
ids.append((enqueue('v13-process', process, 2400), 'v13-process'))
print("  queued processing")

json.dump([{'id': i, 'label': l} for i, l in ids], open('v13_jobs.json', 'w'), indent=1)
print(f"\n{len(ids)} jobs queued, ids {ids[0][0]}-{ids[-1][0]}")
per_clip_min = 26.5 + 1 + 6   # measured render + QA sheet + cooldown
print(f"estimated wall time ~{len(index)*per_clip_min/60:.1f} h "
      f"({len(index)} clips x {per_clip_min:.0f} min)")
