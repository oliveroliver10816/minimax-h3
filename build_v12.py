# -*- coding: utf-8 -*-
"""v12 — five scenes, every one of them chosen against the four laws we have actually measured.

THE FOUR LAWS, each earned from a shipped clip:

  1. ONE MOTION, ONE TOOL.  (2026-08-05) Every job that was one repeated motion came out good; every
     multi-step procedure failed, 9/9 with no exceptions. The model blends operations, it cannot
     sequence them.
  2. NORMAL -> NORMAL, never DEGRADED -> CLEAN.  (H3_RUSTSTRIP_0042, H3_STRIMMER_0045) Both failed at
     FRAME ONE: asked for rust, got clean steel; asked for thigh-high grass, got a mown lawn. The model
     refuses to render decay, rust or overgrowth as a starting condition.
  3. THE CHANGE MUST BE BIG.  (H3_SLABCUT_0041 vs H3_SCREEDER_0043) A thin grey kerf in a grey slab is
     unreadable however correct the technique. Either a large colour flip or a whole-frame texture
     change.
  4. THE JOB IS DONE STANDING.  (v11 trench-dig, 2026-08-06) A ground-level job renders as fifteen
     seconds of a bent back with her face never once in frame. Enforced by the new `work_height` field,
     which validate() refuses at ground level.

Four scenes are carried from the v11 set that was cancelled after two renders — they were written and
audited, and all four already satisfy laws 1-4. They are patched here for the two defects the two
rendered v11 clips exposed: the head leaving the frame, and the tool drifting into another tool.
The fifth is new.

  door-sand    NEW.  dark varnished door -> bare pale timber. Chest height, face up. Law 3 by colour.
  hand-plane   rough grey sawn board -> pale planed face + a shaving drift. Bench height.
  window-squeegee  opaque grey grime -> clear glass with her own reflection in it. Shoulder height.
  machine-polish   chalky matte oxidised red -> mirror gloss. Bonnet height.
  forge-hammer     plain bar -> drawn taper, orange on black. Anvil height, highest contrast in the set.

Dropped from v11 and why: lawn-edge and silicone-bead are thin same-colour lines (law 3, the SLABCUT
trap) and lawn-edge also needs an overgrown edge at frame one (law 2). felt-torch is black felt on a
grey deck (law 3) and works at deck level (law 4). loft-insulate has the contrast but is a floor-level
job (law 4). trench-dig and demo-sledge are already rendered.
"""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scene_schema import REQUIRED, BUILD_DEFAULTS, render, render_json

CARRIED = ['hand-plane', 'window-squeegee', 'machine-polish', 'forge-hammer']
SRC = {s['trade']: s for s in json.load(open('scenes_v11_source.json'))}

# ── the patches, per scene ───────────────────────────────────────────────────
# framing: v11 trench-dig asked for "boots to head" and still cropped her head off. Naming the head
# as a thing that must be INSIDE the frame, with space above it, is the change.
# work_height: the new required field. Each of these four is genuinely a standing job; stating the
# height is what stops the model dropping her to the floor for it.
# hair: three of the four carried scenes were black-haired. Varied, per [[examples-are-not-rules]].
PATCH = {
 'hand-plane': dict(
   work_height="a joiner's bench at her hip height, standing square to it with her back straight and "
               "her head up, leaning in from the shoulders and never folding at the waist",
   framing="she fills two thirds of the frame height with the board across the lower third; her whole "
           "head is in shot with clear space above her hair, and her face is in profile to the lens for "
           "most of the clip; the lens one step from the bench edge and angled along it",
   hair="dark brown hair in a blunt bob pushed back behind her ears"),
 'window-squeegee': dict(
   work_height="a shop window standing in front of her, working between her shoulder and full stretch "
               "overhead, upright on her feet the whole time and never crouching to the sill",
   framing="she fills the frame from hip to above the top of her bun with the glass filling the rest "
           "behind her; her whole head is in shot with clear space above it and her face reads against "
           "the glass; the lens one step off her shoulder",
   hair="copper-red hair in a high messy bun with wet strands at her temples"),
 'machine-polish': dict(
   work_height="a car bonnet at her hip height, standing over it with her back straight and her head "
               "up, leaning from the shoulders so her weight is above the pad, never kneeling",
   framing="she fills the frame from hip to above her ponytail with the bonnet across the lower third; "
           "her whole head is in shot with clear space above it and her face turns to the lens as she "
           "checks the panel; the lens one step from the wing and angled off her shoulder",
   hair="black hair in a high ponytail"),
 'forge-hammer': dict(
   work_height="the anvil face at her hip height, standing tall over it with her back straight and her "
               "head up, the blow driven from the shoulder and never from a stooped back",
   framing="she fills the frame from hip to above the top of her head with the anvil across the lower "
           "third; her whole head is in shot with clear space above it and the forge light reads across "
           "her face; the lens two steps from the anvil and angled off her hammer shoulder",
   hair="dark blonde hair in a tight low knot"),
}


def S(**kw):
    return kw


# ─── NEW ── DOOR SANDER ───────────────────────────────────────────────────────
# Chosen deliberately as the fifth: it is the highest-contrast change we can get at CHEST height, so
# it tests law 4 in its easiest form — a surface she must stand upright at, with her face in the
# picture for the whole clip. Dark varnish is a NORMAL state, not a degraded one, so law 2 holds.
DOOR_SAND = S(
  trade='door-sand',
  ethnicity_age="Nigerian, late twenties, deep brown skin with a sheen of sweat across her shoulders",
  build=BUILD_DEFAULTS[0],
  hair="black hair in short flat cornrows running straight back to a small gathered puff",
  wardrobe_top="a burnt-orange sports bra",
  wardrobe_bottom="very short faded denim shorts",
  footwear="scuffed tan work boots over bare ankles",
  ppe="a white disposable dust mask sitting over her nose and mouth with its elastic band flat across "
      "the back of her cornrows, and clear safety glasses; her hands are bare, because she reads the "
      "surface with her fingertips between passes",
  lock="face + short flat cornrows to a small puff + burnt-orange sports bra + very short denim shorts "
       "+ white dust mask + the orange random-orbital sander",
  summary="A woman sands a dark varnished door back to bare wood in a bright workshop on a summer "
          "afternoon.",
  single_motion="she runs the orbital sander in slow overlapping straight passes down the same panel "
                "of the door, always along the grain, the same pass over and over",
  tool_name="an ORANGE RANDOM-ORBITAL SANDER",
  tool_geometry="a palm-sized machine the width of her hand, a round flat base disc about as wide as a "
                "saucer under a domed orange body with a black rubber grip on top and a small clear "
                "dust canister clipped off the back, a black cable running from its heel down out of "
                "frame",
  technique="Real practice. She keeps the disc flat on the surface at all times and lets the machine's "
            "own weight do the cutting — pressing down only stalls the orbit and burnishes the varnish "
            "instead of cutting it. She moves at a slow steady walking pace and overlaps each pass by "
            "half the disc so no ridge is left between them, and she works along the length of the "
            "grain rather than across it. She never lets the disc stop moving while it is spinning "
            "against the wood, because a stationary disc digs a hollow.",
  grip="her right palm caps the domed body with the fingers spread down its sides and the thumb hooked "
       "under the front edge, four knuckles silhouetted against the pale sanded wood and the machine's "
       "highlight breaking where each finger crosses it; her left hand rests flat on the door ahead of "
       "the disc, steadying it",
  body_dynamics="the orbit buzzes back through her wrist into her forearm and she rides it with a soft "
                "elbow rather than locking it; her weight stays over her front foot and travels with "
                "the pass, and the machine's small sideways wander at the end of each stroke is checked "
                "by her thumb rather than her whole arm",
  first_frame_material="the door is uniformly dark chestnut-brown varnish, glossy and unbroken across "
                       "every panel, hard enough to throw a soft reflection of the window back at the "
                       "lens, with no bare wood and no scratch anywhere on it",
  final_frame_material="a wide band down the length of the door is sanded back to bare pale honey "
                       "timber, matte and open-grained with the growth rings running visibly through "
                       "it, standing sharply against the dark chestnut varnish still left on the panels "
                       "either side of it",
  byproduct="fine pale dust streams out from under the disc's edge on every pass, drifts sideways "
            "through the window light and settles as a growing pale line along the bottom rail of the "
            "door and on the trestle below it, and it stays there",
  contamination="the same fine pale wood dust she is sanding off, settling on her forearms, across her "
                "collarbones and in a pale film down the front of her burnt-orange sports bra, building "
                "through the clip and streaked where the sweat runs through it — nothing on her is a "
                "different colour or material",
  stage_done="the door has been lifted off its hinges and laid across two trestles, its handle and "
             "escutcheon unscrewed and taken off, and the whole face wiped down with a cloth",
  stage_leftovers="a screwdriver and the two door handles in a jam jar at the far end of the trestle, "
                  "a folded dust sheet over the trestle bar, and a coil of the sander's spare discs",
  stage_banned="no paint tin, no brush or roller, no wood stain, no varnish — nothing from the "
               "finishing stage that comes after this one",
  set_inventory="one door laid flat across two timber trestles at frame centre, one jam jar with a "
                "screwdriver and two handles at the far end of it, one coil of spare discs and one "
                "folded dust sheet beside her, one tall window at frame left, a bare workshop wall "
                "behind",
  static_props="the trestles, the jam jar and its contents, the coil of spare discs, the folded dust "
               "sheet — none of these move at any point unless her hand is physically on them",
  load_path="the door is carried by the two trestles, which stand on the workshop floor; the sander is "
            "carried entirely by her right hand and rests its own weight on the door; the cable hangs "
            "from the machine's heel and runs down over the trestle bar",
  light_fixture="one tall workshop window",
  light_position="at frame left, level with the door and slightly behind her working shoulder",
  light_shadow="a soft directional key that rakes across the door face so the sanded band reads matte "
               "and the varnish beside it throws a hard specular strip; her own shadow falls across the "
               "far end of the door and the dust in the air reads as bright drifting motes",
  light_not_lit="the workshop wall behind her, the floor under the trestles and the far end of the "
                "room — no lamp, no overhead fluorescent, no fill from the camera side",
  camera_move="one slow truck to the left along the door, holding the same distance throughout",
  camera_anchor="the leading edge of the sanded band where the pale wood meets the dark varnish",
  camera_flank="the window side, and never crosses over the door to her back",
  framing="she fills the frame from hip to above the top of her head with the door across the lower "
          "third; her whole head is in shot with clear space above it and her face is toward the lens "
          "over the work for most of the clip; the lens two steps from the trestle and angled along the "
          "door",
  work_height="a door laid flat across trestles at her chest height, standing square to it with her "
              "back straight and her head up, leaning in only from the shoulders and never kneeling or "
              "bending at the waist",
  beat_normal_open="Already sanding at frame one. The sander runs one slow pass down the panel and a "
                   "band of bare pale wood appears behind the disc exactly where it has passed and "
                   "nowhere else, dust streaming out from under its edge; the dark varnish ahead of the "
                   "disc and on the panels either side is untouched and unbroken.",
  beat_hyperlapse_1="Pass after pass, the identical slow straight run down the grain each time with a "
                    "half-disc step over between them, the pale band widening down the door and the "
                    "dust line along the bottom rail growing.",
  beat_wardrobe_adjust="She lifts the sander clear and sets it down flat on the trestle bar, both hands "
                       "off the tool: she hitches her shorts up straight at both hips, pulls the front "
                       "of her sports bra away from her sternum and shakes it twice so pale dust falls "
                       "off her stomach and hangs in the window light, then drags the back of her wrist "
                       "along her collarbone.",
  beat_slowmo="She pulls the mask down under her chin, blows a long breath along the sanded band that "
              "sends the dust rolling off it in a slow wave through the light, and runs her bare "
              "fingertips down the bare wood to read it.",
  beat_hyperlapse_2="Mask back up over her nose on camera, sander back in her right hand, and the same "
                    "slow overlapping pass runs on until the pale band reaches the full length of the "
                    "door.",
  beat_completion="She sets the sander down on the trestle bar, sweeps her bare palm once down the bare "
                  "band and leans back out of the way so the door fills the frame — a wide pale honey "
                  "band of open-grained bare timber running the whole length of it, dark chestnut "
                  "varnish still glossy on the panels either side, pale dust heaped along the bottom "
                  "rail.",
  soundscape="A high bare workshop with a long hard reflection off the walls. The sander is a steady "
             "mid-pitched buzz that drops in pitch and loads up whenever the disc meets the varnish and "
             "rises again as it clears, the extractor canister rattles faintly, her breath is loud "
             "behind the mask, and a blackbird carries in through the open window between passes.",
  dialogue="")


if __name__ == '__main__':
    scenes = []
    for key in CARRIED:
        s = dict(SRC[key])
        s.update(PATCH[key])
        scenes.append(s)
    scenes.append(DOOR_SAND)

    out = []
    for s in scenes:
        missing = [f for f in REQUIRED if f not in s or not str(s[f]).strip()]
        if missing:
            raise SystemExit(f"{s['trade']}: missing {missing}")
        j = render_json(s)          # validate() runs inside; all five guards fire here
        out.append({'key': s['trade'], 'prompt': j, 'dialogue': s.get('dialogue', '')})
        spoken = 'line' if s.get('dialogue') else '----'
        print(f"  {s['trade']:<16} {len(j):5d} chars JSON  {spoken}  (labelled form {len(render(s))})")

    json.dump(out, open('scenes_v12.json', 'w'), indent=1)
    json.dump(scenes, open('scenes_v12_source.json', 'w'), indent=1)
    print(f"\n{len(out)} scenes built as JSON, all guards passed")
