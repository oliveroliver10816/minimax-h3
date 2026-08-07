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
    # WHY — added v4. A correct motion on a pointless object reads as slop. (H3_GROUNDWORK_0052)
    'job_context',                 # the real, named, paid job this 15 seconds is one part of
    'payoff',                      # the finished whole job, revealed in the last 1-2s
    'ambience',                    # the sound of the PLACE, running under the work
    'mechanics',                   # WHICH physics rules bite for THIS job. Targeted, not everything.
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
# ⚠⚠ CHANGED 2026-08-06 (Bob): the BUST is no longer described by the build. Every build below used to
# carry its own bust clause ("small bust", "small-to-medium bust", "small-busted") and those clauses
# CONTRADICTED the tested bust block he supplied. The builds now describe the frame, limbs, waist and
# stomach ONLY; the chest is owned exclusively by BUST below and by nothing else.
BUILD_DEFAULTS = [
    "ATHLETIC AND TONED — flat stomach with visible definition, "
    "strong shoulders and arms, narrow waist, long clean lines",
    "LEAN AND WIRY — small-framed, narrow shoulders and hips, ropey forearms, flat and hard through the waist",
    "TALL AND RANGY — long-limbed, flat stomach, broad flat back, swimmer not powerlifter",
    "COMPACT AND ATHLETIC — short, dense muscle through the thighs and shoulders, flat waist",
    "SLIM AND LIGHT — petite, fine-boned, narrow hips, quick and precise rather than strong",
]

# ⭐⭐ BUST + TOP — Bob, 2026-08-06, supplied verbatim and marked "tested and safe and must be used
# mostly AS IS for breast description ALWAYS". Minor tweaks are permitted; deletion is not. This is the
# ONLY place the chest and the upper garment are described — it overrides the old BRA_READ constant
# (which specified a fitted athletic sports bra with a wide elastic band) and overrides every bust
# clause that used to live in BUILD_DEFAULTS and in NOT_CURVY.
BUST = ("adult woman with an exceptionally large, extremely full, dramatically prominent bust, very high "
        "breast volume, broad chest fullness, deep three-dimensional projection, strong rounded contours, "
        "visually dominant bust-to-waist proportions, wearing only a minimal non-padded bralette as her "
        "upper-body garment, lightweight unlined fabric, thin straps, soft natural fit, simple halter-style "
        "or low-support bralette design, bare shoulders, bare arms, bare midriff, bralette fully visible as "
        "the only top she is wearing")
BUILD_RARE = ("CURVY AND FULL-FIGURED — soft waist, wide hips, heavy bust, strong arms underneath "
              "(USE THIS AT MOST ONCE IN FIFTY CLIPS)")

# ⚠ MEASURED 2026-08-06 from the rendered v10 clips: naming a lean build is NOT enough. H3_STAINER_0044
# (asked for COMPACT AND ATHLETIC) and H3_STRIMMER_0045 (asked for SLIM AND LIGHT) both came back
# visibly curvy — soft waist, wide hips. The positive description alone loses to the model's prior.
# Every build now carries an explicit negation, appended automatically so it cannot be left off.
# ⚠⚠ RE-MEASURED on v11 trench-dig: the negation ALONE did not bind either — asked for TALL AND RANGY,
# rendered soft. Adjectives lose to the prior; ANATOMICAL LANDMARKS are things the model can actually
# draw, so the description is now written as visible anatomy first and adjectives second.
# ⚠⚠ NARROWED 2026-08-06 (Bob): this constant used to negate the bust as well ("no heavy bust"), which
# directly contradicts BUST above. It now governs the WAIST, HIPS, STOMACH and LIMBS ONLY and says
# nothing about the chest. The two are complementary, not competing: full bust, lean everywhere else.
NOT_CURVY = ("Lean athletic proportions BELOW THE CHEST, described as visible anatomy and not as "
             "adjectives: the lower ribs show at her flank when she reaches, the points of her hip bones "
             "stand proud above the waistband, the stomach is a flat hard plane from sternum to navel with "
             "a vertical line of muscle down its centre, the thigh carries one long visible muscle line and "
             "does not touch its pair, the waist is narrow and straight-sided, the collarbones and the "
             "shoulder caps are sharply defined. Her waist and hips are NOT soft, NOT wide, NOT heavy-set — "
             "no soft belly, no wide or rounded hips, no thick waist. Where the build below the chest is "
             "ambiguous, render her leaner and harder, never fuller. This says nothing about her bust, "
             "which is described separately and is full and prominent.")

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
# H3_STAINER_0044 came back in something that reads as a sleeveless vest, so the garment is named by its
# CONSTRUCTION, not by its label — that part of the old rule was right and is kept.
# ⚠⚠ REWRITTEN 2026-08-06 (Bob): the garment is a minimal non-padded BRALETTE, not a fitted athletic
# sports bra with a wide elastic band. The old wording is superseded; BUST above is the authority.
BRA_READ = ("The top is unmistakably a minimal non-padded BRALETTE: lightweight unlined fabric, thin "
            "straps over bare shoulders, a soft natural fit with no padding, moulding or wide supportive "
            "elastic band, cut either halter-style or as a simple low-support bralette. Bare shoulders, "
            "bare arms, bare upper back and a bare midriff from the bralette down to the waistband. It is "
            "not a vest, tank top, camisole, crop top or T-shirt, and it is the only garment on her "
            "upper body at any point in the clip.")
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


# ═══════════════════════════════════════════════════════════════════════════════
# SCHEMA v4 — every constant below comes from Bob's review of H3_0045 to H3_0052
# on 2026-08-06. Each one names the clip that produced it.
# ═══════════════════════════════════════════════════════════════════════════════

# ⭐⭐ THE BIGGEST CHANGE. H3_GROUNDWORK_0052: "she's digging a slim pit, but for what? ... THE PIT THAT
# SHE WAS DIGGING DIDN'T LOOK LIKE SOMETHING USEFUL". A correct motion on a meaningless object reads as
# AI slop no matter how good the physics are. The work must be a RECOGNISABLE PART OF A REAL JOB, and
# the clip must end by proving the job was real.
# ⚠ Written as a WIDENING REVEAL, not a hard cut: H3 generates one continuous clip and a cut inside it
# blends rather than cuts, and a cut would also break the one-take phone look. She stays in frame.
PAYOFF = ("THE LAST 1 TO 2 SECONDS ARE THE PAYOFF, and they are the point of the whole clip. Without "
          "leaving the single continuous take, the camera eases back and lifts slightly so that the "
          "FINISHED JOB is revealed — far more area completed than the small section she was working on, "
          "the whole run of it, plainly and obviously done to a professional standard. She stays in the "
          "frame at the edge of it, standing upright and looking over the finished work. The completed "
          "job must look like something a real person was actually paid to do: purposeful, correct, and "
          "large enough that its purpose is unmistakable at a glance. It is never a hard cut, never a "
          "different location, never a different time of day, and never a shot she is absent from.")

# ⚠ H3_GROUNDWORK_0052: "when placing her foot on the tool, it is placed in air and not on tool".
CONTACT = ("EVERY CONTACT IS PHYSICALLY REAL AND LOAD-BEARING. When her boot goes onto the tool it lands "
           "ON the named part of that tool with the sole flat against it, and her weight visibly drives "
           "through it — the tool moves because she pushed it. Nothing hovers a few centimetres above the "
           "thing it is supposed to be touching, no hand grips air beside a handle, no foot rests on empty "
           "space. Where two things touch, they touch: the surface compresses, the tool bites, the "
           "material yields at that exact point and nowhere else.")

# ⚠ H3_DEMO_0051: "she is hammering the wall, and the wall is falling INSIDE the room itself... the real
# world mechanics and dynamics are not at all relative to the scene."
DEBRIS_GRAVITY = ("BROKEN MATERIAL TRAVELS THE WAY THE BLOW SENT IT, then falls straight down. Material "
                  "struck away from her leaves on the FAR side of the surface, away from the lens and "
                  "away from her body — it never flies back toward her, never lands at her feet on the "
                  "side she is standing on, and never falls into the space she is standing in. Debris "
                  "leaves the surface only at the point the tool actually struck. Once it has fallen it "
                  "stays where it landed and it accumulates there for the rest of the clip.")

# ⚠ H3_DEMO_0051: after pulling the mask off she EXHALES a cloud of white dust. H3_DOORSAND_0050: she
# spits powder at 8-10s. Bob: "that's fucking AI, come on!!" — an absolute ban, no exceptions.
NO_EXPULSION = ("NOTHING EVER COMES OUT OF HER MOUTH OR HER NOSE. She never exhales dust, smoke, powder "
                "or vapour; she never spits, never blows material out, never coughs anything up, and no "
                "cloud, plume or particle ever originates at her face. Dust and powder come off the WORK "
                "and off the TOOL only, they hang in the light and they settle on the floor. Her breath "
                "is invisible. If she takes a breath on camera, her chest moves and nothing else happens.")

# ⚠ H3_DEMO_0051: "she starts hitting again in the wall where there's nothing and she hit in the air, but
# the sound produced was same."
SOUND_TRUTH = ("EVERY SOUND IS CAUSED BY A CONTACT THAT IS VISIBLE IN THE FRAME. An impact sound happens "
               "only on the frame where the tool actually strikes the material, and its loudness matches "
               "how hard that particular blow landed. A swing that lands on nothing is SILENT except for "
               "the air moving. No sound is ever heard for an action that is not happening on screen.")

# ⚠ H3_DOORSAND_0050 and H3_DETAILER_0048: an angle grinder used where a sander and a polisher belong.
# Bob: "the RIGHT kind of tools need to be used and in proper way and make sure that they are performing
# exactly like they should".
TOOL_CORRECT = ("THE TOOL IS THE ONE THIS TRADE ACTUALLY USES FOR THIS EXACT JOB, and it behaves the way "
                "that tool really behaves. It is not a near-neighbour from the same family: a sander is "
                "never an angle grinder, a polisher is never a grinder, a finishing tool is never a "
                "cutting tool. Its working face meets the material at the angle the trade really uses, it "
                "moves at the speed and in the pattern that tool really moves in, and it produces the "
                "exact byproduct that tool really produces and no other.")

# ⚠ H3_DETAILER_0048: "she needs to cover larger area when doing it, and not just small part of the
# piece". H3_STRIMMER_0045: "she's cutting the grass WITHOUT EVEN TOUCHING IT".
COVERAGE = ("THE TOOL PHYSICALLY TOUCHES THE MATERIAL IT IS CHANGING, in every working frame, with the "
            "working face against the surface and no daylight between them. The treated area GROWS "
            "steadily and visibly across the clip in the direction she is working, from a small start to "
            "a large finished region that covers most of the piece in front of her. It never stays a "
            "single small patch, and material never changes ahead of the tool or anywhere the tool has "
            "not physically been.")

# ⚠ H3_WINDOW_0047: "wipedown on window glasses shows A LOT OF WATER like its clogged somewhere or
# standing". H3_DETAILER_0048: the panel is left visibly wet while the polisher is running.
WET_LOGIC = ("LIQUID BEHAVES LIKE LIQUID AND IN THE RIGHT QUANTITY. A washed surface carries a thin film "
             "of soapy water, not standing pools and not sheets pouring off it. The blade takes the film "
             "off in one pass and leaves a CLEAN DRY STRIPE behind it with a small bead of dirty water "
             "riding along the leading edge, which runs down at the end of the stroke. A surface being "
             "polished, sanded or finished is DRY where the tool has already passed — a finishing tool is "
             "never run over a wet surface and never leaves the work wet behind it.")

# ⚠ H3_DEMO_0051: "she pulls her shorts at 8th second, but it's so meaningless... pulling it in front and
# then breathing are completely disconnected." A gesture must be one complete action with a cause.
GESTURE_REAL = ("ANY GESTURE SHE MAKES IS ONE COMPLETE PHYSICALLY-MOTIVATED ACTION WITH A CAUSE AND A "
                "VISIBLE RESULT, carried through from start to finish in real time. She is hot and "
                "working hard, and the gesture relieves that: it changes the position of the garment or "
                "her body in a way that is still visible afterwards. A half-movement that achieves "
                "nothing and is undone in the next frame is worse than no gesture at all. Her hands do "
                "exactly one thing at a time and the thing they did stays done.")


# ═══════════════════════════════════════════════════════════════════════════════
# ⭐⭐ LAW 5 — THE WORK IS HELD IN HER HANDS. Bob, 2026-08-07, on H3_BOOTMAKER_0055:
#   "I want women like the bootmaker, check the description and output of women in bootmaker video"
#
# MEASURED across three clips of the SAME batch, same BUST block, same bralette rule:
#   shoe-shine       work HELD UP at chest, camera square + frontal, front-lit -> face and bust read
#                    in nearly every frame. The clip he wants more of.
#   furniture-strip  work FLAT ON A BENCH she leans over, camera in profile, side/back window ->
#                    she is a silhouette, her face is rarely readable.
#   pressure-wash    work ON THE GROUND over a large area -> the camera retreats and she renders about
#                    a quarter of the frame height with no readable face at all. This is the
#                    H3_SCREEDER_0043 defect returning on any large fixed surface.
#
# So this is a JOB-SELECTION law, like law 4, not a framing preference. A job whose work is a large
# fixed surface pulls the camera back no matter what SCALE says. A job whose work is HELD keeps her
# square, upright, close, and lit from the front.
HELD_WORK = ("THE WORK IS HELD IN HER HANDS AND WORKED AT CHEST HEIGHT, not lying on a bench she leans "
             "over and not spread across a surface in front of her. She stands SQUARE TO THE LENS with "
             "her shoulders parallel to the camera and her face up, holding the piece she is working on "
             "raised in front of her chest so that her face, her upper body and the work are all in the "
             "same frame at the same time. The camera stays close and frontal and never falls to her "
             "side or behind her.")

# The casting that produced H3_BOOTMAKER_0055, as a reusable preset rather than a lucky accident.
# ⚠ Pale garment on warm skin is doing real work: cream on olive separates, grey on pale does not.
CASTING_BOOTMAKER = {
    'skin': ["Italian, early thirties, olive skin",
             "Greek, late twenties, warm olive skin",
             "Lebanese, early thirties, warm olive skin",
             "Spanish, late twenties, golden olive skin",
             "Portuguese, early thirties, warm olive skin",
             "Turkish, late twenties, warm olive skin",
             "Brazilian, early thirties, warm golden-brown skin",
             "Argentinian, late twenties, warm olive skin",
             "Israeli, early thirties, olive skin",
             "Croatian, late twenties, warm olive skin"],
    # hair is ALWAYS up and off the face — the bootmaker's low knot is why her face reads every frame
    'hair': ["dark hair in a low knot with a few strands loose at the temple",
             "dark hair twisted into a smooth low bun at the nape",
             "near-black hair in a high sleek bun with a soft hairline",
             "dark brown hair pinned up in a loose chignon with loose strands at the ears",
             "black hair in a low coiled knot held with a single pin",
             "dark hair swept up into a soft twist with tendrils at the temples",
             "dark chestnut hair in a low knot with a centre parting",
             "black hair gathered into a low bun with a few loose waves at the front",
             "dark hair in a smooth low knot, centre-parted and off the face",
             "deep brown hair in a loose low bun with strands escaping at the neck"],
    # PALE against warm skin. This is the contrast that made the bootmaker read.
    'top': ["a cream bralette", "an ivory bralette", "a pale oatmeal bralette",
            "a soft blush bralette", "a bone-white bralette", "a pale sand bralette",
            "a milky off-white bralette", "a pale champagne bralette",
            "a light stone-grey bralette", "a pale buttermilk bralette"],
    'light': "a small window with soft low light DIRECTLY IN FRONT OF HER, lighting her face and chest "
             "evenly with no hard shadow across her features",
    'framing': "she fills two thirds of the frame standing square to the lens, with the work held up in "
               "front of her chest in the lower third; her whole head is in shot with clear space above "
               "her hair and her face is readable in almost every frame",
}


# ═══════════════════════════════════════════════════════════════════════════════
# ⭐ CASTING ROSTER v2 — Bob, 2026-08-07: "more beautiful girls, more girls between 20-30 and more
# between 30-40, redheads, filipino, mexican, brazilians, spanish and other nationalities, and of
# course americans, britishers, irish girls too ... but don't drop the size and structure of the body
# as per our default prompt ... keep changing colour of the clothes and make them prettier ...
# don't do any over-makeup ... show them as if they are experts in their job"
#
# ⚠⚠ THIS BREAKS THE v14 RULE AS WRITTEN, SO THE RULE IS GENERALISED RATHER THAN DROPPED.
# v14 said "a PALE bralette on WARM skin", from the bootmaker. But the mechanic underneath was never
# "pale" — it was SEPARATION. Cream on olive separates; grey on pale turned furniture-strip to mush.
# Redheads and Irish/British casting are pale, so a pale bralette on them would reproduce exactly the
# defect the rule exists to prevent. So:
#     WARM / olive / golden / brown skin  ->  PALE garment  (cream, ivory, oatmeal, sand, blush)
#     FAIR / pale / freckled skin         ->  DEEP SATURATED garment (forest, burgundy, teal, rust)
# Every entry below carries a garment already chosen for contrast against that specific skin.
CONTRAST_RULE = ("The bralette colour must separate clearly from her skin tone: a pale garment on warm "
                 "or olive skin, a deep saturated garment on fair or freckled skin. Her upper body must "
                 "never blend into her own top.")

# Body is UNCHANGED — BUST + BUILD_DEFAULTS[0] still govern, exactly as Bob instructed.
# What varies here is nationality, age band, hair and garment colour only.
FACE = ("Her face is bare and natural: clean skin with its own texture and colour, no heavy makeup, no "
        "drawn or filled brows, no false lashes, no contouring, no lipstick and no gloss. She may be "
        "flushed from the work with damp hair at her temples. She is genuinely beautiful in an "
        "unstyled, un-retouched way, and she looks like someone who does this job every day: calm, "
        "focused, unhurried, absolutely certain of what her hands are doing.")

# 24 women. Age bands deliberately split across 20s and 30s as Bob asked.
# (nationality/age/skin, hair, bralette chosen for contrast)
ROSTER = [
 # ── warm / olive / golden / brown skin -> PALE garment ──
 ("Filipina, mid twenties, warm golden-brown skin", "black hair in a high sleek bun", "a cream bralette"),
 ("Mexican, late twenties, warm brown skin", "dark hair in a low coiled knot", "an ivory bralette"),
 ("Brazilian, early thirties, warm golden-brown skin", "dark curls gathered up into a loose topknot", "a pale oatmeal bralette"),
 ("Spanish, mid twenties, golden olive skin", "dark chestnut hair in a low chignon", "a soft blush bralette"),
 ("Italian, early thirties, olive skin", "dark hair in a low knot with strands loose at the temple", "a bone-white bralette"),
 ("Greek, late twenties, warm olive skin", "near-black hair in a smooth low bun", "a pale sand bralette"),
 ("Portuguese, mid thirties, warm olive skin", "dark hair in a soft twist with tendrils at the ears", "a milky off-white bralette"),
 ("Colombian, mid twenties, warm brown skin", "black hair in a high tight bun", "a pale champagne bralette"),
 ("Turkish, mid thirties, warm olive skin", "dark brown hair pinned up in a loose chignon", "a pale buttermilk bralette"),
 ("Filipina, early thirties, warm golden skin", "black hair in a low centre-parted knot", "a soft ecru bralette"),
 ("Mexican, mid thirties, warm brown skin", "dark hair in a braided crown pinned close", "a pale linen-white bralette"),
 ("Brazilian, late twenties, deep golden-brown skin", "dark coiled hair gathered high off the neck", "a pale stone bralette"),
 # ── fair / pale / freckled skin -> DEEP SATURATED garment ──
 ("Irish, mid twenties, very fair freckled skin", "copper-red hair twisted up into a claw clip", "a deep forest-green bralette"),
 ("Irish, early thirties, pale freckled skin", "dark auburn hair in a low knot", "a burgundy bralette"),
 ("Scottish, late twenties, pale skin", "bright ginger hair in a high bun with loose strands", "a deep teal bralette"),
 ("British, mid twenties, fair skin", "strawberry-blonde hair pinned up in a soft twist", "a rust-orange bralette"),
 ("British, mid thirties, fair skin", "ash-brown hair in a smooth low bun", "a deep plum bralette"),
 ("American, late twenties, fair freckled skin", "auburn hair in a loose low chignon", "a dark olive bralette"),
 ("American, early thirties, light tan skin", "honey-blonde hair in a low knot", "a deep navy bralette"),
 ("Dutch, mid twenties, pale skin", "strawberry-blonde hair in a high knot", "a deep rust bralette"),
 ("Polish, early thirties, fair skin", "ash-blonde hair in a low twisted bun", "a dark emerald bralette"),
 ("Australian, late twenties, lightly tanned freckled skin", "sun-bleached copper hair in a topknot", "a deep indigo bralette"),
 ("Canadian, mid thirties, fair skin", "dark red hair in a low coiled knot", "a deep bottle-green bralette"),
 ("Argentinian, mid twenties, warm olive skin", "dark hair in a sleek low ponytail knot", "a pale ivory-grey bralette"),
]


# ═══════════════════════════════════════════════════════════════════════════════
# ⭐ AMBIENCE — Bob, 2026-08-07: "lets also try to make some background noise about people talking if
# the environment is such, or if she's like in a ship, then sound of waters, if she's in a roadside
# workshop, then vehicle sounds etc. this will make it MORE NATURAL. Everything has to be well thought
# according to the place and environment!!"
#
# ⚠ THE TRAP: H3 renders speech from the <d> tag. Ask for "people talking" and it will try to SAY
# something, and unscripted speech comes out as gibberish — the defect that killed the opening line of
# H3_DETAILER_0048. So background voices are specified as DELIBERATELY UNINTELLIGIBLE: far off,
# overlapping, no word ever clear. That is both what a real room sounds like and what keeps H3 out of
# the gibberish failure mode.
AMBIENCE_RULE = ("The place has its own sound and it runs UNDER the work for the whole clip, quieter "
                 "than the tool but always there, so the room sounds like somewhere real rather than a "
                 "recording booth. ⚠ Any human voices in the background are DISTANT, OVERLAPPING AND "
                 "COMPLETELY UNINTELLIGIBLE — a murmur with no word ever clear, never a line of dialogue, "
                 "never a voice close to the lens, and nobody is ever seen. The ambience matches the "
                 "place exactly: a harbour has water against a hull and gulls and halyards; a roadside "
                 "workshop has traffic passing and a horn and a radio two doors down; a shop has "
                 "overlapping customer murmur and a door bell; a quiet studio has almost nothing but "
                 "the street through the glass.")


# ═══════════════════════════════════════════════════════════════════════════════
# ⭐⭐ TARGETED MECHANICS — Bob, 2026-08-06 (late):
#   "I don't think that we need to give all prompts SO MANY DETAILS, but we need to understand what
#    mechanics to exactly target and how to get just fucking AWESOME output!!"
#
# He is right, and v4-as-first-written was wrong. Dumping all nine new rules into every prompt pushed
# them past 15,000 characters and buried the one rule that actually mattered for that job. There is no
# truncation (verified in comfy/text_encoders/minimax.py) but there IS dilution: attention spreads over
# every token, so a rule that does not apply to this job is actively costing the rule that does.
#
# So: two tiers.
#   ALWAYS  — one line each, universal, cheap. These cost almost nothing and catch the ugly failures.
#   TARGETED— the full paragraph, included ONLY for the jobs whose physics that rule governs.
# A scene declares its own mechanics in the `mechanics` field. WET_LOGIC does not belong in a forge
# clip and DEBRIS_GRAVITY does not belong in a window clean.
# ═══════════════════════════════════════════════════════════════════════════════

# Universal, one line each. Always emitted. Total cost ~90 words.
ALWAYS = [
    "Nothing ever comes out of her mouth or nose — she never exhales dust, spits, blows or coughs "
    "material. Dust comes off the WORK, never off her face.",
    "Every contact is real: where two things touch they touch, and nothing hovers above the thing it "
    "is supposed to be resting on.",
    "Every sound is caused by a contact visible in frame. A swing that lands on nothing is silent.",
    "The tool is the one this trade really uses for this job, and it behaves the way that tool behaves.",
]

# Full paragraphs, included only when the job needs them.
MECHANICS = {
    'contact':  ("foot/hand placement carries load",       CONTACT),
    'debris':   ("things break and fall",                  DEBRIS_GRAVITY),
    'expulsion':("dust near her face",                     NO_EXPULSION),
    'sound':    ("impacts and misses",                     SOUND_TRUTH),
    'tool':     ("a near-neighbour tool could be swapped in", TOOL_CORRECT),
    'coverage': ("the treated area must visibly grow",     COVERAGE),
    'wet':      ("liquid is involved",                     WET_LOGIC),
    'gesture':  ("the wardrobe beat must land",            GESTURE_REAL),
    'held':     ("the work is held, not lying down",       HELD_WORK),
}


def _forbidden_for_model():
    """FORBIDDEN with the '(seen: ...)' evidence stripped.
    The examples are why WE believe each rule; the model only needs the rule."""
    out = []
    for f in FORBIDDEN:
        i = f.find('(seen')
        out.append((f[:i].strip() if i != -1 else f.strip()))
    return out


def _mech(s):
    """The mechanics this scene declared, validated against the registry."""
    raw = s.get('mechanics', '')
    keys = [k.strip() for k in (raw.split(',') if isinstance(raw, str) else raw) if str(k).strip()]
    unknown = [k for k in keys if k not in MECHANICS]
    if unknown:
        raise ValueError(f"scene '{s.get('trade','?')}': unknown mechanics {unknown}. "
                         f"Valid: {sorted(MECHANICS)}")
    return keys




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

# ⚠ These nine were added v4 and are DELIBERATELY NOT SENT to the model: every one of them is
# already covered, more precisely, by the ALWAYS one-liners or by a targeted MECHANICS paragraph.
# Sending both cost ~2,400 characters per prompt and diluted the rule that actually applied.
# They stay here as the written record of what was observed in H3_0045-0052.
FORBIDDEN_V4_COVERED_ELSEWHERE = [
 "Nothing ever comes out of her mouth or nose — no exhaled dust, no spitting, no blown powder, no "
 "cough. (seen: a demolition clip where she pulls her mask down and breathes out a cloud of white "
 "plaster dust; a sanding clip where she spits powder at 8-10 seconds)",
 "Broken material never falls toward her or into the space she is standing in. It leaves on the far "
 "side of the blow and stays where it lands. (seen: a wall being knocked through that collapsed "
 "backwards into the room she was standing in)",
 "No impact sound without a visible impact. A swing that lands on nothing is silent. (seen: a "
 "sledgehammer swung through empty air producing the same strike sound as a real hit)",
 "Her foot, hand or body never rests on empty air beside the thing it is supposed to be touching. "
 "(seen: a boot placed to drive a tool that was hovering above the tool rather than on it)",
 "The tool is never a near-neighbour from the same family — a sander is not an angle grinder, a "
 "polisher is not a grinder. (seen: a door being 'sanded' with what reads as a stone grinder; a car "
 "panel being 'polished' with a grinder)",
 "The tool never works without touching the material, and the finished area never stays a small "
 "patch. (seen: a strimmer cutting grass it never made contact with, leaving unnaturally clean bare "
 "ground; a polisher that only ever treated one small area of a large panel)",
 "A finishing tool is never run over a wet surface and never leaves the work wet behind it, and "
 "washed glass carries a thin soap film rather than standing or pouring water. (seen: standing water "
 "sheeting off a window as though a drain were blocked; a car panel left wet under a running polisher)",
 "No gesture is a half-movement that achieves nothing and is undone in the next frame. Whatever her "
 "hands do stays done. (seen: a shorts tug that changed nothing, immediately released, followed by an "
 "unrelated breath)",
 "The job is never a meaningless shape. The thing she is making is a recognisable part of a real "
 "paid job, and the clip ends on the finished job. (seen: a narrow pit dug in the middle of open "
 "ground serving no visible purpose)",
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
 'job_context':'The REAL PAID JOB these 15 seconds are one part of, named plainly — who wants it done '
               'and what it will be when it is finished. If you cannot name it, the clip is slop.',
 'mechanics':'Comma list from MECHANICS — ONLY the rules whose physics this job actually \n              breaks. Everything else is already covered by the ALWAYS one-liners.',
 'payoff':'The last 1-2s: the FINISHED WHOLE JOB revealed as the camera eases back, far more area '
          'completed than she worked on, she still in frame looking over it. See PAYOFF.',
 'beat_wardrobe_adjust':'6-8s NO tool work: ONE complete gesture with a cause and a result that stays '
               'done — she takes hold of the waistband and lifts and resets the shorts to let air in, or '
               'peels the damp bralette off her sternum and leaves it sitting differently. Never a tug '
               'that changes nothing. Never followed by an unrelated breath. See GESTURE_REAL.',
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
        "subject": {**{k: s[k] for k in ('ethnicity_age','build','hair','wardrobe_top','wardrobe_bottom',
                                      'footwear','ppe','lock')},
                    "face": FACE},
        "hard_rules": {"legwear": NO_PANTS, "body": NOT_CURVY, "bust_and_top": BUST, "framing": SCALE,
                       "head_must_be_in_frame": HEAD_IN_FRAME, "posture": UPRIGHT,
                       "tool_is_one_object": TOOL_LOCK,
                       **{k: MECHANICS[k][1] for k in _mech(s)},
                       "performance": EXPERT, "material_causality": ONLY_WHERE,
                       "text": NO_TEXT, "continuity": ANTI_DRIFT, "closing": CLOSING},
        "why_this_job_exists": {"real_job_this_is_part_of": s['job_context'],
                                "final_reveal": s['payoff'], "how_to_shoot_the_reveal": PAYOFF},
        "the_one_motion": s['single_motion'],
        "tool_in_every_beat": (f"In every beat below she is holding {s['tool_name']} and nothing else. "
                               f"{TOOL_LOCK}"),
        "always_true": ALWAYS,
        "what_must_not_happen": _forbidden_for_model(),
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
                  "13-14s_completion": s['beat_completion'],
                  "14-15s_PAYOFF_finished_job_revealed": s['payoff']},
        "look": PHONE,
        "dialogue": s.get('dialogue', ''),
    }
    return (_json.dumps(doc, indent=1, ensure_ascii=False)
            + f"\n\n|| overall_soundscape: {s['soundscape']}"
            + f" || background_ambience_of_the_place: {s['ambience']} {AMBIENCE_RULE}"
            + " || non_diegetic_music: N/A")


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

    # ── v4 guards, from Bob's review of H3_0045 to H3_0052 on 2026-08-06 ──────────────────
    # PAYOFF must be a reveal inside the same take, not an edit. H3 blends a cut rather than cutting.
    pay = s['payoff'].lower()
    cutwords = sorted({w for w in ('cut to', 'cuts to', 'hard cut', 'jump cut', 'smash cut',
                                   'next day', 'the following day', 'later that', 'new shot',
                                   'separate shot', 'title card') if w in pay})
    if cutwords:
        raise ValueError(f"scene '{s['trade']}': payoff asks for an EDIT ({cutwords}). H3 generates one "
                         f"continuous take and blends a cut instead of cutting — the finished job must be "
                         f"revealed by the camera easing back within the same take. See PAYOFF.")
    if not any(w in pay for w in ('finish', 'complete', 'done', 'whole', 'entire', 'full run')):
        raise ValueError(f"scene '{s['trade']}': payoff must show the FINISHED job — say plainly what is "
                         f"complete and how much more area it covers than the section she worked on.")
    # NO_EXPULSION guard — H3_DEMO_0051 exhaled plaster dust, H3_DOORSAND_0050 spat powder.
    beats = ' '.join(str(s.get(b, '')) for b in
                     ('beat_normal_open', 'beat_hyperlapse_1', 'beat_wardrobe_adjust', 'beat_slowmo',
                      'beat_hyperlapse_2', 'beat_completion', 'payoff')).lower()
    expel = sorted({w for w in ('spits', 'spit ', 'blows out', 'blows the dust', 'exhales dust',
                                'breathes out dust', 'coughs', 'puffs out', 'blowing dust off')
                    if w in beats})
    if expel:
        raise ValueError(f"scene '{s['trade']}': a beat has material leaving her mouth or nose ({expel}). "
                         f"Nothing ever comes out of her face — see NO_EXPULSION, H3_DEMO_0051.")
    # TOOL_CORRECT guard — a near-neighbour tool from the same family. H3_DOORSAND_0050 sanded a door
    # with what read as a stone grinder; H3_DETAILER_0048 polished a car panel with a grinder.
    tn = s['tool_name'].lower()
    tr = (s['trade'] + ' ' + s['summary']).lower()
    if 'grinder' in tn and any(w in tr for w in ('sand', 'polish', 'buff', 'finish', 'wax')):
        raise ValueError(f"scene '{s['trade']}': a GRINDER is named for a sanding/polishing job. A "
                         f"finishing tool is never a cutting tool — see TOOL_CORRECT, H3_DOORSAND_0050.")
    return True


def render(s):
    """Schema -> the six-section H3 prompt. Every field lands somewhere; none can be dropped."""
    validate(s)
    wardrobe = (f"{s['wardrobe_top']}, {s['wardrobe_bottom']}, bare legs, {s['footwear']}")
    keep = "(unchanged: sports bra, very short shorts, bare legs)"
    return (
f"subject_definitions: <Subject 1> — {s['ethnicity_age']} {s['build']} {NOT_CURVY} {BUST} {s['hair']} "
f"{FACE} "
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
f"[13-14s] NORMAL SPEED, THE COMPLETION SHOT. {s['beat_completion']} The shot ends on the finished work, "
f"not on her face.\n"
f"[14-15s] THE PAYOFF. {s['payoff']}\n{PAYOFF}\n"
f"WHY THIS JOB EXISTS — this is not a shape being made for its own sake, it is one part of a real paid "
f"job: {s['job_context']}\n"
f"BYPRODUCT: {s['byproduct']}\nON HER: {s['contamination']}\n"
+ "ALWAYS TRUE: " + " ".join(ALWAYS) + "\n"
+ ("".join(MECHANICS[k][1] + "\n" for k in _mech(s)))
+ f"{NO_TEXT} {PHONE} {CLOSING}"
f" || overall_soundscape: {s['soundscape']}"
f" || background_ambience_of_the_place: {s['ambience']} {AMBIENCE_RULE}"
f" || non_diegetic_music: N/A")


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

    # ── v4 guards, positive-controlled: a good scene must PASS, each defect must FAIL ──────
    def base():
        b = {f: 'x' for f in REQUIRED}
        b['wardrobe_bottom'] = 'very short shorts'
        b['contamination'] = 'the same material she is applying'
        b['framing'] = 'she fills two thirds of the frame, whole head in shot'
        b['work_height'] = 'a bench at her chest height, standing square to it'
        b['single_motion'] = 'she drives the plane down the board in one long stroke, over and over'
        b['payoff'] = ('the camera eases back to show the whole door finished, every panel done, '
                       'far more area complete than the section she worked')
        b['job_context'] = 'a joiner paid to re-hang a front door for a landlord'
        b['mechanics'] = 'coverage, gesture'
        b['tool_name'] = 'A JACK PLANE'
        b['trade'] = 'hand-plane'
        b['summary'] = 'a joiner planing a board flat on a bench'
        return b
    good = base()
    try:
        render(good); print("v4 POSITIVE CONTROL OK -> a clean scene still renders")
    except ValueError as e:
        print("v4 POSITIVE CONTROL FAILED ->", e)
    for label, mutate in (
        ("PAYOFF-IS-A-CUT", lambda b: b.update(payoff='cut to the finished driveway the next day')),
        ("PAYOFF-NOT-FINISHED", lambda b: b.update(payoff='the camera drifts across the yard')),
        ("EXPULSION", lambda b: b.update(beat_slowmo='she pulls the mask down and blows out dust')),
        ("WRONG-TOOL", lambda b: (b.update(tool_name='AN ANGLE GRINDER'),
                                  b.update(summary='she is sanding a door flat'))),
    ):
        b = base(); mutate(b)
        try:
            render(b); print(f"{label} GUARD FAILED — the defect was allowed through")
        except ValueError as e:
            print(f"{label} GUARD OK -> {str(e)[:110]}")
    print(f"\n{len(REQUIRED)} required fields, {len(OPTIONAL)} optional")
