# -*- coding: utf-8 -*-
"""
JOB CATALOGUE — the trades we shoot, with the real working knowledge behind each one.

Bob, 2026-08-06:
  "I WANT YOU TO WRITE 100 SUCH JOBS WHICH WE'LL BE TARGETING OR MAYBE 200 JOBS. THEN, I WANT YOU TO
   GRAB AS MUCH DETAIL AND INFORMATION AND WORDINGS THAT NEEDS TO BE USED AND HOW THE PROCESS ACTUALLY
   IS WHILE DOING THAT JOB. IF YOU DO THAT, YOU CAN ACTUALLY TELL THE MINIMAX TO HOLD A FUCKING THING
   THAT WE WANT IN ACTUAL TERMS IN THE HANDS OF THE WORKER."

WHY THIS FILE EXISTS
    Every defect in H3_0045-0052 that was not a physics bug was a KNOWLEDGE bug. The door was "sanded"
    with a stone grinder, the car was "polished" with a grinder, the strimmer cut grass it never touched,
    and a trench was dug for no reason. None of those are model failures — the prompt did not know the
    trade. This file is that knowledge, written once, so a scene author never has to invent it.

HOW IT PLUGS IN
    Each entry fills the hardest fields of scene_schema.REQUIRED directly:
      tool_name · tool_geometry · technique · grip · single_motion · first_frame_material ·
      final_frame_material · byproduct · ppe · work_height · job_context · payoff · stage_banned
    The scene author still writes casting, light, camera, set and beats per clip — those are what make
    two clips of the same trade different films.

THE FOUR LAWS, restated, because every entry here is pre-screened against them:
    1. ONE MOTION with ONE tool, repeated. If the description needs "then", it is two clips.
    2. NORMAL -> NORMAL. The state change must be legible in a still frame at 0s and at 15s.
    3. BIG CHANGE. Colour or form must change a lot, not a thin line of the same colour.
    4. DONE STANDING, at a surface between waist and shoulder.
    v4 adds: 5. IT MUST BE PART OF A REAL PAID JOB, AND END ON THE FINISHED JOB.

FIELD NOTES
    tool_name        CAPS, the exact trade name. "A RANDOM-ORBITAL SANDER", never "a sander".
    tool_geometry    What it looks like to someone who has never seen one. Named parts, size, material.
    technique        How the trade actually does it, including the bit an amateur gets wrong.
    single_motion    One sentence, present tense, repeatable. This is the whole clip.
    change           (first -> final) the visible material change. This is the deliverable.
    byproduct        What comes off, where it goes, and that it stays there.
    payoff           The finished WHOLE job revealed in the last 1-2s. Never a cut. See PAYOFF.
    banned           Objects from another stage of the same job that must not be in shot.
    grade            A = proven or near-certain on H3. B = should work. C = risky, read the note.
    note             The specific trap for this job.
"""

# ─────────────────────────────────────────────────────────────────────────────
# The families. Breadth is deliberate: a different woman AND a different trade
# every clip means the catalogue has to be wider than one industry.
# ─────────────────────────────────────────────────────────────────────────────
FAMILIES = [
    'masonry', 'plaster', 'paint', 'carpentry', 'metalwork', 'automotive', 'glass',
    'flooring', 'roofing', 'groundwork', 'plumbing', 'electrical', 'restoration',
    'stone', 'upholstery', 'signage', 'food-trade', 'leather', 'marine', 'agriculture',
]

JOBS = []


def J(**kw):
    JOBS.append(kw)


# ═══════════════════════════════════════════════════════════════════════════════
# MASONRY & CONCRETE
# ═══════════════════════════════════════════════════════════════════════════════

J(key='pointing-repoint', family='masonry', grade='A',
  trade='repointing a brick wall',
  job_context='a bricklayer paid to repoint the weathered front elevation of a Victorian terrace before '
              'the winter, because the old lime joints have blown and are letting water into the brick',
  tool_name='A POINTING TROWEL AND A BRICK HAWK',
  tool_geometry='a small flat steel blade about the length of her hand, tapering to a rounded point, '
                'with a short wooden handle and a bright worn face; the hawk is a square aluminium plate '
                'about a forearm across with a vertical wooden grip underneath it',
  technique='Real repointing practice. The joints are raked out first, so the clip starts with open '
            'joints. She holds the loaded hawk up against the wall just under the joint she is filling, '
            'so the mortar has nowhere to fall but back onto the hawk. She cuts a thin ribbon of mortar '
            'off the hawk with the edge of the trowel and pushes it into the joint with the BACK of the '
            'blade, pressing hard enough to compact it, then strikes it flush. Verticals are filled '
            'before horizontals because the horizontal run locks them in. The amateur error is buttering '
            'the face of the brick — a bricklayer keeps the mortar inside the joint line.',
  grip='her right hand holds the trowel handle with the index finger laid along the ferrule, her left '
       'carries the hawk flat with the thumb hooked over its top edge, four fingers and the opposed '
       'thumb silhouetted against the pale mortar',
  single_motion='she cuts a ribbon of mortar off the hawk and presses it into the open joint with the '
                'back of the trowel, over and over along the course',
  first='open raked-out joints, dark hollow shadow lines between dry red bricks, the wall reading as a '
        'grid of gaps',
  final='every joint filled with fresh pale grey mortar struck flush and even, the wall reading as one '
        'clean tight surface, the colour difference between old brick and new joint unmistakable',
  byproduct='crumbs of mortar drop from the joint onto the hawk and onto the scaffold board at her feet, '
            'building a small grey pile that stays there',
  ppe='a pair of close-fitting grey nitrile-dipped gloves, because lime mortar burns bare skin',
  work_height='a wall face at her chest height, standing square to it on a scaffold board',
  payoff='the camera eases back to show the whole elevation repointed, course after course of crisp pale '
         'joints running the full width of the wall — far more area finished than the small patch she '
         'was on, the complete elevation rather than the section',
  banned='no tiles, no paint tins, no plasterboard — this is the pointing stage and nothing later exists',
  place='a residential street: traffic passing at the end of the road, a scaffold pole ringing when knocked, a radio on another scaffold lift, and the distant overlapping murmur of the crew above with no word ever clear',
  note='STRONG. Grey-on-red is a big colour change and the joint grid makes progress legible frame to '
       'frame. This is the reference masonry job.')

J(key='render-float', family='masonry', grade='A',
  trade='floating a sand-and-cement render coat',
  job_context='a rendering crew paid to re-render the gable end of a house that was patched badly years '
              'ago, ready for painting',
  tool_name='A PLASTIC FLOAT',
  tool_geometry='a rectangular orange plastic pad about the size of a paperback with a closed plastic '
                'handle moulded across its back, the working face scuffed matt from use',
  technique='Real rendering practice. The float is worked in tight overlapping circles with steady even '
            'pressure, kept almost flat with only the leading edge lifted a few degrees so it does not '
            'dig. The circles bring the fines and a little water to the surface, which is what closes the '
            'texture. She works from the bottom of the section upward so anything that drops lands on '
            'work not yet floated. Too much water and it slurries; too little and it tears.',
  grip='her whole right hand wraps the moulded handle with the wrist locked straight, the left hand flat '
       'on the wall beside the working area for balance, fingers splayed against the wet render',
  single_motion='she works the float in tight overlapping circles across the wet render, moving steadily '
                'upward across the panel',
  first='a rough scratchy grey render coat, ridged and open, with trowel ridges and pinholes across it',
  final='a flat even matt surface with a uniform fine texture, the ridges gone, the wall reading as one '
        'continuous plane',
  byproduct='small crumbs of render fall away under the float and drop down the wall face onto the '
            'boards, and a fine grey dust dries on her forearms',
  ppe='nothing on her face; her hands are bare and grey to the wrist because a renderer reads the '
      'suction of the wall through her fingers',
  work_height='a wall panel between her waist and her shoulders, standing to it',
  payoff='the camera eases back to reveal the whole gable rendered flat and even from corner to corner, '
         'the entire wall finished rather than the one panel she was working',
  banned='no paint, no roller, no scaffolding boards stacked, no plasterboard',
  place='an open site: a mixer turning steadily, a wheelbarrow over rough ground, wind across scaffold sheeting, and far-off unintelligible shouting between trades',
  note='Big flat area, obvious texture change. Keep the float circles small — a long sweeping arm reads '
       'as plastering, which is a different job.')

J(key='block-lay', family='masonry', grade='B',
  trade='laying dense concrete blocks',
  job_context='a bricklayer paid to raise the inner leaf of a garage wall to plate height',
  tool_name='A BRICK TROWEL',
  tool_geometry='a large diamond-shaped steel blade the length of her forearm, worn bright on the '
                'underside, with a heavy dark wooden handle and a steel ferrule',
  technique='Real blocklaying practice. She lays a full even bed of mortar along the top of the course '
            'with one sweep of the trowel, furrows it down the centre with the blade tip so the block '
            'beds without floating, butters the end of the next block, sets it down and taps it level '
            'with the trowel handle, then cuts the squeezed-out mortar off the face in one upward stroke '
            'and throws it back on the board. The tell of a real bricklayer is that the squeeze-out is '
            'cut off cleanly every single time and never smeared.',
  grip='her right hand holds the trowel handle with the thumb along the top of the ferrule; her left '
       'palm sits flat on the top face of the block as she beds it, fingers spread and visible',
  single_motion='she spreads a bed of mortar, sets a block into it and cuts the squeeze-out away in one '
                'upward stroke, block after block along the course',
  first='a half-built grey block wall ending mid-course, a clean mortar board beside it',
  final='the wall two full courses higher, level and true, the joints cut clean, a visibly taller wall',
  byproduct='cut-off mortar lands back on the board and on the ground at the foot of the wall in a '
            'growing grey heap that stays there',
  ppe='grey nitrile-dipped gloves',
  work_height='a wall course at her waist rising to her chest, standing square to it',
  payoff='the camera eases back to show the whole garage wall standing complete to plate height, the '
         'full run of it, not just the two courses she laid',
  banned='no render, no plaster, no roof timbers, no paint',
  note='Grade B: it edges toward two operations (bed, then set). Keep the sentence as one cycle. Progress '
       'is legible because the wall gets taller.')

J(key='screed-level', family='masonry', grade='A',
  trade='screeding a floor bay',
  job_context='a floor screeder paid to lay a level sand-and-cement screed across a new extension floor '
              'so the tiler can work on it next week',
  tool_name='A SCREED BOARD',
  tool_geometry='a long straight aluminium bar, taller than she is, with a sharp square bottom edge and '
                'a box section, dull silver and streaked with wet grey screed',
  technique='Real screeding practice. The board rides on two set rails at finished height. She works it '
            'with a continuous sawing motion side to side while drawing it back toward herself, so the '
            'blade shears the high spots off and pushes surplus material back into the hollows. She never '
            'lifts the board off the rails. Any hollow that appears gets a shovelful thrown in and the '
            'board comes back over it. The amateur error is pushing rather than sawing, which drags voids.',
  grip='both hands are on the top edge of the board about shoulder-width apart, wrists straight, four '
       'fingers over the front face and thumbs behind it, the whole body behind the pull',
  single_motion='she saws the screed board side to side and draws it back over the rails, shearing the '
                'surface flat as she retreats down the bay',
  first='a rough heaped bed of dark wet screed, humped and uneven, footprints in it',
  final='a flat matt level plane of screed running the length of the bay, uniform in colour, with a crisp '
        'square edge along the rails',
  byproduct='a rolling wave of surplus screed builds along the front of the board and stays as a ridge '
            'behind her at the end of each pass',
  ppe='rubber knee-length work boots and grey nitrile gloves',
  work_height='⚠ SPECIAL CASE. Shot standing, with the board held at waist height and her back straight; '
              'she never kneels. This is the only floor-level job that passes law 4, because the board is '
              'long enough to be worked upright.',
  payoff='the camera eases back to reveal the entire extension floor screeded flat and level wall to '
         'wall, a whole room of finished floor rather than one bay',
  banned='no tiles, no adhesive, no notched trowel, no underlay',
  place='a bare new-build interior with a hard concrete echo: a mixer running in the next bay, boots on grit, and voices two rooms away with no word ever clear',
  mechanics='coverage, contact, gesture',
  note='PROVEN — H3_SCREEDER_0043 is one of the best clips shot. ⚠ It is also the clip that produced the '
       'SCALE rule: the camera pulled back down the bay until she was unreadable. Keep her close.')

J(key='slab-cut', family='masonry', grade='B',
  trade='cutting a paving slab',
  job_context='a landscaper paid to lay a patio, cutting the closing slabs to fit against the house wall',
  tool_name='A PETROL DISC CUTTER WITH A DIAMOND BLADE',
  tool_geometry='a heavy two-handed machine with a bright steel guard over a large flat diamond-rimmed '
                'disc, a rear pistol grip with a trigger and a front bale handle, orange body, water hose '
                'clipped to the guard',
  technique='Real slab-cutting practice. The slab is marked and sat on a bench. She scores a shallow '
            'guide pass along the line first, then makes repeated deeper passes rather than forcing the '
            'blade through in one go, letting the disc do the work and keeping the water feed running so '
            'the cut runs as a grey slurry rather than a dust plume. She stands to the side of the blade '
            'line, never behind it.',
  grip='her right hand on the rear pistol grip with the index finger on the trigger, her left wrapped '
       'over the front bale handle, both wrists locked, arms straight',
  single_motion='she runs the cutter along the marked line in repeated deepening passes, the same stroke '
                'each time',
  first='a whole grey paving slab on the bench with a chalk line across it',
  final='a clean straight cut all the way through, the offcut sitting free with a crisp square edge',
  byproduct='grey slurry sprays out along the blade line and runs off the bench onto the ground, building '
            'a wet grey fan that stays',
  ppe='clear safety glasses, ear defenders over her head with the band flat across her hair, and heavy '
      'gloves — this is a genuinely dangerous tool and the kit must be visibly correct',
  work_height='a slab on a cutting bench at her waist, standing square to it',
  payoff='the camera eases back to show the whole patio laid and closed up to the house wall, every cut '
         'slab in place, the full area finished',
  banned='no pointing trowel, no jointing compound, no plants — this is the cutting stage',
  note='Grade B for safety optics: the PPE has to read correctly or the clip looks reckless. Water feed '
       'ON — a dry cut throws a dust cloud that hides the work.')


# ═══════════════════════════════════════════════════════════════════════════════
# PLASTER & DRYWALL
# ═══════════════════════════════════════════════════════════════════════════════

J(key='plaster-skim', family='plaster', grade='A',
  trade='skimming a wall with finish plaster',
  job_context='a plasterer paid to skim a re-boarded living room wall ready for decorating',
  tool_name='A STAINLESS STEEL FINISHING TROWEL',
  tool_geometry='a long flat rectangular stainless blade about the length of her forearm with rounded '
                'corners, mirror bright on the face, mounted on a curved bar with a soft grey rubber grip',
  technique='Real plastering practice. Plaster is loaded onto the trowel from the hawk and laid on in '
            'upward sweeps with the leading edge of the blade lifted only a few degrees. Pressure is '
            'light on the way up and the blade is flattened progressively as the coat is laid. She works '
            'wet edge to wet edge so nothing dries between passes. The trowel is never worked in circles '
            'and never pushed downward on the first coat.',
  grip='her right hand wraps the rubber grip with the index finger extended up the bar, her left holds '
       'the hawk level under the working area, fingers hooked over its edge',
  single_motion='she lays plaster on the wall in long upward sweeps of the trowel, one overlapping the '
                'last, working across the wall',
  first='dull pink-grey plasterboard with visible joints and screw dimples',
  final='a continuous wet silver-grey plaster sheet, flat and glossy with the light sliding across it, '
        'every joint and screw hole gone',
  byproduct='plaster droppings fall from the trowel and land at the foot of the wall on the dust sheet, '
            'building a pile that stays',
  ppe='nothing on her face; hands bare and plaster-grey to the wrist',
  work_height='a wall from her waist to above her head, standing to it',
  payoff='the camera eases back to reveal the entire room skimmed, all four walls wet and silver and '
         'reflecting the light, a whole room finished rather than one section',
  banned='no paint, no roller, no filler tubs, no sandpaper',
  place='an empty house stripped back: a very live room echo, a radio playing low in another room, and a bucket set down on bare boards',
  note='PROVEN in v8. The wet-silver sheen is one of the strongest state changes available — the light '
       'does the work. Keep the sweeps upward.')

J(key='tape-and-joint', family='plaster', grade='B',
  trade='taping and jointing plasterboard seams',
  job_context='a drywall finisher paid to tape out a new stud partition before decorating',
  tool_name='A 12-INCH TAPING KNIFE',
  tool_geometry='a wide thin flexible stainless blade about a forearm across, square-cornered, with a '
                'blue soft-grip handle set behind it on a raised spine',
  technique='Real taping practice. Compound is loaded onto the blade from a mud pan and drawn down the '
            'seam in one continuous pull, the blade held at a low angle and feathered wider than the tape '
            'so the edges disappear. She pulls from top to bottom in one movement rather than short '
            'strokes, and wipes the blade on the pan edge at the end of every pull.',
  grip='her right hand on the blue handle with the thumb on top of the spine, the left holding the mud '
       'pan flat against her hip',
  single_motion='she draws the loaded knife down the seam in one long continuous pull, seam after seam',
  first='raw grey plasterboard with dark open seams and rows of screw dimples',
  final='wide smooth white bands of compound running down every seam, feathered into the board, the '
        'seams invisible as lines',
  byproduct='compound scraped off the blade edge builds on the lip of the mud pan and drips land on the '
            'floor and stay',
  ppe='hands bare and white to the knuckles',
  work_height='a wall seam from her waist to above her head, standing to it',
  payoff='the camera eases back to show the whole partition taped out, every seam and corner banded '
         'white, the entire wall ready for paint',
  banned='no paint, no sanding pole, no skim plaster',
  note='Grade B: white-on-grey is a smaller colour change than plaster. Light it from the side so the '
       'feathered edge reads.')


# ═══════════════════════════════════════════════════════════════════════════════
# PAINT & DECORATING
# ═══════════════════════════════════════════════════════════════════════════════

J(key='wallpaper-strip', family='paint', grade='A',
  trade='stripping old wallpaper',
  job_context='a decorator paid to strip three layers of old paper off a hallway before it is replastered',
  tool_name='A STRIPPING KNIFE',
  tool_geometry='a stiff wide steel blade about a hand across with a square ground edge and a chunky '
                'wooden handle, the blade dulled and slightly bent at one corner',
  technique='Real stripping practice. The paper is soaked first, so it comes away wet and heavy. She '
            'works the blade in low and almost flat to the wall, pushing upward under the seam and '
            'lifting a whole sheet rather than picking at it. The blade is kept flat so it does not gouge '
            'the plaster underneath — a gouged wall means a replastering bill, which is why a decorator '
            'works at that angle.',
  grip='her right hand wraps the wooden handle with the thumb pressed on the blade spine for control, '
       'her left flat on the wall holding the lifted sheet away',
  single_motion='she pushes the blade up under the wet paper and peels a whole sheet away from the wall, '
                'sheet after sheet',
  first='a wall covered in dark patterned wallpaper, soaked and darkened, bubbling at the seams',
  final='bare pale pink plaster across the whole wall with the paper gone, a hard colour and texture flip',
  byproduct='heavy wet strips of paper fall away from the blade and land at the foot of the wall, '
            'building a sodden pile on the dust sheet that stays',
  ppe='hands bare and wet',
  work_height='a wall from her waist to above her head, standing to it',
  payoff='the camera eases back to reveal the whole hallway stripped to bare plaster, every wall clear, '
         'a room-sized change rather than one panel',
  banned='no paste, no new paper, no roller, no filler',
  note='PROVEN in v8. Dark pattern to bare pink is a huge change and the falling sheets are naturally '
       'dramatic. One of the best jobs in the catalogue.')

J(key='roller-paint', family='paint', grade='B',
  trade='rolling emulsion onto a wall',
  job_context='a decorator paid to repaint an office wall in a strong colour over old magnolia',
  tool_name='A LONG-PILE ROLLER ON A SHORT POLE',
  tool_geometry='a fat fluffy roller sleeve on a wire cage frame, the sleeve loaded and heavy, on a short '
                'metal pole with a moulded grip',
  technique='Real rolling practice. She lays the paint on in a large W across the section first, then '
            'rolls back across it to spread it out and finishes with light parallel strokes in one '
            'direction, all without reloading. She keeps a wet edge and never rolls into paint that has '
            'started to set. Pressure is light — pressing hard makes tramlines from the sleeve ends.',
  grip='both hands on the pole, the right high and the left low, wrists straight, the arms doing the '
       'work rather than the back',
  single_motion='she rolls the loaded sleeve up and down the wall in overlapping parallel passes, '
                'advancing across the section',
  first='a flat pale magnolia wall, tired and patchy',
  final='a deep saturated block of new colour covering the whole wall, wet-looking and even, the old '
        'colour gone',
  byproduct='fine spray flecks off the roller onto the dust sheet and onto her forearms in THE SAME '
            'colour she is rolling',
  ppe='hands bare',
  work_height='a wall from her waist to above her head, standing to it',
  payoff='the camera eases back to reveal the whole office wall painted corner to corner in the new '
         'colour, the full run of it finished',
  banned='no brushes in shot, no masking tape being applied, no wallpaper',
  note='⚠ This is the clip that produced the CONTAMINATION rule — v9 shipped her painting in RED while '
       'covered in WHITE splatter. The paint on her must be named as the same colour.')

J(key='spray-door', family='paint', grade='B',
  trade='spraying a door with an HVLP gun',
  job_context='a spray finisher paid to refinish a set of kitchen doors in a booth',
  tool_name='AN HVLP SPRAY GUN',
  tool_geometry='a compact gun with a gravity-feed cup sitting on top, a fluid needle at the front, a '
                'trigger under the barrel and an air line trailing from the base of the handle',
  technique='Real spraying practice. The gun is held a fixed hand-span from the surface and kept exactly '
            'parallel through the whole pass — the wrist does not arc, or the coat goes thick in the '
            'middle and dry at the ends. Each pass overlaps the last by half. She triggers on before the '
            'edge of the panel and off after it, so there is no build-up where the pass starts.',
  grip='her right hand on the pistol grip with the index finger on the trigger, the left hand steadying '
       'the air line clear of the wet work',
  single_motion='she draws the gun across the door in a straight parallel pass, overlapping the last by '
                'half, pass after pass down the panel',
  first='a dull sanded primer-grey door, matt and chalky, sitting on trestles',
  final='a fully coated wet gloss surface in strong colour, reflecting the booth lights along its length',
  byproduct='fine overspray drifts and settles as a light dust on the trestles and on her forearms in '
            'THE SAME colour she is spraying',
  ppe='a half-face respirator with twin cartridges, the strap flat across the back of her head, and '
      'clear safety glasses above it',
  work_height='a door laid flat on trestles at her waist, standing over it, back straight',
  payoff='the camera eases back to reveal the whole run of kitchen doors sprayed and gleaming on the '
         'trestles, the entire set finished rather than one door',
  banned='no brushes, no rollers, no sandpaper, no masking being removed',
  note='Matt-to-gloss is a strong change. ⚠ The respirator covers her face — pair it with a beat where '
       'she is turned to the lens before she puts it on.')


# ═══════════════════════════════════════════════════════════════════════════════
# CARPENTRY & JOINERY
# ═══════════════════════════════════════════════════════════════════════════════

J(key='hand-plane', family='carpentry', grade='A',
  trade='planing a board flat',
  job_context='a joiner paid to make a run of solid oak shelves for a fitted alcove, flattening each '
              'board before it is cut to length',
  tool_name='A JACK PLANE, WORKED WITH BOTH HANDS',
  tool_geometry='a cast-iron body as long as her forearm, painted black with a bright bare steel sole, a '
                'round knob at the front and a curved wooden tote at the back, and a thin steel blade '
                'edge showing in a slot across the sole',
  technique='Real hand-planing practice. She works WITH the grain, reading its direction off the board '
            'edge first, because against it the plane tears instead of shearing. Pressure starts on the '
            'front knob at the beginning of the stroke and transfers to the rear tote as the plane runs '
            'off the far end, which is what stops the ends being rounded over. ⚠ A jack plane is a '
            'TWO-HANDED tool and is never worked one-handed.',
  grip='her right hand wraps the wooden tote with the index finger extended along the body and her LEFT '
       'HAND CAPS THE FRONT KNOB — both hands are on the plane in every frame, four fingers and the '
       'opposed thumb silhouetted against the pale board',
  single_motion='she drives the plane down the length of the board in one long stroke with both hands on '
                'it, stroke after stroke',
  first='a grey furry sawn board, ridged with saw marks across its face',
  final='a bright creamy planed surface running the whole length of the board, flat and faintly shining, '
        'the saw marks gone',
  byproduct='long curled shavings lift out of the mouth of the plane, drift down and build a drift along '
            'the front of the bench that stays there',
  ppe='clear safety glasses; hands bare, because a plane is read through the fingers',
  work_height='a board on a heavy bench at her waist, standing square to it, back straight',
  payoff='the camera eases back to reveal the whole stack of shelves planed and stacked on the bench, '
         'every board bright and finished, the full set rather than the one board',
  banned='no power sander, no varnish, no screws or brackets',
  note='PROVEN — H3_JOINER_0046. ⚠ THE FAULT THAT CLIP EXPOSED: it rendered a small BLOCK plane worked '
       'ONE-HANDED. The hand-count is now inside the motion sentence, not just in the grip field.')

J(key='door-sand', family='carpentry', grade='A',
  trade='sanding varnish off a door',
  job_context='a joiner paid to strip and refinish a solid front door for a landlord, taking the failed '
              'varnish back to bare wood before it is re-oiled',
  tool_name='A RANDOM-ORBITAL SANDER',
  tool_geometry='a palm-sized orange machine with a round rubber backing pad under it holding a circular '
                'abrasive disc, a domed body she cups from above and a dust hose trailing off the back',
  technique='Real sanding practice. The machine is moved slowly and steadily across the grain direction '
            'in overlapping passes, letting the orbit do the cutting — pressing down stalls the pad and '
            'burnishes the surface instead of cutting it. She never holds it in one spot, because a '
            'random-orbital left still will dish the timber. ⚠ It is NOT an angle grinder and does not '
            'behave like one.',
  grip='her right hand cups the domed body from above with the thumb and fingers wrapped round its skirt '
       'and her left rests flat on the door beside the pad, both hands visible',
  single_motion='she works the sander in slow overlapping passes along the door, advancing steadily down '
                'its length',
  first='a door in dark chestnut varnish, glossy, cracked and lifting in patches',
  final='bare pale honey timber across the whole door with the grain showing, every trace of the dark '
        'varnish gone',
  byproduct='pale dust streams from under the pad and settles along the trestles and the floor beneath, '
            'building up and staying',
  ppe='a white disposable dust mask over her nose and mouth with the elastic flat across the back of her '
      'head, and clear safety glasses',
  work_height='a door laid flat across trestles at her chest height, standing square to it',
  payoff='the camera eases back to reveal the whole door stripped to bare timber end to end, and a second '
         'finished door standing against the wall behind it, the whole job done',
  banned='no varnish tin, no brush, no oil rag — this is the stripping stage',
  note='⭐ BEST CLIP IN THE PROGRAMME — H3_DOORSAND_0050 is the ONLY clip with no tool fault at all. '
       '⚠ Bob read the tool as a stone grinder, so tool_geometry must lead with ORANGE PALM-SIZED ROUND '
       'PAD. ⚠ That clip also spat powder at 8-10s — see NO_EXPULSION.')

J(key='chisel-mortice', family='carpentry', grade='B',
  trade='chopping a mortice by hand',
  job_context='a joiner paid to make a pair of oak gates, chopping the mortices for the rails',
  tool_name='A MORTICE CHISEL AND A WOODEN MALLET',
  tool_geometry='a thick square-sectioned steel chisel as long as her hand with a leather-washered '
                'wooden handle; the mallet is a solid beech block on a tapered handle, its faces dented',
  technique='Real morticing practice. She works from the middle of the marked mortice outward, driving '
            'the chisel straight down with the flat back toward the end of the hole, levering the chip '
            'out on each stroke. She stops short of the scribed line and pares back to it at the end so '
            'the shoulder stays crisp. The chisel is kept vertical — leaning it wanders the hole.',
  grip='her left hand holds the chisel low near the blade with the thumb along the flat, her right swings '
       'the mallet, both hands visible against the pale timber',
  single_motion='she drives the chisel down into the mortice with the mallet and levers the chip out, '
                'stroke after stroke along the hole',
  first='a marked-out oak rail on the bench with only scribed lines where the mortice will be',
  final='a clean rectangular mortice cut square into the timber with crisp shoulders, a real hole where '
        'there was a pencil line',
  byproduct='square chips of oak lever out and fall onto the bench top, building a pile that stays',
  ppe='clear safety glasses; hands bare',
  work_height='a rail on a bench at her waist, standing over it',
  payoff='the camera eases back to reveal the whole gate frame dry-assembled on the bench, every mortice '
         'and tenon fitted together, the complete frame rather than the one joint',
  banned='no glue, no clamps in use, no finished gate hanging',
  note='Grade B: the change is a hole appearing, which is smaller than a colour flip. Light it so the '
       'hole reads as dark against pale oak.')


# ═══════════════════════════════════════════════════════════════════════════════
# METALWORK & FABRICATION
# ═══════════════════════════════════════════════════════════════════════════════

J(key='forge-hammer', family='metalwork', grade='A',
  trade='drawing down a bar at the anvil',
  job_context='a blacksmith paid to make a set of hand-forged gate hinges for a restoration job, drawing '
              'each strap down to a taper',
  tool_name='A CROSS-PEEN HAMMER, SWUNG IN ONE HAND, WITH TONGS IN THE OTHER',
  tool_geometry='a hammer with a square flat face on one side and a blunt wedge peen on the other, on a '
                'slim hickory handle about a forearm long; the tongs are long flat-jawed steel with '
                'looped reins',
  technique='Real blacksmithing practice. The bar comes out of the FORGE FIRE at bright orange heat and '
            'she has only a short working window before it drops to red and must go back in. She strikes '
            'over the far edge of the anvil face with overlapping blows, rotating the bar a quarter turn '
            'between passes so it draws evenly and does not go diamond-shaped. The blows are rhythmic and '
            'unhurried, and each one leaves a visible flat.',
  grip='her right hand holds the hammer near the end of the handle with the thumb along the top, her '
       'left grips the tong reins with all four fingers and the thumb closed round them',
  single_motion='she strikes the glowing bar over the edge of the anvil, turning it a quarter turn '
                'between blows, drawing it steadily longer and thinner',
  first='a short thick square bar glowing bright orange, held on the anvil face',
  final='a long slim drawn taper, the metal visibly stretched to twice its length, still glowing at the '
        'working end and darkening to grey at the tip',
  byproduct='bright orange scale flakes fly off the bar at every blow, arc away from her across the '
            'anvil and land on the dark floor where they cool to black flecks and stay',
  ppe='clear safety glasses and one heavy tan leather glove on her TONG hand, hammer hand bare',
  work_height='an anvil at her hip-to-waist height, standing square to it with her back straight',
  payoff='the camera eases back to reveal the whole set of finished hinges laid out along the bench, '
         'every strap forged and tapered, the complete set rather than the one bar',
  banned='no welder, no angle grinder, no paint, no modern fixings',
  note='⭐ Bob: "This is something REAL". ⚠ Two fixes he asked for: SHOW THE FORGE FIRE and the bar going '
       'into it, and STOP HER FACE COMING SO CLOSE TO THE HOT BAR — a working distance is now stated. '
       '⚠ In H3_SMITH_0049 the hammer grew into a sledge and then vanished. Hand-count is in the motion.')

J(key='angle-grind-cut', family='metalwork', grade='B',
  trade='cutting steel box section',
  job_context='a fabricator paid to make a steel balcony balustrade, cutting the uprights to length',
  tool_name='AN ANGLE GRINDER WITH A THIN CUTTING DISC',
  tool_geometry='a compact machine with a side handle screwed into the head, a half-moon guard over a '
                'thin flat abrasive disc, a slim barrel body she grips in one hand and a trailing cable',
  technique='Real cutting practice. The disc is brought into the steel at a steady rate and let cut — '
            'forcing it flexes and shatters a thin disc. She cuts a shallow scoring pass along the mark '
            'first so the disc cannot walk, then deepens through the wall of the section, keeping the '
            'disc exactly in the plane of the cut. She stands to the side of the sparks, never in them.',
  grip='her right hand round the barrel body with the index finger on the paddle switch, her LEFT HAND '
       'FIRMLY ON THE SIDE HANDLE — this tool is always two-handed',
  single_motion='she runs the cutting disc along the marked line, deepening the same cut with each pass',
  first='a length of grey steel box section clamped in a bench vice with a soaper mark across it',
  final='a clean square cut straight through, the offcut dropping free, a bright silver cut face where '
        'the grey mill scale was',
  byproduct='a hard fan of orange sparks streams away from the disc, arcs across the bench and dies on '
            'the floor, leaving grey dust that stays',
  ppe='a full clear face shield down over her face, ear defenders, and heavy gloves',
  work_height='a vice on a bench at her waist, standing square to it',
  payoff='the camera eases back to reveal the finished balustrade standing complete against the wall, '
         'every upright cut and welded in place, the whole assembly rather than the one cut',
  banned='no sander, no polish, no paint — this is the cutting stage',
  note='Grade B: the face shield hides her. Sparks are visually superb but the PPE cost is real — use '
       'a beat with the shield lifted. ⚠ Never let this tool appear in a sanding or polishing job.')

J(key='mig-weld', family='metalwork', grade='C',
  trade='running a MIG weld along a seam',
  job_context='a fabricator paid to build a steel frame for a mezzanine floor',
  tool_name='A MIG WELDING TORCH',
  tool_geometry='a curved gooseneck torch with a copper shroud at the tip, a thick corrugated hose '
                'running back over her shoulder to the machine, a trigger under the handle',
  technique='Real MIG practice. She holds a short consistent stick-out from the tip to the work and '
            'drags the torch along the joint at a steady speed with a small side-to-side weave, tilted '
            'about ten degrees away from the direction of travel. Speed is what decides the bead: too '
            'fast and it is thin and ropey, too slow and it piles up and burns through.',
  grip='her right hand on the torch handle with the index finger on the trigger, her left steadying the '
       'hose clear of the work',
  single_motion='she drags the torch along the seam with a small steady weave, laying a continuous bead',
  first='two grey steel members clamped together with an open joint line between them',
  final='a neat evenly-rippled weld bead running the full length of the joint, blue-brown heat colour '
        'either side of it',
  byproduct='spatter beads fly off the arc, land on the bench and stay as small hard specks',
  ppe='an auto-darkening welding helmet down over her face, heavy leather gauntlets, and a leather apron',
  work_height='a joint on a bench at her chest, standing to it',
  payoff='the camera eases back to reveal the whole mezzanine frame welded up and standing square, every '
         'joint run, the complete structure',
  banned='no grinder, no paint, no bolts',
  note='⚠ GRADE C — the helmet hides her face for the entire working section and the arc blows out the '
       'exposure. Shoot only with the helmet UP for the open and the payoff. Consider skipping.')

J(key='deburr-file', family='metalwork', grade='B',
  trade='filing a cut edge smooth',
  job_context='a fabricator paid to finish a run of steel shelf brackets, taking the burr off every cut '
              'edge before they are painted',
  tool_name='A FLAT BASTARD FILE',
  tool_geometry='a straight steel file about a forearm long with a cross-cut face and a plain wooden '
                'handle on its tang, the face grey and polished from use',
  technique='Real filing practice. A file cuts on the PUSH stroke only, so she presses on the way out '
            'and lifts on the way back — dragging it back under load dulls the teeth. She uses the full '
            'length of the file rather than a short section, and works across the edge at a slight angle '
            'so the strokes cross and the surface stays flat rather than rounding over.',
  grip='her right hand on the wooden handle, her LEFT PALM PRESSED FLAT ON THE FILE TIP to load it, '
       'fingers curled over the far end — a two-handed tool',
  single_motion='she pushes the file along the cut edge under pressure and lifts it clear on the return, '
                'stroke after stroke down the bracket',
  first='a raw cut steel edge, ragged with a bright burr and blue heat colour from the cut',
  final='a straight bright chamfered edge, even along its whole length, the burr gone and the edge '
        'catching the light as a clean silver line',
  byproduct='fine steel filings fall away and build a grey line along the bench under the work and stay',
  ppe='clear safety glasses; hands bare',
  work_height='a bracket in a vice at her waist, standing square to it',
  payoff='the camera eases back to reveal the whole batch of brackets finished and stacked on the bench, '
         'every edge bright, the full set done',
  banned='no paint, no grinder, no welder',
  note='Small change but very legible in raking light. Good filler job between heavy trades.')


# ═══════════════════════════════════════════════════════════════════════════════
# AUTOMOTIVE
# ═══════════════════════════════════════════════════════════════════════════════

J(key='machine-polish', family='automotive', grade='A',
  trade='machine-polishing a car panel',
  job_context='a detailer paid to correct and polish a classic car before it goes to a show, cutting the '
              'oxidised paint back to gloss',
  tool_name='A DUAL-ACTION POLISHER',
  tool_geometry='a two-handed machine with a large soft foam pad on a backing plate, a body barrel she '
                'grips from above, a D-handle on the side and a thick trailing cable',
  technique='Real machine-polishing practice. Compound is spread over the section at low speed first, '
            'then worked at speed in slow overlapping passes, half the pad width at a time, in a cross '
            'pattern — left to right across the whole section, then up and down over the same area. She '
            'keeps the pad FLAT to the panel and moves slowly. ⚠ THE PANEL MUST BE DRY: a polisher is '
            'never run over a wet surface, and the residue is buffed off dry with a folded microfibre.',
  grip='her right hand over the body barrel with the thumb wrapped round it and her LEFT HAND ON THE '
       'D-HANDLE, both hands on the machine in every frame',
  single_motion='she works the polisher across the panel in slow overlapping passes, covering the whole '
                'panel section by section',
  first='a large car panel in chalky oxidised faded red, dull and flat with no reflection in it',
  final='deep glossy mirror-red across the WHOLE panel, the workshop lights and the roof line reflected '
        'sharply in it, the dull chalky colour completely gone',
  byproduct='a light haze of dried compound gathers at the panel edges and in the shut lines and stays '
            'there; fine white dust settles on her forearms',
  ppe='clear safety glasses; hands bare',
  work_height='a car panel at her waist-to-chest height, standing to it with her back straight',
  payoff='the camera eases back to reveal the whole car polished from nose to tail, every panel mirror '
         'bright and reflecting the roof lights, the complete car rather than the one section',
  banned='no grinder, no sandpaper, no water, no hose, no bucket',
  note='⭐ Bob loves this category. ⚠ Three faults from H3_DETAILER_0048: the tool read as a GRINDER, she '
       'covered only a SMALL PATCH, and the panel was left WET under the running polisher. All three are '
       'now hard rules — TOOL_CORRECT, COVERAGE, WET_LOGIC. ⭐ He also asked for a rags-to-restoration '
       'full-hyperlapse treatment of this trade — logged as an open idea.')

J(key='rust-strip', family='automotive', grade='A',
  trade='stripping rust off a panel',
  job_context='a restorer paid to bring a rusted wing back to bare metal before it is primed, as part of '
              'a full body restoration',
  tool_name='A STRIPPING DISC ON AN ANGLE GRINDER',
  tool_geometry='a thick open purple abrasive wheel like coarse felt on a small grinder body, a side '
                'handle screwed into the head, a trailing cable',
  technique='Real stripping practice. The disc is held almost flat to the panel and moved constantly in '
            'overlapping passes — held still it cuts a hollow into the steel. She works from a sound edge '
            'into the rust so she can see the boundary between clean metal and corrosion advancing, and '
            'she keeps the wheel moving to stop the panel heating and warping.',
  grip='her right hand on the barrel body, her LEFT HAND ON THE SIDE HANDLE, both hands on the machine',
  single_motion='she runs the stripping disc across the panel in overlapping passes, driving the rust '
                'boundary steadily across the metal',
  first='an orange-brown rusted panel, scabbed and flaking, no shine anywhere',
  final='bright bare silver steel across the whole panel, the rust completely gone, the surface catching '
        'the light',
  byproduct='a dense plume of orange-brown rust dust streams off the disc away from her and settles as a '
            'rust-coloured drift on the floor that stays',
  ppe='a full clear face shield, a dust mask beneath it, and heavy gloves',
  work_height='a panel clamped upright on a stand at her chest, standing square to it',
  payoff='the camera eases back to reveal the whole car shell stripped to bare bright metal, every panel '
         'clean, the complete body rather than the one wing',
  banned='no primer, no paint, no filler, no polish',
  place='a restoration workshop: an air compressor cycling, a hammer working on another car somewhere behind, and a radio between the two',
  mechanics='coverage, tool, gesture',
  note='PROVEN in v10. Orange to silver is one of the biggest colour flips available. The rust plume is '
       'genuinely cinematic. Strong candidate for the restoration series.')

J(key='tyre-fit', family='automotive', grade='B',
  trade='fitting a tyre to a rim',
  job_context='a tyre fitter paid to put a new set of tyres on a van before its MOT',
  tool_name='A TYRE LEVER',
  tool_geometry='a curved steel bar about a forearm long with a flattened spoon at one end and a hooked '
                'tip, chrome worn to grey at the working end',
  technique='Real tyre-fitting practice. The bead on the far side is dropped into the well of the rim '
            'first, which is the only reason the near side has enough slack to come over — a fitter who '
            'skips that is fighting the tyre. She works the lever in short bites round the rim rather '
            'than one long heave, keeping the bead in the well with her free hand.',
  grip='her right hand round the bar with both the thumb and fingers closed on it, her left palm pressed '
       'flat on the tyre wall holding the bead down in the well',
  single_motion='she levers the bead over the rim edge in short bites, working round the wheel',
  first='a loose black tyre sitting slack over a bare alloy rim, the bead outside the rim edge',
  final='the tyre fully seated on the rim all the way round, sitting square and even, a finished wheel',
  byproduct='black rubber dust and bead lubricant smear onto the rim edge and onto her hands and stay',
  ppe='heavy gloves',
  work_height='a wheel flat on the machine table at her waist, standing over it',
  payoff='the camera eases back to reveal all four finished wheels lined up against the wall, every tyre '
         'fitted, the complete set',
  banned='no balancing weights, no air line, no valve tool',
  note='Grade B: black-on-silver is a decent change but the geometry is fiddly. Keep the camera high '
       'enough to see the bead crossing the rim.')

J(key='headlight-restore', family='automotive', grade='A',
  trade='restoring a clouded headlight',
  job_context='a detailer paid to restore both headlights on a car that has failed its MOT for poor '
              'light output because the lenses have yellowed',
  tool_name='A SANDING PAD ON A SMALL ORBITAL POLISHER',
  tool_geometry='a compact palm-sized orbital machine with a round pad under it holding a fine abrasive '
                'disc, a domed grip she cups from above, a thin trailing cable',
  technique='Real headlight restoration practice. The lens is worked wet in slow overlapping passes '
            'across its whole face, never in one spot, taking the oxidised yellow layer off evenly. The '
            'lens goes CLOUDY WHITE before it goes clear — that milky stage is correct and is the sign '
            'the oxidation is coming off. ⚠ It is then wiped fully dry before the polish stage.',
  grip='her right hand cups the domed body from above, her left steadies the top edge of the headlight, '
       'fingers spread and visible against the lens',
  single_motion='she works the pad across the lens in slow overlapping passes, covering the whole face '
                'of the light',
  first='a headlight lens fogged deep yellow-brown, so clouded the reflector behind it is invisible',
  final='a completely clear glassy lens with the chrome reflector and bulb sharply visible through it, '
        'the yellow entirely gone',
  byproduct='a milky white slurry runs off the lens down the bumper and drips onto the floor, and stays '
            'as a pale streak',
  ppe='clear safety glasses; hands bare and wet',
  work_height='a headlight at her waist-to-chest height on the front of the car, standing to it',
  payoff='the camera eases back to reveal both headlights clear and bright and the whole front of the '
         'car finished, not just the one lens',
  banned='no paint, no masking tape being applied, no grinder',
  note='⭐ EXCELLENT CANDIDATE. Yellow-to-clear is a huge, instantly readable change and the milky middle '
       'stage gives the hyperlapse something to show. Small, contained, waist height.')


# ═══════════════════════════════════════════════════════════════════════════════
# GLASS & GLAZING
# ═══════════════════════════════════════════════════════════════════════════════

J(key='window-squeegee', family='glass', grade='A',
  trade='cleaning a shopfront window',
  job_context='a window cleaner on a commercial round, paid monthly to clean the full glass frontage of '
              'a parade of shops before they open',
  tool_name='A BRASS CHANNEL SQUEEGEE',
  tool_geometry='a straight brass channel about a forearm wide holding a black rubber blade, on a short '
                'handle; the blade edge is straight and slightly worn',
  technique='Real window-cleaning practice. The glass is wetted with a soapy applicator first, so it '
            'carries a THIN EVEN FILM, not running water. She pulls the squeegee in a continuous '
            'fanning motion without lifting it off the glass, each pass overlapping the last by a finger '
            'width, and wipes the blade on a cloth at her hip at the end of each pull. A small bead of '
            'dirty water rides along the leading edge of the blade and runs off at the end of the stroke. '
            '⚠ The blade leaves a CLEAN DRY STRIPE behind it — that dry stripe is the whole point.',
  grip='her right hand holds the handle with the thumb along the top of the channel and the wrist '
       'rolling through the fan, her left flat against the frame',
  single_motion='she pulls the squeegee down the glass in one continuous overlapping stroke, leaving a '
                'clean dry stripe, stroke after stroke across the window',
  first='a shopfront window under an even film of grey soapy water, the inside of the shop invisible '
        'behind it',
  final='completely clear dry glass across the whole frontage, the street and her own reflection sharp '
        'in it, the interior of the shop visible right through',
  byproduct='a bead of dirty water runs off the end of each stroke and down onto the pavement, making a '
            'wet dark line along the base of the window that stays',
  ppe='none needed; hands bare and wet to the wrist',
  work_height='a shop window from her waist to above her head, standing to it on the pavement',
  payoff='the camera eases back to reveal the whole parade of shopfronts cleaned and clear, every pane '
         'sharp and reflecting the street, far more glass than the one window she was on',
  banned='no ladder being climbed, no bucket being carried, no interior cleaning',
  note='⭐ Bob: "starts off really really good, wipes the mirrors just perfectly". ⚠ ONE FAULT: the glass '
       'showed A LOT OF STANDING WATER "like it is clogged somewhere". It must be a THIN SOAP FILM, and '
       'the blade must leave a dry stripe — see WET_LOGIC. ⭐ He also called the bralette beat here the '
       'best in the batch.')

J(key='glass-cut', family='glass', grade='B',
  trade='cutting a sheet of glass to size',
  job_context='a glazier paid to make up replacement panes for a set of sash windows in a restoration',
  tool_name='AN OIL-FED GLASS CUTTER',
  tool_geometry='a slim pen-shaped tool with a small hardened wheel in a fork at the tip and a clear '
                'oil reservoir in the barrel, held like a pencil',
  technique='Real glass-cutting practice. ONE single continuous score in one pass along a straight edge '
            '— never go back over a score, because a second pass shatters the wheel and ruins the break. '
            'The pressure is light and even and you hear a steady hiss, not a scratch. The sheet is then '
            'snapped over the edge of the bench and the break follows the score exactly.',
  grip='her right hand holds the cutter like a pencil with the index finger on top of the barrel, her '
       'left presses the straight edge flat to the glass, fingers splayed and visible through it',
  single_motion='she draws the cutter along the straight edge in one continuous score across the sheet, '
                'pane after pane',
  first='a large plain sheet of glass on a felted bench with a straight edge laid across it',
  final='a cleanly snapped rectangular pane with a crisp straight edge, sitting free of the offcut',
  byproduct='a fine line of glass dust along the score, and slim offcut strips that stay on the bench',
  ppe='cut-resistant gloves and clear safety glasses',
  work_height='a glass bench at her waist, standing over it',
  payoff='the camera eases back to reveal the full set of panes cut and stacked in the rack, every one '
         'square, the complete order rather than the single sheet',
  banned='no putty, no window frame being glazed, no silicone',
  note='Grade B: glass is hard to read on camera — light it against a dark background so the edges '
       'catch. The snap is the satisfying moment.')

J(key='mirror-polish', family='glass', grade='B',
  trade='polishing a large mirror',
  job_context='a specialist cleaner paid to bring the mirrored wall of a gym back to clarity after a '
              'refit has left it hazed with plaster dust and fingerprints',
  tool_name='A FOLDED MICROFIBRE CLOTH',
  tool_geometry='a thick plush square cloth folded into quarters, deep blue, one face damp and the other '
                'kept dry',
  technique='Real glass-polishing practice. She works in straight overlapping passes in ONE direction '
            'only, never circles — circles leave a swirl that shows in raked light. The damp face lifts '
            'the haze and the dry face immediately behind it buffs the trail off before it dries, which '
            'is what stops streaking. The cloth is refolded to a clean face as soon as one is loaded.',
  grip='her right palm flat on the folded cloth with the fingers spread, the whole hand pressing it to '
       'the glass, her left hand steadying at the edge of the panel',
  single_motion='she sweeps the cloth across the mirror in straight overlapping passes, advancing across '
                'the panel',
  first='a large mirror hazed white-grey with dust film, her reflection in it soft and milky',
  final='perfectly clear mirror glass with her reflection and the whole room behind her sharp and bright',
  byproduct='the haze transfers to the cloth, which visibly greys as she works',
  ppe='none; hands bare',
  work_height='a mirror panel from her waist to above her head, standing to it',
  payoff='the camera eases back to reveal the entire mirrored wall clear from end to end, the whole gym '
         'reflected sharply in it',
  banned='no spray bottle being applied, no squeegee, no ladder',
  note='⭐ The reflection is the payoff — her own image sharpening as she works is a state change you '
       'cannot fake. Keep the room behind her interesting.')


# ═══════════════════════════════════════════════════════════════════════════════
# FLOORING
# ═══════════════════════════════════════════════════════════════════════════════

J(key='tile-splashback', family='flooring', grade='B',
  trade='tiling a splashback',
  job_context='a tiler paid to tile the splashback and return wall of a new kitchen before the worktop '
              'goes in',
  tool_name='A NOTCHED ADHESIVE TROWEL',
  tool_geometry='a rectangular steel blade the size of a paperback with square teeth cut along two '
                'edges, on a raised bar with a black handle',
  technique='Real tiling practice. Adhesive is spread on the wall and combed out with the NOTCHED edge '
            'held at a constant angle so it leaves parallel ridges of even height — those ridges are '
            'what collapse and grip when the tile is pressed on. The comb runs all one way, never '
            'swirled. Only as much wall is combed as can be tiled before the adhesive skins.',
  grip='her right hand on the handle with the index finger extended along the bar, wrist locked to keep '
       'the angle constant, her left flat on the wall above the work',
  single_motion='she combs the adhesive out across the wall with the notched edge in straight parallel '
                'passes, advancing along the run',
  first='a bare grey plastered wall above a worktop line, nothing on it',
  final='the whole wall combed with even parallel adhesive ridges, uniform and regular, ready for tile',
  byproduct='adhesive scraped off the trowel builds on the bucket rim and drops onto the dust sheet '
            'below and stays',
  ppe='grey nitrile gloves',
  work_height='a wall between her waist and her shoulders, standing to it',
  payoff='the camera eases back to reveal the whole kitchen splashback tiled and grouted, every tile in '
         'place across both walls, the finished job',
  banned='⚠ NO TILES IN HER HANDS, no spacers, no grout float, no sponge — this clip is the COMBING '
         'stage only. v9 blended adhesive, ridges, tiles and spacers into one impossible frame.',
  note='⚠ THE CLIP THAT PRODUCED THE ONE-MOTION LAW. Tiling is a multi-step procedure and the model '
       'blends the steps. It is only shootable if the clip is JUST the combing. Never write "then she '
       'sets the tile".')

J(key='floor-sand', family='flooring', grade='A',
  trade='sanding floorboards',
  job_context='a floor restorer paid to bring back the original pine boards of a Victorian front room '
              'that have been under carpet for forty years',
  tool_name='A DRUM FLOOR SANDER',
  tool_geometry='an upright machine on wheels with a wide drum under its body, a long angled handle bar '
                'she holds at waist height, a dust bag on the back and a thick cable',
  technique='Real floor-sanding practice. She works ALONG the grain of the boards, never across, and the '
            'drum is lowered onto a moving machine and lifted before it stops — a drum left down on a '
            'stationary machine gouges a dish in seconds that no later grade will remove. Each run '
            'overlaps the last by a third of the drum width.',
  grip='both hands on the handle bar at waist height, wrists straight, arms extended, the whole body '
       'walking the machine forward',
  single_motion='she walks the sander along the boards in one steady run, overlapping the last pass, '
                'run after run across the room',
  first='dark grey-brown boards, dirty and stained, the grain invisible under old finish',
  final='bright pale honey pine with the grain and the board lines sharp, running the length of the room',
  byproduct='pale dust escapes at the drum edges and settles as a fine drift along the skirting and stays',
  ppe='a white disposable dust mask, ear defenders, clear safety glasses',
  work_height='⚠ SPECIAL CASE like screeding: the handle bar sits at her waist and she walks upright '
              'behind the machine, back straight, so a floor job still passes law 4',
  payoff='the camera eases back to reveal the whole room of boards sanded pale and even from wall to '
         'wall — far more area finished than the run she was on, an entire floor rather than the strip',
  banned='no varnish, no brush, no edging sander, no carpet',
  place="an emptied Victorian front room: a hard bright echo off bare walls, the drum machine's rising and falling load, and traffic through a sash window",
  mechanics='coverage, contact, gesture',
  note='⭐ STRONG. Dark to pale across a whole floor is an enormous change and the machine is worked '
       'standing upright. One of the best law-4-compatible floor jobs.')

J(key='grout-float', family='flooring', grade='B',
  trade='grouting a tiled floor',
  job_context='a tiler paid to grout a finished bathroom floor as the last stage before the fittings go in',
  tool_name='A RUBBER GROUT FLOAT',
  tool_geometry='a rectangular pad the size of a paperback with a thick soft black rubber face and a '
                'moulded plastic handle across its back',
  technique='Real grouting practice. The float is worked DIAGONALLY across the joints at about '
            'forty-five degrees, which is what forces grout into them rather than dragging it back out. '
            'Pressure is firm on the fill pass and the float is then turned onto its edge and swept '
            'across to strike off the surplus, again diagonally.',
  grip='her right hand wraps the moulded handle with the wrist locked at the working angle, her left '
       'flat on the tile beside it',
  single_motion='she works the float diagonally across the joints, pressing grout in and striking the '
                'surplus off, advancing across the tiles',
  first='a tiled surface with open dark empty joints between every tile, reading as a grid of gaps',
  final='every joint filled flush with pale grout, the grid crisp and even, the tiles reading as one '
        'continuous surface',
  byproduct='surplus grout gathers along the float edge and drops into the bucket and onto the sheet '
            'and stays',
  ppe='grey nitrile gloves',
  work_height='⚠ shoot this on a WALL or a raised bench of tile, not a floor — a floor puts her on her '
              'knees and fails law 4',
  payoff='the camera eases back to reveal the whole bathroom tiled and grouted, every joint filled '
         'across the full area',
  banned='no adhesive, no notched trowel, no spacers, no sponge',
  note='Grade B and only on a vertical surface. Same family of change as repointing — a grid of dark '
       'gaps filling pale — which is why it reads so well.')


# ═══════════════════════════════════════════════════════════════════════════════
# ROOFING
# ═══════════════════════════════════════════════════════════════════════════════

J(key='lead-dress', family='roofing', grade='A',
  trade='dressing lead flashing',
  job_context='a roofer paid to form the lead flashing round a chimney stack on a re-roof, so the joint '
              'sheds water for the next sixty years',
  tool_name='A BOXWOOD DRESSER AND A LEAD BOSSING STICK',
  tool_geometry='a shaped block of pale hardwood about the size of her hand with a rounded working face '
                'and a shaped grip, worn smooth and honey-coloured',
  technique='Real leadwork practice. Lead is worked by STRETCHING AND MOVING it, not hammering it flat — '
            'she strikes with the rounded face of the boxwood and walks the blows along, driving the '
            'metal down into the angle a little at a time. Steel would mark and split it, which is the '
            'whole reason the tool is wood. She works from the middle of a bay outward so surplus is '
            'pushed to the ends.',
  grip='her right hand wraps the shaped wooden grip with the thumb along its top, her left holds the '
       'lead sheet down flat against the brickwork',
  single_motion='she dresses the lead down into the angle with overlapping blows of the boxwood, walking '
                'the blows along the flashing',
  first='a flat dull-grey lead sheet standing proud and unformed against the brick, not touching the '
        'angle',
  final='the lead dressed tight into every contour of the brick and tile, following the steps of the '
        'stack exactly, bright where the dresser has burnished it',
  byproduct='chalky white lead oxide comes off on the dresser face and marks her forearms grey and stays',
  ppe='heavy gloves — lead is worked gloved',
  work_height='a chimney stack at her chest, standing to it on a flat roof',
  payoff='the camera eases back to reveal the whole stack flashed all the way round and the finished '
         'roof running away from it — far more than the one bay she was dressing, the complete job',
  banned='no mortar, no sealant gun, no tiles being laid',
  place="a rooftop: wind across the slates, pigeons, a distant siren, the whole town's traffic as a soft floor of sound far below",
  mechanics='contact, sound, gesture',
  note='⭐ UNDERRATED. Lead going from a stiff flat sheet to something that follows every contour is a '
       'genuinely remarkable transformation, and the boxwood tool is visually unusual.')

J(key='felt-torch', family='roofing', grade='C',
  trade='torching down roofing felt',
  job_context='a flat-roofer paid to re-cover a garage roof with torch-on felt',
  tool_name='A ROOFING GAS TORCH',
  tool_geometry='a long steel wand with a wide bell nozzle at the end, a trigger valve at the grip and a '
                'red hose running back to a gas bottle',
  technique='Real torching practice. The flame is played across the roll and the deck together, and she '
            'watches for the surface sheen that says the bitumen has gone molten — that sheen, not a '
            'timer, is the signal to roll forward. The roll is walked forward with the foot as it bonds.',
  grip='both hands on the wand, right on the grip with the finger on the valve, left further down the '
       'shaft',
  single_motion='she plays the flame across the seam and walks the roll forward as the bitumen turns '
                'glossy, advancing down the roof',
  first='a dull matt grey-black felt roll standing unbonded on a bare deck',
  final='a fully bonded glossy black membrane running the length of the roof with sealed seams',
  byproduct='a bituminous smoke haze drifts away and molten bitumen squeezes out at the seam as a black '
            'bead that stays',
  ppe='heavy gloves and boots',
  work_height='⚠ FAILS LAW 4 — a flat roof is a ground-level job and it puts her bent over for the whole '
              'clip. Only shootable on a parapet or upstand at waist height.',
  payoff='the camera eases back to reveal the whole garage roof covered and glossy black, every seam '
         'run, the complete roof',
  banned='no paint, no chippings, no gutter work',
  note='⚠ GRADE C AND DROPPED ONCE ALREADY from v12: black-on-grey is a weak colour change AND an open '
       'flame beside bare legs looks reckless on camera. Only revisit at an upstand.')


# ═══════════════════════════════════════════════════════════════════════════════
# GROUNDWORK & LANDSCAPING
# ═══════════════════════════════════════════════════════════════════════════════

J(key='pressure-wash', family='groundwork', grade='A',
  trade='pressure-washing a patio',
  job_context='a cleaning contractor paid to bring back a black-green algae-covered patio before a house '
              'goes on the market',
  tool_name='A PRESSURE WASHER LANCE WITH A ROTARY NOZZLE',
  tool_geometry='a long straight steel lance with a pistol grip and trigger at the base, a hose running '
                'back to the machine, and a small spinning nozzle head at the tip',
  technique='Real pressure-washing practice. The lance is held at a constant height and angle and drawn '
            'in slow overlapping stripes with about a third overlap — a rotary nozzle held still cuts a '
            'scar into the stone, and an inconsistent height leaves visible banding that never washes '
            'out. She works away from the clean area so dirty water never runs back over it.',
  grip='her right hand on the pistol grip with the index finger holding the trigger in, her left further '
       'up the lance steadying it, both hands on the tool',
  single_motion='she draws the lance across the slabs in slow overlapping stripes, advancing steadily '
                'across the patio',
  first='a patio black-green with algae and ingrained dirt, the slabs indistinguishable from the joints',
  final='clean pale buff stone across the whole area with the slab edges and colour sharply visible, an '
        'unmistakable before-and-after boundary where the cleaning stopped',
  byproduct='a fan of filthy black water sprays out ahead of the nozzle and runs off across the '
            'uncleaned area, and the dirt line stays',
  ppe='rubber boots; clear safety glasses',
  work_height='⚠ the lance is long enough that she works STANDING UPRIGHT with her back straight, which '
              'is the only reason a ground job passes law 4 here',
  payoff='the camera eases back to reveal the entire patio cleaned pale and even, far more area finished '
         'than the stripe she was on, the whole patio done rather than the section, and the algae gone '
         'from every slab',
  banned='no jointing sand, no brush, no sealer',
  note='⭐ PROVEN in v8 and one of the most watchable jobs there is — the clean stripe advancing is the '
       'single most legible state change in the whole catalogue.')

J(key='turf-lay', family='groundwork', grade='B',
  trade='laying turf',
  job_context='a landscaper paid to turf the back garden of a new-build house as the last stage of the '
              'garden',
  tool_name='A TURFING KNIFE',
  tool_geometry='a short curved blade with a hooked tip on a plain wooden handle, the steel dark and the '
                'edge bright',
  technique='Real turfing practice. Rolls are laid in a stretcher bond like brickwork so the joints '
            'never line up, each butted tight to the last with no gap and no overlap. She works forward '
            'off a board so she never treads the laid turf, and trims the edge with the knife drawn '
            'toward herself along the line.',
  grip='her right hand round the wooden handle with the thumb on the spine, her left flat on the turf '
       'holding it to the line',
  single_motion='she butts each roll tight against the last and trims the edge with the knife, advancing '
                'the lawn forward',
  first='bare raked brown soil, flat and empty',
  final='a continuous green lawn covering the whole area with tight invisible joints, one unbroken '
        'surface of grass',
  byproduct='trimmed crescents of turf and loose soil fall at the cut line and stay in a small heap',
  ppe='gloves',
  work_height='⚠ FAILS LAW 4 as normally worked — it is a ground-level job. Only shootable if the turf '
              'is being cut and butted on a raised bench or bank at waist height.',
  payoff='the camera eases back to reveal the whole garden turfed green from fence to fence, the '
         'complete lawn rather than the rolls she laid',
  banned='no mower, no sprinkler, no fertiliser spreader',
  note='⚠ Brown-to-green is a superb change but the posture is wrong. v9 also shipped it as DISCONNECTED '
       'PATCHES rather than one advancing lawn — that is where the "one continuous piece of work" rule '
       'in FORBIDDEN comes from.')

J(key='hedge-trim', family='groundwork', grade='A',
  trade='trimming a hedge flat',
  job_context='a gardener on a maintenance contract paid to cut back the long boundary hedge of a '
              'country house twice a year',
  tool_name='A PETROL HEDGE TRIMMER',
  tool_geometry='a long double-sided cutter bar with reciprocating teeth, an engine housing at the back, '
                'a rear grip with a trigger and a front bale handle over the top',
  technique='Real hedge-cutting practice. She works in wide steady sweeps with the bar held FLAT and '
            'parallel to the face she is cutting, moving from the bottom of the face upward so cuttings '
            'fall away clear of the uncut hedge. The line is taken off a string or off the eye down the '
            'run — a hedge is cut to a plane, not to the shape it already has.',
  grip='her right hand on the rear grip with the finger on the trigger, her LEFT HAND OVER THE FRONT '
       'BALE HANDLE, both hands on the machine at all times',
  single_motion='she sweeps the trimmer bar flat along the face of the hedge in steady overlapping '
                'passes, advancing along the run',
  first='a shaggy overgrown hedge, ragged and uneven with long shoots sticking out in every direction',
  final='a dead-flat face and a crisp square top running the whole length, geometrically straight, every '
        'stray shoot gone',
  byproduct='a shower of green clippings flies off the bar away from her and builds a deep green drift '
            'along the base of the hedge that stays',
  ppe='clear safety glasses, ear defenders, heavy gloves',
  work_height='a hedge face from her waist to above her head, standing to it',
  payoff='the camera eases back to reveal the entire hedge run cut flat and square from one end to the '
         'other, hundreds of feet finished rather than the section she was on',
  banned='no rake, no barrow, no shears, no ladder',
  place='a country garden: birdsong under the machine, wind in the hedge itself, a dog barking two fields away, and gravel underfoot',
  mechanics='debris, coverage, gesture',
  note='PROVEN in v8. Ragged-to-geometric is a strong form change and the flying clippings read '
       'beautifully in backlight.')

J(key='strim', family='groundwork', grade='C',
  trade='strimming rough grass',
  job_context='a grounds contractor paid to cut back the rough verge along a car park boundary',
  tool_name='A PETROL STRIMMER WITH A NYLON LINE HEAD',
  tool_geometry='a long shaft with a bicycle handle bar across it, an engine at the top, a guard and a '
                'spinning nylon line head at the bottom',
  technique='Real strimming practice. The head is swept in a scything arc from right to left so the cut '
            'material is always thrown to the already-cut side, and the line is kept at a constant '
            'height off the ground with the guard just clearing it. ⚠ THE LINE MUST PHYSICALLY MEET THE '
            'GRASS — the cut happens at the tip of the line and nowhere else, and the ground left behind '
            'is stubble and cuttings, never bare clean earth.',
  grip='both hands on the handle bar, right on the throttle grip, left across the bar, harness over her '
       'shoulder',
  single_motion='she sweeps the strimmer head through the grass in a scything arc, advancing along the '
                'verge',
  first='long shaggy overgrown grass, waist-high and uneven',
  final='an evenly cut stubble across the whole verge with cut grass lying where it fell, the line of '
        'uncut grass ahead of her clearly marking how far she has got',
  byproduct='cut grass and sap fly off the head away from her, streak her boots and shins green and '
            'build a scatter of cuttings that stays',
  ppe='a full clear face shield, ear defenders, and boots',
  work_height='⚠ ground level, worked standing upright behind a long shaft',
  payoff='the camera eases back to reveal the whole verge cut back the full length of the car park '
         'boundary, the finished run',
  banned='no mower, no rake, no blower',
  note='⚠⚠ GRADE C — H3_STRIMMER_0045, Bob: "COMPLETELY no go, looks like the AI used here is from back '
       'in 2023. She is cutting the grass WITHOUT EVEN TOUCHING IT and the surface is very clean after '
       'the grass was removed." Both faults are now covered by COVERAGE. Do not re-shoot until a '
       'contact-and-stubble test passes on another job first.')


# ═══════════════════════════════════════════════════════════════════════════════
# PLUMBING & HEATING
# ═══════════════════════════════════════════════════════════════════════════════

J(key='pipe-solder', family='plumbing', grade='A',
  trade='soldering a copper joint',
  job_context='a plumber paid to run a new heating circuit through a house, sweating every joint on the '
              'flow and return before the system is filled',
  tool_name='A BLOWTORCH AND A COIL OF SOLDER WIRE',
  tool_geometry='a compact gas torch with a knurled brass valve and a slim blue flame at the nozzle, '
                'screwed onto a small gas canister; the solder is a bright silver wire on a coil',
  technique='Real soldering practice. The joint is cleaned and fluxed first, so the clip opens on bright '
            'copper. She heats the FITTING, not the solder, playing the flame round it evenly until the '
            'flux runs clear, then touches the wire to the joint away from the flame — if the joint is '
            'hot enough the solder is drawn in by capillary action all the way round on its own. Feeding '
            'solder into the flame instead of the joint is the classic amateur error.',
  grip='her right hand holds the torch with the thumb on the valve, her left feeds the solder wire, '
       'both hands clearly separated either side of the joint',
  single_motion='she plays the flame round the fitting and touches the solder wire to the joint, watching '
                'the silver ring draw itself in, joint after joint along the run',
  first='a dull matt copper joint, freshly cleaned, with a dry unsoldered collar',
  final='a bright silver fillet drawn cleanly all the way round the collar of every joint, the copper '
        'heat-bloomed rose and gold either side of it',
  byproduct='flux bubbles and browns at the joint and a thin dark residue runs down the pipe and stays',
  ppe='heavy gloves; clear safety glasses',
  work_height='pipework on a wall at her chest height, standing to it',
  payoff='the camera eases back to reveal the whole run of copper pipework installed and soldered across '
         'the wall, every joint bright — far more of the circuit complete than the one joint she was on, '
         'the whole installation rather than the single fitting',
  banned='no wrench, no press-fit tool, no plastic pipe, no radiator being hung',
  note='⭐ VERY STRONG. The solder ring drawing itself round the joint is a real, uncanny, watchable '
       'moment and it happens in about a second — perfect for the slow-motion beat.')

J(key='pipe-bend', family='plumbing', grade='B',
  trade='bending copper pipe',
  job_context='a plumber paid to first-fix a bathroom, forming the offsets that take the pipes round the '
              'joists',
  tool_name='A SCISSOR PIPE BENDER',
  tool_geometry='two long steel handles hinged at a shaped former, with a curved guide block and a '
                'roller, painted red and worn bright at the pivot',
  technique='Real bending practice. The pipe is seated in the former with the guide block over it and '
            'the handles brought together in one smooth continuous squeeze — hesitating mid-bend leaves '
            'a flat or a ripple in the outside of the curve. The mark is set back from the former by a '
            'known allowance because the pipe shortens as it bends.',
  grip='both hands wide on the two handles, arms straight, the whole upper body driving them together',
  single_motion='she squeezes the bender handles together in one smooth movement, drawing a clean curve '
                'into the pipe, bend after bend',
  first='a straight length of bright copper pipe lying in the former',
  final='a smooth round bend formed in the pipe with no flats, ripples or kinks on the outside of the '
        'curve, the pipe now an offset shape',
  byproduct='nothing comes off; the former leaves a bright burnished band on the copper that stays',
  ppe='none; hands bare',
  work_height='a bender on a bench at her waist, standing to it',
  payoff='the camera eases back to reveal the whole bathroom first-fix complete, every pipe bent and '
         'clipped through the joists, the full run',
  banned='no solder, no torch, no fittings being pushed on',
  note='Grade B: the change is a shape change rather than a colour change. Light the copper hot so the '
       'curve reads. The smoothness of a real bend is the tell.')

J(key='drain-rod', family='plumbing', grade='B',
  trade='rodding a blocked drain',
  job_context='a drainage engineer called out to clear a blocked kitchen drain at a restaurant before '
              'service',
  tool_name='DRAIN RODS WITH A RUBBER PLUNGER HEAD',
  tool_geometry='a set of stiff yellow-brown flexible rods that screw together, with a black rubber disc '
                'head at the working end',
  technique='Real rodding practice. Rods are always turned CLOCKWISE while pushing, because '
            'anticlockwise unscrews them and leaves a section in the drain — that is the one rule '
            'everybody in the trade knows. She works with a short punching rhythm rather than one long '
            'shove, feeling for the blockage and hitting it repeatedly.',
  grip='both hands on the last rod, right hand turning it clockwise, left hand feeding it forward',
  single_motion='she punches the rods forward and turns them clockwise, driving into the blockage over '
                'and over',
  first='a chamber standing full of dark still water right up to the rim',
  final='an empty clean chamber with the water gone and the benching visible and the drain running clear',
  byproduct='dirty water and debris surge and drop away down the drain; splashes mark the chamber '
            'surround and stay',
  ppe='long heavy gauntlets',
  work_height='⚠ a chamber at ground level fails law 4 unless she works from a standing position with '
              'long rods and her back straight',
  payoff='the camera eases back to reveal the whole yard drainage running clear, every chamber empty '
         'and the water gone',
  banned='no jetter hose, no camera reel, no cement',
  note='PROVEN in v8. The water level dropping away is a superb, instantly legible change. ⚠ Keep it '
       'visually clean — this job can read unpleasant if the content of the drain is emphasised.')


# ═══════════════════════════════════════════════════════════════════════════════
# ELECTRICAL
# ═══════════════════════════════════════════════════════════════════════════════

J(key='conduit-bend', family='electrical', grade='B',
  trade='bending steel conduit',
  job_context='an electrician paid to install a surface conduit run along a factory wall, forming each '
              'set and offset on site',
  tool_name='A CONDUIT BENDING MACHINE',
  tool_geometry='a bench-mounted former with a curved shoe, a long steel handle and a stop, painted '
                'green and worn bright at the shoe',
  technique='Real conduit practice. The mark is lined up to the former stop and the handle pulled in one '
            'continuous movement to the angle mark on the machine. A set is two matched bends and the '
            'second is pulled with the tube rotated exactly flat to the first, or the run comes off the '
            'wall. Electricians measure the set, they do not eye it.',
  grip='her right hand at the end of the long handle with both hands stacked on it for the pull, the '
       'left lower down the shaft',
  single_motion='she pulls the bending handle through in one continuous sweep, forming the same angle '
                'into length after length',
  first='straight grey steel conduit lengths racked on the bench',
  final='matched formed sets and offsets in every length, all identical, ready to run',
  byproduct='none; a bright wear band appears where the shoe gripped',
  ppe='gloves',
  work_height='a bench machine at her waist, standing to it',
  payoff='the camera eases back to reveal the finished conduit run installed the full length of the '
         'factory wall, every set matching, the complete installation',
  banned='no cable, no draw tape, no consumer unit',
  note='Grade B. The satisfying part is that every piece comes out identical — shoot the finished rack.')

J(key='cable-pull', family='electrical', grade='B',
  trade='pulling cable into a conduit run',
  job_context='an electrician paid to rewire a workshop, drawing the new circuits through the installed '
              'conduit',
  tool_name='A STEEL DRAW TAPE',
  tool_geometry='a flat spring-steel tape on a large open reel with a hooked end, the tape bright and '
                'faintly blued',
  technique='Real cable-pulling practice. The tape is fed through first and the cables taped to its hook '
            'in a long tapered head so nothing catches at a bend. She pulls with a steady continuous '
            'hand-over-hand rhythm rather than jerks, because a jerk snags the head at an elbow and a '
            'snagged head has to come all the way back out.',
  grip='hand over hand on the cable, both hands closing alternately, the whole body leaning back into '
       'the pull',
  single_motion='she draws the cable hand over hand out of the conduit in a steady rhythm, the loop on '
                'the floor growing behind her',
  first='an empty conduit run with only the draw tape showing at the outlet',
  final='the full circuit drawn through with a long coil of cable emerging and looped on the bench, the '
        'run visibly loaded',
  byproduct='cable lubricant marks her palms and the conduit mouth and stays',
  ppe='gloves',
  work_height='an outlet box at her chest, standing to it',
  payoff='the camera eases back to reveal the whole workshop wired, every conduit loaded and every box '
         'fed, the complete installation',
  banned='no live board, no test meter, no stripped conductors',
  note='Grade B: the change is "empty becomes full" which is legible but modest. Good hyperlapse job — '
       'the growing coil does the storytelling.')


# ═══════════════════════════════════════════════════════════════════════════════
# RESTORATION & REFINISHING  ⭐ Bob: "I really like such works of restoration and it is also a heavy
# all-time-watched job" — this family is a priority.
# ═══════════════════════════════════════════════════════════════════════════════

J(key='furniture-strip', family='restoration', grade='A',
  trade='stripping old finish off a chest of drawers',
  job_context='a furniture restorer paid to bring a Victorian mahogany chest back from a black '
              'overpainted state for a dealer',
  tool_name='A CABINET SCRAPER',
  tool_geometry='a thin rectangular steel plate about the size of a postcard with a burnished burr along '
                'its edge, held flexed between both hands',
  technique='Real scraping practice. The plate is flexed with the thumbs into a shallow bow and pushed '
            'along the grain at a steep angle so the burr takes a true shaving, not dust — dust means '
            'the burr has gone and it must be turned again. It cuts, it does not abrade, which is why a '
            'scraper leaves a surface no sandpaper can match.',
  grip='both hands hold the plate at its edges with all eight fingers behind it and BOTH THUMBS pressing '
       'in the middle to flex it, every finger silhouetted against the wood',
  single_motion='she pushes the flexed scraper along the grain and lifts a fine shaving, stroke after '
                'stroke across the panel',
  first='a chest front in cracked flaking black overpaint, opaque and dead, no grain visible',
  final='glowing red-brown mahogany with the figure and the grain fully revealed across the whole front',
  byproduct='fine curled black-and-brown shavings lift off the edge and drift down onto the bench and '
            'the floor, building a pile that stays',
  ppe='clear safety glasses; hands bare',
  work_height='a chest front standing at her chest height, standing to it',
  payoff='the camera eases back to reveal the whole chest stripped back to bare glowing mahogany, every '
         'drawer front and the carcass done — far more of the piece finished than the one panel she was '
         'working, the complete chest rather than the section',
  banned='no wax, no polish, no cloth, no sandpaper, no chemical stripper',
  note='⭐⭐ ONE OF THE BEST JOBS IN THE CATALOGUE. Black to glowing mahogany is an enormous colour flip, '
       'the shavings are beautiful, it is done standing, and it is exactly the restoration content Bob '
       'asked for.')

J(key='patina-brass', family='restoration', grade='A',
  trade='polishing tarnished brass',
  job_context='a metal restorer paid to bring back the brass fittings of a ship-style pub bar during a '
              'refurbishment',
  tool_name='A WADDING POLISH AND A SOFT CLOTH',
  tool_geometry='a torn handful of impregnated pink wadding, and a folded soft yellow cloth used dry '
                'for the buff',
  technique='Real brass practice. The wadding is worked in tight circles until the tarnish lifts and '
            'blackens the wad, then it is left a moment to haze and buffed off with the DRY cloth in '
            'straight strokes. The blackening of the wadding is the sign the tarnish is coming off. '
            'Lacquered brass must be stripped first or nothing happens at all.',
  grip='her right hand closed round the wadding with the fingers pressing it to the metal, her left '
       'steadying the fitting',
  single_motion='she works the wadding in tight circles over the brass and buffs it off, moving along '
                'the fitting',
  first='brass gone dull brown-green with tarnish, no reflection in it at all',
  final='mirror-bright gold brass with her own reflection and the bar lights sharp in it',
  byproduct='the wadding blackens visibly in her hand and black smears mark her fingers and stay',
  ppe='none; hands bare',
  work_height='a bar rail at her waist-to-chest height, standing to it',
  payoff='the camera eases back to reveal the whole bar front gleaming, every rail and fitting polished '
         'gold along its full length',
  banned='no lacquer, no spray, no wire wool, no grinder',
  place='a pub being refitted before opening: chairs being stacked, a drill somewhere in the back, and two people talking at the far end with no word ever clear',
  note='⭐ Dull brown to mirror gold, plus her reflection appearing in the metal. Small, contained, '
       'waist height, cheap set. Excellent.')

J(key='leather-burnish', family='leather', grade='A',
  trade='burnishing the edge of a leather belt',
  job_context='a leatherworker paid to make a run of hand-finished belts for a shop, finishing every '
              'edge before they are buckled',
  tool_name='A WOODEN EDGE SLICKER',
  tool_geometry='a turned hardwood cone with grooves of different widths cut round it, held in the palm, '
                'honey-coloured and polished from use',
  technique='Real burnishing practice. The edge is damped and a little gum applied, then the grooved '
            'slicker is run along it FAST and under pressure — the burnish comes from friction heat and '
            'speed, not from force alone. The fibres lay down and the edge goes from furry and pale to '
            'hard, dark and glassy. Going slowly just wets the edge and does nothing.',
  grip='her right hand closed round the wooden cone with the groove seated on the edge, her left holding '
       'the strap flat and taut on the bench',
  single_motion='she runs the slicker fast along the damp edge of the strap under pressure, passing '
                'after passing down its length',
  first='a raw cut leather edge, pale, furry and fibrous',
  final='a hard glassy dark-burnished edge running the whole length of the belt, smooth and shining',
  byproduct='a little gum and fibre dust gathers along the edge and on the bench and stays',
  ppe='none; hands bare',
  work_height='the strap held up taut between her hands at chest height over the bench, standing square',
  payoff='the camera eases back to reveal the whole run of belts finished and laid out on the bench, '
         'every edge burnished dark, far more than the single strap she was working',
  banned='no dye, no buckle, no stitching pony, no knife',
  mechanics='held, coverage, gesture',
  note='⭐ Beautiful, small, tactile, standing, and the change is dramatic in close-up. Pale furry to '
       'dark glassy is a genuine transformation.')

J(key='shoe-shine', family='leather', grade='A',
  trade='mirror-shining a leather boot',
  job_context='a bootmaker paid to finish a pair of bespoke boots for a customer collection',
  tool_name='A POLISHING CLOTH STRETCHED OVER TWO FINGERS',
  tool_geometry='a soft cotton cloth wound tight round the index and middle finger and twisted at the '
                'back of the hand, the working face slightly damp',
  technique='Real bulling practice. Tiny amounts of wax are worked in tight circles with a barely damp '
            'cloth, building layer on layer — the shine comes from filling the grain with many thin '
            'layers, never from one thick one. Water is used a drop at a time. The toe cap is worked '
            'first because it is the only part that will hold a true mirror.',
  grip='the cloth is stretched tight over her index and middle fingers with the thumb locking it at the '
       'back, her left hand inside the boot holding it up to the light',
  single_motion='she works the wrapped fingers in tight small circles over the toe cap, building the '
                'shine layer by layer',
  first='a dull scuffed matt leather toe cap with no reflection at all',
  final='a true mirror finish on the cap reflecting the window and her own face, the rest of the boot '
        'deep and even',
  byproduct='the cloth face darkens with wax and the used circles show as a haze that buffs away',
  ppe='none; hands bare',
  work_height='a boot held up at her chest on her own hand, standing',
  payoff='the camera eases back to reveal the finished pair standing side by side on the bench, both '
         'mirror-bright all over — far more of each boot finished than the toe cap she was working, the '
         'complete pair rather than the one cap',
  banned='no brush, no laces being threaded, no shoe tree being fitted',
  note='⭐ The reflection appearing in the leather is the payoff. Extremely cheap set, fully controllable '
       'light, standing, close. Very strong.')


# ═══════════════════════════════════════════════════════════════════════════════
# STONE
# ═══════════════════════════════════════════════════════════════════════════════

J(key='stone-bank', family='stone', grade='B',
  trade='banker masonry — working a stone block',
  job_context='a banker mason paid to cut replacement window mullions for a cathedral restoration',
  tool_name='A TUNGSTEN-TIPPED CHISEL AND A DUMMY MALLET',
  tool_geometry='a short steel chisel with a broad tipped edge, and a heavy round-headed brass-coloured '
                'mallet the size of a fist on a short wooden handle',
  technique='Real banker practice. She works from the arris inward and always drives the chisel with '
            'the stone supported behind the cut, never toward an unsupported edge, or the corner spalls '
            'off and the block is scrap. The blows are light and rapid rather than heavy — stone is '
            'removed by many small strikes, not by force.',
  grip='her left hand holds the chisel low against the stone with the thumb along its shaft, her right '
       'taps rapidly with the round mallet',
  single_motion='she taps the chisel across the face of the stone in rapid light blows, working the '
                'surface steadily flatter',
  first='a rough sawn limestone block, grey, coarse and irregular',
  final='a crisply worked face with clean arrises and a fine even tooled texture across the whole block',
  byproduct='pale stone chips and dust fly off away from her and build a white drift on the banker and '
            'the floor that stays',
  ppe='clear safety glasses and a dust mask',
  work_height='a stone on a banker bench at her waist, standing square to it',
  payoff='the camera eases back to reveal the finished mullions racked along the wall of the shop, every '
         'one worked, the complete set',
  banned='no angle grinder, no polish, no mortar',
  note='Grade B: pale-on-pale is a weaker colour change, so it lives or dies on the TEXTURE change and '
       'raking light. The flying chips are excellent.')

J(key='terrazzo-grind', family='stone', grade='B',
  trade='grinding a terrazzo surface',
  job_context='a stone finisher paid to grind and polish a new terrazzo reception counter on site',
  tool_name='A WET STONE POLISHER WITH A DIAMOND PAD',
  tool_geometry='a compact machine with a round diamond pad under it, a water feed line to the head and '
                'a side handle, water running constantly at the pad',
  technique='Real stone-finishing practice. The pad is kept flat and moving in overlapping passes with '
            'the water always running — a dry pad burns the resin and glazes the stone. Grades are worked '
            'in sequence, and the surface goes from cloudy to clear as the finer grades come on.',
  grip='her right hand on the machine body, her LEFT ON THE SIDE HANDLE, both hands on it throughout',
  single_motion='she works the polisher in overlapping passes across the terrazzo, covering the whole '
                'counter top',
  first='a dull grey rough-cast terrazzo surface with the aggregate barely visible and no shine',
  final='a deep polished surface with every chip of coloured aggregate sharp and the whole top mirror '
        'reflective, the room reflected in it',
  byproduct='pale slurry runs off the edge of the counter and pools on the sheeting below and stays',
  ppe='clear safety glasses; rubber boots',
  work_height='a counter top at her waist, standing to it',
  payoff='the camera eases back to reveal the whole reception counter polished along its full length, '
         'the aggregate glowing, the complete top finished',
  banned='no grinder with a cutting disc, no dry dust, no sealer',
  note='⚠ Wet job — the surface must read WET while grinding and be shown squeegeed clear at the payoff. '
       'That is the correct wet logic, unlike the car panel fault.')


# ═══════════════════════════════════════════════════════════════════════════════
# UPHOLSTERY & TEXTILE
# ═══════════════════════════════════════════════════════════════════════════════

J(key='upholstery-tack', family='upholstery', grade='A',
  trade='stretching and tacking upholstery fabric',
  job_context='an upholsterer paid to recover a set of dining chairs in new fabric for a restaurant',
  tool_name='A MAGNETIC TACK HAMMER',
  tool_geometry='a slim long-handled hammer with a small magnetised face at one end and a claw at the '
                'other, the head narrow and bright',
  technique='Real upholstery practice. She picks a tack up on the MAGNETIC face, places it and sets it '
            'with one tap, then drives it home with a second — the magnet is why the other hand never '
            'has to hold the tack. Tension is set by working opposite sides alternately, never round in '
            'a circle, so the fabric pulls square and the weave stays straight.',
  grip='her right hand at the end of the hammer handle, her LEFT FIST CLOSED ON THE FABRIC pulling it '
       'taut across the frame, knuckles and tendons showing with the strain',
  single_motion='she pulls the fabric taut and taps a tack home along the rail, tack after tack round '
                'the seat',
  first='loose slack fabric draped over a bare chair frame, wrinkled and shapeless',
  final='drum-tight fabric stretched over the whole seat with a straight weave and crisp edges, the '
        'shape of the seat fully defined',
  byproduct='spare tacks and fabric trimmings gather on the bench and the floor and stay',
  ppe='none; hands bare',
  work_height='a chair frame on a trestle at her waist, standing to it',
  payoff='the camera eases back to reveal the full set of chairs recovered and lined up, every seat '
         'drum-tight — far more than the one frame she was working, the complete set',
  banned='no staple gun, no foam being cut, no sewing machine',
  place='a small upholstery shop: a sewing machine running in bursts behind her, a radio, and the street door going now and then',
  mechanics='contact, sound, gesture',
  note='⭐ Slack-to-taut is a real, satisfying form change and the strain in the pulling hand sells the '
       'physical effort. Standing, close, cheap set.')

J(key='carpet-stretch', family='upholstery', grade='C',
  trade='stretching a carpet onto gripper',
  job_context='a carpet fitter paid to fit a bedroom carpet in a new let',
  tool_name='A KNEE KICKER',
  tool_geometry='a padded head on a short adjustable bar with a toothed plate at the far end',
  technique='Real fitting practice. The toothed head is set into the carpet a hand-span from the wall '
            'and driven with the knee, and the carpet is hooked onto the gripper in the same movement.',
  grip='both hands on the head positioning it, the knee delivering the drive',
  single_motion='she drives the kicker with her knee and hooks the carpet onto the gripper, working '
                'along the wall',
  first='loose rucked carpet lying slack with wrinkles across it',
  final='flat drum-tight carpet across the whole room with no wrinkle anywhere',
  byproduct='trimmed carpet offcuts and fibre gather along the skirting and stay',
  ppe='knee pads',
  work_height='⚠ FAILS LAW 4 OUTRIGHT — this job is done on the knees for its entire duration.',
  payoff='the camera eases back to reveal the whole room carpeted flat and tight to every wall',
  banned='no underlay being laid, no gripper being nailed',
  note='⚠ GRADE C — LISTED SO IT IS NOT PROPOSED AGAIN. A knee kicker is worked kneeling; there is no '
       'standing version. Do not shoot.')


# ═══════════════════════════════════════════════════════════════════════════════
# DEMOLITION & STRIP-OUT
# ═══════════════════════════════════════════════════════════════════════════════

J(key='demo-sledge', family='masonry', grade='A',
  trade='breaking through a stud partition',
  job_context='a strip-out crew paid to take down a non-structural stud partition so two small rooms '
              'become one open-plan living space, working from the room that is being kept',
  tool_name='A CLUB HAMMER',
  tool_geometry='a short heavy steel head with two flat square faces, on a stubby hickory handle about '
                'a forearm long, the faces chipped and bright at the edges',
  technique='Real strip-out practice. She works between the studs, never on one, because the board '
            'spans the gap and shatters there while a stud just absorbs the blow. She starts a hole and '
            'then works OUTWARD from its edge, breaking back to the stud line, so each blow has a free '
            'edge to break toward. ⚠ SHE STRIKES AWAY FROM HERSELF into the far room, so the board '
            'breaks out on the FAR side of the wall and falls into the room being demolished, never '
            'back over her.',
  grip='her right hand at the end of the hammer handle with the thumb wrapped, her left flat on the '
       'board beside the hole steadying herself, both hands visible',
  single_motion='she swings the club hammer into the plasterboard between the studs, breaking the hole '
                'wider from its edge with every blow',
  first='an intact painted white stud partition wall, flat and unbroken',
  final='a large ragged hole broken right through with the timber studs standing exposed inside it and '
        'daylight from the far room coming through, the wall visibly opened up',
  byproduct='broken chunks of plasterboard punch through and fall AWAY from her into the far room, and '
            'white gypsum dust hangs in the light and settles on the floor on both sides and stays',
  ppe='clear safety glasses and a white disposable dust mask over her nose and mouth, the elastic flat '
      'across the back of her head, worn for the whole clip',
  work_height='a wall face from her waist to above her head, standing square to it',
  payoff='the camera eases back to reveal the whole partition gone and the two rooms opened into one '
         'long light-filled space, the complete job rather than the one hole',
  banned='no plasterboard being fixed, no plaster, no paint, no new timber',
  mechanics='debris, expulsion, sound, contact',
  note='⚠⚠ THREE FAULTS IN H3_DEMO_0051, all from Bob: (1) THE WALL FELL INSIDE THE ROOM SHE WAS '
       'STANDING IN — "it looks so unreal and inauthentic"; she now strikes away from herself and the '
       'debris leaves on the far side. (2) SHE EXHALED WHITE DUST after pulling the mask off — banned '
       'outright, and the mask now stays ON. (3) SHE HIT EMPTY AIR AND THE SAME IMPACT SOUND PLAYED. '
       'He also noted there was NO HYPERLAPSE in that clip. ⭐ He liked the hammer hits and the falling '
       'pieces — "the hammer hitting and wall pieces falling look great" — so the job stays.')


# ═══════════════════════════════════════════════════════════════════════════════
# ⭐⭐ HELD-WORK BENCH TRADES — added 2026-08-07 after H3_BOOTMAKER_0055.
# Every job below is worked with the piece HELD UP IN HER HANDS at chest height, which is the
# framing that made the bootmaker clip work (LAW 5, see scene_schema.HELD_WORK). Compare with
# pressure-wash, where the work is a large fixed surface and the camera retreats until she is a
# quarter of the frame with no readable face.
# ═══════════════════════════════════════════════════════════════════════════════

J(key='silver-polish', family='restoration', grade='A',
  trade='polishing a tarnished silver teapot',
  job_context='a silversmith paid to bring a family teapot back for a customer before an anniversary, '
              'taking off decades of black tarnish',
  tool_name='A SOFT POLISHING CLOTH CHARGED WITH SILVER ROUGE',
  tool_geometry='a folded square of soft dark cloth, the working face already loaded pink-grey with '
                'rouge, held over the pads of her fingers',
  technique='Real silver practice. She works in small straight overlapping strokes following the shape '
            'of the piece, never circles, because circles leave a swirl that catches the light on a '
            'curved surface. The cloth blackens as the tarnish transfers — that blackening IS the '
            'progress indicator. Raised decoration is worked last and lightly, so the dark stays in '
            'the recesses where it belongs and the highlights come up bright.',
  grip='her right hand holds the charged cloth over her fingertips with the thumb behind it, her left '
       'hand cradles the teapot by its foot and turns it steadily against the cloth — the piece is '
       'held up in front of her chest the whole time',
  single_motion='she works the rouge cloth in short straight strokes over the silver, turning the pot '
                'in her other hand as the bright region spreads',
  first='a teapot almost black with tarnish, dull and dead, with no reflection anywhere on it',
  final='a fully bright mirror-polished silver teapot reflecting the window and her own face, the '
        'black gone from every raised surface',
  byproduct='the cloth face turns from pink-grey to jet black as the tarnish lifts, and black smudges '
            'mark her fingertips and stay',
  ppe='none; hands bare',
  work_height='the teapot held up in her hands in front of her chest, standing square',
  payoff='the camera eases back to reveal the whole tea service polished and set out on the bench — '
         'pot, jug, sugar bowl and tray all mirror bright, far more finished than the one pot she was '
         'holding, the complete set rather than the single piece',
  banned='no lacquer, no dip solution, no wire wool, no machine buffer',
  mechanics='held, coverage, gesture',
  note='⭐⭐ THE STRONGEST HELD-WORK JOB IN THE CATALOGUE. Black to mirror is the biggest colour flip '
       'available, her reflection appears in the metal, and the cloth blackening gives the hyperlapse '
       'something to show. Bootmaker framing exactly.')

J(key='copper-planish', family='metalwork', grade='A',
  trade='planishing a copper bowl smooth',
  job_context='a coppersmith paid to raise a set of copper serving bowls for a restaurant, planishing '
              'the hammer marks out of each one',
  tool_name='A PLANISHING HAMMER, WORKED OVER A STEEL STAKE',
  tool_geometry='a light hammer with a highly polished slightly domed round face and a slim springy '
                'handle; the stake is a smooth mushroom-shaped steel head standing up from the bench',
  technique='Real planishing practice. The bowl is held against the stake and the hammer falls in fast '
            'light overlapping blows, each one landing exactly where the metal touches the stake — the '
            'metal is trapped between hammer and stake and that is what flattens it. She rotates the '
            'bowl continuously so the blows spiral outward. A polished hammer face is essential: any '
            'mark on the face prints straight into the copper.',
  grip='her right hand holds the hammer loosely near the end of the handle and lets it bounce, her left '
       'hand grips the rim of the bowl and turns it against the stake, holding it up at chest height',
  single_motion='she taps the bowl against the stake in fast light overlapping blows, turning it '
                'steadily so the planished area spirals outward',
  first='a rough raised copper bowl covered in coarse dents and irregular hammer marks, dull and uneven',
  final='a smooth even bowl covered in a regular jewelled pattern of tiny facets, catching the light in '
        'hundreds of small highlights, every coarse dent gone',
  byproduct='nothing comes off; the copper brightens where it is worked and a fine ring sounds at each '
            'blow',
  ppe='ear defenders over her head with the band flat across her hair',
  work_height='the bowl held against a stake standing at her chest height, standing square to it',
  payoff='the camera eases back to reveal the whole set of finished bowls lined up along the bench, '
         'every one planished and glittering, far more than the single bowl she was holding',
  banned='no polish, no lacquer, no grinder, no torch',
  mechanics='held, contact, sound, coverage',
  note='⭐ The facet pattern spreading across the bowl is a beautiful, unusual and unmistakable change. '
       'Bright copper on warm skin. ⚠ The blows must land where the bowl touches the stake — that is '
       'the contact mechanic.')

J(key='knife-sharpen', family='metalwork', grade='A',
  trade='sharpening a knife on a whetstone',
  job_context='a knife maker paid to put a finished edge on a run of chef knives before they go out '
              'to a restaurant supplier',
  tool_name='A WATER WHETSTONE',
  tool_geometry='a flat rectangular grey stone about the size of a paperback, sitting in a wooden '
                'cradle, its surface wet and gleaming with grey slurry',
  technique='Real sharpening practice. She holds a constant low angle for every single stroke — the '
            'angle is the whole skill and any wobble rounds the edge. She pushes the blade along the '
            'stone edge-first as if slicing a thin layer off it, sweeping from heel to tip so the '
            'curve of the belly gets the same treatment as the flat. The grey slurry that builds on '
            'the stone is doing the cutting and is never rinsed away mid-session.',
  grip='her right hand holds the handle with the index finger extended along the spine, her LEFT '
       'THREE FINGERTIPS PRESS THE BLADE FLAT ONTO THE STONE, both hands visible against the steel',
  single_motion='she draws the blade edge-first along the wet stone from heel to tip at a constant '
                'angle, stroke after stroke',
  first='a dull grey blade with a visibly rounded nicked edge that catches no light along its length',
  final='a bright polished bevel running the whole length of the blade with a keen edge that throws a '
        'hard white line of light',
  byproduct='grey metal slurry builds on the stone and runs off the cradle onto the bench, and water '
            'drips and stays',
  ppe='none; hands bare and wet',
  work_height='a stone in a cradle on a bench at her chest height, standing square to it',
  payoff='the camera eases back to reveal the whole roll of finished knives laid out on the bench, '
         'every edge bright, far more than the single blade she was sharpening',
  banned='no electric grinder, no belt sander, no honing steel, no strop',
  mechanics='held, wet, contact, gesture',
  note='⭐ The bright bevel line appearing along a dull blade is superb in raking light. ⚠ Wet job: '
       'the stone stays wet and the slurry stays on it — that is correct, unlike the car panel fault.')

J(key='gold-leaf', family='restoration', grade='A',
  trade='laying gold leaf on a picture frame',
  job_context='a gilder paid to re-gild a carved picture frame for a gallery, laying loose leaf over '
              'the red bole ground',
  tool_name='A GILDERS TIP',
  tool_geometry='a wide flat brush of long fine hair set in a thin card handle, held between two '
                'fingers, so light it moves in a breath of air',
  technique='Real water gilding practice. She draws the tip across her forearm to pick up a static '
            'charge, which is the only thing holding the leaf, lifts one leaf of gold and lays it onto '
            'the wetted bole. The leaf is never touched with a finger — it would tear and stick '
            'instantly. It is laid, not pressed, and it takes up the moment it meets the wet ground.',
  grip='the tip is held lightly between the index and middle finger of her right hand with the thumb '
       'steadying it, her left hand turns the frame section up at chest height',
  single_motion='she lifts a leaf of gold on the tip and lays it onto the wet red ground, leaf '
                'overlapping leaf along the moulding',
  first='a carved frame in deep matt red bole, dull and chalky, with no shine anywhere on it',
  final='a fully gilded frame in brilliant water-gold, the carving catching the light along every '
        'curve, the red completely covered',
  byproduct='torn fragments of gold leaf drift down and settle on the bench and on the front of her '
            'bralette and stay',
  ppe='none; hands bare — a gilder works bare-handed',
  work_height='a frame section held up on a turntable at her chest, standing square to it',
  payoff='the camera eases back to reveal the whole frame gilded on all four sides, every carved leaf '
         'and bead bright gold, far more than the short section she was laying',
  banned='no burnisher, no varnish, no brush of paint, no size being applied',
  mechanics='held, coverage, gesture',
  note='⭐⭐ Red to brilliant gold is enormous, and the leaf floating on the tip is genuinely magical '
       'on camera. ⚠ Gold leaf is fragile — the "never touched with a finger" line is the realism tell.')

J(key='saddle-stitch', family='leather', grade='A',
  trade='saddle-stitching a leather strap',
  job_context='a leatherworker paid to hand-stitch a run of bridle-leather bag straps for a shop, the '
              'stitching being the part the customer pays for',
  tool_name='TWO HARNESS NEEDLES ON ONE WAXED THREAD',
  tool_geometry='two blunt short needles, one at each end of a single length of thick waxed linen '
                'thread, the thread dark and slightly tacky',
  technique='Real saddle stitching. Both needles pass through the SAME hole from opposite sides on '
            'every stitch, which is what makes the seam self-locking — if one thread breaks the rest '
            'does not unravel, unlike a machine lockstitch. The second needle always goes in behind '
            'the first thread, never in front, or the stitch leans the wrong way and the whole seam '
            'reads crooked. Both hands pull the thread taut together with the same tension every time.',
  grip='a needle held between the thumb and first two fingers of EACH hand, the strap clamped upright '
       'in a stitching pony gripped between her knees so the work stands at her chest',
  single_motion='she passes both needles through the same hole from opposite sides and pulls both '
                'threads taut together, stitch after stitch down the strap',
  first='two loose leather layers with a bare pricked line of empty holes running down them and no '
        'thread anywhere',
  final='a tight even row of slanted stitches running the whole length of the strap, the two layers '
        'pulled into one solid piece',
  byproduct='beeswax flakes off the thread and gathers on the leather surface and on her fingers and '
            'stays',
  ppe='none; hands bare',
  work_height='a strap held upright in a stitching pony at her chest height, standing square to it',
  payoff='the camera eases back to reveal the whole run of finished straps hanging along the bench '
         'rail, every one stitched end to end, far more than the section she was working',
  banned='no sewing machine, no pricking iron in use, no dye, no buckle',
  mechanics='held, gesture',
  note='⭐ Both hands working in opposition at chest height is visually distinctive and reads as real '
       'craft immediately. Empty holes filling with a locked row of stitches is a clean change.')

J(key='sole-trim', family='leather', grade='A',
  trade='trimming a new sole on a boot',
  job_context='a cobbler paid to resole a pair of welted boots for a customer, cutting the oversized '
              'new sole back flush to the welt',
  tool_name='A CURVED COBBLERS KNIFE',
  tool_geometry='a short heavy blade with a deep curved cutting edge and a squat wooden handle worn '
                'smooth and dark, the edge honed bright',
  technique='Real trimming practice. The knife is drawn TOWARD herself in short controlled pulls with '
            'the blade angled to follow the welt exactly, taking a thin ribbon each pass rather than '
            'trying to cut the full waste in one. Her thumb rides the boot as a fence so the blade '
            'cannot run in past the welt line. Cutting away from the body would be safer but would '
            'lose the angle, which is why cobblers cut toward themselves and control it with the thumb.',
  grip='her right hand wraps the wooden handle with the thumb braced against the sole edge as a fence, '
       'her left hand grips the boot by the last and holds it up at chest height',
  single_motion='she draws the curved knife toward herself along the sole edge, taking a thin ribbon '
                'of leather off each pass, working round the boot',
  first='a boot with a new sole glued on and standing proud all the way round, oversized and ragged '
        'with a rough overhanging edge',
  final='a sole cut perfectly flush to the welt all the way round, a clean continuous curve with a '
        'crisp bright cut edge, the boot reading as finished',
  byproduct='long thin ribbons of pale leather curl off the blade and drop onto the bench, building a '
            'nest that stays',
  ppe='none; hands bare',
  work_height='a boot held up on a last in her left hand at chest height, standing square',
  payoff='the camera eases back to reveal the finished pair standing side by side on the bench, both '
         'soles trimmed and edged, the complete pair rather than the one boot',
  banned='no glue pot, no hammer, no polish, no laces',
  mechanics='held, contact, gesture',
  note='⭐ Ragged overhang to a crisp continuous curve is a clean form change, and the curling ribbons '
       'are excellent. Same workshop world as the bootmaker clip that Bob liked.')

J(key='blade-grind', family='metalwork', grade='B',
  trade='grinding a bevel on a knife blade',
  job_context='a knife maker paid to make a batch of chef knives, grinding the primary bevel on each '
              'blank before heat treatment',
  tool_name='A BELT GRINDER WITH A CERAMIC BELT',
  tool_geometry='a bench machine with a long abrasive belt running vertically over two wheels, a flat '
                'steel platen behind the belt, the belt dark and the wheels bright',
  technique='Real grinding practice. The blank is held flat against the platen and moved steadily '
            'across the belt from heel to tip with even pressure, dipped in water between passes so '
            'the steel never blues — a blued edge has lost its temper and the blank is scrap. She '
            'grinds one side, flips, and matches the other by eye against the light on the edge.',
  grip='both hands hold the blank flat, fingertips of both hands pressed along its spine, thumbs '
       'underneath, the work raised against the belt at chest height',
  single_motion='she draws the blank across the belt from heel to tip under even pressure, pass after '
                'pass, the bright bevel widening',
  first='a flat dull grey knife blank with square edges and no bevel at all',
  final='a clean even bright bevel running the whole length of the blade, symmetrical and mirror '
        'scratched, the blank now unmistakably a knife',
  byproduct='a hard fan of orange sparks streams down and away from the belt into the tray below and '
            'dies there, leaving grey dust that stays',
  ppe='a clear face shield down over her face, ear defenders, and a dust mask',
  work_height='a belt grinder standing at her chest height, standing square to it',
  payoff='the camera eases back to reveal the whole batch of blades racked along the bench, every '
         'bevel ground and matching, far more than the single blank she was grinding',
  banned='no handle scales, no polish, no etching, no sharpening stone',
  mechanics='held, contact, coverage',
  note='Grade B: the face shield hides her, which is exactly the bootmaker quality we are chasing. '
       'Shoot with the shield UP for the open and the payoff, or drop this one.')

J(key='dough-shape', family='food-trade', grade='A',
  trade='shaping a sourdough boule',
  job_context='a baker paid to produce the day\'s sourdough for a bakery counter, shaping each loaf '
              'before it goes into the banneton to prove overnight',
  tool_name='HER TWO BARE HANDS AND A PLASTIC DOUGH SCRAPER',
  tool_geometry='a flexible curved plastic scraper about the size of her palm with one straight edge '
                'and one curved edge, dusted white with flour',
  technique='Real shaping practice. She drags the slack dough toward herself across an UNFLOURED patch '
            'of bench — the friction against bare bench is what builds the skin, and flour there would '
            'stop it working. She turns the dough a quarter and drags again, each pull tightening the '
            'surface into a taut drum. She works fast and lightly because a warm over-handled dough '
            'tears its own skin.',
  grip='both hands cupped behind the dough with the little fingers under its base and the scraper held '
       'in her right hand, the dough lifted and turned up at chest height between drags',
  single_motion='she drags the dough toward herself to tighten its skin and turns it a quarter, over '
                'and over, the ball pulling tighter each time',
  first='a slack shapeless spread of pale wet dough sitting flat and formless on the bench',
  final='a taut round high-domed boule with a smooth tight skin and a visible seam underneath, holding '
        'its own shape',
  byproduct='flour dusts off the dough onto the bench and onto her forearms and the front of her '
            'bralette and stays',
  ppe='none; hands bare and floured',
  work_height='a bench at her waist with the dough lifted to her chest as she turns it, standing square',
  payoff='the camera eases back to reveal the whole bench of shaped loaves lined up in their bannetons '
         'ready to prove, far more than the single boule she was shaping',
  banned='no oven, no baked bread, no scoring lame, no mixer',
  mechanics='held, contact, gesture',
  note='⭐ Slack formless to taut and domed is a big form change, the hands are the tool, and flour on '
       'skin lights beautifully. ⚠ Keep the bench patch UNFLOURED where she drags — that is the tell.')

J(key='brass-bell', family='restoration', grade='A',
  trade='polishing a tarnished brass ship\'s bell',
  job_context='a marine restorer paid to bring back the brass fittings of a classic yacht before it '
              'goes back to its owner, the bell being the piece everyone looks at',
  tool_name='A WADDING POLISH HELD IN THE BARE HAND',
  tool_geometry='a torn handful of pink impregnated wadding, already blackening at the working face, '
                'and a folded yellow duster tucked into her waistband for the buff',
  technique='Real brass practice. The wadding is worked in tight circles until the tarnish lifts and '
            'blackens the wad, then it is left to haze for a moment and buffed off with the DRY duster '
            'in straight strokes. The blackening of the wadding is the progress indicator. Lacquered '
            'brass must be stripped first or nothing happens at all, which is the mistake an amateur '
            'makes before wondering why the piece will not come up.',
  grip='her right hand closes round the wadding with the fingers pressing it to the curve of the bell, '
       'her left hand hooks inside the bell mouth and turns it steadily against the wadding, the whole '
       'bell held up in front of her chest',
  single_motion='she works the wadding in tight circles over the curve of the bell, turning it against '
                'her hand as the bright region spreads round it',
  first='a bell gone dull brown-green with tarnish, flat and dead, with no reflection in it at all',
  final='a mirror-bright gold bell with the sky, the rigging and her own face curved and sharp in its '
        'surface, the brown completely gone',
  byproduct='the wadding blackens visibly in her hand and black smears mark her fingers and the front '
            'of her bralette and stay',
  ppe='none; hands bare',
  work_height='the bell held up in both hands in front of her chest, standing square',
  payoff='the camera eases back to reveal the whole yacht\'s brasswork finished — bell, portholes, '
         'cleats and binnacle all mirror gold along the deck, far more than the single piece she was '
         'holding',
  banned='no lacquer, no spray, no wire wool, no machine buffer',
  mechanics='held, coverage, gesture',
  note='⭐ Same mechanic as silver-polish and just as strong: brown to mirror gold, her reflection '
       'appearing in a CURVED surface, and the wadding blackening in her hand. Held at chest.')

J(key='hat-block', family='upholstery', grade='A',
  trade='blocking a felt hat over a wooden block',
  job_context='a milliner paid to make a run of felt hats for a shop, blocking each hood over the '
              'wooden form before it is wired and trimmed',
  tool_name='HER TWO BARE HANDS AND A LENGTH OF BLOCKING CORD',
  tool_geometry='a soft cotton cord about a finger thick, and a smooth pale wooden hat block on a '
                'stand, the block worn honey-coloured and shiny at the crown',
  technique='Real millinery practice. The felt hood is steamed until it is soft and slightly damp, '
            'then pulled down over the block and worked with the heels of both hands from the crown '
            'DOWNWARD, stretching it a little at a time all the way round rather than forcing it down '
            'one side. The cord is tied into the brim line to hold the shape while it dries. Felt '
            'stretches when warm and sets where it cools, which is why she works fast.',
  grip='both hands cupped over the crown with the heels of the palms pressing down and outward, '
       'fingers splayed over the felt, the block held up on its stand at her chest',
  single_motion='she works the warm felt down over the block with the heels of both hands, turning '
                'the block steadily so the felt draws down evenly all the way round',
  first='a shapeless floppy cone of grey felt with no form at all, soft and slumped',
  final='a crisp fully-formed hat with a sharp crown and an even brim line, holding its own shape '
        'exactly to the block',
  byproduct='steam rises off the warm felt and drifts away, and fine felt fibres come away on her '
            'palms and stay on her forearms',
  ppe='none; hands bare and damp',
  work_height='a hat block on a stand at her chest height, standing square to it',
  payoff='the camera eases back to reveal the whole run of blocked hats standing along the shelf, '
         'every one crisp and formed, far more than the single hood she was working',
  banned='no ribbon, no wire, no needle, no scissors, no steamer in shot',
  mechanics='held, contact, gesture',
  note='⭐ Shapeless to sharply formed is a huge form change, both bare hands are the tool, the steam '
       'lights beautifully and her face is completely clear. Bootmaker framing exactly.')

J(key='spoon-carve', family='carpentry', grade='A',
  trade='hollowing a wooden spoon bowl',
  job_context='a green woodworker paid to make a run of hand-carved cherry serving spoons for a shop, '
              'hollowing the bowl of each one',
  tool_name='A HOOK KNIFE',
  tool_geometry='a short curved steel blade bent into a tight hook at the tip, bright along its inside '
                'edge, on a stubby oval wooden handle worn dark',
  technique='Real green-woodworking practice. She cuts ACROSS the grain in a scooping arc, never along '
            'it, because along the grain the hook dives and tears out the bottom of the bowl. The cut '
            'is driven by the thumb of the holding hand pushing against the back of the blade — a '
            'short, controlled, powerful stroke rather than a long sweep, so the blade can never run. '
            'Green wood cuts like cheese; seasoned wood fights back and splits.',
  grip='her right hand wraps the wooden handle with the blade hooked inward, her LEFT THUMB PRESSES '
       'AGAINST THE BACK OF THE BLADE to drive each cut while her left fingers hold the blank, both '
       'hands up in front of her chest',
  single_motion='she drives the hook knife across the grain in a short scooping arc with her thumb '
                'behind the blade, lifting a curl of wood each time, cut after cut',
  first='a flat solid cherry spoon blank with a plain unhollowed bowl end, pale and featureless',
  final='a deeply hollowed smooth bowl cut into the blank with clean tooled facets inside it and the '
        'dark red heartwood revealed, the blank now unmistakably a spoon',
  byproduct='pale curls of green cherry lift off the blade and drop onto the bench and the floor, '
            'building a heap that stays',
  ppe='none; hands bare — a carver reads the wood through the blade',
  work_height='the spoon blank held up in both hands in front of her chest, standing square',
  payoff='the camera eases back to reveal the whole run of finished spoons laid out along the bench, '
         'every bowl hollowed and smooth, far more than the single blank she was holding',
  banned='no sandpaper, no oil, no axe, no band saw',
  mechanics='held, contact, gesture',
  note='⭐ TRUE held-work: both hands and the piece are up at chest with nothing between her and the '
       'lens. Flat blank to deep hollowed bowl is a big form change and the curls are beautiful. '
       'Replaced dough-shape in v14 — dough NEEDS bench friction to build skin, so it would have '
       'rendered as the lean-over-a-bench framing this batch exists to avoid.')


# ═══════════════════════════════════════════════════════════════════════════════
# ⭐ HELD-WORK + STRONG PLACE — added 2026-08-07. Bob asked for environmental sound that matches the
# location, so every job below was chosen partly for the SOUND OF ITS PLACE: a harbour, a barbershop,
# a café, a roadside workshop, a flower market. The `place` field feeds scene_schema's `ambience`.
# ⚠ Background voices must be distant, overlapping and UNINTELLIGIBLE — H3 renders speech from the
# <d> tag and unscripted speech comes out as gibberish (the fault in H3_DETAILER_0048's opening line).
# ═══════════════════════════════════════════════════════════════════════════════

J(key='net-mend', family='marine', grade='A',
  trade='mending a torn fishing net',
  job_context='a net mender paid by a trawler skipper to repair the cod end before the boat sails on '
              'the evening tide, because a hole that size empties the whole haul',
  tool_name='A WOODEN NETTING NEEDLE',
  tool_geometry='a flat wooden shuttle about the length of her hand with a forked tongue at one end '
                'and a notch at the other, wound with orange twine, worn smooth and pale',
  technique='Real net mending. She reads the tear first to find the direction of the mesh, because a '
            'net is only repairable if the new meshes follow the old rows exactly. Every knot is a '
            'sheet bend tied into the existing mesh bar, pulled down hard onto the knot below so the '
            'mesh keeps its exact size — an oversized mesh lets fish out and the repair is worthless. '
            'She works from one side of the hole across to the other, never round it.',
  grip='her right hand holds the needle and throws each knot, her left thumb and forefinger pinch the '
       'mesh bar to hold the loop open, the net held up at chest height on a hook in front of her',
  single_motion='she throws a sheet bend into the open mesh with the needle and pulls it down hard, '
                'knot after knot across the hole',
  first='a green net hanging on the hook with a large ragged hole torn right through it, the loose '
        'mesh bars swinging free',
  final='the hole completely closed with a patch of fresh orange mesh knotted into the green, every '
        'mesh the same size as the ones around it, the net whole again',
  byproduct='cut ends of orange twine drop away and gather on the quay stones at her feet and stay',
  ppe='none; hands bare and salt-dried',
  work_height='the net hung on a hook at her chest height, standing square to it',
  payoff='the camera eases back to reveal the whole net hanging mended down the quay, every hole '
         'closed along its full length, far more than the one tear she was working',
  banned='no fish, no boat engine parts, no floats being fitted, no winch',
  mechanics='held, contact, gesture',
  place='a working harbour: water slapping against the hull and the quay wall, gulls calling overhead, '
        'halyards ticking against masts, a diesel engine idling somewhere out of shot, and the distant '
        'overlapping murmur of crew on another boat with no word ever clear',
  note='⭐⭐ Bob asked specifically for "if she is like in a ship, then sound of waters". This is that '
       'clip. Orange into green is a strong colour change and the hole closing is unmistakable.')

J(key='razor-hone', family='leather', grade='A',
  trade='honing a straight razor on a strop',
  job_context='a barber paid to keep the shop\'s razors shaving-sharp, stropping each one before the '
              'first client of the day',
  tool_name='A LEATHER STROP',
  tool_geometry='a long hanging strip of thick dark leather with a brass swivel at the top and a '
                'canvas backing strip behind it, the leather burnished almost black down its centre',
  technique='Real stropping practice. The razor is drawn SPINE FIRST along the leather, never edge '
            'first, because edge-first would slice the strop and roll the edge over instantly. She '
            'flips the blade over its SPINE at the end of each pass, never over its edge. The strop is '
            'kept under steady tension with the free hand — a slack strop bellies up and rounds the '
            'bevel, which is the single most common way a beginner ruins a razor.',
  grip='her right hand holds the razor by its tang between thumb and forefinger with the blade laid '
       'flat, her LEFT HAND PULLS THE STROP TAUT at chest height, both hands in frame',
  single_motion='she draws the razor spine-first along the taut strop and flips it over its spine at '
                'the end of the pass, stroke after stroke',
  first='a straight razor with a dull grey edge that catches no light along its length',
  final='a bright mirror edge throwing a hard white line, the whole bevel polished and reflective',
  byproduct='a faint grey line of metal polish builds along the centre of the strop and stays',
  ppe='none; hands bare',
  work_height='a strop hanging at her chest height, standing square to it',
  payoff='the camera eases back to reveal the whole row of razors laid open along the barber counter, '
         'every edge bright and ready, far more than the single blade she was honing',
  banned='no client in the chair, no lather, no clippers running, no whetstone',
  mechanics='held, contact, gesture',
  place='a working barbershop: clippers buzzing at another chair, a radio playing low, scissors '
        'snipping, the door bell going, and the constant overlapping murmur of men talking with no '
        'word ever clear',
  note='⭐⭐ Bob asked for "people talking if the environment is such" — a barbershop is the most '
       'natural talking room there is. ⚠ The spine-first rule is the realism tell; get it backwards '
       'and every barber watching knows instantly.')

J(key='latte-art', family='food-trade', grade='A',
  trade='pouring latte art',
  job_context='a barista paid to work the morning rush in a busy café, finishing every flat '
              'white on the bar before it goes out to the tables',
  tool_name='A STAINLESS MILK JUG',
  tool_geometry='a small polished stainless jug with a sharp pointed spout and a rolled handle, '
                'beaded with condensation, holding glossy white steamed milk',
  technique='Real latte art. She starts pouring from HIGH with a thin stream so the milk sinks under '
            'the crema and does not mark the surface, then drops the spout close to the cup and lets '
            'the flow widen — only then does the white bloom on top. The pattern comes from the jug '
            'wiggling side to side as she draws back, and the finish is a single line pulled straight '
            'through the middle. Milk that has sat for even a minute separates and will not pour.',
  grip='her right hand holds the jug by its rolled handle with the thumb over the top, her left hand '
       'cradles the cup tilted toward her, both raised at chest height',
  single_motion='she pours from high, drops the spout to the surface and wiggles it back through the '
                'crema, drawing the same pattern cup after cup',
  first='a cup of flat dark brown espresso crema with nothing on its surface at all',
  final='a sharp white rosetta with clean symmetrical leaves and a straight line pulled through the '
        'middle, standing bright against the brown',
  byproduct='a few drops of milk run down the outside of the jug onto the bar tray and stay there',
  ppe='none; hands bare',
  work_height='a cup held up in her left hand at chest height, standing square to the bar',
  payoff='the camera eases back to reveal the whole pass filled with finished cups lined up along the '
         'bar, every one carrying the same pattern, far more than the single cup she poured',
  banned='no grinder running in her hands, no portafilter, no food, no till',
  mechanics='held, wet, gesture',
  place='a busy café at the morning rush: the espresso machine hissing and knocking, cups and saucers '
        'clattering, a grinder running in bursts, and a constant wash of overlapping customer '
        'conversation with no word ever clear',
  note='⭐ The pattern appearing out of plain brown in about two seconds is one of the most watched '
       'things on the internet. Perfect held-work framing and a naturally busy room.')

J(key='wheel-true', family='automotive', grade='A',
  trade='truing a bicycle wheel',
  job_context='a bike mechanic in a roadside workshop paid to true a buckled wheel for a courier who '
              'is waiting for it, because the rim is rubbing the brake and the bike is unrideable',
  tool_name='A SPOKE WRENCH',
  tool_geometry='a small flat red steel key about the size of a coin with a notched slot cut into its '
                'edge, held between finger and thumb',
  technique='Real wheel truing. She turns the nipple in quarter turns only and always works the pair '
            'of spokes either side of the buckle — tighten on one side, loosen the opposite, so the '
            'rim is pulled straight without the wheel losing its dish or the tension going uneven. She '
            'spins the wheel and listens as much as looks: the rim ticking the gauge tells her where '
            'the high spot still is. Big turns chase the buckle from side to side forever.',
  grip='her right finger and thumb pinch the little wrench onto the nipple, her left hand steadies '
       'the rim and spins it, the wheel standing in a truing stand at her chest',
  single_motion='she gives a nipple a quarter turn and spins the wheel to check it against the gauge, '
                'spoke after spoke round the rim',
  first='a visibly buckled wheel wobbling side to side as it spins, the rim swinging past the gauge',
  final='a dead-true wheel spinning with no visible movement at all, the rim running a perfect line '
        'past the gauge',
  byproduct='nothing comes off; her fingers blacken with rim grime and stay marked',
  ppe='none; hands bare',
  work_height='a wheel in a truing stand at her chest height, standing square to it',
  payoff='the camera eases back to reveal the whole row of finished wheels hanging along the workshop '
         'wall, every one true, far more than the single wheel she was working',
  banned='no tyre, no inner tube, no chain, no brake pads being fitted',
  mechanics='held, contact, sound, gesture',
  place='a roadside workshop with the shutter up: traffic passing close outside, a horn, a scooter '
        'accelerating away, a radio playing two doors down, and the occasional distant unintelligible '
        'exchange between people out on the pavement',
  note='⭐⭐ Bob asked for "if she is in a roadside workshop, then vehicle sounds". This is that clip. '
       '⚠ The change is MOTION not colour — a wobble becoming still — so hold the camera steady on '
       'the gauge and let the rim do the work.')

J(key='flower-bind', family='upholstery', grade='A',
  trade='binding a hand-tied bouquet',
  job_context='a florist paid to make up the week\'s hand-tied bouquets for a shop, binding each one '
              'before it goes into the bucket',
  tool_name='A SPOOL OF WAXED BINDING TWINE',
  tool_geometry='a spool of fine dark green waxed twine, and the bouquet itself held in her left fist '
                'at the binding point',
  technique='Real hand-tying. Every stem goes in at the SAME angle in the same direction, so the '
            'stems spiral round a single binding point — that spiral is the only reason the bouquet '
            'stands up on its own when it is set down. She keeps her left hand loose as a collar and '
            'never grips, because a squeezed bouquet crushes the stems and the whole thing collapses. '
            'The twine is bound at the point where the spiral crosses, and nowhere else.',
  grip='her left fist forms a loose collar round the spiral of stems holding the bouquet up at chest '
       'height, her right hand passes the twine round and round the binding point',
  single_motion='she lays another stem into the spiral at the same angle and binds a turn of twine '
                'round the binding point, stem after stem',
  first='a loose scatter of cut stems lying separately on the bench with no shape at all',
  final='a full round domed hand-tied bouquet with an even spiral of stems below it, bound tight and '
        'standing on its own',
  byproduct='cut leaves and stem ends drop away onto the bench and the floor and build a pile that stays',
  ppe='none; hands bare and green-stained',
  work_height='the bouquet held up in her left fist at chest height, standing square',
  payoff='the camera eases back to reveal the whole shop bench filled with finished bouquets standing '
         'in their buckets, far more than the single one she was tying',
  banned='no cellophane, no ribbon bow, no vase, no scissors cutting to length',
  mechanics='held, gesture',
  place='a flower shop open to the street: the door bell going, buckets being moved on a wet tiled '
        'floor, a van pulling away outside, and the overlapping murmur of customers browsing with no '
        'word ever clear',
  note='⭐ Loose scatter to a standing domed bouquet is a big form change, full of colour, and it is '
       'held in the hand at chest the whole time.')

J(key='violin-varnish', family='restoration', grade='A',
  trade='varnishing a violin',
  job_context='a luthier paid to finish a commissioned violin, laying the colour coats over the '
              'sealed spruce before it is set up',
  tool_name='A SOFT SQUIRREL-HAIR VARNISH BRUSH',
  tool_geometry='a flat soft brush about a thumb wide with long pale hair and a plain wooden handle, '
                'the tip loaded amber and translucent',
  technique='Real varnishing. She lays the varnish on in one direction only, following the length of '
            'the grain, and never brushes back over a stroke that has started to set — going back '
            'drags the coat and leaves a mark that shows for the life of the instrument. Coats are '
            'thin and many rather than thick and few. The brush is barely loaded and is drawn out to '
            'nothing at the end of each stroke.',
  grip='her right hand holds the brush handle like a pen with the index finger along the ferrule, her '
       'left hand holds the violin by its neck and turns it to the light at chest height',
  single_motion='she draws the loaded brush along the grain in one thin even stroke and lifts off at '
                'the end, stroke after stroke across the belly',
  first='a pale bare spruce violin belly, matt and chalky, with the grain flat and lifeless',
  final='a deep glowing amber varnished surface with the flame in the maple and the grain of the '
        'spruce lit up in three dimensions under the gloss',
  byproduct='a faint smell-haze of spirit varnish and one or two stray brush hairs settle on the '
            'bench and stay',
  ppe='none; hands bare',
  work_height='the violin held up by its neck in her left hand at chest height, standing square',
  payoff='the camera eases back to reveal the whole row of finished instruments hanging from the '
         'workshop beam, every one glowing amber, far more than the single violin she was varnishing',
  banned='no strings, no bridge, no chin rest, no sandpaper',
  mechanics='held, coverage, gesture',
  place='a quiet upstairs workshop: almost nothing but the street below through the glass — a car '
        'passing now and then, a bicycle bell, faint traffic — and the creak of the wooden floor',
  note='⭐⭐ Chalky pale to glowing amber is a huge change and the flame in the maple appearing under '
       'the varnish is spectacular. The quiet room is a deliberate contrast to the barbershop and café.')

J(key='fly-tie', family='leather', grade='B',
  trade='tying a fishing fly',
  job_context='a fly tier paid to fill a shop\'s order of trout flies, tying each one on the vice '
              'before it goes into the box',
  tool_name='A BOBBIN HOLDER LOADED WITH TYING THREAD',
  tool_geometry='a small sprung wire frame holding a spool of fine olive thread with a thin brass tube '
                'at its top, hanging under its own weight from the hook',
  technique='Real fly tying. The thread is wound in touching turns always in the same direction, and '
            'the bobbin is allowed to hang so its own weight keeps the tension constant — that hanging '
            'weight is the whole trick and is why a tier never grips the bobbin while wrapping. '
            'Materials are tied in at the SAME point so the body stays slim; crowding the eye is the '
            'error that makes a fly useless to cast.',
  grip='her right hand walks the bobbin round the hook shank while her left thumb and forefinger pinch '
       'the material in place, the vice standing at her chest',
  single_motion='she walks the hanging bobbin round the hook shank in touching turns, wrap after wrap '
                'down the body',
  first='a bare bright hook clamped in the vice with nothing on it at all',
  final='a finished fly with a slim tapered olive body, a soft hackle standing out all round and a '
        'neat head, the bare hook completely dressed',
  byproduct='trimmed ends of hackle and thread fall away onto the bench and the floor and stay',
  ppe='none; hands bare',
  work_height='a tying vice standing at her chest height, standing square to it',
  payoff='the camera eases back to reveal the whole box of finished flies laid out in rows, every one '
         'identical, far more than the single fly she was tying',
  banned='no rod, no reel, no line, no fish',
  mechanics='held, gesture',
  place='a riverside cabin with the window open: water running over stones outside, birdsong, wind in '
        'the trees, and a wooden floor creaking',
  note='Grade B: the object is SMALL, so the camera must be close and the fly must fill the lower '
       'third. Bare hook to a fully dressed fly is a good change if the scale reads.')

J(key='glass-engrave', family='glass', grade='B',
  trade='wheel-engraving a glass',
  job_context='a glass engraver paid to cut a set of commissioned wine glasses for a restaurant, '
              'engraving the pattern into each bowl',
  tool_name='A COPPER ENGRAVING WHEEL ON A LATHE SPINDLE',
  tool_geometry='a small flat copper disc the size of a coin spinning on a horizontal spindle, fed '
                'with a drip of oil and abrasive, the wheel edge dark with slurry',
  technique='Real wheel engraving. The GLASS is moved against the wheel, never the wheel against the '
            'glass, and she works blind — the cut is happening on the far side of the glass from her '
            'eye, so she reads it through the glass as it appears. Pressure is light and constant; '
            'pushing harder chips the surface rather than cutting it. The wheel is dressed with '
            'abrasive slurry and it is the slurry that cuts, not the copper.',
  grip='both hands cradle the bowl of the glass from beneath with all the fingers spread underneath '
       'it, presenting it up against the spinning wheel at chest height',
  single_motion='she presses the glass up against the spinning copper wheel and draws it steadily '
                'through, cut after cut building the pattern',
  first='a plain clear wine glass with nothing on its bowl at all',
  final='a deeply cut frosted pattern standing white against the clear glass all the way round the '
        'bowl, catching the light in every facet',
  byproduct='grey oily slurry runs off the wheel down the glass and onto the tray beneath and stays',
  ppe='clear safety glasses',
  work_height='a lathe spindle at her chest height, the glass presented up to it, standing square',
  payoff='the camera eases back to reveal the whole set of engraved glasses standing on the bench, '
         'every one carrying the same pattern, far more than the single glass she was cutting',
  banned='no diamond burr, no sandblasting, no paint, no acid',
  mechanics='held, wet, contact',
  place='a small workshop: the steady hum of the lathe spindle, oil dripping into the tray, and faint '
        'traffic through a high window',
  note='Grade B: clear glass is hard to read. Light it against a dark background so the white frosted '
       'cut stands out. The blind-cutting detail is the realism tell.')

J(key='candle-dip', family='food-trade', grade='A',
  trade='hand-dipping tapered candles',
  job_context='a chandler paid to make a run of hand-dipped beeswax tapers for a shop, building each '
              'pair up dip by dip',
  tool_name='A WOODEN DIPPING FRAME',
  tool_geometry='a simple wooden crossbar the width of her shoulders with pairs of wicks hanging from '
                'it, held level in both hands, the wax on them thickening with every pass',
  technique='Real chandlery. The wicks are lowered into the molten wax and drawn straight back out in '
            'one smooth movement — held under for more than a second and the previous layer melts off '
            'instead of building. Between dips she waits for the wax to go from glossy to matt, which '
            'is the sign it has set enough to take the next layer. Dozens of dips make the taper, and '
            'rushing makes a lumpy candle.',
  grip='both hands hold the ends of the wooden crossbar level at chest height, wrists locked so the '
       'wicks hang dead straight',
  single_motion='she lowers the hanging wicks into the wax and draws them straight back out, dip after '
                'dip, the tapers thickening each time',
  first='thin bare white wicks hanging straight and almost invisible from the frame',
  final='a matched row of smooth thick honey-coloured tapered candles hanging from the same frame, '
        'even and glossy',
  byproduct='wax drips run down each taper and drop back into the pot, and a few set on the bench and '
            'stay',
  ppe='none; hands bare',
  work_height='the frame held level in both hands at chest height, standing square',
  payoff='the camera eases back to reveal racks of finished tapers hanging the length of the room, '
         'hundreds of them, far more than the single frame she was dipping',
  banned='no moulds, no wicking needle, no lighter, no packaging',
  mechanics='held, wet, gesture',
  place='a quiet chandlery: the low roar of a burner under the wax pot, wax dripping, floorboards '
        'creaking, and rain against a window',
  note='⭐ Invisible thread to a thick honey taper is a big build-up change and the hyperlapse is the '
       'perfect format for it — dozens of dips compressed. Both hands, chest height, face clear.')

J(key='guitar-fret-polish', family='restoration', grade='A',
  trade='polishing the frets of a guitar neck',
  job_context='a guitar tech paid to set up a used guitar for resale, polishing the oxidised frets '
              'back to mirror so the strings bend without dragging',
  tool_name='A FRET RUBBER AND A SLOTTED STEEL FRET GUARD',
  tool_geometry='a thin steel plate with a slot cut in it that drops over one fret to mask the wood, '
                'and a small dark rubber block charged with abrasive held in her fingers',
  technique='Real fret work. The guard drops over one fret at a time so the fingerboard wood is never '
            'touched — abrasive on rosewood leaves a permanent grey scar. She works ALONG the fret, '
            'never across it, so the polishing scratches run in the same direction the string will '
            'move. Each fret is finished completely before the guard moves on.',
  grip='her right hand works the rubber block along the fret with the fingers pressed on top of it, '
       'her left hand holds the neck up at chest height and shifts the guard fret by fret',
  single_motion='she rubs the block along the masked fret until it comes up bright, then moves the '
                'guard down and does the next one, fret after fret',
  first='a neck of dull grey oxidised frets, flat and lifeless against dark rosewood',
  final='a full run of mirror-bright frets down the whole neck, each one throwing a hard line of '
        'light, the grey completely gone',
  byproduct='grey metal residue gathers on the guard and on her fingertips and marks the bench and stays',
  ppe='none; hands bare',
  work_height='a guitar neck held up in her left hand at chest height, standing square',
  payoff='the camera eases back to reveal the whole finished guitar on the bench with every fret '
         'gleaming down the neck, far more than the few frets she was working',
  banned='no strings on the neck, no tuners being turned, no amplifier, no soldering iron',
  mechanics='held, coverage, gesture',
  place='a music shop workroom: someone testing an amplifier in the next room in short bursts, a '
        'guitar being strummed briefly, a till, and low overlapping talk with no word ever clear',
  note='⭐ A run of frets going from grey to mirror down a whole neck is a strongly patterned change '
       'and the guard makes the craft legible. Music-shop ambience is distinctive.')


# ============================================================================
# ⭐ HEAVY TECHNICAL TRADES — added 2026-08-08 on Bob's instruction
# "add some more hardcore jobs where men-dominate ... in workshops, more manly labor is needed
#  ... and more intense work is there"
#
# ⚠ EVERY ONE OF THESE WAS FACT-CHECKED BY A SECOND AGENT AND EVERY ONE CAME BACK WITH REAL
# ERRORS — 10 for 10. Examples of what was caught: an ALUMINIUM head being scraped with a STEEL
# scraper (gasket makers publish the opposite — plastic on aluminium); a GNSS rover doing a job
# that is a TOTAL STATION's work; a work_height that was backwards on its own physics; and a
# first-frame state that broke law 2. The corrections are merged in below. Do not assume a
# confident-sounding trade description is right because it is detailed.
#
# ⭐ NEW FIELD `grime` — Bob: "the workers have more grease or black oil on their body parts not
# everywhere but how a labourman would have it in general ... no need to overdo it". It describes
# PLACED dirt: knuckle creases, nail rims, one dragged forearm smear — never an even coating.
# ============================================================================

J(key="auto-diagnose", family='technical', grade='A',
  trade="scraping the burnt gasket off a cylinder head face",
  job_context="a service technician in an independent garage paid to fix a car that has been dropping coolant with nothing on the floor under it — mayonnaise emulsion under the oil filler cap, bubbles rising in the header tank with the engine running and one cylinder well down on a compression test all read the same way, so the diagnosis is a blown head gasket, the head has come off onto the bench and every trace of the old gasket has to come off its sealing face before a new one goes anywhere near it",
  tool_name="A GASKET SCRAPER",
  tool_geometry="a short stubby tool about the length of her hand, nothing like a chisel to hold: a flat hardened steel blade roughly two fingers wide, square across its end and ground to a single bevel on one side only, bedded into a chunky moulded plastic handle that fills her palm; the blade is worn bright along the working edge and dull grey behind it, and the whole of it is smeared black with old gasket and oil",
  technique="Real engine-repair practice. The head lies face-up on wooden blocks on the bench, and before a blade touches metal every opening in it is stopped up with clean white rag — the inlet and exhaust ports, the coolant holes, the oil drainbacks — because a flake that drops into a gallery does not come back out and ends up circulating through the engine. She holds the scraper almost FLAT to the face, flat side riding the metal and the bevel uppermost, a shallow angle off it, and PUSHES it away from herself so the edge shears the burnt gasket off in hard curls rather than digging under it, keeping the corners of the blade off the face. A scraper stood up steep does not clean faster, it gouges — and a gouge across a sealing face is a leak path no gasket can bridge, so the whole job is scrap. She works one direction across the whole face rather than picking at the stubborn bits, the rag stays packed until the last stroke, and the face is wiped off with solvent on a lint-free rag at the end. ⚠ THE AMATEUR ERROR IS REACHING FOR A POWER TOOL. The gasket makers name them by name — Scotch-Brite pads, Roloc and bristle discs, body grinders, sandpaper — and a wire wheel, a flap disc or an abrasive disc on a die grinder does the same thing: it takes metal off, destroys the flatness the gasket seals against and fills the engine with grit no amount of washing gets back out. A sealing face is cleaned by hand or it is not cleaned. ⚠ Steel only touches this face because it is a CAST-IRON head. On an aluminium face the same makers specify a plastic scraper or a plastic razor blade, and a hardened steel blade is the exact thing they warn against.",
  grip="her right hand wraps the moulded handle with the index finger laid along the flat top of the blade, well back from the edge, to hold the angle down; her LEFT HAND FLAT ON THE HEAD BEHIND THE BLADE — on the near edge she is pushing away from, never beside the stroke and never in front of it, because the blade breaks through the crust and overruns across the chamber edges — bracing the head against the push, both hands in frame in every beat, four fingers and the opposed thumb silhouetted against the machined metal",
  single_motion="she pushes the scraper flat along the head face and lifts a hard curl of burnt gasket off it, stroke after stroke across the face",
  first="the face of a cast-iron cylinder head buried under burnt-on gasket, a hard black and brown crust ringing every combustion chamber with soot spread between them, no machined metal visible anywhere on it, clean white rag stuffed into the ports and the coolant holes, the head resting face-up on wooden blocks",
  final="the whole face scraped back to bare machined iron, one continuous clean plane with the cutter pattern showing across it, every chamber edge, coolant hole and bolt hole sharp against the metal, the black crust completely gone and only faint heat staining left in the rings around the chambers",
  byproduct="hard black curls and brittle flakes of burnt gasket lift off the blade edge, drop onto the bench top and over the edge onto the floor, building a dark gritty pile beside the head that stays there",
  ppe="clear safety glasses, because scraped gasket comes off hard and flies upward off the blade; hands bare, because the angle of a scraper is read through the fingers and a glove cannot feel the moment the edge starts to dig",
  work_height="a cylinder head laid face-up on wooden blocks on a bench top at her hip height, so the sealing face sits at about waist height and she works down onto it, standing square to the bench with her back straight and her weight behind the push — never crouching to it and never lifting it, because an iron head is a two-hand lift and it stays on the bench for the whole job",
  payoff="the camera eases back to the car itself on the ramp behind her, bonnet up and the bay closed out — the head back on and torqued down, the cam cover, both manifolds and the belt refitted, the loom clipped back along the block, coolant filled — the finished job rather than the one face she cleaned",
  banned="no new head gasket, no torque wrench, no tube of sealant — this is the cleaning stage and nothing from the rebuild exists yet",
  place="a busy independent garage with the roller door up to the road: an impact wrench rattling on a ramp behind her, the compressor cutting in and out, a ratchet clicking somewhere out of shot, a car started and revved on the forecourt outside, a radio playing between the ramps, and the distant overlapping banter of two fitters with no word ever clear",
  grime="engine oil where a mechanic actually carries it and nowhere else: black worked deep into the creases of her knuckles and into the fine lines of her fingertips, a permanent dark rim under every nail and around the cuticles that no wash takes out, and one long dragged smear up the inside of her right forearm from reaching past a manifold earlier in the day — her palms comparatively clean where she has been wiping them on a rag, her face clean, and her top carrying only a single dark handprint low on one hip where she braced against a wing, not a coating",
  note="⚠ THE DIAGNOSIS IS IN job_context, NOT ON CAMERA. A technician diagnosing is a woman looking at a scan tool — no motion, no state change, no clip. What is shot is the repair the diagnosis bought, and the mayonnaise-and-bubbles story is what makes it a real paid job rather than unexplained activity. ⚠ TOOL: it must not read as a wood chisel, a putty knife or a paint scraper — lead the geometry with the STUBBY MOULDED HANDLE THAT FILLS HER PALM and the short wide bevelled blade, and keep the blade almost flat to the metal, because a steep blade reads as chopping and is also the wrong technique. ⚠ CAST-IRON HEAD, OLDER COMPOSITE GASKET — not aluminium. On a modern multi-layer steel gasket there is very little material left behind and correct practice is a plastic razor and solvent, so a big black-to-bright flip on an MLS engine would be a lie; and on an ALUMINIUM head the gasket makers also specify a plastic scraper, so a hardened steel blade on a bright alloy face is the one thing a gasket engineer would pick at. Iron keeps the steel blade honest and still gives the full flip. ⚠ RAG: it goes into the PORTS, THE COOLANT HOLES AND THE OIL DRAINBACKS of the head — NOT 'the bores'. Rag stuffed in the bores is the block-deck half of this job, done with the pistons still in the engine; there are no bores, pistons or liners on a bench. Get that wrong and the detail meant to prove the shooter has done the job proves the opposite. ⚠ NEVER let a wire wheel, a flap disc or a die grinder into the frame in any beat: it is the exact amateur error the clip is built on, and it is the same tool-substitution failure that made 0050 read as a stone grinder and 0048 as a grinder instead of a polisher. ⚠ LEFT HAND BEHIND THE BLADE, never beside or in front of the push — the blade overruns the crust and skates, and a palm parked in the stroke line is the one thing a mechanic watching would wince at. ⚠ I am confident about the scraper, the rag packed into the ports and galleries and the no-abrasives rule, which every gasket maker publishes — though note the makers do allow a coarse wire wheel on cast iron, so keep the ban on camera without claiming it is an absolute. I am NOT confident that every pattern of gasket scraper carries a steel striking cap on the butt — plenty are a plain handle — so it is deliberately left out of the geometry and must not be invented if the render fights it. ⭐ The rag packed into the ports and coolant holes from the very first frame is the one detail that tells a mechanic watching that this was shot by someone who has done the job. Light the head hard from one side or a flat machined face goes featureless; black crust to bare machined metal is as big a flip as rust-strip and it earns grade A.",
  mechanics='contact, gesture',
  )

J(key="aircraft-inspect", family='technical', grade='A',
  trade="blending and polishing the fan blade leading edges of a turbofan",
  job_context="an aircraft engine mechanic on a scheduled check, working her way round the fan set of a parked airliner and dressing out every nicked and eroded leading edge she has just measured, because blade damage inside the manual's blend limit gets blended in place with the engine on the wing, and damage outside it means that blade comes out of the disc and is replaced — a separate job with its own moment-weight matching, fan trim balance and sign-off",
  tool_name="A RUBBERISED ABRASIVE BLOCK",
  tool_geometry="a dense dark grey-brown rubber block about the size of a bar of soap with no handle of any kind, silicon-carbide grit impregnated all the way through it so it cuts the same however far it wears down, its working corner already rubbed into a rounded scoop that matches the radius of a blade edge",
  technique="Real on-wing blade work. The damage is measured against the manual's blend limit before anything touches it — inside the limit it is blended here, outside it the blade comes out of the disc and is replaced, which is a different job with its own sign-off. The block is worked ALONG the span, parallel to the leading edge, and never across the chord: a turning blade is in radial tension, so a mark running across the aerofoil sits square to the load and that is where a crack starts. The blend is drawn out as a long shallow dish that feathers into the metal either side, never a notch with a step in it, and the edge keeps its original rounded radius — a leading edge is not a knife, and sharpening it is the error that marks out someone who has never done one. Nothing steel goes near the blade; ferrous contamination on titanium is a defect in its own right. The block is kept moving, because held in one place it cuts a flat into the aerofoil, and the work stays on the outer span where the erosion and the nicks actually are. What it leaves is clean satin metal, not a mirror. Each blend is measured for depth and length against the limit afterwards and written up, because a blade only carries so much material. Everything that comes off is caught and every tool is counted in and counted out, because one loose item left in an inlet writes off an engine.",
  grip="her right hand pinches the block against the edge with the thumb on the concave face of the blade and the fingers wrapped onto the convex side so the block straddles the leading edge, her LEFT PALM PRESSED FLAT ON THE BLADE FACE steadying the blade and taking the push of every stroke — both hands are on the blade in every frame",
  single_motion="she draws the abrasive block down the leading edge of the blade in one long stroke along the span, stroke after stroke over the same stretch of outer edge, then pulls the fan round by hand and starts the next blade",
  first="the fan blades at the open inlet dull and grey, their leading edges scuffed, pitted and nicked under a dark oily film of soot, not one edge catching the light, the whole fan reading as a dead grey ring",
  final="a clean band of bare bright metal running down the outer span of every leading edge right round the fan, satin rather than mirror, each blade now catching the light along its edge where the whole fan read as a dead grey ring before",
  byproduct="fine dark metal dust and crumbs of grit-loaded rubber come off under the block, drift down the face of the blade and settle on the white FOD mat laid across the bottom of the inlet, building a grey line along it that stays",
  ppe="clear safety glasses, close-fitting blue nitrile gloves, her hair tied up and clear of her collar, and no rings, no watch and no loose badge anywhere on her — an engine inlet is a FOD-controlled area and anything not fastened down does not come into it",
  work_height="a fan blade turned round to her chest at the open inlet of a narrowbody's engine, the nacelle hanging low enough under the wing that the fan centreline sits at chest height off the hangar floor, standing square to it with her back straight, the fan pulled round by hand between blades so the next one comes up to the same height, and she never stoops to the bottom of the inlet and never works off a stand",
  payoff="the camera eases back only as far as the whole fan face, every blade round the ring now carrying a dressed leading edge and the mat and tooling already lifted clear of an empty inlet, then keeps widening until the engine stands cowled under the wing of a complete airliner with the crew closing up the second one — far more of the check done than the few blades she was working; the ring of bright edges has to land while the inlet still fills the frame, because the stripes stop reading the moment the shot is wider than the engine",
  banned="no video borescope or its reel, no compressor-wash cart or its hose, no torque wrench, and NO STEEL TOOL OF ANY KIND — no file, no scraper, nothing ferrous anywhere near the blade; no rotating beacon and nobody at the controls; this is the blending stage and nothing from the inspection or the button-up exists",
  place="a maintenance hangar at night: a huge hollow echo off the roof, a ground power unit droning outside the doors, an air line hissing and a tug crossing the apron, a step ladder foot scraping on concrete, a tannoy call bouncing off the roof with not one word intelligible, and the distant overlapping talk of the crew on the other engine with nothing ever clear",
  grime="the dirt is engine dirt and it is PLACED, not general: black-grey oily soot off the inlet smeared over the blue nitrile — worked into the creases across both sets of gloved knuckles, heaviest on the pads of the right thumb and forefinger where they pinch the block, a wide dull smear across the heel and base of the left glove where the palm has been pressed flat on the blade face — a dirty rim where each cuff ends, and a darker band along the inside of both bare forearms where she leans on the inlet lip; the backs of the gloves stay comparatively clean, everything above the elbow is clean, and there is nothing on her face — an engine bay is oily rather than dusty, so the marks are greasy and sit exactly where metal and oil have actually been touched",
  note="Grade B. ⚠ THE CHANGE IS A STRIPE, NOT A FIELD — one bright band per blade on the OUTER span, so it only reads if the fan fills the frame and a single hard source rakes down the inlet; keep the blade faces dark and let the dressed edges carry the light, and land the reveal before the shot widens past the engine. ⚠ Satin, not mirror: a rubberised block leaves clean bare metal, brighter than the sooty blade but never chrome — a mirror finish is the tell that nobody has done one. ⚠ Uncertainty stated rather than invented: on-wing leading-edge blending is genuinely routine and the spanwise-only rule is solid trade knowledge, but the exact abrasive an operator reaches for varies by engine type and by what that type's manual calls out — a rubberised silicon-carbide block is the common one for dressing and polishing a fan blade edge, while the metal on a deeper nick is usually taken down first with a fine-cut file or an abrasive stone; if a specific engine is ever named in a scene, read that type's manual rather than trusting this line. ⚠ This must read as a NARROWBODY fan of solid titanium blades — a widebody's fan centre is head height and needs a platform, and composite blades with a metal leading-edge sheath are a different repair with much tighter limits. ⚠ Do not let a steel tool read as being dragged along the blade — ferrous contamination on titanium is a real concern in the trade and a file in shot invites the wrong reading. ⚠ FOD discipline is what sells the clip to anyone who has done the job: hair up, nothing in a top pocket, a mat under the inlet, every crumb landing on it — and the mat and the debris are GONE before any wide shot of a closed-up engine. ⚠ GLOVES AND GRIME CANNOT BOTH BE SKIN-DEEP: with nitrile on, the soot lives on the gloves and on the bare forearms above the cuff, never in her knuckle creases or under her nails — if the skin grime is wanted instead, the gloves come out of ppe. ⚠ Her left hand steadies the blade and takes the push of the stroke; the fan turns easily by hand but it does not spin on its own in a closed hangar, so never stage it as though she is holding back a windmilling fan. ⚠ Nothing in shot may suggest a live engine — an inlet is only entered with the engine tagged out and the aircraft chocked.",
  mechanics='contact, gesture',
  )

J(key="machinery-align", family='technical', grade='A',
  trade="hand-scraping a machine slide back into flatness",
  job_context="a millwright brought into a factory for a planned shutdown to rebuild a worn machine slide, because the machine had drifted out of alignment and was marking every part it made; the cast-iron saddle is off the machine and up on the bench to be scraped true before the whole thing goes back together",
  tool_name="A CARBIDE-TIPPED HAND SCRAPER, WORKED WITH BOTH HANDS",
  tool_geometry="a straight flat steel bar as long as her forearm from elbow to fingertip and a little wider than two fingers, hollowed slightly along its underside so only the working end rides the metal, with a small square carbide tip brazed into that end — its end face standing a few degrees PAST square to the underside, a slight negative rake, and ground with a barely-visible curve across its width so the corners cannot dig — lapped on diamond until the edge catches the light as one hard bright line; a fat turned wooden mushroom handle on the other end sitting in her palm; the bar itself is dull grey and blue-stained along its length from the work. NOT a paint scraper, NOT a wood chisel, NOT a card scraper: LONG FLAT STEEL BAR, FAT WOODEN MUSHROOM HANDLE, TINY SQUARE CARBIDE TIP.",
  technique="Real hand-scraping practice. The face is PRINTED first — engineer's blue spread in a thin even film on a master straight edge and the straight edge rubbed across the casting, so the blue transfers only to the HIGH spots and the clip opens on a face already carrying its print. She scrapes ONLY where the blue sits and nowhere else: taking the whole face down makes it lower, not flatter, and chasing the blue across an untouched surface is the error every beginner makes. The stroke is short, about the width of two fingers, driven forward with the blade nosed down a few degrees and lifted clear at the end, cutting a couple of tenths of a thousandth at a time. Each pass crosses the last at roughly a right angle, which is what makes the flake pattern read and what stops the tip tracking in its own groove. The carbide is honed on a diamond lap constantly, because a dull tip tears the iron and leaves a torn grey smear instead of a clean bright flake; the tip is not a knife — its end face stands a few degrees past square to the underside so it cuts cast iron instead of digging, with a faint curve across its width so the corners cannot catch. ONE PRINT IS ONE PASS: when the last blue island has been cut away the pass is over, and in the real job the face is then wiped, the straight edge re-blued and the whole surface printed again, finer each time — it is that repeated printing, not one long session of scraping, that eventually breaks three big islands into hundreds of small even points. NONE OF THE RE-PRINTING HAPPENS ON CAMERA: this clip is one print cycle and one motion, scraping only, and the straight edge and the tin of blue sit untouched on the bench throughout. The result is counted rather than eyed — a small window laid on the face and the points inside it counted, twenty to forty to the square inch for a good bearing surface, and the hollows between those points are what hold the oil once the machine runs again.",
  grip="her right hand wraps the wooden mushroom handle at the far end with the butt of it pressed into her hip so her body drives the stroke rather than her arm, and her LEFT HAND IS CLAMPED DOWN ON TOP OF THE BAR a hand's width behind the carbide tip — palm flat on the steel, four fingers curled over the far edge and the THUMB HOOKED OVER THE NEAR EDGE, the whole hand pressing straight down; nothing of either hand goes under the bar, because the underside is what rides the casting. Both hands are on the scraper in every frame, and the highlight running down the bar breaks where each finger crosses it.",
  single_motion="she drives the scraper forward in one short two-handed push and lifts it clear at the end of the stroke, cut after cut across the blued face, each set of flakes crossing the last at a right angle",
  first="a dull grey cast-iron face carrying its print — three or four big dark blue islands where the surface stands high, and wide bare grey hollows between them with no blue on them at all",
  final="an even silver frosted face, covered edge to edge in a regular pattern of small crossing crescent flakes, every flake a bright freshly-cut facet throwing back the raking light — the big dark blue islands entirely cut away, blue surviving only as a few traces trapped in the deepest hollows near the edges, the whole face flipped from dull grey-and-blue to bright crosshatched silver.",
  byproduct="cast iron does not peel, it breaks — the carbide throws off tiny brittle grey crumbs of iron and a fine grey powder ahead of and beside the blade, a chip at a time and never a curl, each crumb dull grey with one bright fleck where it fractured; they gather in a soft grey line along the far edge of the casting and drift onto the bench, building a small grey pile flecked blue with the print that came away with them, and it stays there.",
  ppe="clear safety glasses; hands bare, because the depth of the cut is read through the blade and no fitter scrapes in gloves",
  work_height="the casting set down on three blocks on a heavy bench and chocked against a bench stop so it cannot walk under the push, its scraped face at HIP-TO-WAIST height, roughly 95 cm off the floor and no higher — the handle is butted into her hip, so the scraper has to run level out of her hip and across the face; she stands square behind it, feet split one in front of the other, back straight with the whole torso leaning IN behind the tool so the push comes from her legs and hips rather than her arms, head up and looking down the length of the blade at the print, never stooped or crouching over the casting.",
  payoff="the camera eases back to reveal the whole machine rebuilt and standing complete on the shop floor behind her — the slide back in, every cover and guard on, hoses coiled and the machine clean and standing ready at the end of the shutdown — the entire machine finished rather than the one casting she had on the bench, far more of the job done than the face she was working.",
  banned="no dial indicator, no shim packs, no torque wrench — this is the scraping stage and nothing from the refit exists yet; and the tool is NEVER a paint scraper, a wood chisel, a cabinet card scraper or a powered Biax.",
  place="a factory maintenance bay during a planned shutdown: the plant unnaturally quiet with one line still running somewhere beyond the wall, a compressor cycling on and off, an overhead crane travelling with its warning bell, the hum of high-bay lights, and two fitters talking somewhere down the shop with no word ever clear",
  grime="black gear oil is worked into the creases of her knuckles and sits dark under her nails from stripping the machine down, with one broad dulled smear across the back of her left hand and up the inside of that forearm where she reached in past the ways; her fingertips and the ball of her right thumb are stained blue from feeling the print, and a blue thumbprint sits on the edge of the casting where she last turned it; grey cast-iron dust has settled in the fine hairs of both forearms and greys the oil rather than covering it; her palms are clean and shiny where the handle rides, and all of it stops at mid-forearm — above that her skin is ordinary",
  note="Grade B, and the risk is the TOOL, not the job. Nobody has rendered a hand scraper on H3 and the model's prior for \"scraper\" is a paint scraper or a wood chisel, so tool_geometry must lead with LONG FLAT STEEL BAR, FAT WOODEN MUSHROOM HANDLE, TINY SQUARE CARBIDE TIP — the same fix door-sand needed after Bob read a random-orbital sander as a stone grinder. ⚠ The flake pattern is fine detail: shoot close with the light raking along the face, or blue-to-frost is the only part of the change that survives. ⚠ Do NOT \"correct\" this back to a dial indicator and shims, which is what factory alignment looks like in real life — a needle swinging and settling is not a visible change and it fails law 3, which is exactly why the scraping stage was chosen and why the gauges are in banned. ⚠ Honest caveat: many shops now scrape with a powered Biax, and a millwright would recognise either; the hand tool is chosen because it is two-handed, quiet and reads as craft, not because the power tool is wrong.",
  mechanics='contact, gesture',
  )

J(key="hvac-braze", family='technical', grade='A',
  trade="brazing a refrigeration line set",
  job_context="a refrigeration engineer paid to install the cold room for a new restaurant kitchen, brazing the copper line set that carries the refrigerant between the evaporator inside the cold room and the condensing unit out in the plant room, because the whole system is one sealed circuit and every joint has to stay gas-tight for the life of it",
  tool_name="AN AIR-ACETYLENE TORCH WITH A SWIRL TIP, AND A STICK OF 15% SILVER BRAZING ROD",
  tool_geometry="a slim chrome-and-brass handle about the length of her hand with a knurled needle valve at its base, a short curved neck and a fluted brass swirl tip at the end burning a broad roaring blue cone that swirls on itself, bushy-edged rather than needle-pointed; a single red hose runs back off the rack to a SINGLE-GAUGE regulator on a squat acetylene cylinder standing upright on a two-wheeled trolley. Alongside it, chained upright, a taller slim nitrogen cylinder carries a TALL TWO-GAUGE REGULATOR WITH A CLEAR FLOWMETER TUBE AND A FLOATING BALL RIDING LOW IN IT, and a thin purge hose runs from that flowmeter to a brazing tee in the pipework and is clipped clear of the joint she is heating — the nitrogen hose goes to the PIPE and never to the torch, and only the red fuel hose reaches her hand; the rod is a straight dull grey stick about half a metre long and barely thicker than a matchstick, slightly flattened, its last inch bent into a shallow hook",
  technique="Real refrigeration brazing practice, and it is NOT soldering. Dry nitrogen trickles through the pipe the whole time she works — a bare few cubic feet an hour, in at a tee and out of the open end of the run — because copper brazed in still air grows black flake oxide on the INSIDE, and those flakes travel with the refrigerant, block the metering device and kill the compressor. Skipping the purge is the mistake that separates a refrigeration engineer from someone who has only ever soldered a water pipe. Copper into copper with a phos-copper rod needs NO FLUX AT ALL — the phosphorus in the rod is the flux — and stray flux inside a sealed system is contamination, so there is no flux tin and no flux brush anywhere on this job. She heats the FITTING and the tube, never the rod, holding the tip of the blue cone about a rod's width off the metal and working it round and round the socket until the copper comes up to a dull cherry red. Only then does the rod touch, on the far side of the joint from the flame, and the alloy is drawn down into the socket by capillary action. The alloy chases the heat, so she leads it round the collar with the flame rather than trying to push it. The amateur error is melting the rod in the flame and dripping it on, which leaves a lumpy bead sitting on the outside with nothing drawn into the joint at all. A flame pad hangs behind the joint, because the wall behind it is the thing that actually catches fire.",
  grip="her right hand wraps the torch handle with the thumb resting on the knurled valve wheel and the flame pointed away from her body down the line; her left holds the brazing rod between the thumb and first two fingers about a hand back from the tip, the last inch bent into a shallow hook so she can lay it into the collar without looking — both hands clearly separated either side of the joint, four fingers and the opposed thumb silhouetted against the glowing copper",
  single_motion="she works the roaring blue cone round the socket until the copper glows dull cherry red and feeds the rod in behind it, the silver drawing itself right round the collar, joint after joint along the run",
  first="a bright bare copper line set slipped together but unjoined, one uniform salmon-pink the whole length of the rack, not a fillet and not a mark of heat colour anywhere on it, every socket still raw and unringed, nothing yet holding the run to itself",
  final="every socket ringed with a dull grey fillet of frozen alloy and a wide band of dark scale bloomed into the copper either side of it — near-black at the joint, softening out through peacock blue and rose into the raw salmon of the untouched run — the whole line reading as one solid brazed circuit",
  byproduct="a drop of surplus alloy runs to the underside of the joint and freezes there as a small bright tear, and fine black scale flakes off the heated copper and drifts down onto the rack and the concrete below, building a dark scatter that stays",
  ppe="light-tinted brazing glasses — a pale green shade, not a welding helmet, so her face stays readable — and one heavy leather glove with a gauntlet cuff on her torch hand, her rod hand bare",
  work_height="a horizontal line run on a wall rack between her chest and her shoulders, the pipe standing proud of the rack on its brackets so she can carry the flame right round the back of each socket, standing square to it with her back straight, her hair tied back off her face because the heat rises past her, and the flame pointed away from her along the pipe. ⚠ the same joints down at the condensing unit are at ankle height and fail law 4 — shoot the wall-rack run and nothing lower",
  payoff="the camera eases back to reveal the whole line set finished the full length of the plant-room wall and out through the louvre to the condensing unit — every joint ringed silver and heat-banded, every bracket fixed, far more of the system complete than the one collar she was working, the whole installation rather than the single joint",
  banned="no vacuum pump and no micron gauge, no black foam pipe insulation, no refrigerant cylinder or gauge manifold — all three belong to later stages of the same job; the only cylinders in shot are the acetylene bottle on the trolley and the nitrogen bottle feeding the purge",
  place="a restaurant plant room behind the kitchen, a wheeled fire extinguisher standing by the trolley because this is hot work in an occupied building: the roar of the torch over a constant deep hum from an existing condensing unit, a compressor kicking in and out, an extract fan running somewhere above the ceiling, condensate ticking into a tray, and the muffled overlapping voices of a kitchen through the wall with no word ever clear",
  grime="refrigeration brazing dirt is black, sooty and PLACED, and on a first fix it is oxide scale far more than oil. Her bare rod hand carries it worst — black copper scale ground into the creases of the palm and the knuckle folds, a smear across the first two knuckles where she has steadied hot copper, dark rims under every nail and a thin dark line down each cuticle, with older dark oil from the van and the existing plant worked in underneath it. The back of that same hand is greyed where she has wiped it down her thigh. On the gloved arm the dirt only starts above the gauntlet cuff: a clean band of skin at the wrist where the leather has sat, dusty grey forearm above it. One dark streak crosses her cheekbone where she has pushed her hair back with the back of a wrist. The plant room is hot and the torch is hotter, so sweat runs at her temples and down her neck and breaks the dust film into tracks. Her chest and shoulders carry only a light dusting of black flake fallen from the joints above her — never the worked-in dirt of her hands.",
  note="Grade B. ⚠ THE NITROGEN PURGE IS THE WHOLE TELL: a brazing clip with no nitrogen bottle and no thin purge hose teed into the line reads as a plumber soldering a water pipe to anyone in the trade — show the bottle, the TWO-GAUGE REGULATOR WITH ITS FLOWMETER BALL, and the hose. A nitrogen cylinder sits at over two thousand psi; a hose taped straight onto it is the howler that kills the shot for anyone in the trade. ⚠ Do NOT let this render as pipe-solder. Brazing runs roughly three times the temperature of soldering — the alloy flows at 1300°F against a solder's 400°F — the copper must visibly GLOW dull cherry red before the rod goes in, and the finished joint carries a wide band of dark scale rather than the clean rose bloom of a soldered joint; if the copper never glows, it is the wrong job. ⚠ COLOUR, corrected: copper held at brazing heat goes BLACK, not rainbow. Plum-violet-straw-rose is the temper sequence of STEEL. The joint is near-black cupric scale with an iridescent blue-rose fringe at the cool edge, and the fillet itself is DULL GREY — BCuP-5 is 80% copper and the phosphorus leaves a dark residue, so nothing here is bright silver. The big change is salmon against near-black, which is a stronger read than the pastel version, not a weaker one. ⚠ TOOL, stated honestly: an air-acetylene torch with a swirl tip is right for this whole job — a cold-room line set runs 3/8\" to 1-1/8\" and TurboTorch's own table rates a single A-11 tip to silver-braze 7/8\" to 1-5/8\". Oxy-acetylene is for heavy-wall and large-diameter work, and it is TWO hoses, two regulators and two bottles. Pick one deliberately and never render a mixture of the two — which means the acetylene regulator must be SINGLE-gauge, because a bottle with two gauges on it is the oxy-acetylene silhouette. The second cylinder in shot is nitrogen and its hose must be seen going to the pipework, never to the torch. ⚠ PPE: one glove on the torch hand with the rod hand bare is genuine trade practice, the same shape as forge-hammer, and it is what makes the hand grime visible at all; keep that bare hand beside or above the joint, never under it, because surplus alloy runs to the underside. If the kit has to read fully correct instead, glove both hands and move the grime up onto the forearms. The glasses must stay a LIGHT tint — brazing has no arc, so no helmet is needed, and an auto-darkening helmet would hide her face for the entire clip, which is what dropped mig-weld to grade C. ⚠ AIRFLOW TESTING WAS CONSIDERED AND REJECTED as the other half of this brief: a capture hood at a ceiling diffuser has no visible state change — the result is a number on a screen — and it puts her under the ceiling with her head tipped back, failing laws 2, 3 and 4. Brazing is the standing, high-contrast half of the trade.",
  mechanics='contact, gesture',
  )

J(key="powerline-splice", family='technical', grade='A',
  trade="splicing high-voltage overhead line conductor",
  job_context="a transmission line crew paid to string a new section of high-voltage overhead line across farmland, joining the end of one conductor drum to the start of the next where the reel ran out, so the pull can carry on to the next tower",
  tool_name="A 60-TON HYDRAULIC COMPRESSION PRESS WITH HEXAGONAL DIES",
  tool_geometry="a squat steel head about the size of a loaf of bread, a thick C with a swinging latch that shuts across its open throat; two half-moon die blocks sit inside it, one seated in the ram below and one under the cap above, each stamped with its die index number; a black rubber hydraulic hose runs from the back of the head down to a foot pump on the ground, an oblong lifting ring is welded on top, and the whole head hangs on a yellow nylon sling off the boom of the line truck at her chest because it is far too heavy to hold up unsupported",
  technique="Real transmission splicing practice. The steel inner sleeve over the two conductor cores is already compressed and buried inside — it was struck from its centre stop outward — so this clip is the outer aluminium sleeve only. The insertion depth was measured off the centre of the joint and marked with a permanent marker or tape, NEVER scored with a knife, because a knife nick in an aluminium strand is exactly where the conductor breaks two winters later. The aluminium was wire-brushed bright before the sleeve went on, and the joint compound is injected through the filler hole afterwards until it shows at both ends and plugged, so what squeezes out at the mouth is compound that was already sealed inside, not grease she spread on. The conductor has to enter dead straight AND stay supported straight out for several metres either side, or the sleeve bows as it grows. She reads the die index stamped on the sleeve and runs the dies that carry the same number. The rule that governs the whole clip: she starts at the START CRIMP knurl nearest the CENTRE of the sleeve and works outward to the end, never back from the end toward the centre, because each crimp extrudes metal ahead of itself and the sleeve gets longer as it goes — working outward lets that growth run off the open end instead of piling up and bowing the joint. Each crimp OVERLAPS the last by about a quarter of a die bite so no uncompressed band is left between them, and she holds pressure until the two die halves close metal to metal; releasing at the gauge number instead leaves an undersized crimp that pulls out under tension. The centre band of the sleeve, sitting over the steel, is deliberately never struck at all.",
  grip="both hands set the press before every squeeze — her left palm under the head taking its weight off the sling so it sits square to the sleeve, her right hand swinging the latch shut across the throat — and then both come away CLEAR of the dies before any pressure goes on, her left dropping to the conductor beyond the sleeve and her right resting on the sling above the head, all eight fingers dark and silhouetted against the bright aluminium; her right boot rests flat on the pump pedal on the ground and presses it down through every crimp",
  single_motion="she closes the head over the next crimp mark along the sleeve and squeezes it home until the dies meet, striking one hexagon after another out toward the end",
  first="a plain round aluminium splice sleeve over the joined conductor ends, smooth and factory-bright and perfectly cylindrical, the crimp marks along it still unstruck and the start knurls showing either side of the bare centre band, the stranded conductor running away out of both sides",
  final="the sleeve struck into a continuous chain of hexagonal flats running from the middle of the sleeve out to one end, wider across the corners and visibly longer than that half started, the round tube gone completely on the worked side — while the far half beyond the untouched centre band is still smooth and factory-round, waiting for the second pass — and grey compound standing proud at the mouth she has worked toward",
  byproduct="grey zinc-loaded compound squeezes out of the mouth of the sleeve at every crimp and drops onto the splicing stand and the grass beneath it, and a thin bright fin of aluminium flash stands up along the die parting line where the halves met — both are still there because the joint is not finished; the flash only gets filed off with a file or emery cloth once the last crimp is struck, never during",
  ppe="a white hard hat with the chinstrap done up, clear safety glasses, and a long-sleeved flame-resistant work shirt with the sleeves down; her leather rigger gloves are pushed through her belt and her hands are bare for the splice, because the die has to be felt onto the mark — the section is dead, bonded and earthed at the work site as well as at both ends, which is what makes splicing it bare-handed on the ground ordinary rather than reckless",
  work_height="the conductor carried on splicing stands at her waist and the press hanging on its sling at her chest, standing square to it, never crouching to the ground; several metres of conductor run out straight and supported on either side of the joint so its weight cannot hang off the end of the sleeve while she compresses",
  payoff="the camera eases back to reveal the whole span pulled up and strung, the conductor running away in one long clean curve from tower to tower across the field with every joint made along it, far more of the line finished than the single splice she was working",
  banned="no armour rods or suspension clamps, no sag board or dynamometer, no hot stick or rubber insulating gloves — this is the splicing stage and nothing later exists",
  place="open farmland under the line: the tensioner engine running steadily a field away, conductor whining over the travellers on the tower above, wind humming through the strung wires, a pickup idling with its beacon turning, a handheld radio squawking in short clipped bursts that are never intelligible, and the distant overlapping voices of the crew down the pull with no word ever clear",
  grime="the inhibitor is a stiff grey-black zinc grease and it lands exactly where a lineman carries it: worked deep into the creases of both palms and the webs between her fingers, a hard black rim under every nail and along the cuticles, dark smears across the knuckles of her right hand where she wipes the excess off the sleeve, and two or three finger-length streaks up the inside of her left forearm where the sleeve has rested against it. Fine grey aluminium dust off the wire brush greys the skin between the smears and a thin sheen of hydraulic oil sits on the fingers that handled the hose coupler. It reads glossy rather than dusty because it is grease, and it stops at the wrists and the elbow — her upper arms, her neck and her face stay clean.",
  note="Grade B. ⚠ The change is FORM not colour — a smooth round tube becoming a chain of hexagons — so rake the light along the sleeve and let the flats catch it; lit flat this reads as nothing happening. ⚠ The model will want to put this up a pole or in a bucket: the scene must state the conductor is laid on splicing stands on the ground and the section is dead and earthed, or the bare hands read as reckless rather than ordinary. ⚠⚠ ONE CLIP IS HALF A SLEEVE. Centre-out means a single continuous take can only strike from the middle to ONE end — the far half stays round. And the centre band over the steel is never struck at all, so a fully-hexagonal sleeve is a shape this hardware never takes, even when finished. Never write the payoff as 'the whole sleeve'. ⭐ SOURCING CORRECTED: the two quoted lines are verbatim, but they come from the Hubbell FTR/FTA sheet (TD_05_108E), which is a ONE-PIECE, FACTORY-INHIBITOR-FILLED, CENTRE-BARRIER DISTRIBUTION splice — not the two-piece steel-plus-aluminium transmission joint in this scene. The transmission source is AFL INS-ACA100 (Compression Joints on Extra High Strength ACSR), which independently confirms centre-outward and adds four things this entry had wrong or missing: compressions OVERLAP by ~1/4 die bite (not butted), 'Complete die closure is required for each compression' (the entry got this one right), 'The center portion of the joint is not compressed', and 'Remove flash, if present, with file or emery cloth.' ⚠ Compound is INJECTED through a filler hole and sealed with a driven plug — brushing through the compound is a real aluminium practice but it belongs to bolted and distribution connectors, not this joint. ⚠ SAFETY: no thumb over the die cap and no hand under the head while pressure is on — set, latch, hands clear, then pump. A 60-ton press closing on a thumb is the one thing a lineman will laugh at. ⚠ NOT CERTAIN, size judgement not knowledge gap: 60-ton is the transmission tool and it genuinely is too heavy to hold, which is WHY it hangs on its sling; the same splice on distribution conductor is a hand-carried 12-ton tool. If the render fights the sling, drop to the smaller hand-held size rather than letting a 60-ton press hover. ⚠ The foot pump is the least standard object here — it exists, but the usual rig is a hand pump or engine-driven pump worked by a second hand. It earns its place by freeing both her hands; if the render fights the pedal, put a second lineman on a hand pump rather than losing the pump.",
  mechanics='contact, gesture',
  )

J(key="loco-inspect", family='technical', grade='A',
  trade="greasing the lubrication points on a freight locomotive",
  job_context="a depot fitter paid to carry out the scheduled examination on a freight locomotive between turns, working the lubrication schedule down both bogies before the loco goes back into traffic that night",
  tool_name="A LEVER-ACTION GREASE GUN WITH A FLEXIBLE HOSE AND A FOUR-JAW COUPLER",
  tool_geometry="a heavy steel cartridge barrel about a forearm long and a hand-span around, dull grey and slick with grease, with a long steel lever handle folded down its side and a knurled head at the top; a black rubber-covered flexible hose about a hand and a half long comes off the head and ends in a small four-jaw hydraulic coupler, and it is that coupler, not a pointed nozzle, that tells the tool apart from a mastic gun",
  technique="Real depot lubrication practice. Every grease nipple is wiped clean with a rag before the coupler goes near it, because the grit sitting on the nipple head is exactly what the gun then injects straight into the joint. The four-jaw coupler is pushed squarely down onto the nipple until the jaws bite — pushed on at an angle it leaks round the head and the grease ends up on the floor instead of in the joint — and once it has bitten it holds itself on, so her hand comes off it and goes onto the gun before she pumps. She works the lever in slow full strokes and watches the JOINT rather than counting strokes: these are pin-and-bush points, so the point is done when the old dark grease is driven out at the joint face and clean grease follows it through, and not before. She stops the moment clean grease shows, because everything after that lands on the floor and enough of it will push the dirt seal or the rubber boot off a bushed joint, which then runs dry and dirty for the rest of its life. Neither hand is ever at the coupler while she is pumping — a lever gun makes several thousand psi and grease at that pressure goes straight through skin. The coupler comes off with a rock and a twist, never a straight pull. A gun that will not pump has an air lock in the barrel and needs bleeding at the head — pumping harder is the amateur answer and achieves nothing — and a nipple that takes nothing at all is changed for a new one rather than forced, and if the fresh nipple still takes nothing the joint itself is seized and gets written on the card.",
  grip="her left hand sets the flexible hose and pushes the four-jaw coupler squarely down onto the nipple until the jaws bite and hold on their own, and it is then released — a four-jaw coupler stays put by itself, which is the whole reason it is on the gun — so that BOTH hands are on the gun for the pumping, her left wrapped round the greasy steel barrel and her right driving the lever through its full stroke into her palm; four greasy fingers and the opposed thumb are silhouetted against the dull grey barrel, and neither hand ever goes back to the coupler while there is pressure in the hose",
  single_motion="she works the grease gun lever in slow full strokes with both hands on the gun, the coupler seated and holding itself on the nipple, until fresh grease purges out at the joint, point after point down the bogie",
  first="a run of lubrication points down the bogie standing dry and ungreased, the nipple heads bare dark steel with nothing tan anywhere on the frame, the joint faces dull oily grey-black, not a wet highlight or a pale collar anywhere along the row",
  final="a clean tan collar of fresh grease standing proud at every joint down the whole run, each nipple head showing bright metal under a tan smear where the coupler pulled off, the old black grease driven out and hanging or dropped below, the row of points reading wet and pale against the dark steel",
  byproduct="the old grease purges out of each joint in a thick black worm that sags, breaks off under its own weight and drops onto the concrete shed floor at the rail edge and down into the inspection pit below, building a scatter of dark blobs that stay, and a tan smear is left ringing every nipple where the coupler pulled off",
  ppe="an unfastened orange hi-vis vest worn open over the bralette — on a depot the hi-vis is the one thing that is never off, and a fitter without it reads wrong instantly — clear safety glasses and heavy steel-toe boots; hands bare and black to the wrist, which is a deliberate choice for the grease and not an accuracy claim, since most depots would have her in nitrile gloves for the used grease and the metal in it, the loco being stabled and dead with nothing turning anywhere near her",
  work_height="the brake-rigging hanger pins, the slack adjuster and the traction-link and damper pins along the TOP edge of the bogie frame, with the underframe points on the solebar just above them, the whole row standing between her waist and her chest while she stands square to the loco on the concrete shed floor, back straight, head up, leaning in from the shoulders only, never crouching down to the axlebox points and never reaching in under the loco — the low points at wheel height are simply not part of this run, and there is no raised side platform anywhere in shot, because standing on one would put her boots level with the bogie frame and drop the whole row to her ankles",
  payoff="the camera eases back only as far as the far end of the bogie with the loco's flank standing behind it, revealing the whole run finished — every point down the frame carrying its tan collar, far more of them than the two or three she was working, with the black purge worms scattered on the concrete beneath the row — and never further out than that, because at any greater distance a greased locomotive and an ungreased one look identical and a wide shot of the whole loco proves nothing",
  banned="no fuelling hose, no new brake blocks, no sand filler hose, no air filter panels — this is the lubrication stage of the exam and nothing else on the card exists yet",
  place="a locomotive maintenance shed: a huge hard steel echo over everything, a diesel idling at the far end of the shed in a deep uneven rumble, an air compressor loading and unloading, brake air letting go in a sharp hiss, an impact wrench in short bursts, wagons buffering up somewhere out in the yard, a tannoy announcement too far off to make out, and the overlapping murmur of fitters two roads away with no word ever clear",
  grime="grease is only where a greaser's grease actually lands. the pads of her right thumb and first two fingers are black where they grip the lever, the backs of both hands and the ridge of every knuckle are smeared where they have pushed past rigging, and there is a hard black line under every fingernail and worked into the creases of her fingerprints that has clearly been there for days. one broad wet smear of fresh dark grease runs along the outside edge of her left forearm where it has been resting against the bogie frame, and a single dark thumbprint sits high on one cheek where she pushed her hair back. everything else is only fine rust-brown brake dust — her upper arms, her shoulders and the rest of her face are otherwise clean, and her top carries two or three dark finger-wipes at the hip where she wipes her hand and nothing more. the fresh grease sits wet and shining on top of the skin while the old ground-in grime is dull and lives down in the creases: two different ages of dirt, never one even coating",
  note="Grade B. ⚠ THE TOOL TRAP: a lever grease gun is a barrel with a lever and a nozzle, which is also a mastic gun — lead the geometry with the FLEXIBLE HOSE and the FOUR-JAW COUPLER on the end of it or it renders as a caulking gun and the whole clip is wrong. ⚠ It is a TWO-HANDED tool, but not the way it first reads: the coupler is seated and RELEASED, because a four-jaw coupler self-retains, and only then do both hands go to the gun — one on the barrel, one on the lever. A lever gun cannot be driven one-handed, and a bare thumb held at the coupler under several thousand psi is how grease injection injuries happen, so the hands come off the coupler before the first stroke. ⚠ WORK HEIGHT, corrected: a raised side platform makes this WORSE, not better — it sits at solebar height and would put her boots level with the bogie frame and the points at her ankles. On the shed floor the top of the bogie frame is already at waist-to-chest, so she stands on the floor and the run is restricted to the upper points (rigging hanger pins, slack adjuster, traction and damper links, solebar points). Say chest, not shoulder: shoulder height belongs to the loco body, not the bogie. The pit is the only other way to gain height and it is worse — points overhead, purge dripping into her face, camera tipped up. ⚠ LAW 2: the opening state must NOT be crusted, hardened and rust-weeping. Degraded-to-clean is what killed H3_RUSTSTRIP_0042 and H3_STRIMMER_0045 — the model renders the tidy version and the change dies at frame 1. The change here is ADDITIVE and survives: bare dark nipple to tan collar, plus the black purge worm. ⚠ PPE: no hi-vis is the howler a rail fitter spots before anything else — a depot is one of the few places it is genuinely mandatory and orange is the most recognisable thing about the trade. An open hi-vis vest over the bralette is the minimum. Ask whether a rail depot suits this format at all. ⚠ HONEST UNCERTAINTIES, stated rather than invented: which points sit on the exam card and what colour the grease is both vary by loco class and by depot — tan EP2 is specified because tan against black reads on camera, not because it is the only correct answer, and a moly-fortified spec would be near-black and would kill the shot — so keep the frame on the gun, the nipple and the purge and off any one class's rigging. ⚠ Depot protection (not-to-be-moved board, keys secured) is real practice but NO_TEXT bans the lettering, so it is either a plain red board on the handrail or it is left out. ⚠ Purge-to-clean is correct for PIN AND BUSH points only; a genuinely sealed bearing takes a measured shot off the card and is not purged — do not write the sealed-bearing reason onto a rigging pin. The change is real but small, so shoot a tight run of three to five points, keep the black purge worm in frame because that is the moment that proves the job was done, and never pull back past the end of the bogie. ⭐ Chosen over needle-scaling a loco frame, which is the bigger colour change but mandates a face shield — the same reason blade-grind and mig-weld were dropped.",
  mechanics='contact, gesture',
  )

J(key="survey-total-station", family='technical', grade='A',
  trade="setting out a building grid with a robotic total station and prism pole",
  job_context="a setting-out engineer paid to mark every column position, wall line and gridline for the ground floor of a new build onto the concrete blinding, poured and gone off earlier in the week, because the steel fixers and the shuttering gang start on it on Monday morning and nothing can be built until the grid is on the ground",
  tool_name="A 360-DEGREE PRISM ON A TWO-METRE SURVEY POLE, WORKED OFF A ROBOTIC TOTAL STATION",
  tool_geometry="a fist-sized cluster of six glass corner-cube prisms in a slim machined collar, the mirrored facets throwing the light back in hard glints, screwed onto the head of a slim carbon-fibre pole two metres tall — a good head clear above her hard hat — the pole banded red and white down its length and finishing in a hardened steel point; a rugged handheld controller the size of a small tablet, yellow-and-black with a rubber keypad below a bright screen, clamped to the pole at her chest on a folding bracket with a stubby radio aerial off its top; a small round spirit bubble in its own housing just below the bracket; and thirty to fifty metres back down the slab, small in frame and sharp against the hoarding, the total station itself on a yellow tripod with its telescope turned to follow her",
  technique="Real setting-out practice. She works off a robotic total station set up thirty to fifty metres back on a known control station and oriented onto a second known point; she shoots that backsight and checks it reads its published coordinate before a single mark goes down, and closes back onto it at the end of the day — that check is the only thing that makes the rest of the day defensible. The instrument locks onto the prism and turns to track her as she walks. The stakeout screen brings her onto the design position with an arrow and a distance counting down; she sets the steel tip into that spot, keeps the tip absolutely still and brings the TOP of the pole over until the bubble sits dead centre, because shifting the tip starts the search again. She keeps the prism turned square to the instrument and her own body out of the sight line, lets the shot settle rather than snatching it, and never leans her weight on the pole. ⚠ The amateur error is watching the SCREEN instead of the BUBBLE: the numbers settle whether the pole is plumb or not, and one degree of lean on a two-metre pole is thirty-five millimetres out on the ground. The two that cost real money are typed in once at the start of the day and never warn her again — the TARGET HEIGHT, which puts every level she sets out by exactly that much, and the PRISM CONSTANT, which puts every distance out by exactly that much along the line of sight. And the instrument will happily steal its lock off a passing hi-vis strip or a wagon's reflector and hand her a position that is precisely, confidently wrong, so after anything crosses the line between them she checks it is still on her prism before she marks.",
  grip="her LEFT hand closes round the pole at chest height just under the controller bracket with the thumb hooked over the top of the bracket and it never leaves the shaft; her right hand carries the marker can low and inverted, nozzle down, index finger over the tip and her right thumb reaching across to the keypad — the pole is in her left hand in every single frame, four fingers and the opposed thumb silhouetted against the banded red-and-white shaft",
  single_motion="she stands the pole plumb on the next design position until the bubble sits dead centre and lays a hard orange cross at its tip, point after point down the gridline",
  first="the bare grey concrete blinding of the gridline she is walking, running away from her dead flat and clean — no cross, no arrow, no figure anywhere ahead of her tip, the whole strip in front of her nothing but plain concrete",
  final="a dead straight run of hard fluorescent orange crosses and gridline arrows marching the length of the slab with a reference sprayed beside every one, unmissable orange on flat grey",
  byproduct="a fine orange mist blows off each mark and settles on the grey concrete as a smear pulled to one side by the wind rather than a clean ring, and onto the toecaps of her boots, freckling the slab in a widening trail behind her that stays",
  ppe="a white hard hat with the chin strap done up, an orange hi-vis vest over a long-sleeved top AND hi-vis trousers — plant is working on this site, so it is a full hi-vis job and not a vest over ordinary work trousers — clear safety glasses and steel-toe boots; her hands are bare and her heavy gloves are pushed through her belt, because a keypad and a fine bubble adjustment are both worked bare-handed. ⚠ Bare hands is the one item on this site a manager could pull her up for; if it has to be compliant, give her thin close-fitting grey tactile gloves and move the hand-grease band in `grime` onto the glove instead of the skin.",
  work_height="⚠ SPECIAL CASE, the same reasoning as the screed board and the pressure-wash lance. The instrument work is all done standing upright, back straight, head up: the prism sits two metres up, a good head clear above her hard hat, and the bubble and the controller screen sit between her waist and her chest — which is where her eyes and both hands live for the whole plumb-and-shoot cycle, and it is where the job is read. The mark is the one thing that happens low: she bends from the waist, lays the cross at the steel tip and comes straight back up to the standing read. She does not kneel and she does not work down there — the bend is a single beat between two standing frames, not the posture of the job.",
  payoff="the camera eases back and up to reveal the whole floor plate set out — every column position, every wall line and every gridline marked in orange right across the slab from hoarding to hoarding, the line she was walking closing the last gap in it, so one cross at her feet becomes a whole building's footprint laid out on the ground",
  banned="no GNSS rover or satellite antenna on the pole head; the total station IS in shot but small and thirty to fifty metres back on its tripod, never standing beside her; no timber profile boards or pegs and lump hammer, no rebar cages or shuttering — the control stage is finished and the trades that follow have not started",
  place="an open construction site with the plant kept where plant belongs: an excavator tracking and slewing well back beyond a run of barriers, its bucket knocking, a reversing alarm, a generator droning steadily, wind snapping the hoarding sheeting, a lorry crossing the rumble grid at the gate, and the distant overlapping shouting of two gangs with no word ever clear. Nothing is moving inside the slab she is working on.",
  grime="not a greasy trade — a dusty, muddy one, and it sits in three places only. A dark polished band of grit and hand-grease runs through her left fist where the pole shaft has turned in it all week, heaviest in the crook between thumb and forefinger and along the inside of the second knuckle. Her right hand carries the marker: a fine fluorescent orange dusting across the backs of the first two knuckles, a hard orange line down the outside edge of the index finger where the nozzle sits, and orange in the quick of those two nails. Grey concrete dust is dried into the knuckle creases of both hands and sits pale and chalky up the outside edge of the left palm from handling the pole and steadying herself off the cured blinding. Her forearms are otherwise clean, except one dark smear on the inside of the right where she has pushed her sleeve back with a dirty hand. Dried site mud crusts the outside of both boots and is splashed up the backs of her trousers to the knee — none on the fronts of her thighs, none on her face, and nothing anywhere near an even coating.",
  note="Grade B, and the reason is the tool prior: a pole with a round head renders as a METAL DETECTOR unless three things are stated together — the controller clamped at her chest, the hardened steel tip standing in the concrete, and the total station on its tripod back down the slab turned to face her. Those three are what make it a survey instrument rather than a beach toy, and the distant instrument is the strongest of them because a metal detector has no second half. The prism helps too: glass facets throwing hard glints read as optics, not as a search coil. ⚠ This is ONE cycle with a small second object in the off hand, exactly like tongs opposite a hammer: the pole never leaves her left hand and the can never touches the ground. If it starts reading as two jobs, drop the can and shoot pure plumb-and-shoot — but then nothing on the ground changes and it falls to grade C. ⚠ The hard hat peak shadows her eyes; light it low and frontal or the face goes. ⚠ Honesty on the kit: I am confident about the prism pole, the two-metre banded pole, the circular bubble, the pole-mounted controller, the backsight check and the target-height/prism-constant errors. I am NOT certain a live site would let her mark bare-handed, which is why the gloves are stated as pushed through her belt rather than absent. Both the instrument and the prism are described generically — do not let either render with a brand name or a logo. ⚠ Do NOT revert this to a GNSS rover: structural setting out on blinding is millimetre work and GNSS is centimetre work, and every modern rover has IMU tilt compensation, which would make the bubble beat — the best line in the entry — factually obsolete.",
  mechanics='contact, gesture',
  )

J(key="boiler-tend", family='technical', grade='A',
  trade="brushing out the firetubes of a building boiler",
  job_context="a stationary engineer paid to keep the boiler plant of a large hospital running, cleaning the fire side of the lead boiler during the summer shutdown so it passes its annual jurisdictional inspection and burns clean all winter. The plant is dual-fuel and this boiler spent the winter on No. 2 oil, which is what laid the tubes up dead black — a gas-fired boiler only ever carries a light dusting, and a sheet like this one means oil. Soot on a tube is an insulator and the heat that cannot cross it goes up the stack as wasted fuel; worse, soot left sitting in a boiler through a damp summer layup pulls moisture, turns acidic and pits the tubes underneath it. And the inspector cannot read a tube sheet he cannot see.",
  tool_name="A SPIRAL BOILER TUBE BRUSH ON THREADED EXTENSION RODS",
  tool_geometry="a round twisted-wire brush the length of her hand and sized exactly to the bore of the tube, its steel bristles set in a spiral down a twisted steel core, screwed onto a line of pale fibreglass extension rods each about as long as her arm, joined end to end by small brass threaded ferrules",
  technique="Real boiler-room practice. The burner is locked out at its disconnect with her own lock, the fuel supply cock closed and tagged, the boiler dropped off line with its main steam stop shut and the vent cracked so the live header cannot feed it, and the whole thing left overnight to go cold — the standby boiler carries the building. That sequence is OSHA lockout/tagout and plant policy, not a licensing rule about brushes; stationary-engineer licensing varies by jurisdiction, but no plant keeps an engineer who skips it. The front head is unbolted and swung back on its hinge and the rear door is opened too, so every tube has an open end at both ends and the soot she drives through has somewhere to go. The turbulators have already been pulled from the tubes and stood in a row against the boiler front — a tube with a retarder still in it cannot be brushed. The tube sheet then stands exposed. She works the TOP ROW FIRST and comes down the sheet row by row, because soot raked out of a tube above falls straight into the mouths of the ones below and anything cleaned early gets cleaned twice. Each tube takes the brush the full length of the bore and all the way back out, a rod screwed on as she goes deeper, three or four passes until the brush comes back clean. The brush must be sized to the bore so the bristles bear on the tube wall the whole way round — a brush one size under slides down the middle and polishes nothing, leaving a ring of soot exactly where the heat has to cross into the water, which is the entire reason the tube is being cleaned. She drives with the rod and never hammers or levers at the tube ends: the tubes are rolled into that sheet and the rolled joint is what leaks if it is abused.",
  grip="her right hand closes round the rod at her hip and drives it, her left rides the rod at the tube mouth and steers it square into the bore — both hands on the rod in every frame, four fingers and the opposed thumb black and unmistakable against the pale rod",
  single_motion="she drives the brush the full length of the tube with both hands on the rod and draws it straight back out, tube after tube across the sheet",
  first="the band of tube mouths in frame furred and packed solid with dry black soot, every bore choked and reading as matte black felt rather than an open hole, the face of the sheet between the tubes carpeted grey-black, no metal showing anywhere in the band",
  final="the same band with every tube mouth brushed open — each bore now a hard-edged circular opening reading as a deep dark hole instead of a packed matte plug, ringed by the bare grey-brown steel of the tube end and the ligament between tubes, and a clean horizontal boundary straight across the sheet where the rows she has finished meet the soot-black rows still untouched below. NOT bright silver: steel that has run in flue gas carries a dark blue-black oxide and a wire brush takes the soot off it, not the colour. The change is edge and texture — packed and featureless becoming open and sharply defined — not a colour flip.",
  byproduct="dry black soot comes back out of the bore with the brush on every stroke and falls down the face of the sheet onto the sheeting laid under the open door, building a black drift that stays, and a fine black dust hangs in the beam of the work light",
  ppe="a two-strap white N95 disposable respirator over her nose and mouth, one strap high on the crown and one at the nape (a single-strap nuisance dust mask is not rated for oil soot), clear safety glasses, and orange foam earplugs, because the second boiler is firing across the room and a boiler room at the burner end runs 85–95 dBA. Hands bare and black to the wrist, which is what a boiler man's hands really look like at the end of a tube job — recorded honestly as a deliberate choice for the shot and not the safe answer: soot is an IARC Group 1 carcinogen and chimney sweeps' carcinoma was the first occupational cancer ever described, so this is the one item a hospital safety officer would write up.",
  work_height="A Scotch marine tube sheet on a plant boiler this size runs from below her knees to above her head — the shell is about six feet across — so this clip is framed on ONE BAND of it and says so honestly. The camera and the work light see only the rows between her waist and her shoulders; the rows below the frame and the rows above it are the same job on another pass and are simply not in this picture. She stands square to the sheet on the boiler-room floor, back straight and head up, leaning in from the shoulders only, and in this clip she never crouches, never kneels, never reaches overhead and never puts a foot on a step.",
  payoff="the camera eases back and around off her shoulder: first the band she has worked, reading as a clean line of hard-edged rings straight across the sheet with the dead-black rows still below it, then it keeps pulling back INTO THE ROOM behind the camera — the boiler front and its open door now small in frame, and around her the rest of the plant: the second boiler on line, the header, the feedwater pumps, the deaerator tank and the burner control cabinets, far more plant than the handful of tubes she was on. The move is a pull-back into the boiler room, never a look out through the open door — the plant is on her side of the door, not the far side.",
  banned="no combustion analyser or stack probe, no new door rope gasket, no water-side handhole plates being bolted back on, no turbulators being pulled or refitted, and no powered tube-cleaning machine, flexible shaft, spring-steel tape or vacuum hose anywhere in frame — this is the hand-brushing stage of the fire side and nothing before or after it exists",
  place="a mechanical room under a large building: the steady roar of the second boiler still firing across the room, a floor of pump-motor hum and a fan, a header ticking as it warms, the deaerator vent hissing a steady plume off the top of the tank, a steam trap knocking open every so often, nobody else down there at all — and once in a while a tannoy from the building above, far off and completely unintelligible. NOT a relief line hissing: a safety valve that simmers is a fault an engineer stops and deals with, not ambience.",
  grime="soot, and it lands exactly where the job puts it: both hands black to the wrist with the black driven deepest into the knuckle creases and the lines of her palms, a hard crescent under every nail and round every cuticle, while the pads of her fingers and the inside of her grip are smeared part-clean where the rod slides through them again and again. her forearms are streaked rather than coated — dark where a rod has dragged past, pale between. one black handprint sits on the boiler front where she steadies herself and a smudge runs low on her top where she has leaned into the door frame. a mark across one cheekbone left by the back of a wrist, sweat cutting a clean line down through the soot at her throat, grey dust caught in the fine hair on her forearms. no even film anywhere — clean skin next to black skin, the way it actually goes",
  note="⚠ DOWNGRADED FROM ⭐ GRADE A TO GRADE B — the A was awarded for a change that does not physically happen. Brushed firetube steel is NOT bright silver: it carries a dark blue-black flue-gas oxide and the bore is the mouth of a long dark tube, so the read is packed-matte-black becoming open-hard-edged-dark, an EDGE AND TEXTURE change, not a rust-strip-scale colour flip. It is still legible tube by tube, and the strongest frame in the clip is the horizontal boundary marching down the sheet as she works top-down — clean rings above, dead black below. Do not ask for the whole sheet finished; that is hours of work and forces a time cut. ⚠ LAW 2 RISK, TREAT AS THE PRIMARY HAZARD: `first` demands an extreme degraded state and a tube sheet is a strongly tidy object in the model's prior. This is the same shape as H3_RUSTSTRIP_0042, which failed at frame 1 — asked for rust, rendered clean. Storyboard-test frame 1 before spending GPU time. ⚠ THE BOILER MUST BE A FIRETUBE (Scotch marine) — fire inside the tubes, water round them. On a watertube boiler the water is inside the tubes and this job does not exist in this form; never mix the two in one set. ⚠ THE BOILER MUST BE OIL-FIRED (or dual-fuel run on No. 2 oil). Gas-fired firetube boilers accumulate only a dusting; a sheet with no bare metal showing is the oil signature, and on gas it would read as a broken burner rather than an annual. ⚠ CORRECTED CLAIM — the previous note said the powered rotary tube cleaner is a water-side descaling tool and wrong here. THAT IS FALSE. Powered fire-side soot cleaners are the industry standard for this exact job (Goodway SAM-3, Goodway RAM-4X rotary shaft with wire brushes, Elliott Soot-Buster), normally run with an inline vacuum. The hand brush on rods is still genuinely correct — it is the in-house / small-plant / no-vac route, and it is the right pick HERE only because it is a hand tool with a visible human motion. ⚠ SCALE TENSION, ACCEPTED KNOWINGLY: a large hospital plant would more often bring a contractor with a powered machine, and its tube sheet spans knee-to-overhead with 16 ft tubes (4–5 rods on and off per tube). Written as the in-house engineer doing her own shutdown work, framed on the waist-to-shoulder band only, it is safe — but do not also claim the whole sheet gets finished in this clip. ⚠ TURBULATORS must be stated as already pulled, or the tubes as bare — brushing a tube with a retarder still in it is the detail a real engineer spots first. ⚠ Light INTO the sheet or nothing reads, and it matters MORE now that the payoff is edge definition rather than colour: it is a dark cavity, and the cleaned rings only exist if a work light rakes across the sheet face. ⚠ She never enters the boiler — that is why this is not a permit-required confined space. Do not let anyone 'improve' the shot by putting her inside the shell. ⚠ The dust mask covers her face for the working section — open on a beat with it still off and her turned to the lens, and it then stays ON for the rest of the clip.",
  mechanics='contact, gesture',
  )

J(key="sound-desk", family='technical', grade='A',
  trade="building the mix at line check on a front-of-house sound desk",
  job_context="a live sound engineer paid to mix front of house for a band at an outdoor event, standing the show through at line check an hour before doors while the broadcast split off the stage box feeds the outside-broadcast truck parked behind the stage",
  tool_name="A DIGITAL LIVE MIXING CONSOLE",
  tool_geometry="a wide flat black desk about the span of her outstretched arms, sitting on a folding frame at her waist under an open-sided front-of-house tent; along its front edge two banks of motorised hundred-millimetre faders stand in a row with ribbed grey caps, one rotary encoder and a small backlit colour scribble strip above each fader, a cluster of selected-channel encoders and a large glass touchscreen angled up in the middle, and a thin vertical LED meter ladder running beside every fader; a strip of matt low-tack tape is stuck along the flat armrest lip BELOW the fader banks with channel names written on it small in marker — never across the meter ladders, which have to stay readable — a clear plastic desk cover is rolled back and strapped along the rear edge with its loose corner lifting in the wind, and the coiled headphone lead runs down from her head into a socket in the desk's front edge and loops to the deck.",
  technique="Real line-check practice. The desk starts dead: every channel muted and every fader flat at the bottom. She works channel by channel in patch order — kick, snare, hats, toms, overheads, bass, guitars, keys, vocals — because that order matches the stage box numbering and is what lets her find any channel blind in the dark later. On each channel she has that one source played on its own, listens on PFL in the headphones — pre-fade listen reaches her through the mute, which is why she can check a channel that is still shut — and sets the level at the HEAD AMP until the average sits mid-ladder with the peaks never touching the top. Only then does the fader come up. Gain first, fader second, every time, and the solo goes to her headphones alone and never to the PA. ⚠ The bit an amateur gets wrong is treating the fader as the volume control: unity is not the top of the throw, it sits about three-quarters up with roughly ten decibels of travel left above it, and an amateur who pushes everything to the top to get level has nowhere left to go when the band lifts. ⚠ And the matching error runs the other way: once a channel is set, more level comes off the FADER and never off the head amp again, because the head amp sits upstream of the monitor sends and those sends are PRE-FADE — a gain change she makes for her own mix out front lands in the band's wedges at the same time and can ring the stage. Gain is set once, at line check. From then on only faders move.",
  grip="her right index finger sits in the ribbed cap of one fader and pushes it up the throw with the middle finger tucked behind it and the thumb held clear of the neighbouring channel, her left hand spread flat on the desk edge beside the meter bridge with four fingers and the opposed thumb silhouetted dark against the lit scribble strips",
  single_motion="she pushes the next channel fader up its throw to the unity mark with one finger, channel after channel along the bank",
  first="a dead desk: every fader parked flat at the bottom of its throw in one straight unbroken line across both banks, every meter ladder dark because nothing on the stage is making a sound yet, the whole surface reading as a black slab with a single hard line along its front",
  final="the faders standing in a staggered ridge across both full banks, every one set at its own height around the unity mark, and on the one channel being played right now a single meter ladder lit and moving in green with its peak flicking amber while every other ladder stays dark — the desk reading as a skyline where it read as a flat line",
  byproduct="nothing comes off the work; torn black ends of the gaffer tape she dressed the loom with drop onto the deck by her boots and stay there in a small tangle, and her fingertips leave dull matt prints across the gloss black of the meter bridge that stay",
  ppe="No protective equipment on her for this half of the job, and that is the honest answer: her moulded flesh-coloured musician's earplugs are OUT, hanging against her collarbone on their thin clear cord with the tiny filter stems showing, waiting for the PA to come up at doors — nobody sets a head amp by ear through fifteen decibels of attenuation. The closed-back headphones are ON, padded headband over the crown, the right cup covering her right ear and the left cup pushed back behind her left ear so she keeps the field and the radio, the coiled lead running down from the headband into a socket in the front edge of the desk and looping to the deck.",
  work_height="a console on its folding frame at her waist with the meter bridge at her chest, standing square to it for the whole show and never sitting to it",
  payoff="the camera eases back to reveal the whole position and the whole rig standing ready — both full banks of the desk in their staggered ridge, the stage beyond with the backline set and lit and nobody on it, the PA hung in two tall columns either side, the outside-broadcast truck's cable runs going away behind, and the empty barriered field stretching out flat and open in front: the entire show checked and waiting, rather than the one bank of channels she was setting",
  banned="no PA cabinets being flown on motors, no drums of multicore being run out across the field, no flightcases being wheeled off — this is the line-check stage and nothing before or after it exists",
  place="an open event field heard from under the front-of-house tent: the PA carrying a single drum and then a bass note flat and loud from a hundred feet away with the slap of the field coming back off the far buildings, wind buffeting the tent skin and rattling the mesh over the desk, a generator running steadily behind her, a two-way radio on the desk breaking into short clipped bursts of chatter that never resolve into words, and the overlapping wash of a crew and an early crowd beyond the barrier with no word ever clear",
  grime="black tape gum along the outer edge of her right palm and on the pads of the first two fingers where the gaffer roll has been torn all afternoon, picked up dark and rolling into little balls; grey cable dirt worked into the creases of both palms and a dark line under the nails from handling connector ends; dry pale dust from case wheels and the field up the backs of both forearms to the elbow, heavier on the right; a healed nick and one fresh red graze across two knuckles off a flightcase catch; a stray blue marker line on the ball of her thumb where she wrote channel names on the tape — her face, neck and the front of her top are clean, because this half of the job is done standing at a desk",
  note="⚠ UNCERTAINTY, STATED RATHER THAN INVENTED: I have not pinned a specific console model, and naming the wrong one reads instantly false to anyone in the trade. The geometry above is written to a plausible desk of this class — motorised 100 mm faders in banks, per-channel scribble strips, a central touchscreen, LED ladders — rather than a brand. ⚠ CORRECTED: it is NOT true that every desk in this class carries a row of encoders above each channel; X32/M32, SQ/Avantis and CL/QL have a single selected-channel section and no per-strip encoders at all. One encoder per strip plus a selected-channel cluster is the safe layout, and it halves the repeating per-channel detail the model has to keep consistent. 🛑 Do NOT put a brand name or logo in shot: H3 renders text as letter-noise, and a garbled maker's badge is the single clearest generated tell available in this frame. Keep the tape strip's marker names small and out of focus. ⚠ THE REAL TRAP IS REPETITION: rows of identical faders and scribble strips are exactly where this model drifts, so the count will change between thirds — hold the camera on ONE bank at a shallow angle and never let the whole desk fill the frame, so a count is never establishable. ⚠ LAW 4 decided the half of the trade we shoot: broadcast gallery and outside-broadcast truck work is done SEATED at a fixed desk and fails outright; the front-of-house position at an event is stood at for the entire show, which is why this entry is written there. ⚠⚠ METERS ARE PRE-FADER — the one an engineer will catch. A fader going up does NOT light its ladder; the ladder lights because the source starts making a sound, and it stays lit with the fader at the bottom. Never let the fader move be rendered as the cause of the meter move. ⚠ SOUND_TRUTH governs this clip harder than any other in the catalogue: at line check ONE source plays at a time, so exactly one ladder moves at a time and the rest stay dark, and every ladder goes dark the instant the sound stops. ⚠ GESTURE_REAL too: no idle knob-twiddling that changes nothing, which is the stock-footage version of this job and reads as fake to every engineer watching. ⚠ Motorised faders must not drift on their own — a fader only moves when her finger is on it.",
  mechanics='contact, gesture',
  )

J(key="hydraulic-press", family='technical', grade='A',
  trade="pressing a new bush into an excavator bucket link",
  job_context="a heavy plant fitter paid to overhaul the worn bucket linkage on a five-tonne excavator with a new pin-and-bush kit, because the old bushes have worn oval and the pins undersize, so the bucket rattles and wanders at the tip",
  tool_name="A 30-TONNE H-FRAME HYDRAULIC SHOP PRESS AND A STEPPED BUSH MANDREL",
  tool_geometry="a man-height steel H-frame of two channel uprights bolted to a top crosshead, with a fat hydraulic cylinder hanging through the middle of the crosshead and a CHROMED RAM ROD coming down out of its nose; a round pressure gauge on the front of the cylinder reading in tonnes, a long return spring up each side of the ram pulling it back, and a long removable steel lever handle standing off the pump at her right hip with a small screw release valve beside it; the work sits across two heavy steel bed plates carried on thick pins pushed through holes in the uprights, set with an open gap between them so the pressed part has somewhere to go; the mandrel is a short turned steel slug the size of a fist, stepped so the small end just clears the bore and the shoulder bears flat on the end face of the bush",
  technique="Real plant-fitting practice. The release valve is screwed shut first, because with it open the pump just circulates oil back to the tank and the ram never moves. The link is set across the bed plates with the boss dead under the ram and the gap open beneath it, the bore is wiped out and a smear of oil is run round its lead-in chamfer, and the bush is sat square on the mouth with the driver on top of it. Where the bush carries a grease hole it is indexed to the drilling in the boss before any pressure goes on, because a bush pressed in a quarter turn out can never be greased and can never be turned back. Squareness is everything: a bush that starts a degree out of line shaves a curl off its own outside diameter, picks up in the bore and will never seat, and no amount of pressure straightens it once it is in. She pumps slowly and reads the GAUGE as well as the ram — pressure climbing steadily and evenly while the ram creeps means the bush is travelling, a sudden spike with no movement means it has cocked, and the spike at the end is the driver shoulder coming up hard on the boss face, which is what sets the bush flush. She keeps her body out of the ram's line and never square in front of the open frame, because a press fit that lets go comes out like a bullet. Where the part is a rolling bearing rather than a plain bush, the load must go through the race that is the interference fit — the outer race going into a housing, the inner race going onto a shaft — because the amateur who presses through the rolling elements dents both races and the bearing is scrap before it has ever turned.",
  grip="her right hand closes over the end of the pump lever with the thumb wrapped round the bar and her left hand grips it a hand's width inboard along the same bar, both hands on the lever through every stroke, her shoulders stacked over it so the effort goes down the bar rather than out of her arms",
  single_motion="she drives the pump lever down through its full stroke with both hands on the bar and lifts it back up, the ram creeping lower and the bronze bush sinking deeper into the boss with every stroke",
  first="a new bright bronze bush standing most of its length proud of the boss, a gold cylinder sitting up out of the black oily forged steel of the link, with the mandrel resting on top of it and the ram nose just touching",
  final="the proud gold cylinder gone — the bush driven fully home, the fist-sized steel driver now sitting flat down on the black boss face where the bright bronze stood up out of it, the chromed ram rod extended a hand's length out of the cylinder, and the far boss of the same link already finished and showing its own thin bright bronze ring flush in the black steel",
  byproduct="the oil smeared round the chamfer is squeezed out ahead of the bush and runs down the black face of the link onto the bed plate, dragging a dark worm of old grease out of the grease drilling in the boss with it, and flakes of rust and hard grease drop through the gap between the plates and build a dark pile on the concrete under the press that stays there",
  ppe="clear safety glasses worn for the whole clip, because a press fit that lets go throws hard fragments; her hands are bare and black, since a fitter reads the gauge and the feel of the lever rather than working through gloves",
  work_height="the bed plates pinned high in the frame so the boss and the ram nose sit at her chest and the pump lever swings at her waist, standing to the press with her back straight and never crouching down to it, her body offset to the right of the ram line rather than square in front of the open frame",
  payoff="the camera eases back to reveal the whole linkage rebuilt and back on the machine across the workshop floor — every boss re-bushed with a bright bronze ring flush in the black steel, every new pin through and retained, the bucket hanging square and tight on the arm — the complete linkage rather than the single bush she pressed",
  banned="no grease gun, no sledge hammer and drift, no line reamer — this is the pressing stage, and the knocking-out and the sizing and greasing stages do not exist",
  place="a heavy plant workshop with the roller shutter up: the press frame creaking and ringing as it takes load, an impact wrench running in short bursts in the next bay, an excavator idling out on the yard, a compressor cutting in and out, a length of steel dropped on the concrete, and two fitters talking over all of it from the far end of the shop, distant and overlapping with no word ever clear",
  grime="old black pin grease worked into the creases of both palms and dark under every fingernail and right round the cuticles, the fingertips and the pads of both thumbs almost black, the kind of stain that does not wash out; the backs of the knuckles carry two or three smeared streaks where she has wiped a hand down her thigh, and one broad dark swipe runs along the outside of her right forearm where she reached into the boss — the rest of her forearms are clean skin with only a thin grey film of dust and swarf across the wrists, not an even coating; a single dark thumbprint sits at the edge of her jaw where she pushed her hair back, and both trouser thighs carry black hand-wipe marks in the same two places she keeps wiping",
  note="Grade B. ⚠ THE TRAP IS TOOL IDENTITY: the model will happily render a DRILL PRESS or a screw-threaded ARBOR PRESS, both of which are the wrong tool, so tool_geometry leads with the H-FRAME, THE CHROMED RAM ROD, THE ROUND GAUGE AND THE LONG LEVER, and the ram must never turn like a screw — it slides straight down out of the cylinder. ⚠ Second trap is SCALE: the whole travel is only a couple of inches deep inside a big static frame, so the camera has to sit in close on the boss and the ram nose or the clip reads as a woman working a car jack, and the lever hand must stay in the same shot as the bush. ⚠ Third trap is OCCLUSION: the driver is wider than the bush, so once the bush is home the driver shoulder covers it — the readable change is therefore a bright gold cylinder PRESENT then GONE, and the flush bronze ring belongs to the already-finished far boss and to the payoff, never under the ram. ⚠ Fourth: a bush this size takes only two or three tonnes, so on a 30-tonne dial the needle barely lifts off the peg — do not shoot the gauge as the hero, shoot the boss; and the ram creeps only a millimetre or two per stroke at that load, so start the clip with the bush already most of the way home or the per-stroke sink is invisible. ⚠ Flagged rather than invented: shops differ on whether a press fit goes in dry or lightly oiled — a smear of oil on the lead-in chamfer is common shop practice and is what is written here, but a fitter who presses a bronze bush dry to keep the interference is not doing it wrong. ⭐ This is the greasiest trade in the catalogue and is the reference job for the grime field.",
  mechanics='contact, gesture',
  )
