# -*- coding: utf-8 -*-
"""v8 scene builder. Doctrine blocks are shared constants so they cannot drift.
Budget: ~5,200 chars (~345/video-second). The forensic rules cost length, so the prose is
compressed rather than the rules dropped."""
import json

NOTEXT = ("No lettering anywhere: no signs or boards, no decals or stickers on tools, machines, helmets or "
"tins, no labels, no plates, and no writing or scratched marks on the ground or on any wet surface.")
PHONE = ("Filmed by a co-worker on a phone: one continuous unbroken handheld take, live drift, slightly "
"crooked horizon, highlights clipping flat white, dark corners grainy and smeared by noise reduction, "
"contrast flat, focus hunting once and snapping back, fast hands smearing, colour straight out of the phone.")
CLOSE = ("Every change of position happens on camera; nothing enters or leaves frame and no object appears "
"that was not in the first frame. THE FINAL FRAME MUST NOT LOOK LIKE THE FIRST FRAME.")

def build(subj, lock, summary, retain, first, final, stage, inv, load, light, cam, ppe, beats, byprod, sound):
    return (
f"subject_definitions: <Subject 1> — {subj} Lock: {lock}.\n\n"
f"summary: {summary}\n\n"
f"retention_analysis: <Subject 1> (appears in [Shot 1]): fully_preserved — identity, {retain}, unchanged "
f"for the full 15 seconds; her shoulder, arm and waist thickness are identical in the first and last frame; "
f"the tool keeps the same shape, size and type in every beat.\n\n"
f"detailed_description: FIRST FRAME: {first}\nFINAL FRAME at 15.0s: {final}\n"
f"STAGE: {stage}\nSET, fixed and persisting: {inv}\nLOAD PATH: {load} Nothing ends in mid-air or is held "
f"up from outside frame.\nLIGHT: {light}\nCAMERA, separate from subject motion: {cam}\n"
f"PPE, unchanged in every beat: {ppe} She never touches her head and removes nothing.\n"
f"BEATS. {beats}\nBYPRODUCT: {byprod}\n{NOTEXT} {PHONE} {CLOSE}"
f" || overall_soundscape: {sound} || non_diegetic_music: N/A")

S = {}

S['pressure-wash'] = build(
 subj=("Mexican, early forties, warm brown skin, laughter lines; STOCKY AND SOLID — medium height, thick "
 "waist and thighs, heavy bust, forearms like rope. Black hair greying at the temples in a bandana-wrapped "
 "bun. Olive sports bra, grey shorts, rubber boots."),
 lock="face + bandana-wrapped greying bun + olive sports bra + yellow gauntlets + black lance with red trigger guard",
 summary="A woman pressure-washes a filthy stone patio and cuts a clean stripe through the algae, bright overcast morning.",
 retain="the bandana bun, olive sports bra, yellow gauntlets and black lance",
 first="the flagstones are uniformly black-green with algae, edge to edge, no clean area anywhere.",
 final=("a hard-edged clean stripe two slabs wide runs from the bottom of frame to her boots — pale buff "
 "sandstone with the slab joints now visible — the black-green filth still untouched on both sides of it, and "
 "black slurry pooled along the stripe's lower edge."),
 stage=("Done already: moss scraped and swept, the drain grate lifted aside, the machine primed and running. "
 "Left from that step: a stiff yard broom on the grass, a paint-scraper on the wall coping, a heap of green "
 "moss scrapings on the border. NOT present: no detergent bottles, no jointing sand, no pointing trowel."),
 inv=("one red washer body on the path frame-right with a blue inlet hose to a tap, exactly one black "
 "high-pressure hose looping to her lance, one yard broom, one moss heap, a brick garden wall behind."),
 load=("The machine stands on its own wheels on the path; the hose lies slack on the ground throughout; the "
 "lance is carried by her two hands only."),
 light=("Bright overcast — the sky itself is the source, above and behind camera-left. It throws a soft, "
 "short, blurred shadow of her down and right across the wet stone. No second light: her camera-facing side "
 "is the shaded side, no fill, no rim, and the underside of the wall coping stays dark."),
 cam=("one slow push in — static from a low crouch at the foot of the stripe for seven seconds, then creeping "
 "forward and holding. Three-quarters on, the clean stripe itself the anchor running away from the lens. She "
 "stays frame-right of the stripe; the camera never crosses it."),
 ppe="clear wraparound glasses on her eyes, cuffed YELLOW rubber gauntlets on both hands, brighter than the black lance.",
 beats=(
 "[0-3.5s] Already working at frame one, trigger down. Lance angled thirty degrees, nozzle a hand's-span off "
 "the stone, drawn slowly TOWARD her: the black skin lifts instantly and pale stone appears in a hard band "
 "behind it. Her right hand closes on the grip so four knuckles and the thumb-tip are silhouetted against the "
 "wet stone and the grip's highlight breaks where each finger crosses it; her left cups the barrel forward, "
 "thumb opposed and visible on the far side, holding the standoff against the jet's push. End: one clean band "
 "to her boots. "
 "[3.5-8.5s] She side-steps half a slab and lays a second pass overlapping the first by a hand's width, then "
 "a third — the stripe visibly WIDENS to two slabs and lengthens toward the lens. The jet's reaction shoves "
 "back through her wrists into her shoulders and she leans against it. At 6.0s she releases the trigger to "
 "reposition, the motor cuts out and the jet dies to a dribble, then kicks back in. End: a two-slab "
 "hard-edged stripe, filth untouched either side. "
 "[8.5-11.5s] She straightens, drops the lance one-handed to her thigh, drags a forearm across her forehead "
 "leaving a wet smear, chest rising twice, and says it flat: <d>[English] Half the morning, one patio.</d> "
 "Her lips stay closed and still for the rest of the shot. "
 "[11.5-15s] She crouches, lays the lance on the clean stone, and sweeps the slurry off the finished stripe "
 "with two long broom pulls so the pale stone comes up bright and the dirty water runs off the edge. The shot "
 "ends on the stripe, not her face."),
 byprod=("A bow-wave of black slurry is pushed ahead of the jet throughout, runs off the low edge in streaks "
 "and stays there; back-spray progressively darkens her shins and boots; the yellow gauntlets go from clean "
 "to running wet."),
 sound=("An open suburban garden, no reverb, soft air and distant birds. The washer's hard hissing jet "
 "dominates and shifts pitch with nozzle distance; the motor cuts out and restarts at 6.0s; water gurgles at "
 "the drain. The bed ducks under her line and returns after.")
)

S['hedge-trim'] = build(
 subj=("Dutch, late twenties, fair skin pink across the shoulders; TALL AND RANGY — long-limbed, small-busted, "
 "flat stomach, broad flat back. Ash-blonde hair in a stubby plait. Charcoal sports bra, faded denim shorts, "
 "scuffed boots."),
 lock="face + stubby ash-blonde plait + yellow ear defenders + charcoal sports bra + orange petrol trimmer",
 summary="A woman cuts an overgrown privet hedge back to a flat top and plumb face, hot late afternoon.",
 retain="the stubby plait, yellow ear defenders, charcoal sports bra and orange trimmer",
 first=("the privet is shaggy along its whole length, whip growth standing thirty centimetres proud in ragged "
 "tufts, no flat cut anywhere, the string line buried below the growth."),
 final=("a dead-flat top runs two metres from the lens back along the hedge, level with the string, the face "
 "plumb and the sawn ends pale green — while the far end beyond her is still shaggy and untouched — and the "
 "tarp below carries a mounded heap of clippings that was not there at the start."),
 stage=("Done already: the string line pinned taut at both ends, a tarp spread along the base, the trimmer "
 "fuelled and started. Left from that step: a hank of unused string on the tarp, a bow-saw against the fence "
 "where two thick stems came out, a red fuel can on the grass. NOT present: no ladder, no chipper, no blower."),
 inv=("one privet hedge running away from the lens, one taut white string line along its top, one blue tarp "
 "at its base, one bow-saw at frame left, one red fuel can, a close-board fence and a brick gable behind."),
 load=("The trimmer's weight is on her locked front arm and her right hand on the rear handle, nothing else; "
 "the string is pinned to two visible stakes; the tarp lies flat on the grass."),
 light=("Hard late sun from behind her right shoulder, low and unfiltered: long hard-edged shadows of her and "
 "the hedge thrown forward-left across grass and tarp, flying clippings rimmed bright. Her camera-facing side "
 "is in shadow — no fill, no reflector, no second source — and the inside of the hedge stays black."),
 cam=("one slow truck left, tracking her sideways at chest height along the hedge, three-quarters on with the "
 "hedge line the anchor running away from the lens. She holds the right third of frame; the camera stays on "
 "the garden side and never crosses to the fence side."),
 ppe="yellow ear defenders clamped over both ears with the band across her crown, clear wraparound glasses on her eyes, DARK GREY gloves on both hands, darker than the orange trimmer.",
 beats=(
 "[0-4s] Already cutting at frame one. Blade horizontal, teeth parallel to the string and just above it, "
 "swept slowly right to left in a flat arc, cutting on the pull; whip growth comes off in a continuous shower "
 "and the flat top appears behind the blade. Her left hand wraps the front loop handle so four fingers and "
 "the opposed thumb are silhouetted dark against the pale sky and the handle's highlight breaks where each "
 "finger crosses it; her right holds the rear grip, trigger down, forearm locked. End: sixty centimetres of "
 "flat top, level with the string. "
 "[4-8s] She side-steps twice and repeats the sweep, then drops the blade vertical and runs it down the face "
 "in two slow passes to bring it plumb. The engine bogs on a thicker stem and she eases the sweep to let it "
 "cut. The flat top now runs a clear two metres, pale sawn ends catching the sun. End: top flat, face plumb "
 "along the near two metres. "
 "[8-11s] She releases the throttle to a lumpy idle, blade still. She lifts her chin, blows a stuck clipping "
 "off her lip and rolls both shoulders back once; clippings are caught in her plait and stuck to her sweaty "
 "collarbones. No spoken line: her lips stay closed and still for the whole shot. "
 "[11-15s] She squeezes the throttle, lays the blade back on the line and takes one more full sweep along the "
 "flat top. The shot ends on the cut hedge, not on her face."),
 byprod=("Clippings rain off the blade continuously, fall bright through the low sun and build a visible mound "
 "on the blue tarp that grows through the clip and stays; they lodge in her plait, stick to her sweaty "
 "shoulders and collect on her boot toes; one twig jams in the blade and is flicked clear."),
 sound=("An open garden, no reverb, wide and dry. The two-stroke dominates — hard even rasp under load, "
 "bogging on a thick stem, dropping to a lumpy idle at 8.0s — under it the soft continuous patter of clippings "
 "on the tarp and a light breeze. No voices.")
)


S['plaster-skim'] = build(
 subj=("Filipina, mid twenties, tan skin; PETITE AND COMPACT — short, small-framed, fine wrists, small bust, "
 "wiry forearms. Black hair in a low knot under a backwards cap."),
 lock="face + low knot under a backwards navy cap + rust sports bra + red-handled hawk + steel finishing trowel",
 summary="A woman skims a patched wall with finish plaster, midday, bare interior room.",
 retain="the low knot under the backwards navy cap, the rust sports bra and the red-handled hawk",
 first=("the wall is patchy and dry — pink bonding coat in irregular islands, grey old plaster between them, "
 "scars and a taped joint showing, nothing wet anywhere."),
 final=("a continuous wet sheet of silver-grey finish plaster covers the wall from the skirting to above her "
 "reach and across two thirds of its width, reflecting the window as a soft sheen, with the dry patchy pink and "
 "grey still visible only in the far corner beyond it."),
 stage=("Done already: the wall has been scrimmed and bonded, the bonding has gone off, the mix is made and "
 "standing in the bucket. Left from that step: a plaster whisk laid across the bucket rim, a torn scrim roll on "
 "the dust sheet, an empty plaster bag folded in the corner. NOT present: no sanding pole, no paint or roller, "
 "no filler tubes."),
 inv=("one bare interior room, one black plaster bucket at frame right, one whisk across its rim, one folded "
 "empty bag in the corner, one white dust sheet over the floor, one sash window at frame left."),
 load=("The hawk is carried flat on her left palm and forearm and nothing else; the bucket stands on the floor; "
 "the dust sheet lies flat."),
 light=("One tall sash window at frame left is the only source, side-on: it rakes hard across the wet plaster so "
 "every trowel ridge throws a small shadow to the right, and drops off fast — the right end of the wall and her "
 "camera-facing side are in shadow with no fill and no second light, and the room corner behind her is black."),
 cam=("static, held at chest height a step back and three-quarters on, the wall itself the anchor running away to "
 "frame right, with a live handheld drift and no change of angle. She holds the left third throughout and the "
 "camera stays on the window side."),
 ppe="clear safety glasses on her eyes and blue nitrile gloves on both hands, darker than the pale plaster.",
 beats=(
 "[0-4s] Already loading at frame one. Her right hand scoops plaster off the hawk with a rolling flick of the "
 "wrist onto the trowel face; her left hand holds the hawk flat, four fingers hooked under its handle and the "
 "thumb opposed on top, the handle\'s highlight breaks where each finger crosses it. She lays the plaster on low "
 "and firm, trowel at a steep angle, and sweeps it upward — wet silver-grey appearing over dry pink in a broad "
 "band. End: a band of wet plaster from skirting to shoulder height. "
 "[4-8.5s] She reloads twice and lays two more bands, working sideways and overlapping each into the last while "
 "it is still wet so no join shows, then flattens the whole area with the trowel almost parallel to the wall, "
 "long slow passes, pressure easing at the edges. The wet sheet spreads visibly across the wall. Her forearm "
 "trembles slightly on the high passes. End: two thirds of the wall wet and continuous. "
 "[8.5-11s] She lowers the hawk to her hip, tips her head back to read the light across the surface for high "
 "spots, and blows a strand of hair off her cheek. No spoken line — her lips stay closed and still throughout. "
 "[11-15s] She goes back in with the trowel almost flat and closes the surface with three long upward passes, "
 "the last ridges disappearing into an even sheen. The shot ends on the wet wall, not on her face."),
 byprod=("Plaster splatter builds on the dust sheet below in a widening arc and stays; a fine spray of droplets "
 "collects down both forearms and on her shins; one dollop falls off the hawk and slaps the sheet at 6s and stays "
 "there; her gloves go from clean blue to grey-caked."),
 sound=("A bare, empty room with a hard bright slap-back off plaster and floorboards. The trowel\'s wet slap and "
 "long scraping passes dominate, the hawk knocks twice as she reloads, and a dollop lands wetly at 6s. Distant "
 "traffic beyond the window. No voices.")
)

S['plasma-cut'] = build(
 subj=("Samoan, early thirties, brown skin shining with sweat; HEAVY-SET AND POWERFUL — broad, thick through the "
 "back and arms, full-figured, genuinely big and strong. Black hair shaved at the sides with a short topknot."),
 lock="face + shaved sides with short topknot + full dark face shield + charcoal sports bra + blue-handled plasma torch",
 summary="A woman cuts a shape out of a steel plate with a plasma torch on a workshop bench at night.",
 retain="the shaved sides and topknot, the dark face shield, the charcoal sports bra and the blue-handled torch",
 first=("the steel plate is whole and unbroken, a soapstone line drawn across it, no kerf anywhere, the plate "
 "surface flat mill-grey."),
 final=("the cut runs the full length of the soapstone line, a bright orange-edged kerf right through the plate, "
 "and the cut-out piece has dropped free and lies flat on the bench beside the parent plate with a hardened bead "
 "of slag along both edges."),
 stage=("Done already: the plate has been marked out in soapstone, clamped to the bench, and the earth clamp bitten "
 "onto its edge. Left from that step: a soapstone stick on the bench lip, a steel rule and a scriber beside it, an "
 "off-cut leaning against the bench leg. NOT present: no welding rods or MIG torch, no grinder, no paint."),
 inv=("one steel bench with the plate clamped at its centre, one earth clamp with its lead running off to the "
 "machine, one soapstone stick and one steel rule at the bench lip, one extraction hood above at frame right, one "
 "off-cut against the bench leg."),
 load=("The plate is clamped to the bench by two visible G-clamps; the torch lead runs slack to the machine on the "
 "floor; the extraction hood hangs on two visible chains from the roof steel."),
 light=("Only two sources. One caged lamp on the wall behind her left shoulder gives a dull warm key and throws a "
 "hard shadow of her forward across the bench. The cut itself is the second source — a violent blue-white pool that "
 "flares up under the shield, lights the underside of her forearms and the hood above, and dies the instant the "
 "torch stops. There is no fill: the far end of the shop is black and her camera-facing side is dark between flares."),
 cam=("one slow push in on the kerf, static three-quarters on at bench height for the first six seconds then "
 "creeping toward the cut and holding, the clamped plate the anchor. She holds frame-right throughout and the "
 "camera never crosses the bench."),
 ppe="a full dark face shield down over her face on a headband across her crown, black leather gauntlets on both hands, darker than the blue torch handle.",
 beats=(
 "[0-4s] Already cutting at frame one, pierced at the plate edge not the middle. The torch is held with the drag "
 "shield touching the steel, moving at a slow steady walking speed along the soapstone line. Her right hand wraps "
 "the torch body so four knuckles and the opposed thumb are silhouetted black against the cut\'s glare and the "
 "handle\'s highlight breaks where each finger crosses; her left hand steadies her own right wrist, not the plate. "
 "End: a third of the line cut through. "
 "[4-9s] She continues the same steady pass, the arc note steady, the kerf opening bright behind the torch. At 6.5s "
 "the tip snags on a low spot, the note rises and spits, and she slows fractionally and drops her wrist a few "
 "millimetres to hold the standoff rather than lifting away. Sparks blast downward through the kerf the whole time. "
 "End: the line cut but for the last hand\'s width. "
 "[9-11.5s] She finishes the cut and the piece drops free with a flat clang. She lets the torch die, lifts it "
 "clear, and says it through the shield, low and satisfied: <d>[English] Straight through. That\'ll do.</d> Her "
 "lips stay closed and still for the rest of the shot. "
 "[11.5-15s] She sets the torch on its hook, takes a scrap of steel and knocks the hardened slag bead off the cut "
 "edge in three taps so it flakes onto the bench, then turns the cut-out piece flat. The shot ends on the cut plate "
 "and the freed piece, not her face."),
 byprod=("A hard fan of orange sparks and molten dross fires DOWNWARD through the kerf throughout and pools as a "
 "glowing then dulling scatter under the bench, and it stays there; a grey slag bead hardens along both cut edges; "
 "smoke is drawn sideways into the hood; her gauntlets pick up soot."),
 sound=("A big steel-roofed shop with a long hard slap-back. The plasma\'s steady hiss-roar dominates, rising and "
 "spitting at 6.5s; the compressor cycles behind it; the cut piece drops with a flat clang at 9s and the extraction "
 "hood drones. The bed ducks under her line and returns after.")
)

S['wallpaper-strip'] = build(
 subj=("Brazilian, early thirties, warm brown skin damp with sweat; CURVY AND FULL-FIGURED — soft waist, wide "
 "hips, heavy bust, strong arms and shoulders under the softness. Dark curls clipped up with ringlets escaping."),
 lock="face + claw-clipped dark curls with escaped ringlets + teal sports bra + yellow steam plate + orange-handled scraper",
 summary="A woman steam-strips woodchip wallpaper off a hallway wall on a grey afternoon.",
 retain="the claw-clipped curls, the teal sports bra, the yellow steam plate and the orange-handled scraper",
 first=("the wall is covered edge to edge in painted cream woodchip, unbroken, with only one small torn test "
 "patch at skirting level."),
 final=("a large ragged-edged area of bare pink plaster covers most of the wall from the skirting to above her "
 "shoulder, wet and darkened, with the cream woodchip surviving only as a border at the top and along the far "
 "edge — and a soggy heap of stripped paper on the dust sheet that was not there at the start."),
 stage=("Done already: the sockets have been taped over, a dust sheet laid, the steamer filled and brought up to "
 "pressure. Left from that step: a roll of masking tape on the windowsill, a bucket of water by the skirting, a "
 "torn strip of test paper on the sheet. NOT present: no filler or filling knife, no paint tins, no lining paper."),
 inv=("one hallway wall running away to frame right, one yellow steamer body on the floor at frame left with its "
 "hose to the plate, one white dust sheet, one bucket at the skirting, one roll of tape on the sill."),
 load=("The steamer stands on the floor on its own base; the hose lies slack; the plate is held entirely by her "
 "left hand; the dust sheet lies flat."),
 light=("Flat grey daylight from a window behind the camera at frame left, the only source: it lights the wall "
 "evenly and throws a soft, short shadow of her body down and right, dying away completely toward the far end of "
 "the hall. No fill, no second light, no lamp — the far end of the hall and the ceiling stay dim, and the bare "
 "wet plaster reads darker than the dry paper."),
 cam=("static at chest height, three-quarters on, a step back, the wall the anchor running away to frame right, "
 "live handheld drift, no change of angle. She holds the left third; the camera stays on the window side."),
 ppe="clear safety glasses on her eyes and blue nitrile gloves on both hands, contrasting with the yellow plate.",
 beats=(
 "[0-4s] Already at the wall at frame one. Her left hand presses the steam plate flat against the paper, four "
 "fingers hooked over its top edge and the thumb opposed beneath, the plate\'s yellow highlight breaks where each "
 "finger crosses it; steam boils out around all four sides and condensation runs down the wall below it. She holds "
 "it for a slow count, then swings it aside to the next section without letting go. End: one steamed rectangle, "
 "the paper visibly darkened and swollen. "
 "[4-9s] Her right hand works the scraper immediately into the softened seam at a low angle and pulls a long strip "
 "down and toward her; the woodchip comes away in a wet sheet and bare pink plaster appears behind it. She repeats "
 "— steam, swap hands, pull — three more times, the bare area spreading sideways and upward, each strip peeling "
 "further before it tears. End: most of the wall bare and wet. "
 "[9-11.5s] She lowers both tools, shakes a stuck scrap of wet paper off the back of her glove, and pushes an "
 "escaped ringlet off her forehead with her wrist. She says it half-laughing: <d>[English] It\'s coming. Finally.</d> "
 "Her lips stay closed and still for the rest of the shot. "
 "[11.5-15s] She takes the scraper alone and clears the last stubborn tags off the bare plaster in short flat "
 "strokes, dropping each onto the pile. The shot ends on the bare wet wall, not her face."),
 byprod=("Wet paper peelings drop continuously and build into a soggy pile on the dust sheet that grows through "
 "the clip and stays; condensation runs down the bare plaster in visible streaks; scraps stick to her forearm and "
 "to the back of one glove; her gloves and shins darken with wet."),
 sound=("A hard empty hallway with a bright slap-back off bare plaster. The steamer\'s low boil and the hiss of "
 "escaping steam dominate, the wet tearing rip of each strip comes through clearly, and paper lands with a soft "
 "wet slap. The bed ducks under her line and returns after.")
)

S['body-filler'] = build(
 subj=("Korean, late twenties, warm skin; LEAN AND WIRY — small-framed, narrow shoulders and hips, ropey "
 "forearms, flat and athletic. Black hair in a short braid."),
 lock="face + short black braid + white half-mask respirator + slate sports bra + red rubber sanding block",
 summary="A woman block-sands body filler on a car wing in a body shop under harsh fluorescent light.",
 retain="the short braid, the white half-mask respirator, the slate sports bra and the red sanding block",
 first=("the filler on the wing is a lumpy proud grey blob with a black guide-coat speckle over all of it, its "
 "edges standing clearly above the surrounding paint."),
 final=("the repair is a smooth flat oval feathered into the paint, the black guide coat gone from the whole high "
 "area and surviving only as a thin freckling in the low spots at its edge, with a grey dust shadow on the wing "
 "where her hand rested."),
 stage=("Done already: the panel has been dented out, the filler mixed, applied and cured hard, and a black guide "
 "coat misted over it. Left from that step: a filler tin with its lid off on the trolley, a plastic spreader stuck "
 "to a scrap of card, an empty aerosol on the floor. NOT present: no primer or topcoat gun, no masking paper, no "
 "polishing mop."),
 inv=("one car wing on a trestle at frame centre, one steel trolley at frame right with the filler tin and "
 "spreader on it, one aerosol can on the floor, a roller shutter door closed behind, twin fluorescent battens above."),
 load=("The wing rests on two visible padded trestle arms; the trolley stands on its own castors; the block is "
 "held entirely in her right hand."),
 light=("Twin fluorescent battens directly overhead are the only source: they lay a long soft double reflection "
 "along the wing and throw a short shadow of her straight down onto the floor. There is no side light and no fill "
 "— the underside of the wing, the trestle legs and her camera-facing side stay dim, and the shutter door behind "
 "is flat and unlit."),
 cam=("one slow arc, a quarter turn at most, moving left around the wing at waist height, three-quarters on with "
 "the wing the anchor. She holds frame-right; the camera stays on the trolley side and never crosses the trestle."),
 ppe="a white half-mask respirator sealed over her nose and mouth with both straps behind her head, clear goggles on her eyes, and thin black nitrile gloves on both hands, darker than the red block.",
 beats=(
 "[0-4.5s] Already sanding at frame one. The rigid block is held flat, never fingertips: her right hand caps it so "
 "four knuckles and the opposed thumb are silhouetted against the pale wing and the block\'s red highlight breaks "
 "where each finger crosses it; her left palm rests flat on the wing forward of the work, steadying the panel. She "
 "works in a long cross-hatch X, first diagonal then the other. The black speckle starts disappearing from the "
 "crown of the blob. End: the high centre cut flat, guide coat gone there. "
 "[4.5-9.5s] She widens the X outward, easing pressure as she reaches the edge so the filler feathers rather than "
 "steps. At 7s she stops, wipes the surface with a rag and runs the flat of her palm across it, reads a high spot "
 "by feel, and goes back to it with three short passes. The remaining guide coat retreats to a thin freckling at "
 "the perimeter. End: repair flat, edges feathered. "
 "[9.5-11.5s] She lowers the block to her thigh, tips her head to sight along the wing against the fluorescent "
 "reflection to check the shape, and blows dust off the panel with one short breath. No spoken line — her lips stay "
 "closed and still for the whole shot. "
 "[11.5-15s] She takes the rag and wipes the wing clean in two long strokes so the finished repair reads flat and "
 "even under the light. The shot ends on the wing, not her face."),
 byprod=("Fine grey dust streams off the block continuously, settles over the wing, the trolley and the floor and "
 "stays; it builds up her forearms and on the toes of her boots; a clean dust shadow is left on the wing where her "
 "left palm was resting; the black gloves go grey."),
 sound=("A large hard-walled workshop with a long metallic slap-back. The dry rhythmic rasp of the block on filler "
 "dominates, changing pitch as the surface flattens; a compressor hums far off; the rag flaps once at 12s. No voices.")
)

S['log-split'] = build(
 subj=("Nigerian, mid thirties, dark skin, breath showing in the cold; BROAD AND ATHLETIC — square-shouldered, "
 "medium bust, visible arm definition, no softness and no bulk. Cornrows gathered into a short puff."),
 lock="face + cornrows gathered into a short puff + maroon sports bra + red-headed splitting maul + tan boots",
 summary="A woman splits seasoned logs with a maul on a chopping block, cold bright morning.",
 retain="the cornrowed puff, the maroon sports bra and the red-headed maul",
 first=("a stack of whole unsplit rounds stands at frame left, one round squarely on the block, and the split "
 "pile at frame right is almost empty — three pieces only."),
 final=("the split pile at frame right is a clearly grown heap of pale-faced halves and quarters, the round stack "
 "at frame left is visibly smaller, and the block itself carries fresh bright scars and a scatter of new bark "
 "chips that were not there at the start."),
 stage=("Done already: the rounds have been cut to length and barrowed over, the block set level on the frozen "
 "ground, the first few rounds split. Left from that step: a chainsaw on its side against the woodshed with its "
 "bar cover on, a wheelbarrow tipped forward beside the round stack, sawdust from the cross-cutting on the frost. "
 "NOT present: no axe or hatchet, no wedges or sledge, no log-splitter machine."),
 inv=("one chopping block at frame centre, one stack of whole rounds at frame left, one growing split pile at "
 "frame right, one chainsaw against the woodshed behind, one tipped wheelbarrow, a frosted grass yard."),
 load=("The block sits flat on the frozen ground on its own base; the round sits on the block; the maul is "
 "carried entirely by her two hands; the wheelbarrow rests on its wheel and both legs."),
 light=("Hard low winter sun from behind camera-right, the only source: it lights the split faces bright, throws "
 "long hard shadows of her and the block away to the left across the frost, and rims her breath and the flying "
 "chips. No fill and no second source — her camera-facing side is in shadow, the woodshed interior is black, and "
 "the frost in her shadow stays blue."),
 cam=("static at hip height, three-quarters on from the split-pile side, the block the anchor object, with a live "
 "handheld drift and no change of angle. She holds the left third; the camera stays on the split-pile side "
 "throughout."),
 ppe="clear wraparound safety glasses on her eyes and dark green gloves on both hands, contrasting with the red maul head.",
 beats=(
 "[0-4s] Already swinging at frame one. Her hands start apart on the haft — right hand up under the head, left at "
 "the knob — and slide together on the downswing; four knuckles and the opposed thumb of the lower hand are "
 "silhouetted against the frost and the haft\'s highlight breaks where each finger crosses it. She strikes the "
 "existing check in the end grain, not the centre, and her knees bend on impact so the force goes down through the "
 "block. The round splits with a dry crack and both halves fall outward. End: two pale-faced halves on the ground. "
 "[4-9s] She sets a half back up on the block by hand, adjusts it a quarter turn so the check faces her, and "
 "splits it again into quarters; then lifts a fresh round off the stack, thumps it down square, and splits that "
 "too. The split pile visibly grows and the round stack visibly shrinks. One quarter spins off and lands outside "
 "the frame edge. End: split pile clearly larger. "
 "[9-11.5s] She rests the maul head on the block and leans on the haft, chest heaving, breath clouding hard in "
 "the cold, and shakes out her right hand once. She says it flat: <d>[English] Two more rows and I\'m done.</d> "
 "Her lips stay closed and still for the rest of the shot. "
 "[11.5-15s] She swings once more and splits a final round clean, then stands the maul head-down against the "
 "block. The shot ends on the grown split pile and the scarred block, not her face."),
 byprod=("Bark chips and splinters fly off the block at every strike and settle on the frost around it, building "
 "a visible scatter that stays; sawdust from the earlier cross-cutting is already there; her gloves and forearms "
 "pick up bark dust and her breath clouds heavier as the clip goes on."),
 sound=("An open frosted yard with a short crisp echo off the woodshed. Each strike is a dry hard crack followed "
 "by the halves knocking onto frozen ground; the maul head rings faintly on a knot at 6s; her breathing is "
 "audible and cold. The bed ducks under her line and returns after.")
)

S['pointing-brick'] = build(
 subj=("Vietnamese, early thirties, warm skin; VERY SLIM AND LIGHT — petite, fine-boned, small bust, narrow "
 "hips, quick and precise rather than strong. Black hair in a high tight bun."),
 lock="face + high tight black bun + olive sports bra + red-handled hawk + narrow steel pointing iron",
 summary="A woman repoints a raked-out brick wall with a hawk and pointing iron, warm still evening.",
 retain="the high tight bun, the olive sports bra, the red-handled hawk and the narrow pointing iron",
 first=("the brickwork is raked out and empty — every joint in the working area a deep dark recess, the wall "
 "reading as a grid of black lines with no fresh mortar anywhere."),
 final=("the lower six courses are fully pointed, every joint filled flush with pale fresh mortar so the wall "
 "reads as clean bright lines against the brick, while the courses above her hand are still raked out and black — "
 "and mortar droppings lie on the boards below that were not there at the start."),
 stage=("Done already: the joints have been raked out to depth, the dust brushed from them, the wall damped down "
 "and the mortar mixed and standing. Left from that step: a plugging chisel and a lump hammer on the board, a "
 "churn brush on the mortar tub rim, a raking-out dust heap at the foot of the wall. NOT present: no render float, "
 "no bricks or trowel for laying, no sealant gun."),
 inv=("one brick wall filling frame, one scaffold board on two trestles at its foot, one black mortar tub at "
 "frame right, one plugging chisel and lump hammer on the board, one churn brush on the tub rim."),
 load=("The board rests on two visible trestles; the tub stands on the ground; the hawk is carried flat on her "
 "left hand; nothing is propped against the wall."),
 light=("Low warm evening sun from frame left, raking almost along the wall face: it catches every arris and "
 "throws each empty joint into hard black shadow, then makes the newly filled joints read bright by contrast. "
 "There is no fill and no second light — her camera-facing side is shaded, and the underside of every brick stays "
 "dark."),
 cam=("one slow tilt up, static on the lowest courses for six seconds then rising with her work and holding, "
 "three-quarters on with the wall the anchor. She holds frame-right; the camera stays on the sun side and never "
 "crosses."),
 ppe="clear safety glasses on her eyes and grey nitrile gloves on both hands, contrasting with the red hawk handle.",
 beats=(
 "[0-4.5s] Already working at frame one. Her left hand holds the hawk flat and level, four fingers hooked under "
 "its handle and the thumb opposed on top, the red handle's highlight breaks where each finger crosses it; her "
 "right rolls the pointing iron across the hawk to cut a thin sausage of mortar, then presses it into a perpend "
 "with a firm push and a downward draw. Perps first, then the bed joint beneath. End: two perps and one bed joint "
 "filled flush. "
 "[4.5-9.5s] She works along the course, hawk following her hand, filling joint after joint at a steady rhythm, "
 "then steps up a course and repeats. The filled area spreads visibly across and up the wall. At 7s a sausage "
 "breaks and falls; she catches it against the wall with the iron and presses it in rather than starting again. "
 "End: six courses fully pointed. "
 "[9.5-11.5s] She lowers the hawk to her hip, tips her head to sight along the joints against the low sun for a "
 "proud one, and wipes her wrist across her temple. No spoken line — her lips stay closed and still throughout. "
 "[11.5-15s] She sets the hawk on the board, takes the churn brush and works it once along the finished courses "
 "so the joints come up crisp and the loose mortar dust falls away. The shot ends on the pointed wall, not her "
 "face."),
 byprod=("Mortar snots drop down the wall face and onto the board below, building a scatter that stays; brushed "
 "dust hangs visibly in the low raking sun; mortar dries pale grey on her gloved knuckles and on the hawk\'s "
 "surface; a smear collects on her forearm."),
 sound=("An enclosed yard with a close hard slap-back off brick. The iron scrapes and taps against brick "
 "repeatedly, mortar drops onto the board with soft wet knocks, and the churn brush rasps at the end. Evening "
 "birds and a distant road behind. No voices.")
)

S['spray-door'] = build(
 subj=("Polish, mid thirties, fair skin; ATHLETIC AND MID-BUILD — average height, square shoulders, medium bust, "
 "no exaggeration in any direction. Blonde hair pinned flat under a disposable hood."),
 lock="face + hood over pinned blonde hair + full-face respirator + navy sports bra + silver spray gun with a red pot",
 summary="A woman sprays a primed door with deep green topcoat in a spray booth.",
 retain="the hood over her pinned hair, the full-face respirator, the navy sports bra and the silver gun with its red pot",
 first=("the door on the trestles is uniformly matte grey primer, edge to edge, dry and dead flat with no colour "
 "on it anywhere."),
 final=("two thirds of the door is wet, glossy deep green in visible overlapping horizontal bands running from the "
 "hinge edge across, reflecting the booth lights as long soft highlights, with the remaining third still matte "
 "grey primer beyond the last band."),
 stage=("Done already: the door has been denibbed, tacked off, laid on the trestles and its edges sprayed first; "
 "the gun has been filled and the pattern tested on card. Left from that step: a tack cloth balled on the trestle "
 "end, a sprayed test card leaning against the wall, an empty paint tin with its lid beside it. NOT present: no "
 "sanding block or paper, no masking tape, no brushes or rollers."),
 inv=("one door flat on two trestles at frame centre, one tack cloth on the trestle end, one test card against "
 "the wall, one empty tin and lid on the floor, an extraction wall of filters behind, twin booth lights above."),
 load=("The door rests on two visible padded trestles; the gun is carried entirely by her right hand; the air "
 "line runs slack from the gun to a reel on the wall."),
 light=("Twin booth lights above and slightly behind the door are the only sources: they lay two long soft "
 "reflections down the wet green and make the sprayed area read glossy against the dead matte primer. There is no "
 "fill from camera side — her camera-facing side is flat and slightly dim, the floor under the trestles is dark, "
 "and the filter wall behind is evenly lit but featureless."),
 cam=("static at door height, three-quarters on from the hinge end so the door runs away from the lens as the "
 "anchor object, live handheld drift, no change of angle. She holds frame-right and the camera stays on that flank."),
 ppe="a full-face respirator sealed across her face with twin straps behind her head over the hood, and blue nitrile gloves on both hands, contrasting with the silver gun.",
 beats=(
 "[0-4.5s] Already spraying at frame one. The gun is held perpendicular to the door at a fixed hand-span and "
 "moved parallel to the surface, triggered before the edge and released after it. Her right hand wraps the gun "
 "grip so four knuckles and the opposed thumb are silhouetted against the pale primer and the grip\'s highlight "
 "breaks where each finger crosses it; her left hand holds the air line clear of the wet work. Wet green lays down "
 "in a band behind the gun. End: two bands laid, glossy against matte. "
 "[4.5-9.5s] She walks the length of the door laying band after band, each overlapping the last by half, the "
 "colour advancing steadily across the panel. At 7s she checks the wet edge by tipping her head to the light, then "
 "adjusts her pass speed slightly and carries on. End: two thirds of the door wet green. "
 "[9.5-11.5s] She lifts the gun clear and lets it hang at her side, straightens her back and rolls one shoulder, "
 "the respirator fogging faintly at its edge with her breath. No spoken line — her lips stay closed and still "
 "throughout. "
 "[11.5-15s] She lays two more bands and closes the gap to the far edge, then lifts the gun away and stands back. "
 "The shot ends on the wet glossy door, not her face."),
 byprod=("Overspray drifts as a fine visible fog toward the filter wall throughout and settles as a dull dusting "
 "on the trestle tops and the floor edge, and it stays; a faint dry-spray texture shows at the outer margin of the "
 "last pass; her blue gloves pick up green speckle."),
 sound=("A sealed booth with a dead, absorbed acoustic and almost no reverb. The gun\'s even hiss dominates, "
 "cutting cleanly on and off at each pass end; under it the extraction fans drone steadily and the air line "
 "creaks as it drags. No voices.")
)

S['drain-rod'] = build(
 subj=("Turkish, early forties, olive skin; STOCKY AND STRONG — low centre of gravity, dense muscle through the "
 "shoulders and thighs, medium bust. Dark hair in a practical low ponytail."),
 lock="face + low dark ponytail + black sports bra + long red-cuffed gauntlets + yellow drain rods",
 summary="A woman clears a blocked drain with rods at an open inspection chamber, wet grey morning after rain.",
 retain="the low ponytail, the black sports bra, the long red-cuffed gauntlets and the yellow rods",
 first=("the inspection chamber is brim-full of still black water level with the slab edge, nothing of the "
 "benching or the channel visible, a scum of debris floating on the surface."),
 final=("the chamber is empty — the pale concrete benching and the open channel plainly visible at the bottom — "
 "with a greasy dark tide-line marking where the water stood, and wet rods laid out on the slabs beside it."),
 stage=("Done already: the chamber cover has been lifted off and set aside, the rods unrolled from their bag and "
 "the first sections screwed together, a plunger head fitted. Left from that step: the lifted cover leaning "
 "against the wall with its keys hooked in it, the empty rod bag on the slabs, a hose coiled by the tap. NOT "
 "present: no jetting machine or reel, no drain camera, no sealant or repair couplers."),
 inv=("one open inspection chamber at frame centre with black water to the brim, one chamber cover leaning on "
 "the wall at frame left with two lifting keys in it, one empty rod bag, one coiled hose by the tap, wet paving "
 "slabs and a rendered house wall behind."),
 load=("The cover leans against the wall resting on the ground; the rods are supported by her two hands and by "
 "the chamber\'s own channel; nothing is propped on the chamber edge or held from outside frame."),
 light=("Flat grey post-rain daylight from the open sky above, the only source: it makes the standing water a "
 "hard bright mirror of the sky and throws almost no shadow, so the inside of the chamber stays black until the "
 "water drops. No fill and no second light — the wall behind is dull, and once the level falls the benching "
 "reads dim and wet."),
 cam=("one slow push in on the chamber, static three-quarters on from the slab side for the first six seconds, "
 "then creeping toward the open chamber and holding, the chamber itself the anchor. She holds frame-right and "
 "the camera stays on that flank."),
 ppe="clear safety glasses on her eyes and long red-cuffed rubber gauntlets to the elbow on both hands, contrasting with the yellow rods.",
 beats=(
 "[0-4.5s] Already rodding at frame one, kneeling on one knee on the wet slab. She feeds the rod down into the "
 "black water and pushes, turning the whole rod string CLOCKWISE the entire time so the joints cannot unscrew. "
 "Her right hand grips the rod so four knuckles and the opposed thumb are silhouetted against the bright water "
 "and the yellow rod\'s highlight breaks where each finger crosses it; her left hand stays above the water line "
 "on the joint, never below it. End: a metre of rod in, water still to the brim. "
 "[4.5-9.5s] She screws on another section clockwise, feeds it, and pushes and rotates rather than levering. At "
 "6.5s the rod meets the blockage and stops dead; she works it in short pushes, still turning clockwise, and the "
 "water surface begins to swirl. At 8.5s the blockage gives: the level drops visibly and quickly, a whirlpool "
 "forms over the channel, and the greasy tide-line is exposed on the chamber wall. End: level down two thirds. "
 "[9.5-11.5s] She sits back on her heel, turns her face away from the chamber and breathes out through her mouth "
 "once, then looks back down. She says it flat and relieved: <d>[English] There it goes. That was solid.</d> Her "
 "lips stay closed and still for the rest of the shot. "
 "[11.5-15s] She draws the rods back out hand over hand, still turning clockwise, and lays the wet sections in a "
 "line on the slabs beside her; the last of the water draws away and the benching and channel come clear. The "
 "shot ends on the empty chamber, not her face."),
 byprod=("A greasy dark tide-line is left on the chamber wall as the level falls and stays there; sludge coats "
 "the rod ends and drips onto the slabs as she withdraws them, building a visible trail; splashes darken the "
 "slabs and her boots; her gauntlets go from wet-clean to smeared brown."),
 sound=("An enclosed paved yard with a close hard slap-back off the house wall. The rods knock and scrape against "
 "clay pipe, water sucks and gurgles hard as the blockage gives at 8.5s, then drains away steadily; drips fall "
 "from the rods onto the slabs. The bed ducks under her line and returns after.")
)

for k, v in S.items(): print(f"{k:<16} {len(v):5d} chars  ({len(v)/15.083:.0f}/video-sec)")
json.dump([{'key': k, 'prompt': v} for k, v in S.items()], open('scenes_v8.json', 'w'), indent=1)
