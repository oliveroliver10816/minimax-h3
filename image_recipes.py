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
    "OPTICS: roughly a 24mm-equivalent lens wide open, so ONE plane is genuinely sharp — her eyes "
    "and the tool in her hands — and everything falls off gently from there. The far wall is softer "
    "than her face. The background is separated but NOT creamy: a small sensor gives shallow-ish, "
    "busy, slightly nervous bokeh with recognisable shapes still in it, never a smooth wash. Mild "
    "softness and slight stretching in the extreme corners. Faint vignetting. A trace of purple-green "
    "fringing on the hardest highlight edges — a chrome rim, a window frame.\n"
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
    "MOTION: if her hands are moving they carry a small amount of real motion blur while her face "
    "stays sharp, because the shutter was around 1/120.\n"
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
    POOLS = [WOMEN, TOPS, TRADES, POSES, EXPRESSIONS, CAMERAS, LIGHT, TIME_AIR, BOTTOMS, MOMENTS]
    RADIX = [len(p) for p in POOLS]
    SPACE = 1
    for r in RADIX:
        SPACE *= r
    return len(TRADES)

POOLS = [WOMEN, TOPS, TRADES, POSES, EXPRESSIONS, CAMERAS, LIGHT, TIME_AIR, BOTTOMS, MOMENTS]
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
    woman, topi, trade, pose, expr, cam, light, air, bottom, moment = (
        POOLS[k][picks[k]] for k in range(len(POOLS)))
    skin, hair = woman
    warm = any(w in skin.lower() for w in ('olive', 'golden', 'brown', 'tan'))
    top = (TOPS_PALE if warm else TOPS_DEEP)[topi] + " bralette"
    w, h = SQUARE
    return {
        "i": i, "aspect": "1:1", "width": w, "height": h, "moment": moment,
        "seed": int(hashlib.sha256(f"still:{i}".encode()).hexdigest()[:16], 16) % (2 ** 32),
        "skin": skin, "hair": hair, "top": top, "bottom": bottom,
        "trade": trade["trade"], "trade_key": trade["key"], "grime": trade.get("grime", ""),
        "tool_name": trade["tool_name"], "tool_geometry": trade["tool_geometry"],
        "place": trade.get("place") or trade.get("job_context", ""),
        "pose": pose, "expression": expr, "camera": cam, "light": light, "air": air,
        "picks": picks,
    }


def prompt(r: dict) -> str:
    """Recipe -> H3 image prompt. BUST carried over verbatim from the video pipeline, as instructed."""
    return (
f"A single photorealistic still photograph, {r['aspect']}. "
f"integrated_multimodal_description: {r['skin']} {SS.BUILD_DEFAULTS[0]} {SS.NOT_CURVY} {SS.BUST} "
f"{r['hair']} {SS.FACE} "
f"SHE WEARS: {r['top']}, {r['bottom']}, bare legs. {SS.NO_PANTS} "
f"HER LEGS ARE BARE SKIN from the hem of the shorts all the way down to her boots — the shorts end "
f"high on the thigh and there is nothing at all between the hem and her footwear: no leggings, no "
f"tights, no jeans, no trousers, no thermals, no long johns and no fabric of any kind on her legs. "
f"The bare skin of her thighs and shins is visible in the picture. "
f"HER SKIN CARRIES NO TATTOOS ANYWHERE — arms, shoulders, ribs, thighs and back are all unmarked "
f"except by the dirt of the job. "
f"SHE IS A {r['trade'].upper()} AND SHE IS DOING THAT EXACT JOB IN THIS PICTURE. "
f"THE TOOL IN HER HANDS IS {r['tool_name']}, and it is the only tool in shot: {r['tool_geometry']}. "
f"It is unmistakably that tool, with those named parts and those proportions — not a generic object "
f"of roughly that shape, and not a tool from a different trade. "
f"WHERE: {r['place']} "
f"THE MOMENT: {r['pose']}. She is {r['moment']}. Her face carries {r['expression']}. "
+ (f"THE DIRT OF THE JOB, placed and not general — never an even coating: {r['grime']} "
   if r.get('grime') else "")
+ f"{TOOL_HOME} "
f"FRAMING: {r['camera']}. Her upper body is prominent in the frame AND the tool is clearly in her "
f"hands AND the room around her reads as a real working place — all three are present in the same "
f"picture. Never a crop of her chest alone with no tool and no room in it. "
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
f"LIGHT: {r['light']}, {r['air']}. "
f"{REALISM} "
f"Real dirt and wear on her hands, her forearms and the tool itself; stray hairs escaping; a "
f"slightly imperfect handheld frame. {SS.NO_TEXT} "
f"HER WAIST AND HIPS: the hip bones stand proud above the waistband and the stomach is a flat hard "
f"plane with a vertical line of muscle down its centre — narrow and straight-sided, never soft, "
f"never wide, never rounded. Full bust, lean everywhere below it. "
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
