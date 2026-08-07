# -*- coding: utf-8 -*-
"""v16 — the ten grade-A trades v13/v14/v15 never used, each with its own place.

Bob, 2026-08-07: "If there still idleness after the image generation, send another batch for video
generations!!"

Deliberately NOT all held-work. v14 and v15 proved the held-at-chest framing (LAW 5) and it is the
best register we have, but ten more of it in a row would make the library monotonous. This batch is
the surface trades — walls, floors, roofs, panels — where the state change is large and the payoff
reveal has somewhere to go. The casting recipe still applies: roster women, contrast-matched
garment, hair up, front light, close framing, and her face readable.

⚠ hand-plane and door-sand are excluded on purpose: both already shipped, as H3_JOINER_0046 and
H3_DOORSAND_0050.
"""
import json
import jobs_catalogue as JC
import scene_schema as SS

JOB = {j['key']: j for j in JC.JOBS}
R = SS.ROSTER

MAP = {'trade': 'trade', 'job_context': 'job_context', 'tool_name': 'tool_name',
       'tool_geometry': 'tool_geometry', 'technique': 'technique', 'grip': 'grip',
       'single_motion': 'single_motion', 'first': 'first_frame_material',
       'final': 'final_frame_material', 'byproduct': 'byproduct', 'ppe': 'ppe',
       'work_height': 'work_height', 'payoff': 'payoff', 'banned': 'stage_banned',
       'mechanics': 'mechanics', 'place': 'ambience'}

SCENES = []


def scene(key, cast, **over):
    j = JOB[key]
    s = {dst: j[src] for src, dst in MAP.items() if src in j}
    skin, hair, top = R[cast]
    s.update({
        'ethnicity_age': skin, 'hair': hair, 'wardrobe_top': top,
        'build': SS.BUILD_DEFAULTS[0],
        'light_shadow': 'soft shadows falling away behind her, her face and chest evenly lit with no '
                        'hard shadow across her features',
        'light_not_lit': 'the far side of the space behind her stays dark',
        'static_props': 'everything around her sits exactly where it is and never moves on its own',
        'framing': 'she fills two thirds of the frame with the work across the lower third; her whole '
                   'head is in shot with clear space above her hair and her face is readable in most '
                   'frames',
        'camera_flank': 'one side of her, and it never crosses behind her',
        'dialogue': '',
    })
    s.setdefault('mechanics', 'coverage, gesture')
    s.update(over)
    s['key'] = key
    SCENES.append(s)
    return s


def B(o, h1, sm, h2, dn, adj):
    return {'beat_normal_open': o, 'beat_hyperlapse_1': h1, 'beat_slowmo': sm,
            'beat_hyperlapse_2': h2, 'beat_completion': dn, 'beat_wardrobe_adjust': adj}


A = ['no tool work at all — she takes the bottom edge of the bralette in both hands, peels it up off '
     'her damp sternum and resettles it higher, and it sits visibly differently afterwards',
     'no tool work at all — she hooks both thumbs under the straps and resets them wider on her '
     'shoulders, and they sit visibly differently afterwards',
     'no tool work at all — she takes the waistband of her shorts in both hands and lifts and resets '
     'them lower on her hips to let the air in, and they sit visibly differently afterwards',
     'no tool work at all — she pushes a loose strand of hair up into the knot with the back of her '
     'wrist, and it stays up afterwards',
     'no tool work at all — she pulls the bottom band of the bralette straight down to sit flat '
     'against her ribs, and it stays sitting differently afterwards',
     'no tool work at all — she hooks a thumb under one strap and rolls her shoulder to reset it, and '
     'it sits visibly differently afterwards',
     'no tool work at all — she resets the waistband of her shorts square on her hips with both '
     'hands, and it sits visibly differently afterwards',
     'no tool work at all — she peels the damp bralette away from her sternum and lets it fall back '
     'sitting higher, and it stays sitting differently afterwards',
     'no tool work at all — she lifts the bralette band off her ribs with both thumbs and resettles '
     'it, and it sits visibly differently afterwards',
     'no tool work at all — she pushes both shoulder straps outward with her thumbs and resets them, '
     'and they sit visibly differently afterwards']


BOTTOMS = ['very short faded denim shorts', 'very short olive shorts', 'very short black shorts', 'very short charcoal shorts', 'very short washed-indigo shorts', 'very short tan corduroy shorts', 'very short slate-blue shorts', 'very short moss-green shorts', 'very short brown leather shorts', 'very short rust-red shorts']
BOOTS = ['tan steel-toe boots', 'brown leather work boots', 'black rubber site boots', 'scuffed white trainers', 'black steel-toe boots', 'tan work boots dusted pale', 'grey suede work boots', 'green rubber boots', 'black canvas trainers', 'bare feet on a wooden floor']
_n = [0]


def simple(key, cast, adj, *, light, pos, cam, anchor, lock, summ, dyn, contam, done, left, inv,
           load, sound, motion, mid, **over):
    """One repeated motion -> five beats, generated from three sentences rather than six.
    The beats still differ from each other, which the audit checks."""
    i = _n[0]; _n[0] += 1
    return scene(key, cast,
        wardrobe_bottom=BOTTOMS[i], footwear=BOOTS[i],
        light_fixture=light, light_position=pos, camera_move=cam, camera_anchor=anchor,
        lock=lock, summary=summ, body_dynamics=dyn, contamination=contam,
        stage_done=done, stage_leftovers=left, set_inventory=inv, load_path=load,
        soundscape=sound,
        **B(f'{motion}, and the first {mid} appears',
            f'the same stroke repeating fast, {mid} spreading steadily across the work',
            f'one pass at about seventy percent speed: the tool meeting the surface and {mid} '
            f'opening out behind it',
            f'the work continues fast until almost the whole area carries {mid}',
            f'she lifts the tool away and the finished work fills the frame, {mid} covering all of it',
            adj),
        **over)


simple('pointing-repoint', 5, A[0],
  light='low morning sun along the elevation', pos='raking across the wall face from her left',
  cam='a slow truck to the right along the course', anchor='the joints filling pale grey in the red brick',
  lock='the low knot, the pale sand bralette, the aluminium hawk, the raked-out joint line',
  summ='a bricklayer repointing a Victorian terrace front on a bright morning',
  dyn='her left arm holds the hawk steady against the wall while her right works in short strokes; '
      'she rises onto her toes for the high courses',
  contam='the same pale grey lime mortar she is pointing marks her forearms and the front of her bralette',
  done='the joints have been raked out, the wall has been brushed off and the mortar has been mixed',
  left='a raking tool and a churn brush on the scaffold board behind her',
  inv='one brick elevation, one hawk, one pointing trowel, one raking tool, one churn brush, one '
      'mortar board on the scaffold',
  load='the hawk is carried by her left hand and the board rests on the scaffold',
  sound='an open street with a light slap-back off the facade; the scrape of the trowel on the hawk '
        'and mortar crumbs falling onto the board',
  motion='she cuts a ribbon of mortar off the hawk and presses it into the open joint',
  mid='a crisp pale grey joint')

simple('render-float', 18, A[1],
  light='flat overcast daylight across the gable', pos='from directly behind the camera, even and soft',
  cam='a slow push in toward the wall face', anchor='the boundary between the ridged render and the flat floated face',
  lock='the high knot, the deep rust bralette, the orange plastic float, the wet grey render',
  summ='a renderer floating the gable of a house flat on a still overcast day',
  dyn='she leans into the float with her shoulder and works upward; her weight shifts onto her front '
      'foot at the top of every circle',
  contam='the same grey render she is floating dries in flecks on her forearms and across her bralette',
  done='the scratch coat has gone off, the beads have been checked and the wall has been wetted down',
  left='a bucket of water and a scratch comb on the boards behind her',
  inv='one rendered gable, one plastic float, one water bucket, one scratch comb, one board of render '
      'on the scaffold',
  load='the float is carried entirely by her right hand and the render by the wall',
  sound='an open site with no reverb; the wet circular hiss of the float and crumbs dropping onto the boards',
  motion='she works the float in tight overlapping circles across the wet render',
  mid='a flat even matt face')

simple('screed-level', 7, A[2],
  light='site floodlights on stands', pos='ahead of her, throwing her shadow back down the bay',
  cam='a slow truck backward ahead of her as she retreats', anchor='the flat plane of screed appearing behind the board',
  lock='the smooth low bun, the milky off-white bralette, the long aluminium board, the two set rails',
  summ='a screeder levelling a new extension floor under floodlights in the evening',
  dyn='both arms saw the board side to side while her whole body walks backward; her back stays '
      'straight and the load runs through her shoulders',
  contam='the same wet grey screed she is levelling splashes her shins and marks the front of her bralette',
  done='the rails have been set to level, the insulation is down and the first bay has been poured',
  left='a shovel and a spare rail lying along the wall behind her',
  inv='one screed bay, one long aluminium board, two set rails, one shovel, one spare rail, one heap '
      'of screed ahead of her',
  load='the board rides on the two rails and is carried by both her hands',
  sound='a bare concrete shell with a long hard echo; the grate of the board on the rails and screed '
        'slumping ahead of it',
  motion='she saws the board side to side and draws it back over the rails',
  mid='a flat level plane of screed')

simple('plaster-skim', 11, A[3],
  light='a single window at the end of the room', pos='to her right, raking along the wall',
  cam='a slow push in toward the wall', anchor='the wet silver edge where fresh plaster meets bare board',
  lock='the loose chignon, the pale linen-white bralette, the stainless trowel, the aluminium hawk',
  summ='a plasterer skimming a stripped living room wall in the afternoon',
  dyn='she lays the plaster on in long upward sweeps from the shoulder; her wrist flattens the blade '
      'progressively as each pass runs out',
  contam='the same grey plaster she is laying dries on her forearms and across the front of her bralette',
  done='the walls have been boarded, the joints scrimmed and the surface PVAd',
  left='a mixing bucket and a whisk on the dust sheet behind her',
  inv='one boarded wall, one stainless trowel, one hawk, one mixing bucket, one whisk, one dust sheet',
  load='the hawk is carried by her left hand and the plaster by the wall',
  sound='an empty room with a very live echo; the slick drag of steel on wet plaster and droppings '
        'landing on the dust sheet',
  motion='she lays plaster up the wall in one long sweep of the trowel',
  mid='a wet silver-grey sheet')

simple('rust-strip', 20, A[4],
  light='a work lamp clamped to the panel stand', pos='in front of her, low and hard',
  cam='a slow arc around the panel', anchor='the boundary where orange rust becomes bright bare steel',
  lock='the high strawberry-blonde knot, the deep rust bralette, the purple stripping disc, the '
       'orange dust drift',
  summ='a restorer stripping a rusted wing back to bare metal in a body shop',
  dyn='she leans her weight in behind the machine and keeps it moving; the vibration runs up both '
      'forearms and her shoulders stay square',
  contam='the same orange-brown rust dust she is stripping coats her forearms and the front of her bralette',
  done='the wing has been taken off the car, mounted on a stand and degreased',
  left='a wire brush and a tack rag on the bench behind her',
  inv='one rusted wing on a stand, one angle grinder with a stripping disc, one wire brush, one tack '
      'rag, one bare car shell behind her',
  load='the machine is carried by both her hands and the panel by its stand',
  sound='a body shop with a hard flat echo; the rising and falling load of the disc on steel and a '
        'compressor cycling',
  motion='she runs the stripping disc across the panel in overlapping passes',
  mid='bright bare silver steel')

simple('floor-sand', 15, A[5],
  light='two sash windows', pos='behind the camera, flat daylight down the length of the room',
  cam='a slow truck backward ahead of the machine', anchor='the pale stripe of clean pine opening behind the drum',
  lock='the soft twist, the rust-orange bralette, the upright drum sander, the dust bag on its back',
  summ='a floor restorer sanding a Victorian front room back to bare pine',
  dyn='both hands stay on the handle bar at waist height and she walks the machine forward at a '
      'steady pace; her back is straight and the pull runs through her arms',
  contam='the same pale pine dust she is sanding settles on her forearms and across her bralette',
  done='the carpet and gripper have been lifted, the nails punched down and the room emptied',
  left='a nail punch and a rolled length of old carpet against the wall behind her',
  inv='one boarded floor, one drum sander, one nail punch, one rolled carpet, two sash windows',
  load='the machine runs on its own wheels and is steered by both her hands',
  sound='an emptied room with a hard bright echo; the deep rising load of the drum on timber and '
        'traffic through the sash',
  motion='she walks the sander along the boards in one steady run',
  mid='bright pale honey pine')

simple('lead-dress', 9, A[6],
  light='open sky with high cloud', pos='from above and slightly behind the camera',
  cam='a slow push in toward the stack', anchor='the lead pulling tight into the step of the brickwork',
  lock='the low centre-parted knot, the soft ecru bralette, the honey boxwood dresser, the grey lead sheet',
  summ='a roofer dressing lead flashing into a chimney stack on a flat roof',
  dyn='she strikes with the rounded face and walks the blows along; her left hand holds the sheet '
      'flat and takes the rebound',
  contam='the same chalky white lead oxide she is working marks her forearms and the front of her bralette',
  done='the old flashing has been stripped out, the joints raked and the lead cut to size',
  left='a bossing stick and a lead knife on the roof beside her',
  inv='one chimney stack, one lead sheet, one boxwood dresser, one bossing stick, one lead knife, one '
      'flat roof running away behind her',
  load='the lead is held to the brick by her left hand and carried by the stack',
  sound='an exposed rooftop with no reverb at all; the dull knock of boxwood on lead and wind across '
        'the slates',
  motion='she dresses the lead down into the angle with overlapping blows of the boxwood',
  mid='lead tight into every contour')

simple('hedge-trim', 22, A[7],
  light='low afternoon sun behind the hedge', pos='behind the hedge, rimming her and lighting the clippings',
  cam='a slow truck along the face of the hedge', anchor='the dead-flat cut face running away down the hedge',
  lock='the copper topknot, the deep indigo bralette, the long trimmer bar, the green clipping drift',
  summ='a gardener cutting a long boundary hedge flat on a bright afternoon',
  dyn='both hands stay on the machine and her whole upper body sweeps with the bar; she steps sideways '
      'between passes rather than reaching',
  contam='the same green sap and clippings she is cutting stick to her forearms and the front of her bralette',
  done='the ground sheet has been laid, the line has been set and the hedge base cleared',
  left='a rake and a rolled ground sheet against the hedge behind her',
  inv='one long hedge, one petrol trimmer, one rake, one ground sheet, one lawn running away beside her',
  load='the trimmer is carried entirely by both her hands',
  sound='an open garden with soft outdoor reverb; the hard clatter of the cutter bar and clippings '
        'raining onto the sheet',
  motion='she sweeps the trimmer bar flat along the face of the hedge',
  mid='a dead-flat cut face')

simple('patina-brass', 2, A[8],
  light='pendant lamps over the bar', pos='in front of her, warm and low',
  cam='a slow truck along the bar rail', anchor='the bright gold spreading round the rail as she works',
  lock='the loose topknot, the pale oatmeal bralette, the blackening wadding, the brass rail',
  summ='a metal restorer polishing the brass rail of a pub bar during a refit',
  dyn='her right hand works in tight circles while her left steadies the rail; her shoulders stay '
      'level and only her forearm travels',
  contam='the same black tarnish she is lifting off the brass blackens her fingers and marks her bralette',
  done='the rail has been degreased, the lacquer stripped and the fittings masked',
  left='a tin of wadding and a folded duster on the bar top behind her',
  inv='one brass bar rail, one handful of wadding, one folded duster, one tin, one row of unpolished '
      'fittings along the bar',
  load='the rail is carried by its brackets and steadied by her left hand',
  sound='a closed pub with a soft carpeted reverb; the drag of wadding on metal and chairs being '
        'stacked somewhere behind',
  motion='she works the wadding in tight circles along the brass rail',
  mid='mirror-bright gold')

simple('upholstery-tack', 19, A[9],
  light='a north window over the bench', pos='in front of her, soft and even',
  cam='a slow push in toward the seat frame', anchor='the fabric pulling drum-tight across the seat frame',
  lock='the honey-blonde low knot, the deep navy bralette, the magnetic tack hammer, the slack fabric',
  summ='an upholsterer stretching and tacking new fabric onto a dining chair frame',
  dyn='her left fist pulls the fabric taut and the tendons show with the strain while her right taps '
      'in a fast light rhythm',
  contam='the same fabric lint and dust she is working settles on her forearms and across her bralette',
  done='the old cover has been stripped, the webbing checked and the new fabric cut to size',
  left='a tack lifter and a pile of pulled tacks on the bench behind her',
  inv='one chair frame on a trestle, one magnetic tack hammer, one box of tacks, one tack lifter, one '
      'row of finished chairs behind her',
  load='the frame rests on the trestle and the fabric is held by her left fist',
  sound='a small workshop with a soft close reverb; the fast light tap of the tack hammer and fabric '
        'creaking under tension',
  motion='she pulls the fabric taut and taps a tack home along the rail',
  mid='drum-tight fabric')


if __name__ == '__main__':
    out, src = [], []
    for s in SCENES:
        out.append({'key': s['key'], 'trade': s['trade'], 'prompt': SS.render_json(s), 'dialogue': ''})
        src.append(s)
    json.dump(out, open('scenes_v16.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(src, open('scenes_v16_source.json', 'w'), indent=1, ensure_ascii=False)
    lens = [len(o['prompt']) for o in out]
    print(f"{len(out)} scenes built · chars min {min(lens)} max {max(lens)} mean {sum(lens)//len(lens)}")
    for o, s in zip(out, src):
        print(f"  {o['key']:20} {s['ethnicity_age'][:36]:38} {s['wardrobe_top']}")
