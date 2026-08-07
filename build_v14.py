# -*- coding: utf-8 -*-
"""v14 — 10 clips cast and framed on H3_BOOTMAKER_0055.

Bob, 2026-08-07: "I want women like the bootmaker, check the description and output of women in
bootmaker video ... lets go and create 10 more videos!!"

WHAT ACTUALLY MADE THAT CLIP, measured against two others from the SAME batch with the same BUST
block and the same bralette rule:
  shoe-shine       work HELD UP at chest, camera square + frontal, front-lit  -> face and bust read
                   in nearly every frame.
  furniture-strip  work flat on a bench she leans over, camera in profile, side window -> silhouette,
                   face rarely readable.
  pressure-wash    work on the ground over a large area -> she renders about a QUARTER of the frame
                   height with no readable face at all.

So it was never only the casting. Four things together:
  1. LAW 5 — the work is HELD IN HER HANDS at chest height (scene_schema.HELD_WORK)
  2. camera SQUARE and FRONTAL and close, never in profile
  3. light DIRECTLY IN FRONT, so her face and chest are evenly lit with no hard shadow
  4. a PALE bralette on WARM skin — cream on olive separates, grey on pale does not

Every one of the ten below is a held-work bench trade, cast from CASTING_BOOTMAKER, front-lit.
All silent again — dialogue stays off until the picture is signed off.
"""
import json
import jobs_catalogue as JC
import scene_schema as SS

JOB = {j['key']: j for j in JC.JOBS}
C = SS.CASTING_BOOTMAKER

MAP = {
    'trade': 'trade', 'job_context': 'job_context', 'tool_name': 'tool_name',
    'tool_geometry': 'tool_geometry', 'technique': 'technique', 'grip': 'grip',
    'single_motion': 'single_motion', 'first': 'first_frame_material',
    'final': 'final_frame_material', 'byproduct': 'byproduct', 'ppe': 'ppe',
    'work_height': 'work_height', 'payoff': 'payoff', 'banned': 'stage_banned',
    'mechanics': 'mechanics',
}

SCENES = []


def scene(key, i, **over):
    """Trade knowledge from the catalogue; casting from the bootmaker preset; film-making per clip.

    i indexes the casting arrays so all ten women are distinct but share what made her work:
    warm skin, hair up and off the face, a PALE bralette, front light, square close framing.
    """
    j = JOB[key]
    s = {dst: j[src] for src, dst in MAP.items() if src in j}
    s.update({
        'ethnicity_age': C['skin'][i],
        'build': SS.BUILD_DEFAULTS[0],       # ATHLETIC AND TONED — the bootmaker build
        'hair': C['hair'][i],
        'wardrobe_top': C['top'][i],
        'light_fixture': 'a small window with soft low light',
        'light_position': C['light'],
        'framing': C['framing'],
        'camera_move': 'a slow push in toward the work held in her hands, holding the same angle',
        'camera_flank': 'directly in front of her, square on, and it never moves round to her side '
                        'or behind her',
        'dialogue': '',
    })
    s.update(over)
    s['key'] = key
    SCENES.append(s)
    return s


def beats(open_, hl1, slow, hl2, done, adjust):
    return {'beat_normal_open': open_, 'beat_hyperlapse_1': hl1, 'beat_slowmo': slow,
            'beat_hyperlapse_2': hl2, 'beat_completion': done, 'beat_wardrobe_adjust': adjust}


# the wardrobe beat, varied per clip but always ONE complete gesture that stays done
ADJ = [
 'no tool work at all — she sets the piece down and takes the bottom edge of the bralette in both '
 'hands, peels it up off her damp sternum and resettles it higher, and it sits visibly differently '
 'afterwards',
 'no tool work at all — she hooks both thumbs under the straps of the bralette and lifts and resets '
 'them wider on her shoulders, and they sit visibly differently afterwards',
 'no tool work at all — she takes the waistband of her shorts in both hands and lifts and resets them '
 'lower on her hips to let the air in, and they sit visibly differently afterwards',
 'no tool work at all — she reaches back and pushes a loose strand of hair up into the knot with the '
 'back of her wrist, and it stays up afterwards',
 'no tool work at all — she takes the bottom band of the bralette in both hands and pulls it straight '
 'down to sit flat against her ribs, and it stays sitting differently afterwards',
 'no tool work at all — she hooks a thumb under one strap and rolls her shoulder to reset it, then '
 'lets it settle, and it sits visibly differently afterwards',
 'no tool work at all — she takes the waistband of her shorts in both hands and resets them square on '
 'her hips, and they sit visibly differently afterwards',
 'no tool work at all — she peels the damp bralette away from her sternum with one hand and lets it '
 'fall back sitting higher, and it stays sitting differently afterwards',
 'no tool work at all — she lifts the bralette band off her ribs with both thumbs and resettles it, '
 'and it sits visibly differently afterwards',
 'no tool work at all — she pushes both shoulder straps outward with her thumbs and resets them, and '
 'they sit visibly differently afterwards',
]

SET = dict(
    static_props='everything on the bench sits exactly where it is and never moves on its own',
    light_shadow='soft shadows falling away behind her, her face and chest evenly lit with no hard '
                 'shadow across her features',
    light_not_lit='the corners of the workshop behind her stay dark',
)

# ── 1. SILVER POLISH — black to mirror, the strongest held-work change in the catalogue ──
scene('silver-polish', 0, **SET,
  footwear='bare feet on a worn wooden floor',
  wardrobe_bottom='very short brown leather shorts',
  lock='the low knot, the cream bralette, the blackening cloth in her hand, the open window behind',
  summary='a silversmith polishing a black-tarnished teapot back to mirror at the bench in a small '
          'workshop in the evening',
  body_dynamics='her right wrist does all the movement while her shoulders stay perfectly still; her '
                'left forearm carries the weight of the pot steady in front of her chest',
  contamination='the same black tarnish she is lifting off the silver blackens her fingertips and '
                'marks the front of her bralette',
  stage_done='the piece has been washed, dried and checked for lacquer, and the rest of the service '
             'is waiting on the bench',
  stage_leftovers='a soft brush and an open tin of rouge on the bench behind her',
  set_inventory='one silver teapot in her hands, one open tin of rouge, one soft brush, one tray with '
                'the rest of the unpolished service, one small window in front of her',
  load_path='the teapot is carried entirely by her left hand in front of her chest',
  camera_anchor='the bright region spreading across the belly of the pot, and her reflection appearing '
                'in it',
  **beats('she works the charged cloth in short straight strokes across the black tarnish and the '
          'first bright band of silver comes up under her hand',
          'stroke after stroke fast, the bright region spreading round the belly of the pot as she '
          'turns it, the cloth blackening in her hand',
          'one set of strokes at about seventy percent speed: the cloth passing over the tarnish and '
          'the mirror opening behind it with the window reflected in it',
          'the work continues fast over the spout, the handle and the lid until almost none of the '
          'black is left',
          'she turns the finished pot to the light and it fills the frame, fully mirror bright with '
          'the window and her own face curved and sharp in its surface',
          ADJ[0]),
  soundscape='a small wooden workshop with a short warm reverb; the soft rhythmic squeak of cloth on '
             'metal and rain on the window')

# ── 2. BRASS BELL — same mechanic on a curved surface ──
scene('brass-bell', 1, **SET,
  footwear='deck shoes',
  wardrobe_bottom='very short white denim shorts',
  lock='the low bun, the ivory bralette, the blackened wadding in her hand, the bell mouth',
  summary='a marine restorer polishing a tarnished ship\'s bell back to mirror gold on a yacht deck '
          'in the late afternoon',
  body_dynamics='her right wrist works in tight circles while her left arm carries the weight of the '
                'bell steady in front of her chest, her shoulders level',
  contamination='the same black tarnish she is lifting off the brass smears her fingers and marks the '
                'front of her bralette',
  stage_done='the bell has been unshipped, washed and checked for lacquer, and the other fittings are '
             'laid out ready',
  stage_leftovers='a folded yellow duster and an open tin of wadding on the deck box behind her',
  set_inventory='one brass bell in her hands, one open tin of wadding, one folded duster, one row of '
                'unpolished portholes and cleats along the deck, one low sun ahead of her',
  load_path='the bell is carried entirely by her left hand hooked inside its mouth',
  light_fixture='low sun off the water ahead of her',
  camera_anchor='the bright gold region spreading round the curve of the bell',
  **beats('she works the wadding in tight circles over the dull brown brass and the first bright gold '
          'patch comes up under her hand',
          'circle after circle fast, the gold spreading round the curve of the bell as she turns it, '
          'the wadding blackening',
          'one set of circles at about seventy percent speed: the wadding dragging on the metal and '
          'the gold opening behind it',
          'the work continues fast round the shoulder and the lip of the bell until the brown is gone',
          'she turns the finished bell to the light and it fills the frame, mirror gold with the sky '
          'and the rigging curved and sharp in its surface',
          ADJ[1]),
  soundscape='an open deck with no reverb; the soft drag of wadding on metal, water slapping the hull '
             'and rigging ticking in the breeze')

# ── 3. GOLD LEAF — red bole to brilliant gold ──
scene('gold-leaf', 2, **SET,
  footwear='bare feet on a dust-sheeted floor',
  wardrobe_bottom='very short black shorts',
  lock='the loose chignon, the pale oatmeal bralette, the wide flat gilders tip, the deep red bole '
       'under the gold',
  summary='a gilder laying gold leaf onto a carved picture frame at the bench in a quiet studio',
  body_dynamics='her whole body is still and her breathing is shallow because the leaf moves in any '
                'draught; only her right hand travels, and it travels slowly',
  contamination='torn fragments of the same gold leaf she is laying settle on her forearms and on the '
                'front of her bralette',
  stage_done='the frame has been gessoed, the red bole has been laid and polished, and the surface has '
             'been wetted ready to receive the leaf',
  stage_leftovers='a book of loose gold leaf lying open and a soft mop brush on the bench behind her',
  set_inventory='one carved frame section on a turntable at her chest, one open book of gold leaf, '
                'one mop brush, one small window in front of her, one finished gilded frame leaning '
                'against the wall',
  load_path='the frame section is carried by the turntable; the tip is held between two fingers',
  camera_anchor='the leading edge of the gold where it meets the red bole',
  **beats('she draws the tip across her forearm, lifts a leaf of gold on it and lays it onto the wet '
          'red ground, where it takes instantly and flashes bright',
          'leaf after leaf fast, each overlapping the last, the gold running along the moulding and '
          'the red disappearing beneath it',
          'one leaf at about seventy percent speed: the gold floating down off the tip, touching the '
          'wet bole and pulling flat against it',
          'the laying continues fast round the carving until almost no red is left showing',
          'she lifts the tip away and the gilded frame section fills the frame, brilliant gold '
          'catching the light along every carved curve',
          ADJ[2]),
  soundscape='a very quiet studio with a soft close reverb; almost no sound at all, only the faint '
             'rustle of leaf and her breathing kept shallow')

# ── 4. HAT BLOCK — shapeless felt to a sharp formed hat ──
scene('hat-block', 3, **SET,
  footwear='bare feet on a wooden floor',
  wardrobe_bottom='very short charcoal shorts',
  lock='the loose chignon, the soft blush bralette, the honey-coloured wooden block, the steam rising '
       'off the felt',
  summary='a milliner blocking a warm felt hood over a wooden hat block in a small studio in the '
          'morning',
  body_dynamics='she presses down and outward with the heels of both hands and her shoulders drive '
                'the stretch; her weight rocks forward onto the balls of her feet with each press',
  contamination='the same grey felt fibres she is working come away on her palms and settle on her '
                'forearms and the front of her bralette',
  stage_done='the hood has been steamed soft and damp, the block has been set on its stand and the '
             'cord has been cut to length',
  stage_leftovers='a coil of blocking cord and a pair of shears on the bench behind her',
  set_inventory='one felt hood over a wooden block on a stand at her chest, one coil of cord, one '
                'pair of shears, one shelf of finished blocked hats behind her, one window in front',
  load_path='the block is carried by its stand on the bench; the felt is carried by both her hands',
  camera_anchor='the crown of the block, where the felt draws tight first',
  **beats('she presses the warm felt down over the crown with the heels of both hands and the '
          'shapeless hood pulls tight to the wood for the first time',
          'press after press fast, turning the block, the felt drawing down evenly all the way round '
          'and the crown taking a sharp defined shape',
          'one press at about seventy percent speed: the heels of her hands sinking into the warm '
          'felt and the fibres stretching under them with steam lifting away',
          'the working continues fast down toward the brim line until the felt sits tight to every '
          'part of the block',
          'she takes her hands away and the fully blocked hat fills the frame, crisp and formed with '
          'a sharp crown and an even brim line',
          ADJ[3]),
  soundscape='a small quiet studio with a soft reverb; the muffled squeak of damp felt under her '
             'palms and steam hissing off the wool')

# ── 5. KNIFE SHARPEN — a dull edge becoming a hard white line of light ──
scene('knife-sharpen', 4, **SET,
  footwear='black work boots',
  wardrobe_bottom='very short black shorts',
  lock='the low coiled knot, the bone-white bralette, the grey slurry on the stone, the bright bevel '
       'line on the blade',
  summary='a knife maker putting a finished edge on a chef knife at the bench in a workshop in the '
          'evening',
  body_dynamics='her whole upper body moves as one to keep the angle constant; her elbows stay close '
                'to her sides and her wrists do not flex at all through the stroke',
  contamination='the same grey metal slurry coming off the stone marks her fingers and streaks the '
                'front of her bralette',
  stage_done='the blade has been ground and heat treated, the stone has been soaked and the cradle '
             'has been set square on the bench',
  stage_leftovers='a second soaking stone in a tray of water and a folded cloth on the bench behind her',
  set_inventory='one chef knife in her hands, one wet whetstone in a wooden cradle, one tray with a '
                'second stone, one folded cloth, one roll of finished knives at the back of the bench',
  load_path='the knife is carried by both her hands and the stone by the cradle on the bench',
  camera_anchor='the bright bevel line widening along the edge of the blade',
  **beats('she draws the blade edge-first along the wet stone from heel to tip at a constant low '
          'angle and the first bright band appears along the bevel',
          'stroke after stroke fast, the bevel brightening and widening along the whole length of the '
          'blade as the grey slurry builds on the stone',
          'one stroke at about seventy percent speed: the edge riding through the slurry and a fine '
          'bright line opening along the steel behind it',
          'she turns the blade and the strokes continue fast on the second side until both bevels '
          'match',
          'she lifts the knife and turns it to the light and the finished edge fills the frame, a '
          'hard white line of light running its whole length',
          ADJ[4]),
  soundscape='a workshop with a short hard reverb; the wet rhythmic rasp of steel on stone and water '
             'dripping off the cradle')

# ── 6. SOLE TRIM — the bootmaker's own world ──
scene('sole-trim', 5, **SET,
  footwear='bare feet on a worn wooden floor',
  wardrobe_bottom='very short brown leather shorts',
  lock='the soft twist, the pale sand bralette, the curved cobblers knife, the ribbons of leather on '
       'the bench',
  summary='a cobbler trimming a new sole flush to the welt of a boot at the bench in the evening',
  body_dynamics='her right forearm pulls in short controlled arcs toward her body while her left arm '
                'holds the boot dead still up at her chest; her thumb rides the sole as a fence',
  contamination='the same pale leather dust she is cutting settles on her forearms and marks the front '
                'of her bralette',
  stage_done='the old sole has been stripped, the new sole has been glued on and left to cure, and the '
             'welt has been cleaned out',
  stage_leftovers='a glue pot with its brush and a wooden last on the bench behind her',
  set_inventory='one boot on a last in her left hand, one glue pot, one spare last, one second '
                'untrimmed boot on the bench, one small window in front of her',
  load_path='the boot is carried entirely by her left hand on the last in front of her chest',
  camera_anchor='the cut edge advancing round the sole where the ragged overhang becomes a clean curve',
  **beats('she draws the curved knife toward herself along the sole edge and a thin ribbon of leather '
          'curls off, leaving a clean bright cut behind it',
          'pull after pull fast, the boot turning in her hand, the clean cut edge running round the '
          'sole and the ragged overhang disappearing',
          'one pull at about seventy percent speed: the curved blade biting into the leather and the '
          'ribbon curling away off the edge',
          'the trimming continues fast round the heel and the waist until the whole edge is cut flush',
          'she turns the boot up to the light and the finished sole fills the frame, cut perfectly '
          'flush to the welt in one clean continuous curve',
          ADJ[5]),
  soundscape='a small workshop with a warm close reverb; the crisp shear of the blade through leather '
             'and ribbons dropping onto the bench')

# ── 7. SADDLE STITCH — both hands working in opposition ──
scene('saddle-stitch', 6, **SET,
  footwear='bare feet on a wooden floor',
  wardrobe_bottom='very short tan leather shorts',
  lock='the chestnut low knot, the milky off-white bralette, the two needles on one thread, the '
       'stitching pony',
  summary='a leatherworker hand-stitching a bridle-leather bag strap in a stitching pony in a quiet '
          'workshop',
  body_dynamics='both arms work outward in opposition on every stitch and her shoulders open and '
                'close with them; the pony is gripped between her knees so the work never moves',
  contamination='the same beeswax flaking off her thread gathers on her fingers and dusts the front '
                'of her bralette',
  stage_done='the strap has been cut, the edges have been bevelled and the stitching line has been '
             'marked and pricked all the way down',
  stage_leftovers='a pricking iron and a block of beeswax on the bench behind her',
  set_inventory='one leather strap clamped upright in a stitching pony at her chest, one pricking '
                'iron, one block of beeswax, one rail of finished straps behind her, one window ahead',
  load_path='the strap is carried by the jaws of the pony, which is gripped between her knees',
  camera_anchor='the advancing end of the stitch line where the empty holes become a locked row',
  **beats('she passes both needles through the same hole from opposite sides and pulls both threads '
          'taut together, and the first slanted stitch locks tight',
          'stitch after stitch fast, both arms opening and closing, the locked row running steadily '
          'down the strap and the empty holes disappearing',
          'one stitch at about seventy percent speed: both needles crossing in the same hole and the '
          'waxed threads drawing tight from either side',
          'the stitching continues fast down the strap until only a short run of empty holes is left',
          'she pulls the last stitch home and the finished seam fills the frame, a tight even row of '
          'slanted stitches running the whole length of the strap',
          ADJ[6]),
  soundscape='a quiet workshop with a soft close reverb; the creak of waxed thread drawing through '
             'leather and the tick of needles against the pony')

# ── 8. COPPER PLANISH — a jewelled facet pattern spiralling outward ──
scene('copper-planish', 7, **SET,
  footwear='black work boots',
  wardrobe_bottom='very short black shorts',
  lock='the low bun, the pale champagne bralette, the polished domed hammer face, the steel stake',
  summary='a coppersmith planishing the hammer marks out of a raised copper bowl at the stake in a '
          'workshop',
  body_dynamics='her right hand lets the hammer bounce off the work under its own weight in a fast '
                'light rhythm while her left turns the bowl continuously against the stake',
  contamination='the same fine copper dust she is working brightens her fingers and marks the front '
                'of her bralette',
  stage_done='the bowl has been raised from flat sheet, annealed and cleaned, and the stake has been '
             'polished',
  stage_leftovers='a raising hammer and a pair of annealing tongs on the bench behind her',
  set_inventory='one copper bowl in her hands against a steel stake at her chest, one raising hammer, '
                'one pair of tongs, one row of finished bowls along the bench, one window ahead',
  load_path='the bowl is carried by her left hand and supported from beneath by the stake',
  camera_anchor='the boundary where the coarse dents give way to the fine jewelled facets',
  **beats('she taps the bowl against the stake and each blow leaves a small bright facet where the '
          'metal is trapped between the hammer and the steel',
          'blow after blow fast, the bowl turning steadily, the facet pattern spiralling outward and '
          'the coarse dents vanishing beneath it',
          'one blow at about seventy percent speed: the polished hammer face meeting the copper and '
          'the metal flattening against the stake beneath it',
          'the planishing continues fast out toward the rim until almost the whole bowl is faceted',
          'she lifts the bowl to the light and it fills the frame, covered in a regular jewelled '
          'pattern of tiny facets throwing hundreds of small highlights',
          ADJ[7]),
  soundscape='a workshop with a bright hard reverb; the fast ringing tap of hammer on copper over '
             'steel, each blow with its own clear tone')

# ── 9. LEATHER BURNISH — pale furry edge to hard glassy dark ──
scene('leather-burnish', 8, **SET,
  footwear='bare feet on a wooden floor',
  wardrobe_bottom='very short brown leather shorts',
  lock='the smooth low knot, the light stone-grey bralette, the grooved wooden slicker, the darkening '
       'edge of the strap',
  summary='a leatherworker burnishing the raw edge of a belt strap smooth and dark at the bench',
  body_dynamics='her right arm drives fast along the edge and the friction heat builds; her left hand '
                'holds the strap taut and steady across her chest against the pull',
  contamination='the same dark gum and leather dust she is burnishing marks her fingers and dusts the '
                'front of her bralette',
  stage_done='the strap has been cut, the edges have been bevelled and the edge has been damped and '
             'gummed ready to burnish',
  stage_leftovers='an edge beveller and a pot of gum on the bench behind her',
  set_inventory='one belt strap held taut between her hands, one edge beveller, one pot of gum, one '
                'rail of finished belts behind her, one window ahead of her',
  load_path='the strap is carried taut between both her hands over the bench',
  camera_anchor='the boundary on the edge where the pale furry fibres become hard glassy dark',
  **beats('she runs the grooved slicker fast along the damp edge under pressure and the pale furry '
          'fibres lay down into a first band of hard dark shine',
          'pass after pass fast, the dark burnished band running along the length of the strap and '
          'the raw pale edge disappearing behind it',
          'one pass at about seventy percent speed: the wooden groove riding the edge and the fibres '
          'flattening and darkening under the friction',
          'the burnishing continues fast to the end of the strap until the whole edge is glassy',
          'she turns the strap to the light and the finished edge fills the frame, hard and dark and '
          'shining along its entire length',
          ADJ[8]),
  soundscape='a quiet workshop with a warm close reverb; the fast dry squeak of wood on damp leather')

# ── 10. SPOON CARVE — flat blank to a deep hollowed bowl, both hands at chest ──
scene('spoon-carve', 9, **SET,
  footwear='bare feet on a wooden floor',
  wardrobe_bottom='very short olive shorts',
  lock='the low bun, the pale buttermilk bralette, the hooked blade, the pale curls of cherry on the '
       'bench',
  summary='a green woodworker hollowing the bowl of a cherry spoon with a hook knife at the bench',
  body_dynamics='her left thumb drives each cut against the back of the blade and both forearms carry '
                'the load; the strokes are short and controlled and her shoulders stay still',
  contamination='the same pale cherry dust and sap she is cutting marks her hands and dusts the front '
                'of her bralette',
  stage_done='the blank has been axed out to shape, the outside of the bowl has been carved and the '
             'handle has been roughed',
  stage_leftovers='a carving axe and a straight sloyd knife on the bench behind her',
  set_inventory='one cherry spoon blank in both her hands, one carving axe, one sloyd knife, one row '
                'of finished spoons along the bench, one window in front of her',
  load_path='the blank is carried entirely by her left hand in front of her chest',
  camera_anchor='the hollow deepening in the bowl of the spoon',
  **beats('she drives the hook knife across the grain in a short scooping arc with her thumb behind '
          'the blade and the first curl of pale cherry lifts out of the bowl',
          'cut after cut fast, the blank turning in her hand, the hollow deepening and widening and '
          'the curls dropping away',
          'one cut at about seventy percent speed: the hooked edge biting across the grain and the '
          'curl peeling up off the blade',
          'the carving continues fast round the rim until the bowl is fully hollowed and even',
          'she turns the spoon up to the light and the finished bowl fills the frame, deeply hollowed '
          'and smooth with clean tooled facets and the dark heartwood showing',
          ADJ[9]),
  soundscape='a quiet workshop with a warm close reverb; the crisp shear of the hooked blade across '
             'green wood and curls dropping onto the bench')


if __name__ == '__main__':
    out, src = [], []
    for s in SCENES:
        out.append({'key': s['key'], 'trade': s['trade'], 'prompt': SS.render_json(s),
                    'dialogue': s.get('dialogue', '')})
        src.append(s)
    json.dump(out, open('scenes_v14.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(src, open('scenes_v14_source.json', 'w'), indent=1, ensure_ascii=False)
    lens = [len(o['prompt']) for o in out]
    print(f"{len(out)} scenes built")
    print(f"prompt chars: min {min(lens)} max {max(lens)} mean {sum(lens)//len(lens)}")
    for o, s in zip(out, src):
        print(f"  {o['key']:18} {len(o['prompt']):6}  {s['ethnicity_age'][:34]:36} {s['wardrobe_top']}")
