# -*- coding: utf-8 -*-
"""v15 — 10 held-work clips, roster casting, and the sound of the place.

Bob, 2026-08-07:
  "lets also try to make some background noise about people talking if the environment is such, or if
   she's like in a ship, then sound of waters, if she's in a roadside workshop, then vehicle sounds
   etc ... Everything has to be well thought according to the place and environment!!"
  "Make more beautiful girls, more girls between 20-30 ... and more between 30-40, redheads, filipino,
   mexican, brazilians, spanish and other nationalities, and of course americans, britishers, irish
   girls too ... but don't drop the size and structure of the body as per our default prompt ... keep
   changing colour of the clothes and make them prettier ... don't do any over-makeup ... show them as
   if they are experts in their job"

TWO THINGS THAT NEEDED SOLVING RATHER THAN OBEYING LITERALLY:

1. PALE GARMENT vs REDHEADS. v14's rule was "a PALE bralette on WARM skin", read off the bootmaker.
   But the mechanic underneath was never "pale" — it was SEPARATION. Irish, Scottish and British
   casting is fair, so a pale bralette on them reproduces exactly the mush that lost furniture-strip.
   The rule is now: pale garment on warm skin, DEEP SATURATED garment on fair skin. Every roster
   entry carries a colour already matched to its own skin tone. Bob gets his redheads AND his colour
   variety, and the contrast mechanic survives intact.

2. "PEOPLE TALKING" vs GIBBERISH. H3 renders speech from the <d> tag, and unscripted speech comes out
   as gibberish — that is exactly what ruined the opening line of H3_DETAILER_0048. So background
   voices are specified as DISTANT, OVERLAPPING AND COMPLETELY UNINTELLIGIBLE. That is both what a
   real barbershop actually sounds like and what keeps H3 out of its known failure mode.

Body is UNCHANGED: BUST + BUILD_DEFAULTS[0], exactly as instructed. FACE is new — bare skin, no
makeup, and the calm certainty of someone who does this every day.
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
    """Trade + PLACE from the catalogue, casting from the roster, film-making per clip."""
    j = JOB[key]
    s = {dst: j[src] for src, dst in MAP.items() if src in j}
    skin, hair, top = R[cast]
    s.update({
        'ethnicity_age': skin, 'hair': hair, 'wardrobe_top': top,
        'build': SS.BUILD_DEFAULTS[0],
        'light_fixture': 'a window with soft daylight',
        'light_position': SS.CASTING_BOOTMAKER['light'],
        'framing': SS.CASTING_BOOTMAKER['framing'],
        'light_shadow': 'soft shadows falling away behind her, her face and chest evenly lit with no '
                        'hard shadow across her features',
        'light_not_lit': 'the far side of the room behind her stays dark',
        'static_props': 'everything around her sits exactly where it is and never moves on its own',
        'camera_move': 'a slow push in toward the work held in her hands, holding the same angle',
        'camera_flank': 'directly in front of her, square on, and it never moves round to her side '
                        'or behind her',
        'dialogue': '',
    })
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


# ── 1. NET MEND — harbour. Bob's "if she's in a ship, then sound of waters." ──
scene('net-mend', 13,
  wardrobe_bottom='very short faded denim shorts', footwear='rubber deck boots',
  lock='the low auburn knot, the burgundy bralette, the orange twine on the wooden needle, the green '
       'net on the hook',
  summary='a net mender repairing a torn trawl net on a harbour quay in the late afternoon',
  body_dynamics='her right arm throws each knot and her left holds the mesh open under tension; she '
                'leans back slightly against the pull as every knot is drawn down hard',
  contamination='the same salt and net-tar she is handling darkens her fingers and marks the front of '
                'her bralette',
  stage_done='the net has been hauled up onto the quay, the torn section has been found and hung on '
             'the hook, and the needle has been wound with fresh twine',
  stage_leftovers='a second loaded needle and a knife on the quay wall behind her',
  set_inventory='one green net on a hook at her chest, one wooden needle in her hand, one spare '
                'needle, one knife, one coil of orange twine, one trawler tied alongside behind her',
  load_path='the net is carried by the hook on the frame and by her left hand holding the mesh open',
  light_fixture='low afternoon sun off the harbour water',
  camera_anchor='the closing edge of the hole where the orange mesh meets the green',
  **B('she throws a sheet bend into the open mesh with the needle and pulls it down hard, and the '
      'first fresh orange mesh sits locked into the green',
      'knot after knot fast, a row of new orange mesh running across the hole and the torn gap '
      'narrowing steadily',
      'one knot at about seventy percent speed: the needle passing through the mesh bar and the twine '
      'drawing down tight onto the knot below it',
      'the knotting continues fast row after row until only a small gap of daylight is left in the net',
      'she pulls the last knot home and the mended net fills the frame, the hole completely closed '
      'with fresh orange mesh knotted into the green',
      A[0]),
  soundscape='an open quay with no reverb; the rhythmic creak of twine drawing tight and the needle '
             'ticking against the mesh')

# ── 2. RAZOR HONE — barbershop. Bob's "people talking if the environment is such." ──
scene('razor-hone', 1,
  wardrobe_bottom='very short tan corduroy shorts', footwear='black leather boots',
  lock='the low coiled knot, the ivory bralette, the hanging leather strop, the bright razor edge',
  summary='a barber stropping a straight razor to a shaving edge before the first client of the day',
  body_dynamics='her right arm sweeps the full length of the strop while her left holds it taut '
                'against the pull; her shoulders stay level and her wrist never bends',
  contamination='the same grey metal polish coming off the blade marks her fingers and dusts the '
                'front of her bralette',
  stage_done='the razor has been honed on the stone, the strop has been hung and drawn tight, and the '
             'chair has been swept ready',
  stage_leftovers='a closed honing stone and a small tin of strop dressing on the counter behind her',
  set_inventory='one straight razor in her hand, one hanging leather strop at her chest, one honing '
                'stone, one tin of dressing, one row of razors laid open along the counter behind her',
  load_path='the strop hangs from its hook and is held taut by her left hand',
  light_fixture='a large shopfront window with soft daylight',
  camera_anchor='the edge of the razor, which brightens from dull grey to a hard white line',
  **B('she draws the razor spine-first along the taut strop and flips it over its spine at the end of '
      'the pass, and the first band of the edge comes up bright',
      'pass after pass fast, the blade flipping over its spine at each end, the bright edge running '
      'the whole length of the razor',
      'one pass at about seventy percent speed: the flat of the blade riding the leather and the '
      'edge lifting a fine grey line of polish off it',
      'the stropping continues fast until the whole bevel throws one unbroken line of light',
      'she holds the razor up and the finished edge fills the frame, mirror bright along its entire '
      'length',
      A[1]),
  soundscape='a tiled barbershop with a bright hard reverb; the rhythmic slap and drag of steel on '
             'leather')

# ── 3. LATTE ART — café at the morning rush ──
scene('latte-art', 2,
  wardrobe_bottom='very short black shorts', footwear='black canvas trainers',
  lock='the loose topknot, the pale oatmeal bralette, the stainless jug, the brown crema in the cup',
  summary='a barista pouring a rosetta into a flat white on the bar during the morning rush',
  body_dynamics='her right wrist does the whole pattern in small fast movements while her left holds '
                'the cup tilted and dead steady; her shoulders do not move at all',
  contamination='the same white steamed milk she is pouring flecks her fingers and marks the front of '
                'her bralette',
  stage_done='the shot has been pulled, the milk has been steamed to a glossy paint and the cup has '
             'been warmed',
  stage_leftovers='a used portafilter knocked out and a damp bar cloth on the counter behind her',
  set_inventory='one cup in her left hand, one stainless jug in her right, one portafilter, one bar '
                'cloth, one row of empty cups on the pass behind her',
  load_path='the cup is carried entirely by her left hand, the jug by her right',
  light_fixture='a shopfront window with soft daylight',
  camera_anchor='the surface of the crema, where the white pattern blooms out of the brown',
  **B('she pours from high with a thin stream that sinks under the crema, then drops the spout close '
      'and the first white bloom opens on the surface',
      'cup after cup fast, the same pattern appearing each time and the finished cups building along '
      'the pass',
      'one pour at about seventy percent speed: the spout dropping to the surface, the white blooming '
      'and the wiggle drawing the leaves out either side',
      'the pouring continues fast, cup after cup, the pass filling with matching rosettas',
      'she lifts the jug away and the finished cup fills the frame, a sharp symmetrical white rosetta '
      'standing bright against the dark brown',
      A[2]),
  soundscape='a hard-surfaced café with a bright busy reverb; the hiss and knock of the espresso '
             'machine, cups on saucers and a grinder running in bursts')

# ── 4. WHEEL TRUE — roadside workshop. Bob's "then vehicle sounds." ──
scene('wheel-true', 0,
  wardrobe_bottom='very short black shorts', footwear='black work boots',
  lock='the high sleek bun, the cream bralette, the little red spoke wrench, the truing stand',
  summary='a bike mechanic truing a buckled wheel in a roadside workshop with the shutter up',
  body_dynamics='her hands work in small precise movements while her whole body stays still and '
                'square; she leans in from the shoulders to read the gap at the gauge',
  contamination='the same black rim grime she is handling blackens her fingertips and marks the front '
                'of her bralette',
  stage_done='the tyre and tube have been stripped off, the wheel has been dropped into the truing '
             'stand and the gauge has been set close to the rim',
  stage_leftovers='a tyre lever and a rag on the bench behind her',
  set_inventory='one wheel in a truing stand at her chest, one spoke wrench in her fingers, one tyre '
                'lever, one rag, one row of wheels hanging on the wall behind her',
  load_path='the wheel is carried by the truing stand bolted to the bench',
  light_fixture='daylight through the open roller shutter',
  camera_anchor='the gap between the rim and the gauge, which swings wide at first and closes to '
                'nothing',
  **B('she gives a nipple a quarter turn and spins the wheel, and the rim swings visibly past the '
      'gauge with a wobble you can see from across the shop',
      'spoke after spoke fast, quarter turn and spin, quarter turn and spin, the wobble shrinking with '
      'every pass round the rim',
      'one spin at about seventy percent speed: the rim travelling past the gauge and the gap opening '
      'and closing as the buckle comes round',
      'the truing continues fast round the wheel until the rim barely moves against the gauge at all',
      'she spins the finished wheel and it fills the frame running dead true, the gap at the gauge '
      'not changing at all as it turns',
      A[3]),
  soundscape='an open-fronted workshop with a hard flat echo; the tick of the spoke wrench, the '
             'whirr of the spinning wheel and the rim ticking the gauge')

# ── 5. FLOWER BIND — flower shop open to the street ──
scene('flower-bind', 3,
  wardrobe_bottom='very short olive shorts', footwear='bare feet on a wet tiled floor',
  lock='the low chignon, the soft blush bralette, the spool of dark green twine, the spiral of stems',
  summary='a florist binding a hand-tied bouquet at the bench in a shop open to the street',
  body_dynamics='her left fist stays a loose collar and never grips while her right passes the twine; '
                'the bouquet grows heavier and her left forearm braces against it',
  contamination='the same green stem sap she is handling stains her fingers and marks the front of '
                'her bralette',
  stage_done='the stems have been stripped of their lower leaves, the buckets have been sorted by '
             'variety and the bench has been cleared',
  stage_leftovers='a pair of florist snips and a stripped pile of leaves on the bench behind her',
  set_inventory='one bouquet in her left fist at chest height, one spool of twine, one pair of snips, '
                'one stripped leaf pile, buckets of cut flowers along the bench behind her',
  load_path='the bouquet is carried entirely by her left fist at the binding point',
  light_fixture='a shopfront window with soft daylight',
  camera_anchor='the binding point where the stems cross, and the dome of the bouquet growing above it',
  **B('she lays another stem into the spiral at the same angle and passes a turn of twine round the '
      'binding point, and the loose stems become one held shape for the first time',
      'stem after stem fast, each laid at the same angle, the bouquet widening into a full round dome '
      'and the spiral tightening below it',
      'one stem at about seventy percent speed: the stem sliding into the spiral and the twine drawing '
      'round the binding point behind it',
      'the binding continues fast until the bouquet is full and round and the spiral below is even',
      'she sets the finished bouquet down and it stands on its own spiral of stems, filling the frame, '
      'full and round and bound tight',
      A[4]),
  soundscape='a tiled shop with a soft live reverb; stems snapping, twine creaking round the binding '
             'point and buckets shifting on wet tiles')

# ── 6. VIOLIN VARNISH — quiet upstairs studio ──
scene('violin-varnish', 4,
  wardrobe_bottom='very short brown leather shorts', footwear='bare feet on a wooden floor',
  lock='the low knot with loose strands, the bone-white bralette, the soft pale brush, the amber '
       'varnish on the belly',
  summary='a luthier laying an amber varnish coat onto a new violin in a quiet upstairs workshop',
  body_dynamics='her right hand travels slowly and evenly with the wrist locked while her left turns '
                'the instrument to the light; her breathing is slow and her shoulders are still',
  contamination='the same amber varnish she is laying marks her fingertips and spots the front of her '
                'bralette',
  stage_done='the violin has been scraped, sealed and left to dry, and the varnish has been strained '
             'and warmed',
  stage_leftovers='a scraper and a stoppered bottle of varnish on the bench behind her',
  set_inventory='one violin held by the neck in her left hand, one soft brush, one scraper, one '
                'varnish bottle, one row of finished instruments hanging from the beam behind her',
  load_path='the violin is carried entirely by her left hand on its neck',
  light_fixture='a tall studio window with soft daylight',
  camera_anchor='the wet leading edge of the varnish where it crosses onto the bare spruce',
  **B('she draws the loaded brush along the grain in one thin even stroke and the bare chalky spruce '
      'turns deep glowing amber behind it',
      'stroke after stroke fast, each laid beside the last, the amber spreading across the belly and '
      'the pale wood disappearing',
      'one stroke at about seventy percent speed: the soft brush laying the varnish down and the grain '
      'lighting up in three dimensions under it',
      'the varnishing continues fast round the ribs and the back until almost none of the pale wood '
      'is left',
      'she turns the finished violin to the light and it fills the frame, glowing amber with the flame '
      'in the maple lit up under the gloss',
      A[5]),
  soundscape='a quiet wooden room with a soft close reverb; almost nothing but the faint drag of soft '
             'brush hair on wood and a floorboard creaking')

# ── 7. FLY TIE — riverside cabin ──
scene('fly-tie', 14,
  wardrobe_bottom='very short moss-green shorts', footwear='bare feet on a wooden floor',
  lock='the high ginger bun, the deep teal bralette, the hanging bobbin, the bare bright hook in the '
       'vice',
  summary='a fly tier dressing a trout fly in the vice at a riverside cabin window',
  body_dynamics='only her hands move, in small precise circles round the hook, while her forearms '
                'rest lightly against the bench edge and her shoulders stay completely still',
  contamination='the same olive thread wax and hackle fibres she is working cling to her fingers and '
                'dust the front of her bralette',
  stage_done='the hook has been clamped in the vice, the materials have been laid out in order and '
             'the bobbin has been loaded',
  stage_leftovers='a pair of hackle pliers and a scattering of feathers on the bench behind her',
  set_inventory='one bare hook in a vice at her chest, one hanging bobbin, one pair of pliers, one '
                'tray of feathers, one open fly box behind her',
  load_path='the hook is carried by the jaws of the vice; the bobbin hangs under its own weight',
  light_fixture='a cabin window with soft daylight',
  camera_anchor='the hook shank, which goes from bare bright steel to a dressed tapered body',
  **B('she walks the hanging bobbin round the bare hook shank in touching turns and the first slim '
      'olive body begins to build along the steel',
      'wrap after wrap fast, the body tapering, hackle tied in and wound out until it stands proud '
      'all the way round the hook',
      'one wrap at about seventy percent speed: the bobbin swinging round the shank and the thread '
      'laying down beside the last turn with no gap',
      'the tying continues fast to the head until the hook is fully dressed and the body is even',
      'she takes her hands away and the finished fly fills the frame, slim tapered body and soft '
      'hackle standing out all round a neat head',
      A[6]),
  soundscape='a small wooden cabin with a soft dry reverb; the faint whisper of thread wrapping and '
             'the click of the vice')

# ── 8. GLASS ENGRAVE — small workshop ──
scene('glass-engrave', 16,
  wardrobe_bottom='very short slate-blue shorts', footwear='black work boots',
  lock='the smooth low bun, the deep plum bralette, the spinning copper wheel, the frosted white cut '
       'on the glass',
  summary='a glass engraver cutting a pattern into a wine glass on the lathe',
  body_dynamics='both hands cradle the glass from beneath and move it in small controlled arcs while '
                'her forearms rest against the bench edge; her shoulders stay square and still',
  contamination='the same grey abrasive slurry running off the wheel marks her hands and streaks the '
                'front of her bralette',
  stage_done='the glasses have been washed and dried, the wheel has been dressed with abrasive and '
             'the drip feed has been set running',
  stage_leftovers='a second copper wheel and a pot of abrasive on the bench behind her',
  set_inventory='one wine glass in both her hands, one copper wheel spinning on the spindle, one '
                'spare wheel, one pot of abrasive, one tray of finished glasses behind her',
  load_path='the glass is carried entirely by both her hands, presented up to the wheel',
  light_fixture='a high workshop window with soft daylight',
  camera_anchor='the frosted white cut opening in the clear glass under the wheel',
  **B('she presses the glass up against the spinning copper wheel and draws it through, and the first '
      'frosted white cut opens in the clear bowl',
      'cut after cut fast, the glass turning in her hands, the pattern building round the bowl in '
      'bright frosted lines',
      'one cut at about seventy percent speed: the copper edge meeting the glass and the white line '
      'opening behind it under a run of grey slurry',
      'the cutting continues fast round the bowl until the pattern is closed and complete',
      'she lifts the glass away and wipes it, and the engraved bowl fills the frame, a deep frosted '
      'white pattern standing sharp against the clear glass',
      A[7]),
  soundscape='a small workshop with a close hard reverb; the steady hum of the lathe spindle and the '
             'fine grind of copper on glass')

# ── 9. CANDLE DIP — quiet chandlery ──
scene('candle-dip', 12,
  wardrobe_bottom='very short charcoal shorts', footwear='bare feet on a stone floor',
  lock='the copper-red hair in a claw clip, the deep forest-green bralette, the wooden dipping frame, '
       'the honey wax on the tapers',
  summary='a chandler hand-dipping beeswax tapers over the wax pot in a stone-floored workshop',
  body_dynamics='both arms hold the frame dead level and lower it in one smooth movement; her '
                'shoulders carry the weight and her wrists never tip',
  contamination='the same honey-coloured beeswax she is dipping sets in droplets on her hands and '
                'marks the front of her bralette',
  stage_done='the wax has been melted and brought to temperature, the wicks have been cut and hung '
             'square, and the frame has been balanced',
  stage_leftovers='a wick spool and a pair of shears on the bench behind her',
  set_inventory='one wooden dipping frame in both her hands, one deep wax pot below it, one wick '
                'spool, one pair of shears, racks of finished tapers hanging behind her',
  load_path='the frame is carried entirely by both her hands, level at chest height',
  light_fixture='a small window with soft daylight',
  camera_anchor='the hanging wicks, which thicken from bare thread into honey tapers',
  **B('she lowers the bare wicks into the wax and draws them straight back out, and a first thin skin '
      'of honey wax sets along each thread',
      'dip after dip fast, the tapers thickening visibly with every pass, going from thread to pencil '
      'to full candle',
      'one dip at about seventy percent speed: the wicks going under, coming out gleaming wet and the '
      'wax turning from glossy to matt as it sets',
      'the dipping continues fast, layer on layer, until every taper is full and smooth and even',
      'she holds the frame steady and the finished tapers fill the frame, thick smooth honey-coloured '
      'candles hanging in a matched row',
      A[8]),
  soundscape='a stone-floored workshop with a soft cool reverb; the low roar of the burner under the '
             'wax pot and wax dripping back into it')

# ── 10. GUITAR FRET POLISH — music shop workroom ──
scene('guitar-fret-polish', 17,
  wardrobe_bottom='very short rust-red shorts', footwear='white trainers',
  lock='the auburn low chignon, the dark olive bralette, the slotted steel fret guard, the mirror '
       'frets down the neck',
  summary='a guitar tech polishing the oxidised frets of a used guitar back to mirror in the workroom',
  body_dynamics='her right hand works in short fast strokes along each fret while her left holds the '
                'neck steady and shifts the guard; her shoulders stay square to the lens',
  contamination='the same grey metal residue she is polishing off marks her fingertips and dusts the '
                'front of her bralette',
  stage_done='the strings have been taken off, the fingerboard has been cleaned and oiled and the '
             'guard has been dropped over the first fret',
  stage_leftovers='a coiled set of old strings and a bottle of fingerboard oil on the bench behind her',
  set_inventory='one guitar neck held up in her left hand, one fret guard, one rubber block, one coil '
                'of old strings, one bottle of oil, one row of guitars on the wall behind her',
  load_path='the neck is carried entirely by her left hand at chest height',
  camera_anchor='the run of frets, brightening one at a time from dull grey to mirror',
  **B('she rubs the block along the masked fret and it comes up from dull grey to bright mirror while '
      'the fingerboard either side stays untouched',
      'fret after fret fast, the guard stepping down the neck, a run of mirror-bright frets growing '
      'behind it',
      'one fret at about seventy percent speed: the rubber block passing along the crown and the grey '
      'oxidation lifting off into a hard line of light',
      'the polishing continues fast down the neck until almost every fret is throwing its own line of '
      'light',
      'she turns the neck to the light and the finished frets fill the frame, a whole run of mirror '
      'crowns stepping away down the dark fingerboard',
      A[9]),
  light_fixture='a workroom window with soft daylight',
  soundscape='a small workroom with a dry close reverb; the fast dry rub of the block on metal and '
             'the guard ticking as it steps down the neck')


if __name__ == '__main__':
    out, src = [], []
    for s in SCENES:
        out.append({'key': s['key'], 'trade': s['trade'], 'prompt': SS.render_json(s),
                    'dialogue': ''})
        src.append(s)
    json.dump(out, open('scenes_v15.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(src, open('scenes_v15_source.json', 'w'), indent=1, ensure_ascii=False)
    lens = [len(o['prompt']) for o in out]
    print(f"{len(out)} scenes built · prompt chars min {min(lens)} max {max(lens)} "
          f"mean {sum(lens)//len(lens)}")
    for o, s in zip(out, src):
        print(f"  {o['key']:20} {s['ethnicity_age'][:38]:40} {s['wardrobe_top']}")
