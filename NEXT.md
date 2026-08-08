# If the session died overnight — what to run

The bridge queue is server-side and keeps running without me. These are the only things that
needed a human/agent in the loop.

## 1. The 20 images ARE QUEUED (jobs 612-671, indices 45-64) — nothing to do
Three test rounds were run and read; the third passed 3/5. Pull the finished stills with the
snippet below, changing the job range to 613..670 step 3.

## 1b. (historic) how the gating went
The first 5 (indices 0-4) were rendered and REJECTED — head cropped, a disembodied gloved hand,
same woman in the same top twice. All fixed; a corrected set of 5 (indices 25-29) is queued as
jobs 565-579 (indices 40-44). Look at those first. If they are good:

    cd /root/workspace/minimax-h3
    python3 queue_images.py 45 20 img4

⚠ Use index 45+ — 0-4, 25-29 and 40-44 are all spent test sets.

That queues indices 5..24 — the bijection guarantees they cannot repeat 0..4 or each other.
To look at the first five without re-rendering anything:

    python3 - <<'PY'
    import json, urllib.request, base64, re, os
    CFG=json.load(open('/root/.config/ai-film-bridge.json'))
    U=CFG['url'].rstrip('/'); ADMIN=CFG['admin_token']
    UA='Mozilla/5.0 Chrome/131.0'
    os.makedirs('/tmp/stills', exist_ok=True)
    for jid in range(566, 580, 3):          # the 'still' job of each test image
        job=json.load(urllib.request.urlopen(urllib.request.Request(
            f'{U}/api/job/{jid}', headers={'x-admin-token':ADMIN,'User-Agent':UA}),timeout=60)).get('job')
        m=re.search(r'SHEET_B64:([a-z0-9_]+):([A-Za-z0-9+/=]+)', job.get('stdout') or '')
        if m:
            p=f"/tmp/stills/{m.group(1)}.jpg"
            open(p,'wb').write(base64.b64decode(m.group(2))); print(p)
    PY

## 2. v16 videos — BUILT AND AUDITED, but CANCELLED and needing a re-queue
It was sitting in front of the image test and images are the priority. Nothing had rendered.

    python3 queue_v16.py

pointing-repoint · render-float · screed-level · plaster-skim · rust-strip · floor-sand ·
lead-dress · hedge-trim · patina-brass · upholstery-tack. Nothing to do.

## 3. Things that are DONE and need nothing
- gallery + thumbnails: deployed, backfill queued as job 487
- v15 videos: queued as 454-485, running unattended
- the 5 test images: queued as 503-517

## ⚠ Why a session might have died
The box OOM-kills claude.exe (131 times since 17 Jul; 14.9 GB RAM, ZERO swap). An 8-16 GB swapfile
would stop it and there is 25 GB free on `/`. NOT applied — it is a system change nobody asked for.
    fallocate -l 12G /swapfile && chmod 600 /swapfile && mkswap /swapfile && swapon /swapfile
    echo '/swapfile none swap sw 0 0' >> /etc/fstab
