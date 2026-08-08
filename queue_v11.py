# -*- coding: utf-8 -*-
"""Queue the v11 batch on the Blackwell box through ai-film-bridge.

Per scene: one render job (workflow shipped as base64, written on the PC, driven by driver.py) then
a 6-minute cooldown job. The cooldown is not optional — the card pins at 93-95 C and throttles
2,835 -> 1,612 MHz on back-to-back renders, so the clip after a hot one is slower AND softer.

After all ten, one processing job crops, scales to 1080x1920, loudness-normalises and renames each
master into the single library as H3_<ROLE>_<NNNN>.mp4, continuing the existing sequence, then
deletes the master so there is never a second copy.
"""
import json, base64, time, urllib.request

CFG = json.load(open('/root/.config/ai-film-bridge.json'))
U = CFG['url'].rstrip('/')
ADMIN = CFG['admin_token']
AGENT_TOKEN = CFG['agent_token']
AGENT = 'desktop-sflr7d9-4b9f'
PROJ = r'D:\aifilm\projects\minimax-h3'

ROLE = {
 'demo-sledge': 'H3_DEMO',        'trench-dig': 'H3_GROUNDWORK',  'hand-plane': 'H3_JOINER',
 'window-squeegee': 'H3_WINDOW',  'felt-torch': 'H3_FLATROOF',    'lawn-edge': 'H3_EDGER',
 'machine-polish': 'H3_DETAILER', 'silicone-bead': 'H3_SEALER',   'loft-insulate': 'H3_INSULATOR',
 'forge-hammer': 'H3_SMITH',
}


# ⚠ Cloudflare 403s the default `Python-urllib/3.x` User-Agent on this worker. Same token, same
# endpoint, same second: curl -> 200, urllib -> 403. It is not auth and not SSL. Send a browser UA.
# Already recorded in driver.py; it bites any new client written against this bridge.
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


index = json.load(open('v11_index.json'))
assert len(index) == 10, index
ids = []

for i, item in enumerate(index):
    key = item['key']
    wf = open(item['wf'], 'rb').read()
    b64 = base64.b64encode(wf).decode()
    cmd = (
        f"\n$env:AFS_TOKEN='{AGENT_TOKEN}'; $env:AFS_URL='{U}'; $env:AFS_AGENT='{AGENT}'\n"
        f"$w=[Text.Encoding]::UTF8.GetString([Convert]::FromBase64String('{b64}'))\n"
        f"[IO.File]::WriteAllText('{PROJ}\\wf_v11_{key}.json', $w, (New-Object Text.UTF8Encoding($false)))\n"
        f"& 'D:\\aifilm\\comfy\\python_embeded\\python.exe' -s '{PROJ}\\driver.py' "
        f"'{PROJ}\\wf_v11_{key}.json' '{key}'\n"
        f'"driver exit: $LASTEXITCODE"\n'
    )
    ids.append((enqueue(f'v11-{key}', cmd, 3600), f'v11-{key}'))
    print(f"  queued render  {key}")
    time.sleep(7)          # workers.dev throttles rapid calls from this IP with error code 1042
    ids.append((enqueue(f'cool-{key}', '"cooldown 6 min"\nforeach ($i in 1..6) { Start-Sleep -Seconds 60 }',
                        900), f'cool-{key}'))
    print(f"  queued cooldown {key}")
    time.sleep(7)

pairs = ', '.join(f"@('v11_{i['key']}','{ROLE[i['key']]}')" for i in index)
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
ids.append((enqueue('v11-process', process, 2400), 'v11-process'))
print("  queued processing")

json.dump([{'id': i, 'label': l} for i, l in ids], open('v11_jobs.json', 'w'), indent=1)
print(f"\n{len(ids)} jobs queued, ids {ids[0][0]}-{ids[-1][0]}")
print(f"estimated wall time ~{10 * (26 + 6) / 60:.1f} h")
