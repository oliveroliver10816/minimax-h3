# -*- coding: utf-8 -*-
"""v13 — 10 scenes, built ON TOP of jobs_catalogue.py rather than restating it.

Bob, 2026-08-06 (late): "I don't think that we need to give all prompts SO MANY DETAILS, but we need
to understand what mechanics to exactly target and how to get just fucking AWESOME output!!"

So this batch is deliberately LEANER than v12, not heavier, even though it fixes more faults:
  * the trade knowledge comes from the catalogue, written once, not retyped per scene
  * only the MECHANICS that this particular job actually breaks are spelled out in full
  * everything else is covered by four one-line ALWAYS rules

FOUR RE-SHOOTS with a named fix, and six new trades.

⚠ ALL TEN ARE SILENT. H3_DETAILER_0048 opened with a spoken line that came out as gibberish, so
dialogue is off for this batch — one variable at a time. It goes back in once the picture is clean.
"""
import json
import jobs_catalogue as JC
import scene_schema as SS

JOB = {j['key']: j for j in JC.JOBS}

# catalogue field -> schema field
MAP = {
    'trade': 'trade', 'job_context': 'job_context', 'tool_name': 'tool_name',
    'tool_geometry': 'tool_geometry', 'technique': 'technique', 'grip': 'grip',
    'single_motion': 'single_motion', 'first': 'first_frame_material',
    'final': 'final_frame_material', 'byproduct': 'byproduct', 'ppe': 'ppe',
    'work_height': 'work_height', 'payoff': 'payoff', 'banned': 'stage_banned',
}

SCENES = []


def scene(key, **over):
    """Pull the trade knowledge from the catalogue, layer this clip's own film-making on top."""
    j = JOB[key]
    s = {}
    for src, dst in MAP.items():
        if src in j:
            s[dst] = j[src]
    if 'mechanics' in j:
        s['mechanics'] = j['mechanics']
    s.update(over)
    s['key'] = key
    SCENES.append(s)
    return s


# ─────────────────────────────────────────────────────────────────────────────
# 1. FURNITURE STRIP — the restoration job Bob asked for. Black paint -> mahogany.
# ─────────────────────────────────────────────────────────────────────────────
scene('furniture-strip',
  ethnicity_age='Irish, late twenties, pale freckled skin',
  build=SS.BUILD_DEFAULTS[0],
  hair='dark auburn hair twisted up into a claw clip with loose strands stuck to her temples',
  wardrobe_top='a soft charcoal-grey bralette',
  wardrobe_bottom='very short black denim shorts',
  footwear='scuffed tan leather work boots',
  lock='the claw clip, a thin gold chain at her throat, a smear of black paint on her right forearm, '
       'the honey-coloured wooden bench top',
  summary='a furniture restorer scraping black overpaint off a Victorian mahogany chest in a workshop '
          'on a bright morning',
  body_dynamics='the push comes from her shoulders and travels down through locked elbows into both '
                'thumbs; her weight shifts onto her front foot at the end of every stroke and her back '
                'stays straight throughout',
  contamination='fine black and brown dust from the same overpaint she is scraping settles on her '
                'forearms and across the front of her bralette — the same material and colour as the '
                'finish coming off the chest',
  stage_done='the chest has been emptied of drawers, the handles have been removed and the top has '
             'already been scraped back',
  stage_leftovers='a pair of pliers and a small tin of removed brass handles on the bench behind her',
  set_inventory='one mahogany chest carcass standing on the bench, one bench, one tin of handles, one '
                'pair of pliers, one tall sash window to her left, one stack of scraped drawer fronts '
                'leaning against the wall',
  static_props='the tin of handles, the pliers and the stack of drawer fronts sit exactly where they '
               'are and never move',
  load_path='the chest sits solid on the bench and the bench stands on the workshop floor',
  light_fixture='a tall sash window',
  light_position='to her left, low morning sun coming in across the bench',
  light_shadow='long soft shadows thrown to her right, the raised grain of the mahogany catching the '
               'light in relief',
  light_not_lit='the back of the workshop behind her stays dim and unlit',
  camera_move='a slow push in toward the chest front, holding the same angle throughout',
  camera_anchor='the advancing boundary between the black paint and the bare mahogany',
  camera_flank='the window side, and it never crosses behind her',
  framing='she fills two thirds of the frame height with the chest front across the lower half; her '
          'whole head is in shot with clear space above her hair and her face is turned toward the lens '
          'for most of the clip',
  mechanics='coverage, gesture',
  beat_normal_open='she flexes the scraper between both thumbs and pushes it along the grain; a curled '
                   'black shaving lifts away and the first stripe of red-brown mahogany appears',
  beat_hyperlapse_1='the same stroke repeating fast, the bare stripe widening across the chest front '
                    'as shaving after shaving lifts off and drops to the bench',
  beat_wardrobe_adjust='no tool work at all — she takes hold of the bottom edge of the bralette with '
                       'both hands and peels it up off her damp sternum, resettles it higher and lets '
                       'it sit there, the fabric visibly sitting differently afterwards',
  beat_slowmo='one single stroke at about seventy percent speed: the burr biting, the shaving curling '
              'up off the steel and the grain opening out behind it',
  beat_hyperlapse_2='the work continues fast across the last of the black until almost the whole front '
                    'is bare glowing mahogany',
  beat_completion='she lifts the scraper away and the fully stripped chest front fills the frame, '
                  'glowing red-brown with the figure of the grain running right across it',
  soundscape='a quiet high-ceilinged workshop with a soft room reverb; the rhythmic rasp of the '
             'scraper, shavings dropping onto the bench, and faint street noise through the window',
  dialogue='')

# ─────────────────────────────────────────────────────────────────────────────
# 2. MACHINE POLISH — RE-SHOOT. Fixes: the tool read as a grinder, only a small patch was
#    covered, and the panel was left wet under the running polisher.
# ─────────────────────────────────────────────────────────────────────────────
scene('machine-polish',
  ethnicity_age='Filipina, early thirties, warm golden-brown skin',
  build=SS.BUILD_DEFAULTS[3],
  hair='black hair in a high tight ponytail that swings when she moves',
  wardrobe_top='a pale grey bralette',
  wardrobe_bottom='very short black shorts',
  footwear='black canvas trainers',
  lock='the high ponytail, a red shop rag hanging from her waistband, the yellow foam pad on the '
       'machine, the workshop roof lights reflected in the paint',
  summary='a detailer machine-polishing the faded red wing of a classic car in a workshop in the '
          'afternoon',
  body_dynamics='she leans her upper body over the machine so her weight rather than her arms holds '
                'the pad flat; the vibration travels up both forearms and her shoulders stay level',
  contamination='a fine haze of the same white polishing compound she is using dries on her forearms '
                'and along the front of her bralette',
  stage_done='the car has been washed, dried completely and taped at the shut lines',
  stage_leftovers='a bottle of compound and two folded microfibre cloths on a trolley behind her',
  set_inventory='one classic car, one wing panel being worked, one trolley with a compound bottle and '
                'two cloths, one bank of roof lights above, one roller shutter door behind',
  static_props='the trolley, the bottle and the folded cloths sit exactly where they are and never '
               'move on their own',
  load_path='the machine is carried entirely by her two hands and the panel is carried by the car',
  light_fixture='a bank of long fluorescent roof lights',
  light_position='directly above and slightly behind her, running the length of the workshop',
  light_shadow='hard reflected strips of the roof lights lying along the panel, sharpening as the '
               'gloss comes up',
  light_not_lit='the far end of the workshop behind the roller door stays dark',
  camera_move='a slow arc around the front of the wing, holding the same distance',
  camera_anchor='the reflection of the roof lights in the panel, which sharpens from a dull smear into '
                'a hard bright line as she works',
  camera_flank='the front of the car, and it never crosses behind her',
  framing='she fills the upper two thirds of the frame with the wing across the lower third; her whole '
          'head is in shot with clear space above her ponytail',
  mechanics='tool, coverage, wet, gesture',
  beat_normal_open='both hands on the machine, she lays the pad flat on the dull chalky red and works '
                   'it slowly left to right; the first strip of deep gloss appears behind the pad',
  beat_hyperlapse_1='the same crossing passes repeating fast, the glossy region spreading outward '
                    'across the whole wing panel section by section',
  beat_wardrobe_adjust='no tool work at all — she takes the waistband of her shorts in both hands, '
                       'lifts and resets them lower on her hips to let the air in, and they visibly '
                       'sit differently afterwards',
  beat_slowmo='one pass at about seventy percent speed: the foam pad flexing against the paint and the '
              'reflected light bending across the panel behind it',
  beat_hyperlapse_2='the work continues fast until the gloss has reached every edge of the panel and '
                    'the chalky red is entirely gone',
  beat_completion='she lifts the machine clear and the whole polished wing fills the frame, mirror '
                  'red, with the roof lights and the roof line reflected sharply in it',
  soundscape='a large hard-walled workshop with a long reverb tail; the steady rising and falling hum '
             'of the polisher against the panel and a distant compressor cycling',
  dialogue='')

# ─────────────────────────────────────────────────────────────────────────────
# 3. FORGE HAMMER — RE-SHOOT. Fixes: show the forge fire, and stop her face coming so close
#    to the hot bar. Bob: "she seems to be coming so near while looking at the HOT RED iron
#    that it almost feels like she's gonna touch her lips with it — that's a mistake."
# ─────────────────────────────────────────────────────────────────────────────
scene('forge-hammer',
  ethnicity_age='Turkish, mid thirties, olive skin',
  build=SS.BUILD_DEFAULTS[0],
  hair='black hair scraped back into a low bun with a leather tie',
  wardrobe_top='a deep olive-green bralette',
  wardrobe_bottom='very short black shorts',
  footwear='heavy black leather boots',
  lock='the low bun, the tan leather glove on her left hand, the dark anvil horn, the orange glow of '
       'the forge fire behind her',
  summary='a blacksmith drawing a hinge strap down to a taper at the anvil in a dark forge, with the '
          'coke fire burning beside her',
  body_dynamics='the swing starts at her shoulder and the hammer falls under its own weight; her wrist '
                'stays loose, her front foot is planted and her whole torso settles slightly with each '
                'blow',
  contamination='the same dark grey forge scale she is knocking off the bar smudges her forearms and '
                'the front of her bralette',
  stage_done='the fire is lit and drawing, the bar has already been cut to length and the anvil has '
             'been cleaned off',
  stage_leftovers='a pair of tongs and a wire brush lying on the anvil stand behind her',
  set_inventory='one anvil on a timber stump, one coke forge fire glowing orange behind her to the '
                'right, one slack tub on the floor, one spare pair of tongs, one wire brush, one rack '
                'of finished hinge straps on the far wall',
  static_props='the slack tub, the wire brush and the rack of finished straps sit exactly where they '
               'are and never move',
  load_path='the bar is carried by the tongs in her left hand and rests on the anvil face; the anvil '
            'stands on the timber stump on the forge floor',
  light_fixture='the open coke forge fire',
  light_position='behind her and to the right, throwing warm orange light across her back and the '
                 'anvil face',
  light_shadow='hard flickering shadows thrown forward past the anvil, the glowing bar casting its own '
               'light up onto her chin and throat',
  light_not_lit='the roof and the far walls of the forge stay in deep darkness',
  camera_move='a slow push in toward the anvil face, holding the same angle',
  camera_anchor='the glowing working end of the bar on the anvil face',
  camera_flank='the fire side, and it never crosses behind her',
  framing='she fills two thirds of the frame with the anvil face across the lower third; her whole '
          'head is in shot with clear space above her bun, and HER FACE STAYS AT LEAST AN ARM AND A '
          'HALF BACK FROM THE GLOWING BAR AT ALL TIMES — she looks down at the work from a full '
          'working distance and never leans her face in near the hot metal',
  mechanics='contact, sound, gesture',
  beat_normal_open='she draws the bar from the forge fire glowing bright orange, lays it across the '
                   'anvil and strikes; a bright flat appears where the hammer lands and orange scale '
                   'jumps away',
  beat_hyperlapse_1='the same strike-and-quarter-turn repeating fast, the bar visibly lengthening and '
                    'thinning, its colour dropping from orange toward red',
  beat_wardrobe_adjust='no tool work at all — the hammer rests head-down on the anvil face and she '
                       'takes the waistband of her shorts in both hands and lifts and resets them to '
                       'let the heat out, the shorts sitting visibly differently afterwards',
  beat_slowmo='one single blow at about seventy percent speed: the hammer face meeting the orange '
              'metal, the bar flattening under it and a spray of bright scale arcing away across the '
              'anvil',
  beat_hyperlapse_2='she returns the bar to the fire, draws it out bright orange again and the '
                    'striking continues fast until the taper is fully drawn',
  beat_completion='she lays the finished drawn taper across the anvil face and it fills the frame, '
                  'long and slim and still glowing at the tip',
  soundscape='a large stone forge with a hard slap-back echo; the ringing of hammer on anvil, the '
             'roar of the fire and the tick of cooling scale',
  dialogue='')

# ─────────────────────────────────────────────────────────────────────────────
# 4. WINDOW SQUEEGEE — RE-SHOOT. Fix: "wipedown on window glasses shows A LOT OF WATER like
#    its clogged somewhere or standing" — thin soap film, dry stripe behind the blade.
# ─────────────────────────────────────────────────────────────────────────────
scene('window-squeegee',
  ethnicity_age='Brazilian, late twenties, warm brown skin',
  build=SS.BUILD_DEFAULTS[2],
  hair='dark curly hair pulled up into a high bun with a red band',
  wardrobe_top='a white bralette',
  wardrobe_bottom='very short black shorts',
  footwear='black canvas trainers, wet at the toes',
  lock='the red hair band, the brass channel of the squeegee, the blue plastic bucket at her feet, the '
       'blue shopfront across the street reflected in the glass',
  summary='a window cleaner working the glass frontage of a shop on a bright morning before it opens',
  body_dynamics='the pull comes from her shoulder and her wrist rolls through the fan; she rises onto '
                'the balls of her feet at the top of each stroke and settles as it comes down',
  contamination='the same grey soapy water she is taking off the glass runs down her forearm to the '
                'elbow and darkens the front of her bralette',
  stage_done='the glass has already been washed over with the soapy applicator so it carries an even '
             'film, and the frames have been wiped',
  stage_leftovers='the soapy applicator lying across the top of the bucket and a folded scrim tucked '
                  'into her waistband',
  set_inventory='one shopfront window, one blue bucket of water at her feet, one applicator across it, '
                'one folded scrim at her waist, one quiet street behind the camera reflected in the '
                'glass',
  static_props='the bucket and the applicator sit exactly where they are and never move on their own',
  load_path='the squeegee is carried entirely by her right hand; the bucket stands on the pavement',
  light_fixture='open morning daylight',
  light_position='high and behind the camera, lighting the glass face on',
  light_shadow='her own soft shadow thrown onto the lower glass, the wet film glaring where the light '
               'catches it and going clear behind the blade',
  light_not_lit='the interior of the shop stays dim, which is what makes the cleaned glass read',
  camera_move='a slow truck to the left along the frontage, holding the same distance',
  camera_anchor='the clean dry stripe left behind the blade',
  camera_flank='the pavement side, and it never crosses behind her',
  framing='she fills two thirds of the frame with the glass filling the rest; her whole head is in '
          'shot with clear space above her bun and her face reads in profile for most of the clip',
  mechanics='wet, coverage, gesture',
  beat_normal_open='she sets the blade at the top of the glass and pulls it down in one continuous '
                   'stroke; a clean dry stripe opens behind it with a small bead of dirty water riding '
                   'the leading edge',
  beat_hyperlapse_1='stroke after stroke fast, each overlapping the last by a finger width, the clear '
                    'region spreading across the whole window',
  beat_wardrobe_adjust='no tool work at all — the squeegee hangs at her side and she hooks a thumb '
                       'under each strap of the bralette and lifts and resettles it clear of her damp '
                       'skin, and it sits visibly differently afterwards',
  beat_slowmo='one stroke at about seventy percent speed: the rubber blade bending against the glass, '
              'the bead of dirty water rolling along its edge and the dry stripe opening behind it',
  beat_hyperlapse_2='the work continues fast until the last of the soap film is gone and the whole '
                    'window is clear',
  beat_completion='she lifts the squeegee away and the finished glass fills the frame, completely '
                  'clear and dry, the street and her own reflection sharp in it',
  soundscape='a quiet open street with no reverb; the squeak and drag of rubber on glass, water '
             'dripping into the bucket and a distant delivery van',
  dialogue='')

# ─────────────────────────────────────────────────────────────────────────────
# 5. DEMO SLEDGE — RE-SHOOT. Fixes: the wall fell INTO her room; she exhaled dust; she hit air
#    and the impact sound still played; there was no hyperlapse.
# ─────────────────────────────────────────────────────────────────────────────
scene('demo-sledge',
  ethnicity_age='Polish, early thirties, fair skin',
  build=SS.BUILD_DEFAULTS[1],
  hair='ash-blonde hair in a single braid down her back',
  wardrobe_top='a dusty black bralette',
  wardrobe_bottom='very short grey shorts',
  footwear='tan steel-toe boots, white with dust',
  lock='the single braid, the white dust mask over her nose and mouth, the yellow hammer handle, the '
       'bare timber studs inside the wall',
  summary='a strip-out worker breaking through a stud partition to open two small rooms into one, on a '
          'dusty afternoon',
  body_dynamics='the swing starts at her shoulders and her hips rotate into it; the hammer stops dead '
                'in the board and the shock travels back up through her forearms',
  contamination='the same white gypsum dust she is knocking out of the wall coats her forearms, her '
                'shoulders and the front of her bralette',
  stage_done='the room has been cleared, the skirting has been pulled off and the wall has been '
             'checked and marked as non-structural',
  stage_leftovers='a pry bar and a pulled length of skirting board lying against the wall behind her',
  set_inventory='one stud partition wall, one pry bar, one length of pulled skirting, one bare '
                'floorboard floor, one window in the far room visible through the hole as it opens',
  static_props='the pry bar and the skirting board sit exactly where they are and never move',
  load_path='the hammer is carried entirely by her two hands; the wall is carried by the studs and the '
            'floor',
  light_fixture='daylight from the window in the far room',
  light_position='directly ahead of her, coming through the hole she is opening and getting stronger '
                 'as it widens',
  light_shadow='her own shadow thrown back toward the camera, dust hanging in the light beam through '
               'the hole',
  light_not_lit='the room she is standing in stays comparatively dim, which is what makes the '
                'daylight through the hole read',
  camera_move='static at chest height with live handheld drift, no change of angle',
  camera_anchor='the ragged edge of the hole where the next blow will land',
  camera_flank='her left side, and it never crosses behind her',
  framing='she fills two thirds of the frame with the wall filling the rest; her whole head is in shot '
          'with clear space above it and her face is readable in most frames',
  mechanics='debris, expulsion, sound, contact',
  beat_normal_open='she swings the club hammer into the board between two studs; it punches through '
                   'and a chunk of plasterboard breaks out on the FAR side and falls away from her '
                   'into the far room',
  beat_hyperlapse_1='blow after blow fast, each landing on the edge of the hole and breaking it wider, '
                    'the daylight through the opening growing brighter with every hit',
  beat_wardrobe_adjust='no tool work at all and THE MASK STAYS ON — the hammer hangs head-down at her '
                       'side and she takes the waistband of her shorts in both hands and lifts and '
                       'resets them, and they sit visibly differently afterwards',
  beat_slowmo='one single blow at about seventy percent speed: the hammer face meeting the board, the '
              'surface cratering, the chunk punching out on the far side and dust blooming off the '
              'break — every sound tied to that one contact',
  beat_hyperlapse_2='the striking resumes fast, the hole widening back to the studs on both sides '
                    'until the timber frame stands clear inside it',
  beat_completion='she lowers the hammer and the opened wall fills the frame, a large ragged hole with '
                  'the bare studs standing in it and the far room bright beyond',
  soundscape='a bare empty room with a hard flat echo; the crack of the hammer through board, chunks '
             'landing on floorboards in the far room and dust settling',
  dialogue='')

# ─────────────────────────────────────────────────────────────────────────────
# 6. HEADLIGHT RESTORE — new. Yellow to clear is one of the biggest changes available.
# ─────────────────────────────────────────────────────────────────────────────
scene('headlight-restore',
  ethnicity_age='Nigerian, late twenties, deep brown skin',
  build=SS.BUILD_DEFAULTS[0],
  hair='box braids gathered back and tied with a black band',
  wardrobe_top='a burnt-orange bralette',
  wardrobe_bottom='very short faded denim shorts',
  footwear='white trainers with grey scuffs',
  lock='the gathered braids, the orange bralette, the blue spray bottle on the bumper, the chrome '
       'reflector emerging inside the lens',
  summary='a detailer restoring the fogged headlight of a car on a forecourt on a bright day',
  body_dynamics='she leans in from the shoulders with her back straight and her weight on her front '
                'foot; the orbital buzz travels up her right forearm',
  contamination='the same milky white slurry she is taking off the lens spatters her forearms and '
                'speckles the front of her bralette',
  stage_done='the car has been washed, the headlight surround has been masked off and the lens has '
             'been wetted',
  stage_leftovers='a blue spray bottle and a folded microfibre resting on the bumper beside the light',
  set_inventory='one car front, one headlight being worked, one masked surround, one spray bottle, '
                'one folded microfibre, one second untouched yellow headlight on the far side',
  static_props='the spray bottle and the folded cloth sit exactly where they are and never move',
  load_path='the machine is carried by her right hand and the lens is carried by the car',
  light_fixture='open overcast daylight',
  light_position='high and slightly behind the camera, lighting the lens face on',
  light_shadow='soft shadows, the wet lens glaring where the light catches it and clearing as the '
               'yellow comes off',
  light_not_lit='the interior of the car behind the windscreen stays dark',
  camera_move='a slow push in toward the headlight, holding the same angle',
  camera_anchor='the chrome reflector inside the lens, which resolves from an invisible smudge into a '
                'sharp bright shape as the yellow clears',
  camera_flank='the wing side, and it never crosses behind her',
  framing='she fills the upper half of the frame with the headlight large across the lower half; her '
          'whole head is in shot with clear space above her braids',
  mechanics='tool, coverage, wet, gesture',
  beat_normal_open='she sets the pad flat on the deep yellow lens and works it slowly across; the '
                   'surface goes cloudy white where the pad has been',
  beat_hyperlapse_1='overlapping passes repeating fast, the cloudy white region spreading until it '
                    'covers the whole lens and the yellow is gone',
  beat_wardrobe_adjust='no tool work at all — she hooks both thumbs under the straps of the bralette '
                       'and lifts and resettles it off her damp skin, and it sits visibly differently '
                       'afterwards',
  beat_slowmo='one pass at about seventy percent speed: the wet pad flexing on the curve of the lens '
              'and the milky slurry rolling ahead of it',
  beat_hyperlapse_2='she wipes the lens dry and the passes continue fast until the cloudiness has gone '
                    'and the lens is running clear',
  beat_completion='she lifts the machine away and the finished lens fills the frame, completely clear '
                  'and dry with the chrome reflector and the bulb sharp inside it',
  soundscape='an open forecourt with no reverb; the buzz of the orbital against the lens, water '
             'trickling on the bumper and traffic in the distance',
  dialogue='')

# ─────────────────────────────────────────────────────────────────────────────
# 7. PRESSURE WASH — proven. The most legible state change in the catalogue.
# ─────────────────────────────────────────────────────────────────────────────
scene('pressure-wash',
  ethnicity_age='Greek, mid thirties, olive skin',
  build=SS.BUILD_DEFAULTS[3],
  hair='dark hair in a wet ponytail stuck to the back of her neck',
  wardrobe_top='a navy bralette',
  wardrobe_bottom='very short black shorts',
  footwear='green rubber boots to the calf',
  lock='the wet ponytail, the green rubber boots, the yellow lance handle, the hard line between the '
       'clean and dirty slabs',
  summary='a cleaning contractor pressure-washing an algae-covered patio on a bright morning',
  body_dynamics='both hands carry the lance and it kicks back gently against her grip; she walks '
                'backward in small steady steps with her back straight',
  contamination='the same black-green algae slurry she is blasting off the stone speckles her shins, '
                'her forearms and the front of her bralette',
  stage_done='the furniture has been moved off the patio, the loose leaves have been swept and the '
             'machine has been primed',
  stage_leftovers='a stiff yard brush leaning against the wall and a coiled spare hose behind her',
  set_inventory='one algae-covered patio, one lance in her hands, one yard brush against the wall, one '
                'coiled hose, one house wall behind with a closed back door',
  static_props='the yard brush, the coiled hose and the back door sit exactly where they are and never '
               'move',
  load_path='the lance is carried entirely by her two hands and the hose runs back across the slabs',
  light_fixture='open morning sunlight',
  light_position='low and behind her left shoulder, raking across the wet stone',
  light_shadow='a long shadow thrown ahead of her, the wet clean stone flaring bright where the sun '
               'catches it',
  light_not_lit='the shaded strip along the house wall stays dark',
  camera_move='a slow truck backward ahead of her, holding the same distance as she advances',
  camera_anchor='the advancing boundary between the black-green filth and the clean pale stone',
  camera_flank='her right side, and it never crosses behind her',
  framing='she fills the upper two thirds of the frame with the patio running across the lower third; '
          'her whole head is in shot with clear space above her ponytail',
  mechanics='wet, coverage, gesture',
  beat_normal_open='she draws the lance across the slabs in one slow stripe and a band of clean pale '
                   'stone opens behind it out of the black-green filth',
  beat_hyperlapse_1='stripe after stripe fast, each overlapping the last by a third, the clean region '
                    'spreading across the patio',
  beat_wardrobe_adjust='no tool work at all and the lance trigger is released — she takes the '
                       'waistband of her shorts in both hands and lifts and resets them higher on her '
                       'hips, and they sit visibly differently afterwards',
  beat_slowmo='one stripe at about seventy percent speed: the jet biting into the algae and the filth '
              'lifting away in a fan of dirty water',
  beat_hyperlapse_2='the work continues fast until the clean stone has reached the far edge of the '
                    'patio and only a narrow dark strip is left',
  beat_completion='she releases the trigger and the finished patio fills the frame, clean pale stone '
                  'with the slab edges sharp and the algae gone',
  soundscape='an open garden with soft outdoor reverb off the house wall; the hard hiss of the jet on '
             'stone, water running off the slabs and the machine cycling',
  dialogue='')

# ─────────────────────────────────────────────────────────────────────────────
# 8. PIPE SOLDER — new. The solder ring drawing itself round the joint is the moment.
# ─────────────────────────────────────────────────────────────────────────────
scene('pipe-solder',
  ethnicity_age='Vietnamese, early thirties, light brown skin',
  build=SS.BUILD_DEFAULTS[4],
  hair='straight black hair in a short high ponytail',
  wardrobe_top='a slate-blue bralette',
  wardrobe_bottom='very short black shorts',
  footwear='black work boots',
  lock='the short ponytail, the bright copper pipework, the blue flame at the torch nozzle, the coil '
       'of silver solder wire in her left hand',
  summary='a plumber soldering the joints of a new heating circuit against a bare stud wall in a '
          'stripped house',
  body_dynamics='both arms are steady and slightly away from her body; her shoulders stay level and '
                'only her hands move as she plays the flame round the fitting',
  contamination='the same dark flux residue she is using browns her fingertips and marks the front of '
                'her bralette where she has leaned against the pipe',
  stage_done='the pipework has been cut, cleaned bright, fluxed and clipped in place on the wall',
  stage_leftovers='a pipe cutter and a roll of wire wool on the joist shelf behind her',
  set_inventory='one run of copper pipework clipped to a stud wall, one pipe cutter, one roll of wire '
                'wool, one bare stud wall, one window at the end of the room',
  static_props='the pipe cutter and the wire wool sit exactly where they are and never move',
  load_path='the pipework is carried by the clips on the studs; the torch and the solder are carried '
            'one in each hand',
  light_fixture='daylight from the window at the end of the room',
  light_position='to her right and behind, raking along the pipe run',
  light_shadow='soft shadows along the wall, the blue flame throwing its own small hard light on the '
               'fitting',
  light_not_lit='the ceiling void above the joists stays dark',
  camera_move='a slow push in toward the joint being soldered, holding the same angle',
  camera_anchor='the collar of the fitting where the silver ring will appear',
  camera_flank='the window side, and it never crosses behind her',
  framing='she fills two thirds of the frame with the pipe run across the middle; her whole head is in '
          'shot with clear space above her ponytail',
  mechanics='contact, gesture',
  beat_normal_open='she plays the blue flame evenly round the fitting until the flux runs clear, '
                   'touches the solder wire to the joint away from the flame and a bright silver ring '
                   'draws itself all the way round the collar',
  beat_hyperlapse_1='joint after joint fast along the run, each one flashing silver at the collar as '
                    'it takes, the finished joints multiplying down the wall',
  beat_wardrobe_adjust='no tool work at all and the torch is set down on the joist — she hooks both '
                       'thumbs under the straps of the bralette and lifts and resettles it off her '
                       'damp skin, and it sits visibly differently afterwards',
  beat_slowmo='one joint at about seventy percent speed: the wire touching the hot collar and the '
              'silver drawing itself round the whole joint in one smooth ring',
  beat_hyperlapse_2='the work continues fast to the end of the run until every joint on the wall '
                    'carries a bright silver fillet',
  beat_completion='she lifts the torch away and the finished pipe run fills the frame, every joint '
                  'ringed bright silver with the copper heat-bloomed rose and gold around them',
  soundscape='a stripped empty house with a hard bare echo; the steady roar of the torch, the tick of '
             'expanding copper and the hiss of flux',
  dialogue='')

# ─────────────────────────────────────────────────────────────────────────────
# 9. WALLPAPER STRIP — proven in v8. Dark pattern to bare pink plaster.
# ─────────────────────────────────────────────────────────────────────────────
scene('wallpaper-strip',
  ethnicity_age='Mexican, mid twenties, warm brown skin',
  build=SS.BUILD_DEFAULTS[1],
  hair='dark hair in two braids pinned up off her neck',
  wardrobe_top='a dusty rose bralette',
  wardrobe_bottom='very short black shorts',
  footwear='old white trainers',
  lock='the two pinned braids, the wooden handle of the stripping knife, the blue plastic sheet on the '
       'floor, the bare pink plaster appearing behind the paper',
  summary='a decorator stripping soaked patterned wallpaper off a hallway wall in the afternoon',
  body_dynamics='the push comes from her shoulder with the wrist locked flat to the wall; she rises '
                'onto her toes for the high strokes and settles back down',
  contamination='the same wet paper pulp and old paste she is stripping smears her forearms and the '
                'front of her bralette',
  stage_done='the paper has been scored and soaked twice, the floor has been sheeted and the sockets '
             'have been taped over',
  stage_leftovers='a scoring tool and a wet sponge sitting in a bucket behind her',
  set_inventory='one hallway wall half stripped, one bucket with a sponge and a scoring tool, one blue '
                'floor sheet, one stripped section of bare pink plaster to her right',
  static_props='the bucket, the sponge and the scoring tool sit exactly where they are and never move',
  load_path='the knife is carried by her right hand and the lifted sheet by her left',
  light_fixture='daylight through an open doorway',
  light_position='to her left, raking across the wall face',
  light_shadow='the raking light throwing the edge of every lifted sheet into relief',
  light_not_lit='the far end of the hallway stays dim',
  camera_move='a slow truck to the right along the wall, holding the same distance',
  camera_anchor='the boundary between the dark patterned paper and the bare pink plaster',
  camera_flank='the doorway side, and it never crosses behind her',
  framing='she fills two thirds of the frame with the wall filling the rest; her whole head is in shot '
          'with clear space above her braids',
  mechanics='coverage, gesture',
  beat_normal_open='she pushes the blade up under a soaked seam and peels a whole sheet of dark paper '
                   'away; a broad panel of bare pink plaster is left behind it',
  beat_hyperlapse_1='sheet after sheet fast, the pink plaster spreading across the wall as the dark '
                    'paper comes away and drops',
  beat_wardrobe_adjust='no tool work at all — she takes the bottom edge of the bralette in both hands '
                       'and peels it up off her damp sternum and resettles it higher, and it sits '
                       'visibly differently afterwards',
  beat_slowmo='one sheet at about seventy percent speed: the blade sliding in flat under the wet '
              'paper and the whole sheet lifting and folding away from the wall',
  beat_hyperlapse_2='the stripping continues fast until only a few ragged patches of paper are left on '
                    'the plaster',
  beat_completion='she lifts the knife away and the stripped wall fills the frame, bare pink plaster '
                  'from floor to ceiling with the dark paper gone',
  soundscape='a bare hallway with a hard echo; the wet tearing of paper off plaster, sheets slapping '
             'onto the floor sheet and the scrape of the blade',
  dialogue='')

# ─────────────────────────────────────────────────────────────────────────────
# 10. SHOE SHINE — new. Her own reflection appearing in the leather is the payoff.
# ─────────────────────────────────────────────────────────────────────────────
scene('shoe-shine',
  ethnicity_age='Italian, early thirties, olive skin',
  build=SS.BUILD_DEFAULTS[0],
  hair='dark hair in a low knot with a few strands loose at the temple',
  wardrobe_top='a cream bralette',
  wardrobe_bottom='very short brown leather shorts',
  footwear='bare feet on a worn wooden floor',
  lock='the low knot, the cream bralette, the round tin of black wax open on the bench, the window '
       'reflected in the toe cap',
  summary='a bootmaker bringing a bespoke leather boot to a mirror shine at the bench in a small '
          'workshop in the evening',
  body_dynamics='her right hand works in small tight circles with the wrist doing all the movement '
                'while her shoulders stay perfectly still; the boot is held steady on her left hand',
  contamination='the same black wax she is working into the leather darkens her fingertips and marks '
                'the front of the cream bralette',
  stage_done='the boot has been cleaned, the welt has been brushed out and a base coat of wax has '
             'already been laid on and left to harden',
  stage_leftovers='a horsehair brush and a second unshined boot standing on the bench behind her',
  set_inventory='one boot on her left hand, one open tin of black wax, one horsehair brush, one second '
                'boot standing unshined, one small window in front of her',
  static_props='the wax tin, the brush and the second boot sit exactly where they are and never move',
  load_path='the boot is carried on her left hand and her left elbow rests on the bench',
  light_fixture='a small window with low evening light',
  light_position='directly in front of her, so it is the window that appears in the shine',
  light_shadow='soft shadows behind her, the toe cap catching the window as a hard bright rectangle '
               'that sharpens as she works',
  light_not_lit='the corners of the small workshop stay dark',
  camera_move='a slow push in toward the toe cap, holding the same angle',
  camera_anchor='the reflection of the window in the toe cap, which sharpens from a dull smear into a '
                'hard bright rectangle',
  camera_flank='her right side, and it never crosses behind her',
  framing='she fills two thirds of the frame with the boot held up large in the lower third; her whole '
          'head is in shot with clear space above her hair and her face is readable throughout',
  mechanics='coverage, gesture',
  beat_normal_open='she works the wrapped fingers in tight small circles over the dull toe cap and the '
                   'first faint gloss comes up under her hand',
  beat_hyperlapse_1='circle after circle fast, layer on layer, the gloss deepening and spreading '
                    'across the whole toe cap',
  beat_wardrobe_adjust='no tool work at all and the boot rests on the bench — she takes the bottom '
                       'edge of the bralette in both hands and peels it up off her skin and resettles '
                       'it, and it sits visibly differently afterwards',
  beat_slowmo='one set of circles at about seventy percent speed: the damp cloth passing over the wax '
              'and the window reflection tightening behind it',
  beat_hyperlapse_2='the work continues fast until the cap holds a true mirror and the rest of the '
                    'boot is deep and even',
  beat_completion='she turns the boot to the light and the finished toe cap fills the frame, a true '
                  'mirror with the window and her own face reflected in it',
  soundscape='a small wooden workshop with a short warm reverb; the soft rhythmic squeak of cloth on '
             'leather and rain on the window',
  dialogue='')


if __name__ == '__main__':
    out, src = [], []
    for s in SCENES:
        prompt = SS.render_json(s)          # validate() runs inside
        out.append({'key': s['key'], 'trade': s['trade'], 'prompt': prompt,
                    'dialogue': s.get('dialogue', '')})
        src.append(s)
    json.dump(out, open('scenes_v13.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(src, open('scenes_v13_source.json', 'w'), indent=1, ensure_ascii=False)
    lens = [len(o['prompt']) for o in out]
    print(f"{len(out)} scenes built")
    print(f"prompt chars: min {min(lens)}  max {max(lens)}  mean {sum(lens)//len(lens)}")
    for o in out:
        print(f"  {o['key']:20} {len(o['prompt']):6} chars")
