# If the session died overnight — what to run

The bridge queue is server-side and keeps running without me. These are the only things that
needed a human/agent in the loop.

## 1. The 20 remaining images (gated on the first 5 looking right)
Bob's instruction was: 5 images -> verify -> if perfect, 20 more (25 total).
The first 5 are indices 0-4. If they look good:

    cd /root/workspace/minimax-h3
    python3 queue_images.py 5 20 img2

That queues indices 5..24 — the bijection guarantees they cannot repeat 0..4 or each other.
To look at the first five without re-rendering anything:

    python3 - <<'PY'
    import json, urllib.request, base64, re, os
    CFG=json.load(open('/root/.config/ai-film-bridge.json'))
    U=CFG['url'].rstrip('/'); ADMIN=CFG['admin_token']
    UA='Mozilla/5.0 Chrome/131.0'
    os.makedirs('/tmp/stills', exist_ok=True)
    for jid in range(504, 517, 3):          # the 'still' job of each image
        job=json.load(urllib.request.urlopen(urllib.request.Request(
            f'{U}/api/job/{jid}', headers={'x-admin-token':ADMIN,'User-Agent':UA}),timeout=60)).get('job')
        m=re.search(r'SHEET_B64:([a-z0-9_]+):([A-Za-z0-9+/=]+)', job.get('stdout') or '')
        if m:
            p=f"/tmp/stills/{m.group(1)}.jpg"
            open(p,'wb').write(base64.b64decode(m.group(2))); print(p)
    PY

## 2. Another video batch, only if the GPU would otherwise idle
`build_v16.py` is NOT written yet — v13/v14/v15 are the pattern to copy. The 10 unused grade-A
trades already have a `place` written for them in `jobs_catalogue.py`:
pointing-repoint · render-float · screed-level · plaster-skim · rust-strip · floor-sand ·
lead-dress · hedge-trim · patina-brass · upholstery-tack

## 3. Things that are DONE and need nothing
- gallery + thumbnails: deployed, backfill queued as job 487
- v15 videos: queued as 454-485, running unattended
- the 5 test images: queued as 503-517

## ⚠ Why a session might have died
The box OOM-kills claude.exe (131 times since 17 Jul; 14.9 GB RAM, ZERO swap). An 8-16 GB swapfile
would stop it and there is 25 GB free on `/`. NOT applied — it is a system change nobody asked for.
    fallocate -l 12G /swapfile && chmod 600 /swapfile && mkswap /swapfile && swapon /swapfile
    echo '/swapfile none swap sw 0 0' >> /etc/fstab
