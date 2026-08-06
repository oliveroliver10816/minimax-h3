# -*- coding: utf-8 -*-
"""THE SCENE SCHEMA — every element a video needs, as a required field.

Why this exists: the v8 batch put all ten women in trousers because, while compressing prompts to a
character budget, the wardrobe line got silently deleted from 8 of 10 scenes. Prose can lose a field
and still read fine. A SCHEMA CANNOT — build() refuses to produce a prompt if any required field is
missing or empty. That is the whole point.

Verified 2026-08-05 from comfy/text_encoders/minimax.py: the H3 tokenizer calls the encoder with
add_special_tokens=False and NO max_length and NO truncation, so there is no character limit and
nothing is silently cut. Length only dilutes attention; it never truncates.
"""

# ── fields every scene must fill. Nothing here is optional. ──────────────────
REQUIRED = [
    # WHO
    'ethnicity_age', 'build', 'hair',
    'wardrobe_top', 'wardrobe_bottom', 'footwear', 'ppe',
    'lock',                       # 4-5 cheap high-salience items that must not drift
    # WHAT JOB
    'trade', 'summary',
    'single_motion',               # THE one repeated motion. If you need the word "then", it is two clips.
    'tool_name', 'tool_geometry',  # never a bare trade noun — size, silhouette, parts, material
    'technique',                   # HOW THE JOB IS REALLY DONE — researched, not assumed
    'grip',                        # occlusion on a named part, thumb stated
    'body_dynamics',               # forces, load path through the body, what the weight does
    # THE CHANGE — the deliverable
    'first_frame_material', 'final_frame_material',
    'byproduct',                   # origin, trajectory, resting place, persists
    'contamination',               # what ends up ON HER — MUST be the same material/colour she is applying
    # WHERE
    'stage_done', 'stage_leftovers', 'stage_banned',
    'set_inventory', 'load_path', 'static_props',   # what must NOT move on its own
    'light_fixture', 'light_position', 'light_shadow', 'light_not_lit',
    # HOW IT'S SHOT
    'camera_move', 'camera_anchor', 'camera_flank',
    'framing',                     # HOW BIG SHE IS IN FRAME — the v10 screed defect (see SCALE)
    'work_height',                 # WAIST TO SHOULDER. A ground-level job renders as 15s of a back.
    # THE FIVE PHASES — the format that must never be dropped
    'beat_normal_open', 'beat_hyperlapse_1', 'beat_wardrobe_adjust', 'beat_slowmo',
    'beat_hyperlapse_2', 'beat_completion',
    # SOUND
    'soundscape',
]
OPTIONAL = ['dialogue']           # a clip with no line is fine

# ── casting: Bob, 2026-08-05 on v9-roller-paint ─────────────────────────────
# "why do we again have a curvy woman? we'll keep curvy women only 2% of the times.
#  And they must be similar to the ones that we made yesterday H3_CONCRETE_0011"
# DEFAULT BODY = athletic and toned. Curvy/full-figured is roughly 1 clip in 50, not the norm.
BUILD_DEFAULTS = [
    "ATHLETIC AND TONED — flat stomach with visible definition, small-to-medium bust, "
    "strong shoulders and arms, narrow waist, long clean lines",
    "LEAN AND WIRY — small-framed, narrow shoulders and hips, ropey forearms, flat and hard",
    "TALL AND RANGY — long-limbed, small-busted, flat stomach, broad flat back, swimmer not powerlifter",
    "COMPACT AND ATHLETIC — short, dense muscle through the thighs and shoulders, medium bust, flat waist",
    "SLIM AND LIGHT — petite, fine-boned, small bust, narrow hips, quick and precise rather than strong",
]
BUILD_RARE = ("CURVY AND FULL-FIGURED — soft waist, wide hips, heavy bust, strong arms underneath "
              "(USE THIS AT MOST ONCE IN FIFTY CLIPS)")

# ⚠ MEASURED 2026-08-06 from the rendered v10 clips: naming a lean build is NOT enough. H3_STAINER_0044
# (asked for COMPACT AND ATHLETIC) and H3_STRIMMER_0045 (asked for SLIM AND LIGHT) both came back
# visibly curvy — soft waist, wide hips. The positive description alone loses to the model's prior.
# Every build now carries an explicit negation, appended automatically so it cannot be left off.
# ⚠⚠ RE-MEASURED on v11 trench-dig: the negation ALONE did not bind either — asked for TALL AND RANGY,
# rendered soft. Adjectives lose to the prior; ANATOMICAL LANDMARKS are things the model can actually
# draw, so the description is now written as visible anatomy first and adjectives second.
NOT_CURVY = ("Lean athletic proportions, described as visible anatomy and not as adjectives: the lower "
             "ribs show at her flank when she reaches, the points of her hip bones stand proud above the "
             "waistband, the stomach is a flat hard plane from sternum to navel with a vertical line of "
             "muscle down its centre, the thigh carries one long visible muscle line and does not touch "
             "its pair, the waist is narrow and straight-sided, the collarbones and the shoulder caps are "
             "sharply defined. She is NOT curvy, NOT full-figured, NOT heavy-set, NOT soft — no soft "
             "belly, no wide or rounded hips, no heavy bust, no thick waist. Where the build is "
             "ambiguous, render her leaner and harder, never fuller.")

# ⚠ v11 trench-dig, 2026-08-06: the camera framed her torso and THE TOP OF HER HEAD WAS OUTSIDE THE
# FRAME for most of the clip. The trench itself was perfect. A clip in which her face never appears is
# unusable however correct the work is, so the head is now a hard rule, not a framing preference.
HEAD_IN_FRAME = ("Her ENTIRE head is inside the frame at all times — the top of her hair, her whole face "
                 "and her chin are all visible and never cropped by the top edge or a side edge. The "
                 "frame is never cut off at her neck, her chin or her forehead, and there is always clear "
                 "space above her head.")

# ⚠ Same clip: she stayed folded over the trench for the entire fifteen seconds and her face never
# appeared once. This is a JOB-SELECTION law like the one-motion law — a job performed at ground level
# renders as fifteen seconds of a back, no matter what the prompt asks for.
UPRIGHT = ("She works STANDING and UPRIGHT, back straight and head up, at a surface somewhere between "
           "her waist and her shoulders. She may lean in from the shoulders, but she is never folded "
           "over at the hips, never kneeling, never crouched and never on the ground, and her face is "
           "turned toward the lens for most of the clip.")

# ⚠ v11 demo-sledge: the sledgehammer head read as a flat spade blade in several frames partway
# through an otherwise good clip. The tool is named once in the job block and then drifts.
TOOL_LOCK = ("The tool in her hands is the SAME single object in every frame of the clip — same head "
             "shape, same head size, same handle length, same material, same colour. It never turns into "
             "a different tool, never flattens into a blade or a spade, never changes proportion, and no "
             "second tool is ever in her hands at the same time.")

# ── constants that can never be compressed away ─────────────────────────────
NO_PANTS = ("Nothing on her legs but what is named above — she is NEVER in trousers, jeans, overalls, "
            "leggings or any long legwear at any point in the clip.")
# H3_STAINER_0044 came back in something that reads as a sleeveless vest, not a sports bra. Name the
# garment by its construction, not by its label.
BRA_READ = ("The top is unmistakably a fitted athletic SPORTS BRA: a wide elastic band sitting under the "
            "bust, a bare midriff from the band down to the waistband, bare shoulders and a bare upper "
            "back. It is not a vest, tank top, camisole, crop top or T-shirt and it is never loose.")
# H3_SCREEDER_0043 is the reason this exists: the camera pulled out down a long symmetrical bay and she
# rendered as a distant featureless figure. The work was legible; she was not. Both must be legible.
SCALE = ("FRAMING, non-negotiable: she is the subject and she is CLOSE. Her body fills a large part of "
         "the frame and her face is readable whenever it is turned toward the lens. The camera stands at "
         "the distance a co-worker would actually stand at — a few steps away, not across the site. The "
         "work she is doing and her body are in the SAME frame at the same time; never cut to the work "
         "alone and never let her shrink into the background. NEVER a symmetrical head-on composition "
         "looking straight down a receding line — the camera is always off to one side at an angle.")
EXPERT = ("She is an expert and it shows: economical, unhurried, precise. She never strains, fumbles or "
          "rushes. The job looks easy because she has done it ten thousand times.")
ONLY_WHERE = "Material appears ONLY where her tool physically puts it — nothing fills in on its own."
NO_TEXT = "No lettering anywhere: no signs, decals, stickers, labels, plates, or marks on the ground."
PHONE = ("Filmed by a co-worker on a phone: one continuous handheld take, live drift, crooked horizon, "
         "highlights clipping white, grainy shadows, flat contrast, one focus hunt, colour straight out "
         "of the phone.")
ANTI_DRIFT = ("her shoulder, arm and waist thickness are identical in the first and last frame; the tool "
              "keeps its shape, size and type in every beat")
CLOSING = "Nothing enters or leaves frame. THE FINAL FRAME MUST NOT LOOK LIKE THE FIRST FRAME."




# ── WHAT NOT TO DO — every entry is a defect actually observed in a shipped clip. ──────────
# Bob, 2026-08-05: "when I write to you these details, it means these fixes have to be written
# in proper way so that we can embed in JSON, what not to do."
FORBIDDEN = [
 "No object moves, slides, drifts or repositions itself. If anything changes position it is because "
 "her hand is physically on it, on camera, for the whole move. (seen: the paint bucket at her feet "
 "sliding on its own; the spirit level flying away untouched)",
 "No material appears anywhere her tool has not physically been. Nothing fills in, spreads, darkens "
 "or completes itself ahead of the tool. (seen: mortar joints filling with no trowel contact; "
 "adhesive ridges appearing after a flat trowel pass; tiles materialising on the wall)",
 "The tool never changes type, shape, size or orientation. It does not rotate from horizontal to "
 "vertical between beats and it does not become a different tool. (seen: the trowel flipping "
 "orientation; a notched pattern from a flat trowel)",
 "She never holds an object with no purpose. Everything in her hands is being used for the action "
 "described in this beat. (seen: an unexplained mop-like object carried through a turf clip)",
 "Whatever is on her skin and clothing is the SAME material and colour she is applying. (seen: red "
 "paint on the wall, white splatter on her body)",
 "The work area is one continuous piece of work, not scattered fragments. (seen: turf laid as "
 "disconnected patches in a side yard rather than one advancing lawn)",
 "No second person, no extra pair of hands, no disembodied limb enters the frame.",
 "She wears no trousers, jeans, overalls or leggings at any point.",
 "She never shrinks into the distance. She stays close to the lens and large in frame for the whole "
 "clip; the camera does not retreat to a wide establishing view. (seen: a screeding clip where the "
 "camera pulled back down the bay until she was an unreadable figure at the far end)",
 "Her body does not change shape between beats. She does not become fuller, softer or heavier at any "
 "point. (seen: two clips written lean that rendered curvy from the first frame)",
 "She is never bent double for the whole clip — she straightens up and works upright for at least "
 "part of it, so her face and her full body read on camera.",
 "Her head is never cropped by the frame. The top of her hair and her whole face stay inside the "
 "picture in every frame. (seen: a trenching clip framed on her torso in which her face never "
 "appeared once in fifteen seconds)",
 "The tool never turns into a different tool partway through. (seen: a sledgehammer head reading as "
 "a flat spade blade in the middle of an otherwise good clip)",
]

# ── ONE MOTION. This is the whole lesson of 2026-08-05. ────────────────────────────────────
# Measured across 9 clips: every job that was ONE repeated motion came out good; every job that
# was a multi-step procedure failed, with no exceptions in either direction. The model cannot
# sequence operations — it blends them, which is why adhesive, ridges, tiles and spacers all
# appeared at once. A clip is ONE motion with ONE tool, repeated.
MULTI_STEP_WORDS = ('then she', 'after that', 'next she', 'followed by', 'and then', 'once that')

# ── what each element is, so the list is self-explanatory ───────────────────
FIELD_DOC = {
 'ethnicity_age':'Ethnicity and age, e.g. "Colombian, early thirties, warm brown skin"',
 'build':'Pick from BUILD_DEFAULTS. Curvy at most 1 clip in 50.',
 'hair':'Hair state — must be describable in one glance and must not change',
 'wardrobe_top':'Sports bra, colour named',
 'wardrobe_bottom':'Very short shorts or a mini-skirt. NEVER trousers/jeans/overalls/leggings.',
 'footwear':'Boots or shoes',
 'ppe':'Only what the job genuinely needs, with its fixings (straps, band over the crown)',
 'lock':'4-5 cheap high-salience items that must not drift',
 'trade':'Short job name, used in error messages',
 'summary':'One sentence: who, doing what, where, when',
 'single_motion':'THE one repeated motion, with one tool. If you need the word "then", it is two clips.',
 'tool_name':'The tool in CAPS — never a bare trade noun',
 'tool_geometry':'Size, silhouette, named parts, material — what it actually looks like',
 'technique':'HOW THE JOB IS REALLY DONE. Research it. This is the field that decides realism.',
 'grip':'Occlusion on a named part: fingers silhouetted, highlight broken, thumb opposed',
 'body_dynamics':'Forces, load path through the body, what the weight actually does to her',
 'first_frame_material':'What the MATERIAL looks like at 0.0s — untouched',
 'final_frame_material':'What the MATERIAL looks like at 15.0s — visibly, unmistakably changed',
 'byproduct':'Debris: origin, trajectory, where it comes to rest, and that it persists',
 'contamination':'What ends up ON HER — must be the SAME material/colour she is applying',
 'stage_done':'Three things already completed before the clip starts',
 'stage_leftovers':'Three tools from the previous step still lying about',
 'stage_banned':'Three objects that must NOT appear because they belong to another stage',
 'set_inventory':'A counted list of what is in frame and where',
 'static_props':'What sits still and must never move on its own',
 'load_path':'What physically carries every load — nothing ends in mid-air',
 'light_fixture':'The actual light source in the world',
 'light_position':'Where it is relative to her and the camera',
 'light_shadow':'Where the shadows fall and how hard they are',
 'light_not_lit':'What is therefore NOT lit — naming the darkness forces the geometry',
 'camera_move':'ONE move: static, push in, pull out, pan, truck, tilt, arc, tracking',
 'camera_anchor':'A named object in frame the camera is positioned relative to',
 'camera_flank':'Which side the camera stays on — it never crosses',
 'framing':'How big she is in frame and how far the lens is. Must be close, and her whole head must fit.',
 'work_height':'The height of the surface she works at — WAIST TO SHOULDER. Never the ground, never '
               'kneeling or crouching: a ground-level job renders as 15 seconds of a bent back.',
 'beat_normal_open':'0-3s real time: the action and its first visible result',
 'beat_hyperlapse_1':'3-6s sped up: the same real cycle repeating, progress visible',
 'beat_wardrobe_adjust':'6-8s NO tool work: she hitches her shorts, tugs her bra strap straight, peels the damp top off her sternum, wipes sweat. Buys runtime and cuts job-time malfunctions.',
 'beat_slowmo':'8-10s at ~70%: the human beat',
 'beat_hyperlapse_2':'9-13s sped up: work continues to near-completion',
 'beat_completion':'13-15s real time: the finished work fills the frame',
 'soundscape':'Space acoustics + max 3 elements, ducking under any line',
 'dialogue':'OPTIONAL. Max ~22 words. Leave blank for a silent clip.',
}


def blank_template():
    """The BIG LIST — every element, with a note on what goes in it. Fill and render."""
    t = {}
    for f in REQUIRED + OPTIONAL:
        t[f] = ""
    return t


def render_json(s):
    """Same scene, emitted as JSON. H3's encoder is Qwen3-VL — an LLM — so it reads a labelled
    object directly, and a labelled field cannot be skimmed past the way a clause in prose can."""
    validate(s)
    import json as _json
    doc = {
        "subject": {k: s[k] for k in ('ethnicity_age','build','hair','wardrobe_top','wardrobe_bottom',
                                      'footwear','ppe','lock')},
        "hard_rules": {"legwear": NO_PANTS, "body": NOT_CURVY, "top": BRA_READ, "framing": SCALE,
                       "head_must_be_in_frame": HEAD_IN_FRAME, "posture": UPRIGHT,
                       "tool_is_one_object": TOOL_LOCK,
                       "performance": EXPERT, "material_causality": ONLY_WHERE,
                       "text": NO_TEXT, "continuity": ANTI_DRIFT, "closing": CLOSING},
        "the_one_motion": s['single_motion'],
        "tool_in_every_beat": (f"In every beat below she is holding {s['tool_name']} and nothing else. "
                               f"{TOOL_LOCK}"),
        "what_must_not_happen": FORBIDDEN,
        "job": {k: s[k] for k in ('trade','summary','tool_name','tool_geometry','technique','grip',
                                  'body_dynamics')},
        "state_change": {"first_frame": s['first_frame_material'], "final_frame": s['final_frame_material'],
                         "byproduct": s['byproduct'], "on_her": s['contamination']},
        "site": {k: s[k] for k in ('stage_done','stage_leftovers','stage_banned','set_inventory',
                                   'static_props','load_path')},
        "light": {k: s[k] for k in ('light_fixture','light_position','light_shadow','light_not_lit')},
        "camera": {k: s[k] for k in ('camera_move','camera_anchor','camera_flank','framing','work_height')},
        "beats": {"0-3s_normal": s['beat_normal_open'], "3-6s_hyperlapse": s['beat_hyperlapse_1'],
                  "6-8s_she_adjusts_herself": s['beat_wardrobe_adjust'],
                  "8-10s_slowmo": s['beat_slowmo'], "10-13s_hyperlapse": s['beat_hyperlapse_2'],
                  "13-15s_completion": s['beat_completion']},
        "look": PHONE,
        "dialogue": s.get('dialogue', ''),
    }
    return (_json.dumps(doc, indent=1, ensure_ascii=False)
            + f"\n\n|| overall_soundscape: {s['soundscape']} || non_diegetic_music: N/A")


def validate(s):
    """Refuse to build an incomplete scene. This is the guard the v8 batch did not have."""
    missing = [f for f in REQUIRED if not str(s.get(f, '')).strip()]
    if missing:
        raise ValueError(f"scene '{s.get('trade','?')}' is missing required fields: {missing}")
    bad = [w for w in ('trousers', 'jeans', 'pants', 'overalls', 'leggings')
           if w in s['wardrobe_bottom'].lower()]
    if bad:
        raise ValueError(f"scene '{s['trade']}' has forbidden legwear in wardrobe_bottom: {bad}")
    # v9-roller-paint shipped a woman painting in RED while covered in WHITE paint. The material on
    # her body must be named as the SAME material she is applying, or the clip contradicts itself.
    if 'same' not in s['contamination'].lower() and 'matching' not in s['contamination'].lower():
        raise ValueError(f"scene '{s['trade']}': contamination must state it is the SAME material/"
                         f"colour she is applying (v9-roller-paint painted red while covered in white)")
    # FRAMING guard — H3_SCREEDER_0043 rendered her as an unreadable speck at the end of the bay.
    # A shot-size field that says "wide" reintroduces exactly that defect, so refuse it outright.
    fr = s['framing'].lower()
    wide = [w for w in ('wide shot', 'establishing', 'from a distance', 'far back', 'long shot',
                        'aerial', 'drone') if w in fr]
    if wide:
        raise ValueError(f"scene '{s['trade']}': framing asks for a distant shot ({wide}). She must stay "
                         f"close and large in frame — see H3_SCREEDER_0043.")
    # POSTURE guard — v11 trench-dig. A job at ground level renders as fifteen seconds of a bent back
    # with her face never once in frame, whatever the beats ask for. This is a job-SELECTION law: the
    # only reliable fix is to not choose the job, so the schema refuses it at authoring time.
    # ⚠ The guard must be NEGATION-AWARE. A correct scene says "standing, and never crouching to the
    # sill" — a naive substring test fails that good scene while a bad one is written the same way.
    # Split into clauses and only judge the clauses that are not negated.
    import re as _re
    clauses = [c for c in _re.split(r'[,;.]| and | but ', s['work_height'].lower())
               if not _re.search(r'\b(never|not|no|without|rather than|instead of)\b', c)]
    ground = sorted({w for c in clauses
                     for w in ('ground level', 'on the ground', 'kneeling', 'on her knees', 'crouched',
                               'crouching', 'squatting', 'floor level', 'at her feet', 'ankle height')
                     if w in c})
    if ground:
        raise ValueError(f"scene '{s['trade']}': work_height is at ground level ({ground}). The surface "
                         f"must sit between her waist and her shoulders — a ground-level job renders as "
                         f"15 seconds of a bent back with no face (see v11 trench-dig).")
    # ONE MOTION guard — the 2026-08-05 regression. Multi-step procedures always failed.
    low = s['single_motion'].lower()
    hits = [w for w in MULTI_STEP_WORDS if w in low]
    if hits:
        raise ValueError(f"scene '{s['trade']}': single_motion describes a SEQUENCE ({hits}). "
                         f"A clip is ONE repeated motion with ONE tool — split this into two clips.")
    return True


def render(s):
    """Schema -> the six-section H3 prompt. Every field lands somewhere; none can be dropped."""
    validate(s)
    wardrobe = (f"{s['wardrobe_top']}, {s['wardrobe_bottom']}, bare legs, {s['footwear']}")
    keep = "(unchanged: sports bra, very short shorts, bare legs)"
    return (
f"subject_definitions: <Subject 1> — {s['ethnicity_age']} {s['build']} {NOT_CURVY} {s['hair']} "
f"SHE WEARS: {wardrobe}. {BRA_READ} {NO_PANTS} PPE: {s['ppe']} Lock: {s['lock']}.\n\n"
f"summary: {s['summary']}\n\n"
f"retention_analysis: <Subject 1> ([Shot 1]): fully_preserved — identity, {s['lock']}, and her bare legs, "
f"unchanged for 15 seconds; never in trousers at any point; {ANTI_DRIFT}.\n\n"
f"detailed_description: FIRST FRAME: {s['first_frame_material']}\n"
f"FINAL FRAME at 15.0s: {s['final_frame_material']}\n"
f"THE TOOL: {s['tool_name']} — {s['tool_geometry']}\n"
f"HOW THE JOB IS REALLY DONE: {s['technique']} {ONLY_WHERE}\n"
f"GRIP: {s['grip']}\nBODY: {s['body_dynamics']}\n"
f"STAGE: already done — {s['stage_done']} Left from that step: {s['stage_leftovers']} "
f"NOT present: {s['stage_banned']}\n"
f"SET, fixed and persisting: {s['set_inventory']}\n"
f"STATIC PROPS — these sit exactly where they are and DO NOT MOVE, slide, drift or reposition "
f"themselves at any point: {s['static_props']}. If any object changes position it is because she "
f"physically picks it up and moves it ON CAMERA.\n"
f"LOAD PATH: {s['load_path']} Nothing ends in mid-air.\n"
f"LIGHT: {s['light_fixture']}, {s['light_position']}. Shadows: {s['light_shadow']}. Not lit: "
f"{s['light_not_lit']}.\n"
f"CAMERA, separate from subject motion: {s['camera_move']}, anchored on {s['camera_anchor']}; the camera "
f"stays on {s['camera_flank']}.\n{SCALE} SHOT SIZE: {s['framing']}\n{HEAD_IN_FRAME}\n"
f"POSTURE: {UPRIGHT} She works at {s['work_height']}.\n{EXPERT}\n"
f"THE ONE MOTION, repeated for the whole clip: {s['single_motion']} She does nothing else with her "
f"hands at any point. In every beat she is holding {s['tool_name']} and nothing else. {TOOL_LOCK}\n"
f"WHAT MUST NOT HAPPEN:\n- " + "\n- ".join(FORBIDDEN) + "\n"
f"BEATS — normal, hyperlapse, wardrobe beat, slow-motion, hyperlapse, completion shot.\n"
f"[0-3s] NORMAL SPEED. {s['beat_normal_open']} {keep}\n"
f"[3-6s] HYPERLAPSE, accelerated but mechanically correct — every cycle is the same real sequence. "
f"{s['beat_hyperlapse_1']} {keep}\n"
f"[6-8s] SHE ADJUSTS HERSELF — no tool work at all in this beat. {s['beat_wardrobe_adjust']} {keep}\n"
f"[8-10s] SLOW MOTION at about seventy percent speed. {s['beat_slowmo']} {keep}\n"
f"[10-13s] HYPERLAPSE resumes. {s['beat_hyperlapse_2']}\n"
f"[13-15s] NORMAL SPEED, THE COMPLETION SHOT. {s['beat_completion']} The shot ends on the finished work, "
f"not on her face.\n"
f"BYPRODUCT: {s['byproduct']}\nON HER: {s['contamination']}\n{NO_TEXT} {PHONE} {CLOSING}"
f" || overall_soundscape: {s['soundscape']} || non_diegetic_music: N/A")


if __name__ == '__main__':
    # prove the guard fires — this is the v8 bug, caught instead of shipped
    broken = {f: 'x' for f in REQUIRED}
    broken['wardrobe_bottom'] = ''
    try:
        render(broken)
        print("GUARD FAILED — an incomplete scene was allowed through")
    except ValueError as e:
        print("GUARD OK  ->", e)
    broken['wardrobe_bottom'] = 'heavy canvas work trousers'
    try:
        render(broken)
        print("PANTS GUARD FAILED")
    except ValueError as e:
        print("PANTS GUARD OK ->", e)
    # new 2026-08-06: the framing guard, from H3_SCREEDER_0043
    ok = {f: 'x' for f in REQUIRED}
    ok['wardrobe_bottom'] = 'very short shorts'
    ok['contamination'] = 'the same material she is applying'
    ok['framing'] = 'a wide establishing shot of the whole site'
    try:
        render(ok)
        print("FRAMING GUARD FAILED")
    except ValueError as e:
        print("FRAMING GUARD OK ->", e)
    print(f"\n{len(REQUIRED)} required fields, {len(OPTIONAL)} optional")
