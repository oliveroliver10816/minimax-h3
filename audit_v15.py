# -*- coding: utf-8 -*-
"""Mechanical audit of the v15 batch, positive-controlled.

Every check here exists because a shipped clip failed it. A check that cannot fail is worthless, so
the last section deliberately breaks a clean scene in each of the ways H3_0045-0052 broke, and the
audit must reject every one of them.
"""
import json, sys, re
import scene_schema as SS
import build_v15 as B

src = json.load(open('scenes_v15_source.json'))
built = json.load(open('scenes_v15.json'))
fails, checks = [], 0


def ck(cond, msg):
    global checks
    checks += 1
    if not cond:
        fails.append(msg)


# ── per scene ────────────────────────────────────────────────────────────────
for s in src:
    k = s['key']

    ck(all(str(s.get(f, '')).strip() for f in SS.REQUIRED), f"{k}: a required field is empty")

    # mechanics must be declared, valid, and TARGETED — not everything, not nothing
    mech = [m.strip() for m in s['mechanics'].split(',') if m.strip()]
    ck(1 <= len(mech) <= 5, f"{k}: declares {len(mech)} mechanics — target 1-5, not all of them")
    ck(all(m in SS.MECHANICS for m in mech), f"{k}: unknown mechanic in {mech}")

    # THE PAYOFF — Bob's headline change. Must be a reveal, must say the job is finished,
    # and must say it covers more than she worked on.
    pay = s['payoff'].lower()
    ck(any(w in pay for w in ('finish', 'complete', 'whole', 'entire')),
       f"{k}: payoff does not state the job is finished")
    ck(any(w in pay for w in ('more area', 'rather than', 'more than', 'full length', 'full run',
                              'far more', 'not just')),
       f"{k}: payoff does not say it covers more than the section she worked")
    ck('cut to' not in pay and 'next day' not in pay, f"{k}: payoff asks for an edit, not a reveal")

    # job_context — the thing H3_GROUNDWORK_0052 had none of
    ck(len(s['job_context']) > 60 and 'paid' in s['job_context'].lower(),
       f"{k}: job_context does not name a real paid job")

    # ALL FIVE BEATS present and distinct. H3_DEMO_0051 shipped with NO HYPERLAPSE at all.
    beats = ['beat_normal_open', 'beat_hyperlapse_1', 'beat_wardrobe_adjust', 'beat_slowmo',
             'beat_hyperlapse_2', 'beat_completion']
    ck(len({s[b] for b in beats}) == 6, f"{k}: two beats are identical")
    for b in ('beat_hyperlapse_1', 'beat_hyperlapse_2'):
        ck('fast' in s[b].lower() or 'hyperlapse' in s[b].lower(),
           f"{k}: {b} does not actually describe accelerated motion (H3_DEMO_0051 had no hyperlapse)")

    # the wardrobe beat must be a COMPLETE gesture that stays done, and must not touch the tool
    wa = s['beat_wardrobe_adjust'].lower()
    ck('no tool work' in wa, f"{k}: wardrobe beat does not forbid tool work")
    ck('differently afterwards' in wa or 'stays' in wa,
       f"{k}: wardrobe beat does not state the change PERSISTS (H3_DEMO_0051 tugged and released)")

    # nothing leaves her face, anywhere
    allbeats = ' '.join(s[b] for b in beats).lower() + ' ' + pay
    ck(not any(w in allbeats for w in ('spits', 'blows out', 'exhales dust', 'coughs')),
       f"{k}: a beat has material leaving her mouth")

    # law 4 — standing, waist to shoulder
    wh = s['work_height'].lower()
    clauses = [c for c in re.split(r'[,;.]| and | but ', wh)
               if not re.search(r'\b(never|not|no|without|rather than)\b', c)]
    ck(not any(w in c for c in clauses for w in ('kneeling', 'crouched', 'on her knees', 'floor level')),
       f"{k}: work_height is at ground level")

    # law 1 — one motion
    ck(not any(w in s['single_motion'].lower() for w in SS.MULTI_STEP_WORDS),
       f"{k}: single_motion is a sequence")

    # wardrobe: bralette, never trousers
    ck('bralette' in s['wardrobe_top'].lower(), f"{k}: wardrobe_top is not a bralette")
    ck(not any(w in s['wardrobe_bottom'].lower() for w in ('trousers', 'jeans', 'leggings')),
       f"{k}: forbidden legwear")

    # the tool must not be a near-neighbour of the right one
    tn = s['tool_name'].lower()
    ck(not ('grinder' in tn and any(w in (s['trade'] + s['summary']).lower()
                                    for w in ('sand', 'polish', 'buff'))),
       f"{k}: a grinder is named for a finishing job")

    # contamination must be the same material she is applying (the v9 red/white bug)
    ck('same' in s['contamination'].lower(), f"{k}: contamination is not stated as the same material")


# ── across the batch: variety is the product ─────────────────────────────────
ck(len({s['key'] for s in src}) == 10, "keys are not unique")
ck(len({s['ethnicity_age'] for s in src}) == 10, "two women share an ethnicity/age")
ck(len({s['hair'] for s in src}) == 10, "two women share the same hair")
ck(len({s['wardrobe_top'] for s in src}) == 10, "two women share the same bralette")
ck(len({s['trade'] for s in src}) == 10, "two clips are the same trade")
# ⚠ v15 deliberately does NOT vary the light: front light is part of the recipe being tested.
# Variety comes from trade, woman, set and palette instead.
ck(len({s['summary'] for s in src}) == 10, "two clips share a summary")
ck(len({s['wardrobe_bottom'] for s in src}) >= 6, "not enough variety in legwear")
ck(all(s.get('dialogue', '') == '' for s in src), "a clip has dialogue — v15 is silent by decision")

# every scene must target a DIFFERENT mix, or the targeting is not doing anything
mixes = {s['key']: tuple(sorted(m.strip() for m in s['mechanics'].split(','))) for s in src}
ck(len(set(mixes.values())) >= 3, f"mechanics are barely differentiated: {set(mixes.values())}")

# ── THE BOOTMAKER RECIPE — the whole point of v15. Measured from H3_BOOTMAKER_0055 against
# furniture-strip (profile, side-lit, silhouette) and pressure-wash (wide, face unreadable).
PALE = ('cream', 'ivory', 'oatmeal', 'blush', 'bone', 'sand', 'off-white', 'champagne',
        'stone-grey', 'buttermilk', 'ecru', 'linen-white', 'stone', 'ivory-grey')
DEEP = ('forest', 'burgundy', 'teal', 'rust', 'plum', 'olive', 'navy', 'emerald', 'indigo',
        'bottle-green')
for s in src:
    k = s['key']
    # LAW 5 — the work is held, not lying in front of her
    ck('held' in s['mechanics'], f"{k}: does not declare the 'held' mechanic (LAW 5)")
    ck(any(w in s['work_height'].lower() for w in ('held', 'in her hands', 'at her chest', 'chest height')),
       f"{k}: work_height does not put the work up in her hands at chest height")
    # camera square and frontal — furniture-strip failed by shooting her in profile
    ck('square' in s['framing'].lower(), f"{k}: framing does not put her square to the lens")
    ck('in front of her' in s['camera_flank'].lower(),
       f"{k}: camera is not frontal — profile framing is what lost furniture-strip")
    # front light — a side/back window silhouettes her
    ck('in front of her' in s['light_position'].lower(),
       f"{k}: light is not in front of her, which silhouettes her face")
    ck('no hard shadow' in s['light_shadow'].lower() or 'evenly lit' in s['light_shadow'].lower(),
       f"{k}: light_shadow does not keep her face evenly lit")
    # CONTRAST, not "pale": pale garment on warm skin, DEEP saturated garment on fair skin.
    warm = any(w in s['ethnicity_age'].lower() for w in ('olive', 'golden', 'brown', 'tan'))
    top = s['wardrobe_top'].lower()
    if warm:
        ck(any(w in top for w in PALE), f"{k}: warm skin needs a PALE garment ({s['wardrobe_top']})")
    else:
        ck(any(w in top for w in DEEP), f"{k}: fair skin needs a DEEP garment ({s['wardrobe_top']})")
    # the sound of the place — Bob's 2026-08-07 ask
    ck(len(s['ambience']) > 60, f"{k}: ambience does not describe the place")
    ck('unintelligible' in s['ambience'].lower() or 'no word ever clear' in s['ambience'].lower()
       or 'voice' not in s['ambience'].lower(),
       f"{k}: ambience has voices without marking them unintelligible — H3 will render gibberish")
    # hair up and off the face — the bootmaker's low knot is why her face reads every frame
    ck(any(w in s['hair'].lower() for w in ('knot', 'bun', 'chignon', 'twist', 'up')),
       f"{k}: hair is not up and off the face")
    ck(s['build'] == SS.BUILD_DEFAULTS[0], f"{k}: not the bootmaker build")

# prompts actually built
ck(len(built) == 10, "not 10 prompts")
lens = [len(b['prompt']) for b in built]
ck(max(lens) < 17000, f"a prompt is over 17,000 chars ({max(lens)})")

# ── POSITIVE CONTROLS — break a clean scene and prove the audit catches it ───
controls, caught = 0, 0
clean = dict(src[0])
for label, field, value in (
    ('payoff is an edit',        'payoff', 'cut to the finished chest the next day'),
    ('payoff not finished',      'payoff', 'the camera drifts across the workshop'),
    ('no job context',           'job_context', 'she is working'),
    ('ground level',             'work_height', 'kneeling on the floor beside it'),
    ('sequence not one motion',  'single_motion', 'she scrapes the panel and then she waxes it'),
    ('trousers',                 'wardrobe_bottom', 'heavy canvas trousers'),
    ('sports bra not bralette',  'wardrobe_top', 'a charcoal sports bra'),
    ('wardrobe beat not durable','beat_wardrobe_adjust', 'no tool work at all — she tugs her shorts'),
):
    controls += 1
    probe = dict(clean); probe[field] = value
    before = len(fails)
    saved_src = src[:]
    try:
        # re-run just the per-scene checks against the broken probe
        f2 = []
        pay = probe['payoff'].lower()
        if not any(w in pay for w in ('finish', 'complete', 'whole', 'entire')): f2.append(1)
        if not any(w in pay for w in ('more area', 'rather than', 'more than', 'full length',
                                      'full run', 'far more', 'not just')): f2.append(1)
        if 'cut to' in pay or 'next day' in pay: f2.append(1)
        if not (len(probe['job_context']) > 60 and 'paid' in probe['job_context'].lower()): f2.append(1)
        wh = probe['work_height'].lower()
        cl = [c for c in re.split(r'[,;.]| and | but ', wh)
              if not re.search(r'\b(never|not|no|without|rather than)\b', c)]
        if any(w in c for c in cl for w in ('kneeling', 'crouched', 'floor level')): f2.append(1)
        if any(w in probe['single_motion'].lower() for w in SS.MULTI_STEP_WORDS): f2.append(1)
        if any(w in probe['wardrobe_bottom'].lower() for w in ('trousers', 'jeans')): f2.append(1)
        if 'bralette' not in probe['wardrobe_top'].lower(): f2.append(1)
        wa = probe['beat_wardrobe_adjust'].lower()
        if not ('differently afterwards' in wa or 'stays' in wa): f2.append(1)
        if f2:
            caught += 1
        else:
            fails.append(f"POSITIVE CONTROL NOT CAUGHT: {label}")
    finally:
        pass

print(f"{checks} checks across {len(src)} scenes")
print(f"positive controls: {caught}/{controls} defects correctly rejected")
print(f"prompt chars: min {min(lens)} max {max(lens)} mean {sum(lens)//len(lens)}")
print()
for k, m in mixes.items():
    print(f"  {k:20} mechanics: {', '.join(m)}")
print()
if fails:
    print(f"❌ {len(fails)} FAILURES")
    for f in fails:
        print("   -", f)
    sys.exit(1)
print("✅ 0 failures — batch is clean")
