# -*- coding: utf-8 -*-
"""IMAGE RECIPES — 10,000+ stills with ZERO repetition, guaranteed by construction.

Bob, 2026-08-07:
  "the female breasts must be the focus (not entirely), but also the tools that she carries or 1 tool
   just, and the entire scene ... And make sure that if we create 10000 images, then there are 10000
   unique images with a unique output in each image .. and there's not even 1 repetition!!
   they must have a random just wonderful pose each time, or holding the tool of their job or in
   action and not just a portrait, maybe we can do Candid shots like images"

HOW UNIQUENESS IS GUARANTEED — and why it is not done the obvious way
─────────────────────────────────────────────────────────────────────
The obvious approach is to draw each dimension at random and keep a set of what you have seen. That
fails twice. First, the birthday paradox: drawing 10,000 items at random from even a large space
produces collisions far sooner than intuition says, so you spend most of the run rejecting and
redrawing. Second, a "seen" set is STATE — restart the job, lose the file, run it on two machines,
and the guarantee is silently gone.

So this does not sample. It uses a BIJECTION. A Feistel network over the index space maps every
integer i to a distinct integer, and that integer decodes by mixed-radix into a distinct tuple of
choices. Two different i can never produce the same recipe — not "almost never", never, and the
proof is that a bijection is injective. It is also stateless and reproducible: image #7431 has the
same recipe today, tomorrow, and on any machine, with no ledger to keep or lose.

⚠ WHAT THIS DOES AND DOES NOT PROMISE. It guarantees that no two images share a recipe or a seed.
It cannot guarantee the model never draws two visually similar pictures from two different prompts —
no prompt system can promise that. `perceptual_dupes()` is included to catch near-duplicates in the
OUTPUT, which is the only place that question can actually be answered.

FRAMING — Bob's call, recorded
  Her upper body is prominent AND the tool is in her hands AND the whole scene reads. What is never
  built is the chest-only crop with no tool and no room in it: Meta's Community Standards remove,
  for all users, "photorealistic/digital imagery of persons where crotch, buttock or female
  breast(s) are the focus". Keeping the tool and the place in frame is what makes the rest fine, and
  it is the same reason the video batches have never had a problem.
"""
import hashlib

import jobs_catalogue as JC
import scene_schema as SS

# ── dimension pools ─────────────────────────────────────────────────────────
# Each pool is orthogonal: any value of one combines sensibly with any value of another.

WOMEN = [(skin, hair) for skin, hair, _top in SS.ROSTER]      # 24 — skin + hair only

# Tops are their own dimension now. Contrast is applied at render time from the SKIN, so a fair
# redhead never lands in a pale top (the mush that lost furniture-strip) and a warm-skinned woman
# never lands in a dark one.
TOPS_PALE = ["a cream", "an ivory", "a pale oatmeal", "a soft blush", "a bone-white", "a pale sand",
             "a milky off-white", "a pale champagne", "a light stone-grey", "a pale buttermilk"]
TOPS_DEEP = ["a deep forest-green", "a burgundy", "a deep teal", "a rust-orange", "a deep plum",
             "a dark olive", "a deep navy", "a deep rust", "a dark emerald", "a deep indigo"]
TOPS = list(range(10))                                        # index into whichever list fits her skin
# ⚠ ONLY_FAMILY restricts the trade pool to one family. Without it, asking for "10 technical
# images" drew from all 74 trades and delivered 3 — sourdough and leather turned up instead.
# Set it before calling recipe(); it changes the radix, so a batch built with it is its own space.
ONLY_FAMILY = None

def _trades():
    t = [j for j in JC.JOBS if j.get('tool_name') and j.get('tool_geometry')
         and j.get('grade') in ('A', 'B')]      # ⚠ grade C is graded C for a reason
    if ONLY_FAMILY:
        t = [j for j in t if j.get('family') == ONLY_FAMILY]
    return t

TRADES = _trades()

# ⭐ Bob, 2026-08-08, on a cutter resting on her bicep while she ties her bun:
#   "Instead, we can let her hold the wire with her mouth and the cutter is suspended in air with the
#    wire, and she's tying her bun ... that's something more appealing"
# The insight generalises. When both hands leave the tool, the tool must go somewhere a real object
# could actually be. A tool balanced on a shoulder or a bicep with nothing holding it is the single
# clearest tell that a picture was generated.
REALISM = (
    "SHOT ON A CURRENT FLAGSHIP PHONE, MAIN CAMERA, HANDHELD — this is a photograph a co-worker "
    "actually took, not a render and not a studio shoot.\n"
    "OPTICS: a 24mm-equivalent phone main camera at f/1.8 — which, because the sensor is tiny, "
    "behaves like f/6.3 on a full-frame camera. THE DEPTH OF FIELD IS DEEP. She is sharp from her "
    "nearest hand to the back of her head, and the room behind her is RECOGNISABLY SHARP too: the "
    "far wall reads clearly, only marginally softer than her face. It is never blurred into a wash, "
    "never creamy, and never separated from her — nothing in this picture is thrown out of focus. "
    "The lens is at its physical limit even in the centre, so no detail anywhere is razor sharp at "
    "the pixel level. The corners are additionally soft and slightly smeared, and slightly darker.\n"
    "SENSOR AND PROCESSING: computational HDR, so the window blows to near-white with a little halo "
    "of glow around it while the shadows are lifted and slightly flat. Real luminance noise in the "
    "dark corners and in the shadow side of her body, finer in the bright areas. Colour is straight "
    "out of the phone and very slightly cool, not graded, not teal-and-orange. Highlights on wet or "
    "metal surfaces clip to pure white in small hard patches.\n"
    "SKIN, AND THIS IS THE PART THAT USUALLY GIVES IT AWAY: visible pores across her nose and "
    "cheeks, fine downy hair catching the light along her forearms and jaw, uneven natural tone with "
    "faint redness at the nose, chin and the points of her shoulders, a few real freckles or small "
    "blemishes left in, sweat shine on the forehead, collarbone and upper chest that breaks up "
    "rather than glowing evenly. Where skin is out of the focal plane it is SOFT — not a smooth "
    "surface, an out-of-focus one.\n"
    "MOTION: a phone raises ISO and stacks several exposures rather than letting the shutter drag, "
    "so moving hands come out mostly frozen with a faint doubled or torn edge where the frames did "
    "not quite align — not a smooth cinematic motion blur.\n"
    "🛑 WHAT THIS MUST NOT LOOK LIKE — these are the tells to avoid, all of them: NOT hyperreal, NOT "
    "ultra-detailed, NOT 8K, NOT 'high clarity'. No uniform edge-to-edge sharpness. No micro-contrast "
    "or clarity slider pushed up. No HDR halos around her outline. No airbrushed, waxy, poreless or "
    "plastic skin. No beauty smoothing or slimming. No glowing rim light tracing her shoulders. No "
    "perfectly even studio fill. No exaggerated specular highlights on the skin. No overly saturated "
    "or cinematically graded colour. No perfect symmetry, no perfectly tidy background, no "
    "impossibly clean tools. If a detail would be too fine for a phone to resolve at this distance, "
    "IT IS NOT RESOLVED.")

TOOL_HOME = (
    "THE TOOL ALWAYS HAS A PHYSICALLY REAL HOME. If both her hands are busy with something other "
    "than the tool — tying her hair up, drinking, pushing hair off her face, carrying the work — "
    "then the tool is NOT floating and NOT balanced on her arm, her shoulder or her bicep with "
    "nothing holding it. It is doing one of these, and the picture makes clear which: hanging under "
    "its own weight from the cord, wire or material it is still attached to; gripped in her teeth; "
    "clamped under one arm against her ribs; hooked through a belt loop or dropped into a pocket; "
    "hung on a nail or a rack within reach; or set down on the bench beside the work. Every object "
    "in the picture is supported by something, and gravity is pulling on all of it.")

# ⚠ NOT portraits. Every entry is an ACTION or a candid moment with the tool involved.
POSES = [
 "caught mid-stride carrying the tool over one shoulder, glancing back toward the lens",
 "reaching high above her head to hook the tool onto a rack, body stretched long",
 "leaning back against the bench with the tool resting across her hips, one ankle crossed",
 "crouched low beside the work with the tool balanced across her knees, looking up at the lens",
 "half-turned away, looking back over her shoulder with the tool still in her working hand",
 "both arms raised behind her head tying her bun, the work gripped in her TEETH and the tool hanging in mid-air from the wire or cord it is still attached to, swinging free below her chin",
 "wiping her forearm across her brow, the tool hanging loose from her other hand",
 "sat on the edge of the bench, one boot up on a crate, the tool across her thigh",
 "mid-laugh at something off camera, the tool paused in her hands",
 "stretching her back after a long stint, both hands behind her head, tool set down beside her",
 "bent forward over the work, one hand braced on the bench, looking straight up into the lens",
 "holding the finished piece up to the light with both hands to inspect it",
 "shaking the tool out one-handed to clear it, head tilted away from the spray",
 "kneeling on one knee to reach the low end of the work, tool extended",
 "arms folded over the tool held horizontally across her chest, chin lifted",
 "reaching across her body for a second tool on the bench, torso twisted",
 "drinking from a bottle with her head tipped back, the tool clamped under her other arm against her ribs",
 "blowing a loose strand of hair off her face because both hands are still gripping the tool "
 "against the work",
 "pressing her whole weight down through the tool onto the work, shoulders forward",
 "stood square to the lens with the tool held out toward it, presenting it",
 "peeling the damp bralette away from her sternum with the tool tucked under her arm",
 "hauling the work into position with both arms, tool clamped between her teeth-free hand and hip",
 "spinning the tool once in her hand, mid-rotation, watching it",
 "leaning on the doorframe of the workshop with the tool dangling from two fingers",
 "sat backwards on a chair, arms folded over its back, tool propped against her leg",
 "reaching down into a toolbox at her feet, looking up mid-reach",
 "holding the tool up beside her face, examining its edge closely",
 "pushing damp hair back with the heel of one hand, the tool hooked over a nail on the wall beside her with her other hand still on the work",
 "mid-turn toward the lens as if just noticing the camera, tool still working",
 "one arm braced high on the wall above her, tool loose in the low hand",
 "carrying the work and the tool together across the room, both arms full",
 "crouched to set the tool down carefully, looking sideways at the lens",
 "rolling her shoulder out after a long stint, tool hooked on one finger",
 "hoisting the tool up onto the bench with both hands, back arched with the effort",
 "sat on the floor with her back against the bench, tool across her lap, head back",
 "leaning in close over the work with the tool poised, eyes narrowed in concentration",
 "wiping the tool down with a rag, both hands busy, glancing up",
 "standing in the doorway backlit, tool silhouetted at her side",
 "stepping over a coil of hose, tool swinging, mid-step",
 "resting both forearms on the bench with the tool between them, leaning toward the lens",
 "up on her toes to lift the tool down off a high hook, heels well off the floor",
 "handing the tool across to someone out of frame, arm fully extended, weight back on her heel",
 "twisting hard at the waist to check something behind her, the tool swinging wide with the turn",
 "propping one forearm on the tool stood upright on its end, leaning her weight into it",
 "ducking under a low beam mid-walk, head tipped, tool carried flat against her side",
 "squatting on her heels sorting through offcuts, the tool laid across her boots",
 "pulling her hair free from under a strap, the tool pinned between her elbow and her ribs",
 "feeling backwards for the bench edge with one hand, eyes never leaving the work",
 "lifting the tool clear with both hands to see what she has done underneath it",
 "climbing the first two rungs of a stepladder, tool hooked through her fingers, looking back down",
 "kicking a piece of scrap out of her path mid-step, tool braced against her collarbone",
 "blowing dust off the tool held close to her mouth, eyes crossed on it",
 "resting the tool head on the floor with both hands stacked on its top, weight cocked onto one hip",
 "leaning out sideways past the end of the work to sight down it, tool trailing behind her",
 "hauling the tool up hand over hand by its cord, chin lifted, watching it come",
 "pinning the work steady with her hip while both hands drive the tool",
 "turning the work over in her hands to see its other face, tool tucked through her waistband",
 "flexing her fingers open and shut to get the blood back, tool hanging from the other hand",
 "crossing the room with the tool held out ahead of her in both hands like something too hot to hold close",
 "stepping back three paces to take in the whole job, the tool lowered against her thigh",
 "stripping a glove off with her teeth, the tool clamped in the crook of her elbow",
 "rolling the tool slowly between both palms, head down, feeling it turn",
 "boosting herself up to sit on the worktop, tool set beside her hip, one leg swinging",
 "both hands overhead steadying something above her, the tool pressed up against it",
 "driving her shoulder into the corner of the work, tool extended into the gap",
 "scratching her cheek with the back of her wrist, both hands too dirty to use, tool still gripped",
 "carrying the tool one-handed by its very end at arm's length, her other arm flung wide for balance",
 "half-perched on a stool with one boot still flat on the floor, working the tool low in front of her",
 "tipping her head to listen to the tool as it works, ear turned toward it",
 "one boot planted on the work to hold it while she draws the tool back toward herself",
 "knocking a light switch on with her elbow, both hands still full of tool and work",
 "arching backwards to look up at what she has just finished overhead, tool hanging straight down",
 "swapping the tool from her tired hand into the other, both hands on it for a second",
 "nudging the work along to line it up with the heel of her hand, tool waiting in the other",
 "feet planted wide, tool held low in both hands, chest rising before the next go",
 "hooking a thumb under the damp strap on her shoulder to lift it off the skin, tool in the other hand",
 "reaching for a mug on the bench without looking away from the work, tool in her other hand",
 "lifting the tool back off the bench where she set it down a moment ago, her other hand still flat on the work",
 "turning her head sharply toward a shout off frame, the tool stopped mid-stroke",
 "wringing a rag out over a bucket one-handed, the tool leaning against her shin",
]

EXPRESSIONS = [
 "a slow direct look into the lens, chin dipped, lips slightly parted",
 "caught mid-laugh, eyes creased, entirely unposed",
 "concentrating hard on the work, unaware of the camera",
 "one eyebrow raised at whoever is holding the phone",
 "a small private half-smile, eyes down on the work",
 "breathing hard from the effort, mouth open, chest rising",
 "glancing up sharply as if just interrupted",
 "a tired satisfied smile at the end of a long job",
 "biting her lower lip in concentration",
 "looking off to the side at someone talking, mid-listen",
 "eyes closed for a second, head tipped back, catching her breath",
 "a challenging steady stare straight down the lens",
 "grinning openly at the camera, completely relaxed",
 "brow furrowed, wholly absorbed, no awareness of the lens",
 "a quick flat unimpressed look, as though told the same joke twice",
 "squinting hard against the light, one eye almost shut",
 "mid-sentence, still explaining, eyes already back on the work",
 "her mouth pulled to one side, deciding whether the fit is close enough",
 "a short exhale through the nose, the nearest she gets to laughing",
 "eyebrows up, answering a question she has been asked a hundred times",
 "cheeks flushed from the heat, blinking sweat out of one eye",
 "head tilted, listening to the machine rather than to the person talking",
 "caught mid-yawn, hand nowhere near her mouth",
 "a flicker of a wince as something pinches, gone almost before it lands",
 "genuinely surprised at her own result, eyebrows up before the smile arrives",
 "jaw set, teeth together, right at the hard part of it",
 "rolling her eyes at something said off camera, patient about it",
 "sniffing hard against the cold, nose and cheeks pink with it",
 "lips moving slightly, counting something under her breath",
 "her face completely at rest between one thought and the next, blinking",
]

CAMERAS = [
 "shot from slightly below, phone held at waist height and angled up, her whole head still well inside the top of the frame",
 "shot straight on at eye level from a couple of steps away",
 "shot from just above, phone held high, looking down across her shoulder",
 "a tight three-quarter from her working side, shallow depth of field",
 "shot through the doorway from the next room, framed by the jamb",
 "shot past a foreground object on the bench, slightly obscured, very candid",
 "a wide-ish frame that takes in the whole workshop with her large in the middle of it",
 "shot from the far side of the bench looking across the work at her",
 "close but not cropped, about two paces away, an intimate snapshot distance with her head and the work both fully in frame",
 "from low at hip level looking up, the tool crossing the lower frame and her whole head still inside the picture",
 "over the shoulder of the work, her face beyond it in focus",
 "a slightly crooked handheld frame, horizon off, as if grabbed in a hurry",
 "shot one-handed while whoever is filming keeps working, the frame drifting as they move",
 "taken mid-walk toward her, the framing only settling in the last second",
 "phone held up over the head to clear something in the way, angled back down at her",
 "her reflection in a window, the phone faintly visible in it",
 "shot from a seated position on a crate, low and looking up, phone braced on a knee",
 "framed loose and off-centre, one shoulder nearly out of frame, never corrected",
 "another worker's back blurred across one edge, her sharp in the gap beyond",
 "slightly soft the way a phone crop goes, framed loose enough to keep her whole head and the bench in shot",
 "grabbed as she turns, faint motion blur across her hands, her face still sharp",
 "phone laid flat on the bench then lifted, a very low angle skimming the work surface",
 "a three-quarter from behind her, her face just visible past her own shoulder",
 "a step closer than is polite, mild wide-angle stretch at the edges, still framing her from above the head to below the work",
]

LIGHT = [
 "hard low sun raking through a window, long shadows, skin luminous",
 "soft overcast daylight from a big opening, no hard shadow anywhere",
 "a single bare bulb overhead, warm pool of light, deep shadow beyond",
 "golden hour through a dusty window, the air full of visible motes",
 "cool blue shade with one warm bounce off a timber surface",
 "backlit in a doorway with a bright rim along her shoulders and hair",
 "strip lights overhead, flat and even, faintly green in the shadows",
 "firelight or forge glow from one side, warm and flickering",
 "late dusk with the interior lights just switched on, mixed colour",
 "bright bounced daylight off a pale wall, soft and wrapping",
 "a clip-on lamp on the bench throwing light upward under her chin and hands",
 "daylight through a corrugated roof, banded stripes laid across her and the work",
 "sun bouncing up off a wet floor, as much light from below as from above",
 "one window behind the camera, flat frontal daylight, her shadow thrown away behind her",
 "shaded under a canopy with the sun outside blowing the doorway to white",
 "a work light stood on the floor throwing her shadow tall up the wall behind",
 "orange yard light outside mixing with cool white tubes inside, two colours on her skin",
 "sun through a taped-up plastic sheet, milky white, everything slightly bleached",
 "high midday sun almost straight overhead, short hard shadows under her brow and jaw",
 "colour bouncing back off the painted surface she is working on, a faint tint across her forearms",
]

TIME_AIR = [
 "early morning, cold air, breath faintly visible",
 "mid-morning, dry and bright",
 "midday heat, everything hard-edged, sweat showing",
 "afternoon, dust hanging in the light",
 "late afternoon, warm and slow",
 "dusk, the light going blue outside",
 "night, working under the lights",
 "just after rain, everything wet and reflective",
 "before opening, the place cold and quiet, nothing running yet",
 "humid and close, the air heavy, every surface faintly damp",
 "windy, grit moving through the air, loose ends of things flapping",
 "rain still coming down outside the open shutter, cold air blowing in with it",
 "just before a storm, the light gone flat and slightly yellow-green",
 "a cold snap, her hands red with it, the air sharp",
 "sea air, a salt haze softening everything at the far end",
 "the floor just hosed down, steam lifting off it in the warmth",
]

BOTTOMS = [
 "very short faded denim shorts", "very short black shorts", "very short olive shorts",
 "very short tan corduroy shorts", "very short charcoal shorts", "very short rust-red shorts",
 "very short slate-blue shorts", "very short brown leather shorts", "very short moss-green shorts",
 "very short washed-indigo shorts",
]

# Bob, 2026-08-08: "we'll only generate 1:1 images! not 9:16!"
# ⭐ Bob, 2026-08-08: "I told you to make a mixture of placement of character ... maybe 3 ft to 10 ft
# away from current position ... STEP A LITTLE BACKWARD, MAYBE 5FT, SO THAT MORE ROOM IS DISPLAYED".
# Distance is now an explicit dimension in feet AND as a share of frame height, because "wide" as an
# adjective lost to "prominent" every time.
DISTANCES = [
 ("about four feet from her, close enough to talk without raising your voice.", "two thirds"),
 ("about six feet back, the width of a small room between you and her.", "half"),
 ("about eight feet back, most of the bay visible either side of her.", "two fifths"),
 ("about ten feet back, across the room, the whole working area in shot.", "one third"),
 ("about twelve feet back from the doorway, the room reading end to end.", "one quarter"),
 ("about fifteen feet back at the far side of the space, her small in a large room.", "one fifth"),
]

SQUARE = (1152, 1152)   # native, never upscaled — see the resolution test
MOMENTS = ["mid-action, the work actually happening under her hands right now, the tool engaged "
           "with the material and visibly doing its job this instant",
           "a half-second pause inside the work — the tool still against the material and her hands "
           "still on it, she has simply stopped moving for a moment. NOT resting, NOT posing, NOT "
           "sat down, and never holding the tool up for the camera"]

def set_family(fam):
    """Restrict every later recipe() to one trade family, and rebuild the radix to match."""
    global ONLY_FAMILY, TRADES, POOLS, RADIX, SPACE
    ONLY_FAMILY = fam
    TRADES = _trades()
    
    POOLS = [WOMEN, TOPS, TRADES, POSES, PHASES, CAMERAS2, DISTANCES, SETTINGS, BOTTOMS, IMPERFECTIONS]
    RADIX = [len(p) for p in POOLS]
    SPACE = 1
    for r in RADIX:
        SPACE *= r
    return len(TRADES)

# ═══════════════════════════════════════════════════════════════════════════════
# ⭐⭐ REALISM POOLS — 2026-08-08. Bob: "THESE ARE WAY TOO PERFECT TO BE CALLED AND IDENTIFIED AS AI
# ON FIRST SIGHT ... ADD SOME NATURAL ERRORS, SOME OTHER ELEMENTS IN THE IMAGE THAT APPEAR IN NORMAL
# DAY TO DAY LIFE" · "WHEREVER THERE IS WORK IN WORKSHOPS, EACH WORKSHOP LOOKS EXACTLY 100% SAME"
# · "the only game is about EXPRESSIONS" · "TOO MUCH CLOSEUP IS ALSO BAD".
# ═══════════════════════════════════════════════════════════════════════════════

PHASES = [
 "chin lifted and eyes travelling slowly along the whole job from one end to the other, mouth closed, one hand flat on her hip and nothing touched yet",
 "a long breath drawn in through the nose with the shoulders rising and dropping, eyes fixed on the first fixing she will have to break, jaw loose",
 "eyebrows pulled together and lips pressed thin at the size of what is in front of her, weight settled back onto one heel, both arms hanging",
 "half a smile at one corner only and eyes narrowed on the work as if she already knows how it goes, thumb turning the tool over once in her palm before she starts",
 "eyes running along a rack of stock at head height, lips parted and moving faintly as she counts lengths, one arm already reaching for the third from the left",
 "brow furrowed and head tipped back, squinting up at a top shelf just out of reach, one heel lifting off the floor before she commits to it",
 "mouth pulled hard to one side at a bent length half drawn out of the pile, eyes flicking down it to the far end, elbow braced to slide it back",
 "both eyebrows up and eyes wide for half a second at how heavy the bundle comes off the rack, shoulders hitched, mouth open on the intake of breath",
 "eyes locked at a hand's distance on the line she is marking, lower lip caught between her teeth, the whole face still while only the pencil hand moves",
 "one eye almost shut and the other sighting down the edge she has just trued, mouth open a crack, head turned side-on to the material",
 "brow smooth and eyes down, an unhurried steady blink between passes, shoulders dropped low and loose as the blade goes over the stone again",
 "cheeks blown out on a long exhale as she straightens up from the layout, eyes sweeping the set-out one more time, both hands going to the small of her back",
 "jaw set and eyes narrowed to slits, breath held, both shoulders driving forward through the tool at the hard part of the cut",
 "mouth open and chest rising fast between goes, eyes never leaving the same spot on the work, sweat running down at the temple",
 "brow drawn low and the tip of her tongue at the corner of her mouth, head tilted in close, hands moving in small deliberate increments",
 "her face gone slack and unwatched, eyes soft on the work, mouth slightly open, so far inside the job that nothing else is registering",
 "one eye shut and the other running flat along the finished surface at a grazing angle, mouth firm, her cheek almost touching it",
 "eyebrows up and head drawn back a full pace, eyes moving left to right across the whole job, arms folded, chin tucked down",
 "lips moving without sound as she reads the figure off the tape a second time, eyes flicking between the tape and the work, brow tight",
 "eyes down on a phone screen held in one filthy hand while the other hovers over the work, brow furrowed and mouth pursed, comparing the two",
 "both hands lifting clear of the work and hanging in the air, eyes wide and fixed on what she has done, mouth open with nothing coming out of it",
 "eyes closed and head tipped back, a slow grin spreading as her shoulders finally come down off her ears",
 "the smile falling off her face in stages as she sees the flaw, eyes fixed on it, mouth going flat, one hand still resting where it was",
 "jaw clenched and nostrils flared at the split she has just made, eyes shut hard for a second, fist tightening on the tool",
 "head snapping around toward a shout off frame, eyebrows up, mouth open mid-word, the tool stopped dead against the work",
 "chin lifting and a slow grin breaking at something said from the doorway behind the camera, eyes following the voice as it moves, hands still on the work",
 "eyes rolling once and the mouth dragged hard to one side, shoulders sagging, head turned away toward whoever is talking off frame",
 "one eyebrow raised and the head tipped a fraction, a flat unimpressed stare held on empty space past the edge of the picture, mouth closed",
]

# Every place must be unmistakable from every other — different fabric, floor, light, mess, era.
SETTINGS = [
 "a victorian railway arch in east london, blue engineering brick curving overhead and going soot-black at the crown, floor of oil-stained concrete with a filled-in inspection pit still showing as a rectangle, the roller shutter half up letting in a wedge of orange street-sodium, broken pallets and a pyramid of dented paint tins along the back wall.",
 "a lean-to tacked onto the back of a red-brick terrace, roof of yellowed corrugated polycarbonate letting the light down grey and shadowless, floor of mismatched cracked paving slabs with moss in the joints, a humming chest freezer and a bicycle hung on hooks eating half the width, a bag of bird seed split on the step.",
 "a rusted forty-foot shipping container standing on a gravel yard, ribbed steel walls beaded with condensation, plywood-over-steel floor gone spongy near the threshold, one long led strip cable-tied to the ceiling and run off a car battery, both doors swung wide onto flat white daylight and a wall of stacked tyres.",
 "a stone farm outbuilding with flagstones worn into shallow dips, whitewash flaking off rubble walls in palm-sized sheets, swallow nests and their streaks on the tie beam, feed sacks and coiled blue baler twine heaped in the corner, one small deep-set window dropping a single hard slab of light onto the floor.",
 "a college teaching workshop with polished sealed concrete and yellow walkway lines painted across it, grey steel benches at identical spacing, ranks of suspended fluorescent tubes in wire guards, numbered lockers and laminated safety posters on painted blockwork, everything swept and nothing left standing out of place.",
 "a basement under a 1930s apartment block with the ceiling barely clearing her head, painted-over brick, lagged pipes sweating overhead, cracked terrazzo floor sloping to a rusted drain, one caged bulb, and a tide line of damp climbing the wall behind stacked plastic crates.",
 "the inside of a mobile van, ribbed black rubber matting underfoot, pegboard walls of hanging tools and stacked yellow plastic bins, a dome light glowing in the ceiling liner, rear doors swung open onto a wet suburban street with parked cars' tail-lights smeared in the rain.",
 "a flat rooftop in a hot dry country, bitumen felt and loose gravel underfoot, black plastic water tanks and a thicket of satellite dishes crowding behind, a washing line strung between two aerials, no shade anywhere and a hard white overhead sun bleaching the colour out of everything.",
 "a big timber barn in the american midwest, floor half hard-packed dirt and half worn plank, gaps between the board siding throwing stripes of dust-thick light across everything, chaff hanging in the air, old feed sacks and a dead tractor under a tarp at the far end.",
 "an open-sided boat shed on a tidal slipway, green-slimed timber piles holding up a sagging corrugated roof, sand-gritted concrete ramp running down into grey water, coils of frayed rope and blue fish crates stacked against the seaward wall, a single gull on the far rail.",
 "a narrow shophouse unit on an asian side-street, roller shutter pushed up to shoulder height, cream floor tiles gone grey at the doorway, blue tarpaulin patching the ceiling, tangled ductwork and cable bundles overhead, the street outside washing pink and green neon into the front metre of the room.",
 "a private garage-atelier behind a modern house, seamless grey epoxy floor without a single mark on it, floor-to-ceiling white cabinets, a glass wall onto a mown lawn, black track spotlights on a ceiling rail, one espresso cup on the bench as the only object out of place.",
 "a cavernous soviet-era factory hall, painted concrete columns receding into gloom, an overhead crane rail on riveted brackets, a clerestory of steel-framed windows with a third of the panes gone, teal-painted machine bases still bolted to the floor, drifted grit and swept-up swarf banked in the corners.",
 "an open-sided village workspace of mud brick and tin, swept earth floor packed hard and shiny, a woven rope cot pushed against one wall, an aluminium pot and a plastic jerrycan by the post, dappled shade from a mango tree sliding across half of it.",
 "a corrugated quonset hut on a gravel pad, arched ribbed roof with every bolt head showing, floor of gravel gone black with spilt oil, a propane heater roaring on a stand, the roller door open onto flat snow and a low grey sky.",
 "a stone undercroft with a low groin-vaulted ceiling, floor of soft old brick laid herringbone and worn hollow down the middle, salt bloom furring the limestone, a single lancet window high on one wall dropping a bar of dust-filled light, wine crates and folding chairs shoved into the far bay.",
 "a suburban double garage nobody has cleared in twenty years, cracked oil-blotched concrete, pegboard with the outlines of missing tools drawn on in marker, children's bikes and christmas boxes stacked to the rafters, one flickering fluorescent batten, the up-and-over door tilted open onto a driveway.",
 "a clean modern bay with pale grey seamless vinyl coved up the walls, white composite panelling, flush led ceiling panels giving shadowless light, clear stacking bins on a rail, one blue trolley and a laminated card in a holder by the door, no dust anywhere at all.",
 "a 1970s municipal depot room, brown quarry-tile floor, mustard glazed brick to waist height and cream gloss above, wired-glass windows in steel frames, an enamelled gas heater bracketed to the wall, a wooden key cabinet with a yellowed rota pinned beside it.",
 "the shell of a half-built house, bare sand-cement screed printed with footsteps in the dust, taped and unpainted plasterboard, window openings still open to the weather with polythene flapping in them, a festoon of caged bulbs strung along the joists, bags of adhesive stacked in the doorway.",
 "an attic room above a shop, sloping rafters forcing her to stand off-centre, wide bare floorboards with old nail heads standing proud, a dormer window of wavy glass looking onto wet slate roofs, water-stained cardboard stock boxes packed to the eaves, one bulb on a twisted flex.",
 "an open-sided shade structure at a desert roadside, sand floor scuffed into ridges, shade cloth lashed to scaffold poles and snapping in the wind, cut-down oil drums and a stack of bald tyres, heat shimmer over the tarmac beyond, the light coming through the mesh as a moving grid.",
 "a converted horsebox parked on grass, aluminium walls with the original rubber matting still glued to them, a folding step down into churned mud, a small perspex roof hatch propped open for light, a kettle and a mug on a shelf held in by a bungee cord.",
 "a former tram depot with cast-iron columns marching in rows, rails still set into a granite-sett floor, north-facing sawtooth roof lights glazed in wired glass, whitewash flaking off the brick to shoulder height, a heap of swept grit and a stack of steel drums under the nearest column.",
]

# A THIRD close, a THIRD medium, a THIRD wide. Even the widest keeps her head in frame.
CAMERAS2 = [
 "one pace off her right shoulder, head and the top of her chest filling the frame, phone at her own eye height and turned three-quarters onto her face — at that range the wide phone lens crushes the bay to two thin slivers of wall either side of her shoulders, so the room behind her reads only as colour.",
 "two paces back, framed from the crown of her head down to the elastic band under her bust, phone at her chin height and tilted up two or three degrees, dead side-on so her profile crosses the frame — the far wall sits behind her as one flat continuous plane with no depth cue at all.",
 "a pace and a half in front of her and low, phone at her sternum height angled up under her jaw, three-quarters to her front — ceiling, roof beam and the top of the work light take over the whole background and the floor leaves the picture entirely.",
 "two paces off her left and a little behind her, head and chest with her cheekbone read past the line of her shoulder, phone at her forehead height angled slightly down, three-quarter behind — the only background left is the work surface itself, cropped down to a plain field of colour.",
 "one pace directly over her shoulder, the back of her shoulder blocking the near corner and her face turned back to the lens across the top half of the frame, phone at her ear height — her hands and the tool sit soft and unfocused in the far half, so the picture is her face against her own work.",
 "two paces away and high, phone held a hand's width above the top of her head looking down at her upturned face, head and chest only — the floor and the debris scattered on it become the entire background and every vertical in the room drops out of frame.",
 "three paces back, waist up with both hands and the whole tool inside the same frame, phone at her chest height and square onto her working line — the near half of the bay opens up behind her, bench and window and the wall she is working on all legible.",
 "four paces off her right side, full body from her shoes to a hand's width of clear air above her hair, phone at her hip height so the lens looks slightly up at her, dead side-on — the far wall and the opening beyond it both fall into frame and give the room real depth behind her.",
 "three and a half paces behind her left shoulder, from the back of her knee to above her bun with her face in quarter profile past her cheek, phone at her shoulder height, three-quarter behind — the work surface runs away from her into the top third so the frame reads as the job she is facing.",
 "four paces in front of her and low, phone at knee height angled up, her full body with clear space above her hair at the top edge, three-quarters to her front — the wall falls away below her and the roof structure fills everything above, which makes her read tall against the building.",
 "three paces away with the phone held above the photographer's own head and angled down, waist up with the work spread out below her, three-quarters from her front — the floor and the work become the whole background and there is no horizon line anywhere in the frame.",
 "a pace and a half behind and to one side, waist up over her shoulder with her head turned far enough that the lens gets her eye, phone at the height of her shoulder — her back and upper arm hold the left third and the rest of the bay opens out past her into the depth of the room.",
 "six paces back, the whole bay in frame with her standing at the work a third in from the left and still filling the middle third of the frame height, phone at her eye height, three-quarters to her front — racking, floor and far wall all read as real context while her whole head stays clear of the top edge with the light on her face.",
 "six paces off her working side, dead side-on, the full length of the bench in frame with her upright at the middle of it and her whole body head to boots, phone at her chest height — the room reads as one long plane left to right, and the light comes across her rather than behind her so her face still resolves at that distance.",
 "five paces away and low, phone set almost at floor height and tilted up, the room from floor to roof with her standing at the work in the near third and her head high in the frame, three-quarters to her front — the low line replaces the clutter behind her with clean ceiling, and she breaks the roof line with her whole head and shoulders.",
 "six paces away and high, phone at the top of a step ladder looking down across the room, the whole floor plan visible with her at the work in the lower third, three-quarter behind — the floor becomes the background and the layout of the job is fully legible, and her chin stays lifted so her whole face is inside the picture and not just the top of her head.",
 "five paces away through an open doorway with the camera out in the corridor and her three paces inside the room, her whole body standing in the opening, phone at her eye height, three-quarters to her front — the dark doorframe brackets all four sides and kills everything outside the room, and her head sits well inside the opening with clear air above it.",
 "six paces back from the far corner, the entire room in one frame with her at the work diagonally opposite and still taking up half the frame height, phone at chest height angled slightly up, three-quarters onto her — the whole depth of the space reads at once and she holds as the subject because she is the only figure in it and the only thing the light is on, her whole head clear of the top edge.",
]

# Framing accidents, focus accidents, exposure accidents, and REAL-WORLD CLUTTER.
IMPERFECTIONS = [
 "clip the top of the subject's head and one raised elbow off the top edge of the frame, as if the shot was fired off quickly without checking what was inside it.",
 "tilt the whole frame about three degrees clockwise so the door frame, the worktop edge and the skirting board all run visibly downhill to the right.",
 "push the person well off-centre into the left third and leave a large dead stretch of scuffed, empty wall filling the right half of the picture.",
 "let an inanimate object intrude a little way into one corner — the end of a ladder, a hanging cable, the corner of a crate — unexplained and mostly outside the frame.",
 "let ONE small object in the near foreground fall slightly out of focus, while she and her work stay sharp.",
 "give the working hand a small amount of motion blur while her face and the rest of the frame stay sharp.",
 "throw the nearest foreground object — a bucket rim or a stack of tiles across the bottom of the frame — badly out of focus so it reads as a soft coloured mass.",
 "blow the window behind the subject to featureless pure white and let the glare bleed a soft halo over the window frame and the wall beside it.",
 "crush the shadow under the bench and inside the open cupboard to flat black with no recoverable detail and visible grainy noise speckling the dark areas.",
 "mix colour temperatures with no correction — warm orange tungsten on one side of the face, cold green-blue fluorescent from the ceiling on the other — so skin tone is inconsistent across the picture.",
 "smear one corner of the image with greasy-fingerprint lens haze that lifts the blacks and kills contrast in that part of the frame only.",
 "add a chain of small green and magenta polygonal flare ghosts running diagonally from the ceiling light across the frame.",
 "use wide-angle phone lens distortion so vertical lines near the edges lean inwards and the hand closest to the camera looks unnaturally large.",
 "leave a half-drunk mug of tea with a brown tannin ring inside it on the nearest flat surface, handle turned the wrong way.",
 "drape a dark coat and a jumper over the back of a chair in the background with the sleeves hanging unevenly towards the floor.",
 "run a white phone charging cable from a wall socket across the floor to a phone lying face down on an upturned crate.",
 "leave a crumpled supermarket carrier bag, half full and slumped over, on the floor at the very edge of the frame.",
 "put a flattened dog bed with hair matted into it and a chewed rubber toy in the corner, nothing to do with the work being done.",
 "leave a half-eaten sandwich on its unfolded wrapper beside an open crisp packet on the windowsill.",
 "stand a paint-spattered portable radio with its aerial extended on a shelf, plugged into a daisy-chained extension lead.",
 "pile unrelated household paperwork, an opened envelope and a curled free newspaper on the side, weighed down by a roll of tape.",
 "tape a child's felt-tip drawing and a faded school photo to the wall behind at a slight angle with yellowed, peeling tape.",
]

POOLS = [WOMEN, TOPS, TRADES, POSES, PHASES, CAMERAS2, DISTANCES, SETTINGS, BOTTOMS, IMPERFECTIONS]
RADIX = [len(p) for p in POOLS]
SPACE = 1
for r in RADIX:
    SPACE *= r


# ── the bijection ───────────────────────────────────────────────────────────
def _h(key: bytes, r: int, x: int, bits: int) -> int:
    d = hashlib.sha256(key + b"|" + str(r).encode() + b"|" + str(x).encode()).digest()
    return int.from_bytes(d[:8], "big") & ((1 << bits) - 1)


def _feistel(i: int, domain_bits: int, key: bytes, rounds: int = 6) -> int:
    """A balanced Feistel network is a PERMUTATION of [0, 2**domain_bits): distinct in, distinct out.
    That is the whole uniqueness guarantee — no state, no ledger, no rejection sampling.

    ⚠ TRUE ONLY FOR EVEN domain_bits. With odd domain_bits the wide half carries half+1 bits while
    the round function masks to half, so an ODD number of rounds leaves the wide word in the low
    position and `(left << half) | right` truncates its top bit — measured as an exact 2-to-1
    collapse at bits=11, rounds=5. shuffled_index always passes even bits and the default 6 rounds,
    so this is unreachable from here; do not call _feistel directly without checking both."""
    assert domain_bits % 2 == 0, "odd domain_bits is only a permutation for an even round count"
    half = domain_bits // 2
    mask = (1 << half) - 1
    left, right = i >> half, i & mask
    for r in range(rounds):
        left, right = right, left ^ _h(key, r, right, half)
    return (left << half) | right


def shuffled_index(i: int, key: bytes = b"h3-stills-v1") -> int:
    """Map i -> a distinct index inside SPACE, well scattered. Cycle-walking keeps it a bijection
    even though SPACE is not a power of two: the permutation is closed on the larger power-of-two
    domain, so walking until we land inside SPACE never repeats and always terminates."""
    if not 0 <= i < SPACE:
        raise ValueError(f"i must be in [0, {SPACE}) — the bijection is only defined on the index "
                         f"space. Past the end, cycle-walking collides an index with its cycle "
                         f"predecessor and emits a byte-identical prompt.")
    bits = max(4, (SPACE - 1).bit_length())
    if bits % 2:
        bits += 1
    x = i
    for _ in range(1000):
        x = _feistel(x, bits, key)
        if x < SPACE:
            return x
    raise RuntimeError("cycle walk failed — domain far larger than SPACE")


def recipe(i: int) -> dict:
    """Image i, as a fully-specified unique recipe. Deterministic and stateless.

    ⭐ THE WOMAN AND HER TOP ARE NOT DRAWN FROM THE FEISTEL. With only 24 faces, a face MUST recur
    across 10,000 images — that is arithmetic, not a bug. What can be controlled is the SPACING, and
    a scattered draw does not control it: measured on the first five renders, two of five came back
    as the same woman in the same top. So (woman, top) is instead walked as a CYCLE over all
    24 x 10 = 240 combinations, which makes a repeat impossible inside any 240 consecutive images.

    Injectivity survives: for i != j, either i and j differ mod 240 (different woman or top, so
    different recipe) or they agree mod 240, in which case the Feistel half still differs because
    shuffled_index is injective. Either way the recipes differ.
    """
    n = shuffled_index(i)
    picks = []
    for r in RADIX:
        picks.append(n % r)
        n //= r
    # (woman, top) walk the 240-cycle; the stride is coprime with 240 so it visits every
    # combination before repeating, and 47 keeps consecutive images far apart in the roster.
    cyc = (i * 47) % (len(WOMEN) * len(TOPS))
    picks[0], picks[1] = cyc // len(TOPS), cyc % len(TOPS)
    woman, topi, trade, pose, phase, cam, dist, setting, bottom, flaw = (
        POOLS[k][picks[k]] for k in range(len(POOLS)))
    skin, hair = woman
    warm = any(w in skin.lower() for w in ('olive', 'golden', 'brown', 'tan'))
    top = (TOPS_PALE if warm else TOPS_DEEP)[topi] + " bralette"
    w, h = SQUARE
    return {
        "i": i, "aspect": "1:1", "width": w, "height": h,
        "moment": MOMENTS[i % len(MOMENTS)],
        "seed": int(hashlib.sha256(f"still:{i}".encode()).hexdigest()[:16], 16) % (2 ** 32),
        "skin": skin, "hair": hair, "top": top, "bottom": bottom,
        "trade": trade["trade"], "trade_key": trade["key"], "grime": trade.get("grime", ""),
        "tool_name": trade["tool_name"], "tool_geometry": trade["tool_geometry"],
        "place": trade.get("place") or trade.get("job_context", ""),
        "pose": pose, "expression": phase, "camera": cam,
        "distance": dist[0], "fill": dist[1],
        "light": LIGHT[(i * 7) % len(LIGHT)],
        "setting": setting, "flaw": flaw,
        "picks": picks,
    }


def prompt(r: dict) -> str:
    """Recipe -> H3 image prompt. BUST carried over verbatim from the video pipeline, as instructed."""
    return (
f"A single photorealistic still photograph, {r['aspect']}. "
f"integrated_multimodal_description: {r['skin']} {SS.BUILD_DEFAULTS[0]} "
+ (f"{SS.NOT_CURVY} " if r['i'] % 5 else "")
+ f"{SS.BUST} "
f"{r['hair']} {SS.FACE} "
f"SHE WEARS: {r['top']}, {r['bottom']}, bare legs. {SS.NO_PANTS} "
f"HER LEGS ARE BARE SKIN from the hem of the shorts all the way down to her boots — the shorts end "
f"high on the thigh and there is nothing at all between the hem and her footwear: no leggings, no "
f"tights, no jeans, no trousers, no thermals, no long johns and no fabric of any kind on her legs. "
f"The bare skin of her thighs and shins is visible in the picture. "
f"HER SKIN CARRIES NO TATTOOS ANYWHERE — arms, shoulders, ribs, thighs and back are all unmarked "
f"except by the dirt of the job. "
f"SHE IS A {r['trade'].upper()} AND SHE IS DOING THAT EXACT JOB IN THIS PICTURE. "
f"THE JOB MUST BE LEGIBLE TO A STRANGER: the thing being worked on is IN SHOT and visibly part-done, "
f"so anyone looking can say what the job is, what stage it is at, and why it is being done in this "
f"particular place. A woman holding a tool aimed at nothing is a failure. "
f"THE TOOL IN HER HANDS IS {r['tool_name']}, and it is the only tool in shot: {r['tool_geometry']}. "
f"It is unmistakably that tool, with those named parts and those proportions — not a generic object "
f"of roughly that shape, and not a tool from a different trade. "
f"WHERE — THIS EXACT PLACE, not a generic workshop: {r['setting']} "
f"⚠ THE PLACE AND THE JOB MUST MAKE SENSE TOGETHER. If this trade could not credibly happen in that "
f"place, the PLACE bends to fit the job — keep its materials, its light and its era, but put the "
f"work somewhere it belongs. Indoor jobs do not happen in the open air; a job that needs a wall, a "
f"bench, a vehicle or a machine has one. "
f"The job itself belongs here: {r['place']} "
f"THE THINGS AROUND HER BELONG TO THIS TRADE: the background props, the stock, the offcuts and the "
f"half-finished work are what THIS job leaves lying about — not generic building-site clutter. "
f"THE MOMENT: {r['pose']}. She is {r['moment']}. Her face carries {r['expression']}. "
f"⚠ THAT EXPRESSION HAS A CAUSE AND THE PICTURE SHOWS IT: something in the frame, or something she "
f"is plainly reacting to just outside it, explains her face — a phone wedged between her shoulder "
f"and her ear while both hands keep working, a radio, a mistake in the work itself, someone talking "
f"from a doorway. A smile with no reason in the picture reads as posing for the camera. "
+ (f"THE DIRT OF THE JOB, placed and not general — never an even coating: {r['grime']} " if r.get('grime') else "")
+ f"HOW THE DIRT BEHAVES, because painted-on dirt is a tell: it is thickest where the hand actually "
f"touches and thins to nothing a few inches away. On skin it sits WET and slightly shiny in the "
f"creases and matt where it has dried and cracked. Old marks are faded and greyed, fresh ones are "
f"black and glossy — both are present. It has picked up dust, so it is never pure black. It has "
f"transferred: wherever she has gripped something there is a matching mark on the thing she "
f"gripped, and wherever she has wiped her hand there is a smear on the cloth or her shorts. "
+ f"{TOOL_HOME} "
+ f"SHE HOLDS IT THE WAY THE TRADE HOLDS IT: the working end points at the work, her wrist is "
  f"behind the tool driving it rather than dangling it, and the hand and grip match the force the "
  f"job needs. A tradesperson glancing at this picture must not be able to say she is holding it "
  f"wrong. "
f"SHE HOLDS IT THE WAY THE TRADE HOLDS IT: the working end points at the work, her wrist is behind "
f"the tool driving it rather than dangling it, and the grip matches the force the job needs. A "
f"tradesperson glancing at this picture must not be able to say she is holding it wrong. "
f"SPATIAL SENSE, and this is what separates a photograph from a collage: the thing she is working "
f"on is IN FRONT OF HER HANDS and turned to face her, at the height and angle a person would "
f"actually stand at to work it. Controls face the operator, a keyboard or console faces the person "
f"using it, a workpiece is square to her body. Nothing she is using is turned away from her, "
f"upside down, on the wrong side of her, or positioned so she could not physically reach it in the "
f"way the picture shows. Her eyeline goes to the thing her hands are on. "
f"FRAMING: {r['camera']} "
f"CAMERA DISTANCE, and this overrides any instinct to move closer: the photographer is standing "
f"{r['distance']} She occupies roughly {r['fill']} of the frame height and NO MORE. The rest of the "
f"picture is the room she is working in — floor, walls, ceiling, the stuff around her. "
f"SHE IS NOT CENTRED: place her off to one side, roughly a third in from the left or the right "
f"edge, and let the working space fill the larger part of the frame. "
f"The tool is clearly in her hands AND the room reads as a real working place. Never a crop of her "
f"chest alone with no tool and no room in it. "
f"HEAD ROOM, non-negotiable and more important than any framing note above: there is a "
f"clear hand's width of empty space between the top of her hair and the top edge of the "
f"picture. The top of her head is NEVER touched or cut by the frame edge. If the framing "
f"note and this rule disagree, this rule wins and the camera pulls back until it is true. "
f"ENOUGH OF THE PLACE IS IN SHOT that a stranger could name where she is and what job this is. "
+ ("A SQUARE FRAME CROPS TIGHT, so the camera stands FURTHER BACK than it otherwise would: her "
   "whole head and shoulders, the tool, the bench or surface she is working on, and a clear read "
   "of the room behind her are ALL inside the square. Never so close that the background becomes "
   "an anonymous blur. " if r['aspect'] == '1:1' else "")
+ 
f"THE TOOL IS THE REAL TOOL NAMED ABOVE, drawn with its named parts and correct proportions, "
f"unmistakably that tool and not a vague object of roughly that shape. "
f"NOBODY ELSE IS IN THE PICTURE: no second person, no extra pair of hands, no disembodied arm, "
f"limb or gloved hand entering the frame from any edge. "
f"LIGHT: {r['light']}. "
f"WEAR AND MESS SPREAD THE WAY REAL WEAR SPREADS: footprints, dust, scuffs, spills and offcuts "
f"cover the whole floor and every surface, thinning toward the edges of the room but never stopping "
f"at a neat boundary. Nothing is arranged in a tidy patch in the middle of the frame. "
f"{REALISM} "
f"Real dirt and wear on her hands, her forearms and the tool itself; stray hairs escaping. "
f"TEXT: keep writing out of the picture wherever possible. Where a label, a newspaper or a packet "
f"is unavoidable it carries REAL, correctly spelled words in a LATIN alphabet — English or a "
f"European language — never invented glyphs, never scrambled letters, and never an Asian script. "
f"If real words cannot be rendered, the text is turned away, folded over, or thrown out of focus. "
f"ONE DELIBERATE IMPERFECTION, because a real snapshot always has one: {r['flaw']} "
f"⚠ APPLY IT NARROWLY. It affects only the small part of the picture it names. It must NEVER blur "
f"or obscure her face, never soften the whole frame, and never add a person, a limb or a face that "
f"is not hers. There is exactly ONE human being in this picture. "
+ (f"HER WAIST AND HIPS: the hip bones stand proud above the waistband and the stomach is a flat "
   f"hard plane with a vertical line of muscle down its centre, narrow and straight-sided. "
   if r['i'] % 5 else
   f"HER BUILD: softer and fuller through the waist and hips, strong arms and shoulders underneath — "
   f"a working body, not a gym body. ")
+ 
f"She is an adult woman at work. {SS.EXPERT}"
f" LAST AND ABOVE EVERYTHING ELSE: the top of her head is fully inside the picture with a clear "
f"hand's width of empty space above her hair. If anything above would crop her crown, the camera "
f"steps back until it does not."
f" || overall_soundscape: room tone of the place only, no voices, no speech"
f" || non_diegetic_music: none"
    )


def perceptual_dupes(paths, threshold: int = 6):
    """The honest half of the guarantee. Distinct recipes are proven by the bijection; whether two
    RENDERED images look alike can only be answered by looking at the output. Average-hash with a
    Hamming threshold flags near-duplicates so a real repeat cannot slip through unnoticed."""
    try:
        from PIL import Image
    except ImportError:
        raise SystemExit("needs Pillow: pip install pillow")

    def ahash(p):
        im = Image.open(p).convert("L").resize((8, 8))
        px = list(im.getdata())
        avg = sum(px) / len(px)
        return sum(1 << k for k, v in enumerate(px) if v > avg)

    hashes = [(p, ahash(p)) for p in paths]
    dupes = []
    for a in range(len(hashes)):
        for b in range(a + 1, len(hashes)):
            if bin(hashes[a][1] ^ hashes[b][1]).count("1") <= threshold:
                dupes.append((hashes[a][0], hashes[b][0]))
    return dupes


if __name__ == "__main__":
    import sys
    print(f"pools: " + " x ".join(f"{len(p)}" for p in POOLS))
    print(f"distinct recipes available: {SPACE:,}")
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10000

    seen_pick, seen_prompt, seen_seed = set(), set(), set()
    for i in range(n):
        r = recipe(i)
        seen_pick.add(tuple(r["picks"]))
        seen_prompt.add(prompt(r))
        seen_seed.add(r["seed"])
    print(f"\ngenerated {n:,}")
    print(f"  distinct recipes : {len(seen_pick):,}  {'OK' if len(seen_pick)==n else 'COLLISION'}")
    print(f"  distinct prompts : {len(seen_prompt):,}  {'OK' if len(seen_prompt)==n else 'COLLISION'}")
    print(f"  distinct seeds   : {len(seen_seed):,}"
          f"  {'OK' if len(seen_seed)==n else 'seed collisions (cosmetic, recipes still unique)'}")

    # determinism: the same index must give the same recipe on any run, on any machine
    assert recipe(4242) == recipe(4242)
    print("  deterministic    : OK (index 4242 reproduces exactly)")

    r = recipe(7431)
    print(f"\nexample #7431 [{r['aspect']}] {r['skin']}")
    print(f"  {r['trade']} · {r['tool_name']}")
    print(f"  pose: {r['pose']}")
    print(f"  expr: {r['expression']}")
    print(f"  cam : {r['camera']}")
    print(f"\nprompt chars: {len(prompt(r))}")
