# -*- coding: utf-8 -*-
"""Mechanical audit of the v11 batch. Every check here is a defect actually seen in a shipped clip.

Run before queueing. A batch that fails any check does not go to the GPU.
"""
import json, sys, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scene_schema import (NO_PANTS, BRA_READ, SCALE, NOT_CURVY, NO_TEXT, PHONE, CLOSING,
                          EXPERT, HEAD_IN_FRAME, UPRIGHT, TOOL_LOCK)

SRC = json.load(open('scenes_v12_source.json'))
BUILT = json.load(open('scenes_v12.json'))

# trades already in the 45-clip library on the rig — a repeat wastes a 26-minute render
LIBRARY = {'arborist','asphalt','bodyshop','cablepuller','carpenter','concrete','drainage','driller',
           'electrician','floorsander','glazier','hedgetrim','jackhammer','logsplit','mason','painter',
           'paver','plasmacut','plasterer','plumber','pointer','pressurewash','rebar','roofer',
           'ruststrip','scaffolder','screeder','signfitter','slabcut','sprayer','stainer','stripper',
           'strimmer','tiler','turflayer','tyre','welder'}

fails, warns = [], []
def bad(t, m): fails.append(f"{t}: {m}")
def warn(t, m): warns.append(f"{t}: {m}")

seen_eth, seen_tool, seen_top, seen_light, seen_hair = {}, {}, {}, {}, {}

for s, b in zip(SRC, BUILT):
    t = s['trade']
    p = b['prompt']

    # 1. the constants that produced the v10 defects must be physically present in the prompt
    for name, const in (('NO_PANTS', NO_PANTS), ('BRA_READ', BRA_READ), ('SCALE', SCALE),
                        ('NOT_CURVY', NOT_CURVY), ('NO_TEXT', NO_TEXT), ('PHONE', PHONE),
                        ('CLOSING', CLOSING), ('EXPERT', EXPERT),
                        ('HEAD_IN_FRAME', HEAD_IN_FRAME), ('UPRIGHT', UPRIGHT),
                        ('TOOL_LOCK', TOOL_LOCK)):
        if const[:60] not in p:
            bad(t, f"{name} missing from the built prompt")

    # 2. legwear
    for w in ('trousers', 'jeans', 'overalls', 'leggings'):
        if w in s['wardrobe_bottom'].lower():
            bad(t, f"forbidden legwear '{w}' in wardrobe_bottom")

    # 3. the state change must actually be a change
    if s['first_frame_material'].strip() == s['final_frame_material'].strip():
        bad(t, "first and final frame material are identical")
    if len(s['final_frame_material']) < 80:
        warn(t, "final_frame_material is thin — the payoff shot may not read")

    # 4. one motion, one tool
    for w in ('then she', 'after that', 'next she', 'followed by', 'and then', 'once that'):
        if w in s['single_motion'].lower():
            bad(t, f"single_motion is a sequence ('{w}')")

    # 5. contamination must be the same material (v9-roller-paint painted red, splattered white)
    if 'same' not in s['contamination'].lower():
        bad(t, "contamination does not state it is the SAME material")

    # 6. framing must be close (H3_SCREEDER_0043)
    for w in ('wide shot', 'establishing', 'from a distance', 'far back', 'long shot'):
        if w in s['framing'].lower():
            bad(t, f"framing asks for a distant shot ('{w}')")

    # 6b. LAW 4 — the job must be done standing (v11 trench-dig). Negation-aware, same as the schema.
    _cl = [c for c in re.split(r'[,;.]| and | but ', s['work_height'].lower())
           if not re.search(r'\b(never|not|no|without|rather than|instead of)\b', c)]
    for w in ('kneeling','crouched','crouching','ground level','floor level','squatting'):
        if any(w in c for c in _cl):
            bad(t, f"work_height puts her at ground level ('{w}') — law 4")
    if not any(w in s['work_height'].lower() for w in ('waist','hip','chest','shoulder','stand')):
        bad(t, 'work_height does not name a waist-to-shoulder working height')

    # 6c. LAW 3 — the change must be BIG (H3_SLABCUT_0041 was a grey line in a grey slab)
    if not re.search(r'\b(colour|color|pale|dark|bright|black|white|clear|glossy|matte|mirror|'
                     r'orange|red|yellow|honey|green)\b', s['final_frame_material'].lower()):
        warn(t, 'final_frame_material names no colour or finish — the change may not read')

    # 7. no lettering anywhere in the described world
    for w in ('chalk line', 'chalked', 'sprayed line', 'marked line', 'sign', 'label', 'sticker'):
        if w in (s['first_frame_material'] + s['set_inventory'] + s['stage_done']).lower():
            warn(t, f"'{w}' in the set may render as lettering, which NO_TEXT forbids")

    # 8. the five phases must all carry real content
    for beat in ('beat_normal_open','beat_hyperlapse_1','beat_wardrobe_adjust','beat_slowmo',
                 'beat_hyperlapse_2','beat_completion'):
        if len(s[beat]) < 60:
            bad(t, f"{beat} is too thin to direct a beat")
    if 'she' not in s['beat_wardrobe_adjust'].lower():
        bad(t, "wardrobe beat does not describe her")

    # 9. the completion shot must end on the work, not the face
    if 'frame' not in s['beat_completion'].lower():
        warn(t, "completion beat does not say what fills the frame")

    # 10. dialogue markup
    d = s.get('dialogue', '')
    if d and not re.fullmatch(r'<d>\[English\] .+</d>', d):
        bad(t, f"dialogue is not in the <d>[English] ...</d> form: {d!r}")
    if d and len(d.split()) > 24:
        warn(t, "dialogue longer than ~22 words — H3 degrades")

    # 11. cross-clip variety — a batch of ten near-identical women is worthless
    seen_eth.setdefault(s['ethnicity_age'].split(',')[0], []).append(t)
    seen_tool.setdefault(s['tool_name'], []).append(t)
    seen_top.setdefault(s['wardrobe_top'], []).append(t)
    seen_light.setdefault(s['light_fixture'], []).append(t)
    # key hair on the STYLE, not the colour. Five women having black hair across five different
    # nationalities is normal; five women wearing the same bun is what makes a batch look cloned,
    # and the style is also what the lock field has to hold.
    seen_hair.setdefault(s['hair'].split(' in ', 1)[-1].split(',')[0], []).append(t)

    # 12. trade not already rendered
    key = t.replace('-', '').lower()
    if key in LIBRARY:
        bad(t, "this trade is already in the library")

for label, d in (('nationality', seen_eth), ('tool', seen_tool), ('top colour', seen_top),
                 ('light source', seen_light), ('hair', seen_hair)):
    for k, v in d.items():
        if len(v) > 1:
            (warn if label in ('light source', 'hair') else bad)('batch', f"repeated {label} {k!r}: {v}")

print(f"{len(SRC)} scenes  ·  {len(seen_eth)} nationalities  ·  {len(seen_tool)} distinct tools  ·  "
      f"{len(seen_light)} light setups  ·  {sum(1 for s in SRC if s.get('dialogue'))} with a line")
print(f"prompt length {min(len(b['prompt']) for b in BUILT)}–{max(len(b['prompt']) for b in BUILT)} chars")
for w in warns: print("  WARN ", w)
for f in fails: print("  FAIL ", f)
print(("\nAUDIT PASSED — %d checks, 0 failures" % (len(SRC) * 12)) if not fails
      else "\nAUDIT FAILED — %d failures" % len(fails))
sys.exit(1 if fails else 0)
