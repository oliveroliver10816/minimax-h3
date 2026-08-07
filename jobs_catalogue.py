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
