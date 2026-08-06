# -*- coding: utf-8 -*-
"""v9 — the ORIGINAL 5-phase format restored, with the job's real dynamics researched first.
Wardrobe is a constant that can never be compressed away (the v8 bug)."""
import json

WEAR = ("Nothing on her legs but the shortest practical work shorts — she is never in trousers, jeans, "
        "overalls or long legwear of any kind at any point")
NOTEXT = "No lettering anywhere: no signs, decals, stickers, labels, plates, or marks on the ground."
PHONE = ("Filmed by a co-worker on a phone: one continuous handheld take, live drift, crooked horizon, "
"highlights clipping white, grainy shadows, flat contrast, one focus hunt, colour straight out of the phone.")
EXPERT = ("She is an expert and it shows: economical, unhurried, precise — she never strains, fumbles or "
"rushes. The job looks easy because she has done it ten thousand times.")
ONLYWHERE = "Material appears ONLY where her tool physically puts it — nothing fills in on its own."

def build(subj, wear, lock, summary, retain, first, final, stage, setting, light, cam, ppe, tool, dyn, beats, byprod, sound):
    return (
f"subject_definitions: <Subject 1> — {subj} SHE WEARS: a {wear}. {WEAR}. PPE: {ppe} "
f"Lock: {lock}.\n\n"
f"summary: {summary}\n\n"
f"retention_analysis: <Subject 1> ([Shot 1]): fully_preserved — identity, {retain}, and her bare legs in "
f"short work shorts, unchanged for 15 seconds; never in trousers at any point; shoulder, arm and waist "
f"thickness identical in the first and last frame; the tool keeps its shape, size and type in every beat.\n\n"
f"detailed_description: FIRST FRAME: {first}\nFINAL FRAME at 15.0s: {final}\n"
f"THE TOOL: {tool}\nHOW THE JOB IS REALLY DONE: {dyn} {ONLYWHERE}\n"
f"STAGE: {stage}\nSET, fixed and persisting: {setting}\nLIGHT: {light}\n"
f"CAMERA, separate from subject motion: {cam}\n{EXPERT}\n"
f"BEATS — normal, hyperlapse, slow-motion, hyperlapse, completion shot. "
f"{beats}\nBYPRODUCT: {byprod}\n{NOTEXT} {PHONE} Nothing enters or leaves frame. THE FINAL FRAME MUST "
f"NOT LOOK LIKE THE FIRST FRAME."
f" || overall_soundscape: {sound} || non_diegetic_music: N/A")

S = {}

S['logsplit'] = build(
 subj=("Nigerian, mid thirties, dark skin, breath showing in the cold; BROAD AND ATHLETIC — square "
 "shoulders, medium bust, visible arm definition, no bulk. Cornrows in a short puff."),
 wear="maroon sports bra and very short frayed denim shorts, bare legs, tan boots",
 lock="face + cornrowed puff + maroon sports bra + very short denim shorts + red wedge-headed splitting axe",
 summary="A woman splits seasoned logs with a splitting axe on a chopping block, cold bright morning.",
 retain="the cornrowed puff, the maroon sports bra, the very short denim shorts and the red splitting axe",
 first=("one whole round stands on the block, a stack of unsplit rounds fills frame left, and the split "
 "pile at frame right holds only three pieces."),
 final=("the split pile at frame right is a clearly grown heap of pale-faced halves and quarters, the "
 "round stack at frame left is visibly smaller, and the block carries fresh bright scars and a scatter of "
 "new bark chips."),
 stage=("Done already: rounds cross-cut to length and barrowed over, the block set level, the first few "
 "rounds split. Left from that step: a chainsaw on its side against the woodshed with its bar cover on, a "
 "wheelbarrow tipped forward by the round stack. NOT present: no sledgehammer, no steel wedges, no "
 "hydraulic splitter, no hatchet."),
 setting=("one chopping block centre, one stack of whole rounds frame-left, one growing split pile "
 "frame-right, one chainsaw against the woodshed behind, one tipped wheelbarrow, frosted grass."),
 light=("Hard low winter sun from behind camera-right, the only source: split faces read bright, long hard "
 "shadows of her and the block are thrown left across the frost, her breath and the flying chips are rimmed. "
 "No fill and no second light — her camera-facing side is shaded and the woodshed interior is black."),
 cam=("static at hip height, three-quarters on from the split-pile side, the block the anchor object, live "
 "handheld drift, no change of angle. She holds the left third and the camera stays on that flank."),
 ppe="clear wraparound glasses on her eyes and dark green gloves on both hands, contrasting with the red axe head.",
 tool=("a SPLITTING AXE — a heavy wedge-shaped red steel head about as wide as her palm, blunt-cheeked and "
 "thick behind the edge so it forces wood apart rather than slicing it, on a straight hickory handle about "
 "as long as her arm. It is not a hammer, not a sledge and not a thin felling axe: the head is a wedge."),
 dyn=("Real splitting technique. She stands a full arm-and-axe length back, feet shoulder width, the round "
 "set on the block so its END GRAIN faces up and an existing radial check faces her. She lifts the axe "
 "overhead with her hands APART on the handle — right hand up near the head, left at the knob — and on the "
 "downswing the right hand SLIDES DOWN the handle to meet the left, which is what generates the head speed. "
 "Her knees bend and her whole body weight drops through the strike so the force goes down into the block, "
 "not out at the arms. She aims the wedge INTO the existing check, never at the centre of a big round. The "
 "wood parts with a dry crack and the halves fall outward off the block on their own."),
 beats=(
 "[0-3s] NORMAL SPEED. Already mid-lift at frame one. The axe comes overhead, her right hand slides down "
 "to meet her left, her knees bend, and the wedge drives into the check — the round splits with a crack and "
 "both halves fall outward off the block. Her lower hand grips the handle so four knuckles and the opposed "
 "thumb are silhouetted against the frost and the handle's highlight breaks where each finger crosses it. "
 "(unchanged: sports bra, very short shorts, bare legs) End: two pale-faced halves on the ground. "
 "[3-6s] HYPERLAPSE, motion smoothly accelerated many times but mechanically correct — every cycle is the "
 "same real sequence: she sets a piece up on the block by hand, steps back, lifts, hands slide together, "
 "knees bend, it splits, the pieces fall. Round after round. The split pile grows visibly and the round "
 "stack shrinks. (unchanged: sports bra, very short shorts, bare legs) End: split pile clearly larger. "
 "[6-9s] SLOW MOTION at about seventy percent speed. She rests the axe head on the block, leans on the "
 "handle with both forearms, and her chest rises and falls twice; her breath clouds hard in the cold and "
 "drifts through the low sun; she shakes out her right hand once and rolls a shoulder. (unchanged: sports "
 "bra, very short shorts, bare legs, glasses.) End: standing easy, axe on the block. "
 "[9-13s] HYPERLAPSE resumes. Set, lift, slide, split, again and again, and between them she stacks the "
 "split pieces into a rough row at frame right with two hands. End: the row built and the round stack down "
 "to its last two. "
 "[13-15s] NORMAL SPEED, THE COMPLETION SHOT. She splits the final round, stands the axe head-down against "
 "the block, and steps back so the whole finished job fills the frame — the grown split pile and the "
 "stacked row on one side, the empty ground where the rounds were on the other. The shot ends on the "
 "finished wood, not on her face."),
 byprod=("Bark chips and splinters fly at every strike and settle on the frost around the block, building "
 "a scatter that stays; her gloves and bare shins pick up bark dust; her breath clouds heavier as the clip "
 "goes on."),
 sound=("An open frosted yard with a short crisp echo off the woodshed. Each strike is a dry hard crack "
 "followed by halves knocking onto frozen ground; during the hyperlapse the cracks come fast and regular; "
 "her breathing is audible and cold. No voices.")
)

S['pointing'] = build(
 subj=("Vietnamese, early thirties, warm skin; VERY SLIM AND LIGHT — petite, fine-boned, small bust, "
 "narrow hips, quick and precise. Black hair in a high tight bun."),
 wear="olive sports bra and very short khaki work shorts, bare legs, dusty trainers",
 lock="face + high tight bun + olive sports bra + very short khaki shorts + red-handled hawk and narrow pointing trowel",
 summary="A woman repoints a raked-out brick wall with a hawk and pointing trowel, warm still evening.",
 retain="the high tight bun, the olive sports bra, the very short khaki shorts, the red-handled hawk and the narrow pointing trowel",
 first=("every joint in the working area is raked out and EMPTY — deep dark recesses reading as a grid of "
 "black lines, with no fresh mortar anywhere on the wall."),
 final=("the lower six courses are fully pointed, every joint packed flush with pale fresh mortar so the "
 "wall reads as clean bright lines against the brick, while the courses above her reach are still raked out "
 "and black — and mortar droppings lie on the board below."),
 stage=("Done already: joints raked out to depth, dust brushed from them, the wall damped down, the mortar "
 "mixed stiff enough to hold its shape. Left from that step: a plugging chisel and lump hammer on the board, "
 "a churn brush on the tub rim. NOT present: no render float, no bricks or laying trowel, no sealant gun."),
 setting=("one brick wall filling frame, one scaffold board on two trestles at its foot, one black mortar "
 "tub frame-right, one plugging chisel and lump hammer on the board, one churn brush on the tub rim."),
 light=("Low warm evening sun from frame left raking almost along the wall face: it catches every arris, "
 "throws each still-empty joint into hard black shadow, and makes each newly filled joint read bright by "
 "contrast. No fill and no second light — her camera-facing side is shaded and the underside of every brick "
 "stays dark."),
 cam=("one slow tilt up — static on the lowest courses for six seconds, then rising with her work and "
 "holding — three-quarters on with the wall the anchor. She holds frame-right; the camera stays on the sun "
 "side and never crosses."),
 ppe="clear safety glasses on her eyes and grey nitrile gloves on both hands, contrasting with the red hawk handle.",
 tool=("a HAWK — a flat square board about the size of a dinner plate with a short red vertical handle "
 "under its centre, carried level on her left hand — and a NARROW POINTING TROWEL, a thin steel blade about "
 "as long as her hand and only two fingers wide, sized to match the joint."),
 dyn=("The real repointing technique, and it is the whole point of this clip. She holds the hawk LEVEL and "
 "presses its edge flat against the wall DIRECTLY BENEATH the joint she is filling, so it forms a shelf. "
 "With the trowel she cuts a thin sausage of mortar off the pile, then PUSHES that sausage horizontally off "
 "the hawk and INTO the open joint with a firm sliding stroke of the trowel, pressing it back hard to pack "
 "the recess solid. She fills the vertical PERP joints first, then the horizontal BED joint beneath them. "
 "Mortar enters a joint only at the moment the trowel pushes it in, and only into the joint she is working "
 "— no joint ever fills itself, and no mortar appears in a joint she has not yet reached."),
 beats=(
 "[0-3s] NORMAL SPEED. Already working at frame one. Her left hand carries the hawk level, four fingers "
 "hooked under its handle and the thumb opposed on top, the red handle's highlight breaks where each finger "
 "crosses it. She sets the hawk's edge against the wall under a perp, cuts a sausage with the trowel and "
 "pushes it into the joint, then presses it back twice to pack it. That one joint goes from black recess to "
 "packed pale mortar; every other joint stays empty. (unchanged: sports bra, very short shorts, bare legs) End: one perp filled. "
 "[3-6s] HYPERLAPSE, motion smoothly accelerated but mechanically correct — every cycle is the same real "
 "sequence: hawk to the wall, cut, push, press, move along. Perps first along the course, then the bed joint "
 "under them, then up a course and repeat. The filled area spreads sideways and upward one joint at a time "
 "and only where the trowel has been. (unchanged: sports bra, very short shorts, bare legs) End: four courses "
 "pointed. "
 "[6-9s] SLOW MOTION at about seventy percent speed. She lowers the hawk to her hip, tips her head to sight "
 "along the finished joints against the low raking sun to check they are all packed to the same depth, and "
 "wipes the back of her wrist across her temple; brick dust drifts in the light. (unchanged: sports bra, very short shorts, bare legs) End: satisfied, hawk coming back up. "
 "[9-13s] HYPERLAPSE resumes. Two more courses go in the same way, and she scrapes the surplus off the "
 "hawk back into the tub between loads. End: six courses fully pointed. "
 "[13-15s] NORMAL SPEED, THE COMPLETION SHOT. She sets the hawk on the board, takes the churn brush and "
 "sweeps it once along the finished courses so the joints come up crisp and the loose dust falls away, then "
 "steps aside so the pointed wall fills the frame — crisp bright joints below, black empty joints still "
 "above. The shot ends on the wall, not on her face."),
 byprod=("Mortar snots drop from the hawk down the wall face and onto the board below, building a scatter "
 "that stays; brushed dust hangs visibly in the low sun; mortar dries pale grey on her gloved knuckles and "
 "smears on one bare thigh where she rested the hawk."),
 sound=("An enclosed yard with a close hard slap-back off brick. The trowel scrapes and taps on brick "
 "repeatedly, mortar drops onto the board with soft wet knocks; the hyperlapse turns this into a fast even "
 "rhythm; the churn brush rasps at the end. Evening birds behind. No voices.")
)

S['roller-paint'] = build(
 subj=("Colombian, early thirties, warm brown skin; CURVY AND FULL-FIGURED — soft waist, wide hips, heavy "
 "bust, strong shoulders under the softness. Dark curls clipped up, ringlets escaping."),
 wear="cream sports bra and very short paint-flecked denim shorts, bare legs, canvas shoes",
 lock="face + clipped dark curls + cream sports bra + very short denim shorts + yellow roller frame on a pole",
 summary="A woman rolls a long interior wall from white primer to deep terracotta, bright midday.",
 retain="the clipped curls, the cream sports bra, the very short denim shorts and the yellow roller frame",
 first=("the wall is flat white primer from end to end with no colour on it anywhere, only a narrow "
 "terracotta cut-in line already brushed along the ceiling edge and the skirting."),
 final=("two thirds of the wall is solid wet terracotta in one even field with no roller tracks and no "
 "missed patches, meeting the cut-in line invisibly, and the remaining third at frame right is still bare "
 "white primer with a clean wet edge between them."),
 stage=("Done already: the wall filled and sanded, the edges and skirting cut in by brush, the tray filled. "
 "Left from that step: a cutting-in brush laid across the tray corner, a filling knife on the windowsill. "
 "NOT present: no masking tape being applied, no sandpaper in use, no spray gun."),
 setting=("one long bare wall, one paint tray with a ribbed grid on the dust sheet frame-left, one brush "
 "across its corner, one stepladder folded against the far wall, one sash window frame-right."),
 light=("One large window at frame right is the only source, raking sideways along the wall: it makes the "
 "wet paint read glossy and the dry primer dead matte, and throws a soft shadow of her left across the wall. "
 "No fill, no lamp — the left end of the wall falls into shadow and her camera-facing side is dim."),
 cam=("one slow truck right, tracking her along the wall at chest height, three-quarters on with the wall "
 "the anchor running away to frame right. She holds the left third; the camera stays on the window side."),
 ppe="clear safety glasses on her eyes; bare hands, paint-flecked.",
 tool=("a ROLLER — a fluffy sleeve about as long as her forearm on a yellow wire frame screwed to a short "
 "pole, and a ribbed plastic TRAY whose sloped upper half is dry and ridged for rolling off."),
 dyn=("Real rolling technique. She dips only the lower third of the sleeve into the paint well, then rolls "
 "it up and down the tray\'s ribbed slope three or four times so the sleeve loads evenly and sheds its "
 "excess — never a dripping roller. On the wall she lays a big open W about the height of her reach and the "
 "width of her arm span, then fills between its strokes WITHOUT reloading, spreading what is already on the "
 "sleeve. She finishes each section by laying off — light straight vertical passes from top to bottom in one "
 "direction — which is what removes the tracks. She always starts the next section into the WET EDGE of the "
 "last one so no join shows."),
 beats=(
 "[0-3s] NORMAL SPEED. Already loading at frame one: three passes up the ribbed slope, the sleeve turning "
 "even terracotta. She lays the W on the white wall in one continuous movement — colour appearing exactly "
 "under the sleeve and nowhere else. Her right hand grips the pole so four knuckles and the opposed thumb "
 "are silhouetted against the pale wall and the pole\'s highlight breaks where each finger crosses it; her "
 "left steadies it low. (unchanged: sports bra, very short shorts, bare legs) End: one wet W of colour on white. "
 "[3-6s] HYPERLAPSE, accelerated but mechanically correct — every cycle is the same real sequence: dip, roll "
 "off, W, fill in, lay off, step right into the wet edge. The terracotta field spreads steadily along the "
 "wall and the white shrinks. (unchanged: sports bra, very short shorts, bare legs) End: half the wall colour. "
 "[6-9s] SLOW MOTION at about seventy percent. She lowers the roller, steps back, and tips her head to read "
 "the wet sheen sideways against the window light for missed patches; she blows an escaped ringlet off her "
 "cheek and pushes it back with the inside of her wrist, keeping her painty fingers clear of her face. "
 "(unchanged: sports bra, very short shorts, bare legs) End: satisfied, roller coming back up. "
 "[9-13s] HYPERLAPSE resumes. Section after section, always into the wet edge, laying off each one. End: two "
 "thirds of the wall solid terracotta. "
 "[13-15s] NORMAL SPEED, THE COMPLETION SHOT. She lays off the last section top to bottom in three unbroken "
 "vertical passes, lifts the roller away and steps back so the finished wall fills the frame — one even wet "
 "terracotta field meeting the cut-in line invisibly, white primer still waiting at frame right. The shot "
 "ends on the wall, not on her face."),
 byprod=("A fine terracotta spatter builds on the dust sheet under the roller and stays; flecks collect on "
 "her bare shins and the backs of her hands and accumulate through the clip; the tray well empties visibly."),
 sound=("A bare empty room with a bright hard slap-back off plaster and boards. The roller\'s wet nap "
 "sound dominates — a soft tacky hiss on each pass, a rattle as it runs up the tray ribs — and the "
 "hyperlapse turns it into a fast even rhythm. Distant traffic beyond the window. No voices.")
)

S['turf'] = build(
 subj=("Māori, late twenties, brown skin shining with sweat; HEAVY-SET AND POWERFUL — broad, thick through "
 "the back and arms, full-figured and genuinely strong. Black hair shaved at the sides, short topknot."),
 wear="black sports bra and very short olive work shorts, bare legs, muddy boots",
 lock="face + shaved sides with short topknot + black sports bra + very short olive shorts + green turf rolls",
 summary="A woman lays rolls of turf over a prepared bed and turns bare soil into lawn, warm overcast morning.",
 retain="the shaved sides and topknot, the black sports bra, the very short olive shorts and the turf rolls",
 first=("the garden is bare raked soil from the path to the far fence, fine and level and completely brown, "
 "with a stack of rolled green turf on the path and only one row already laid along the path edge."),
 final=("a continuous green lawn covers two thirds of the plot in staggered rows with tight invisible "
 "joints, the remaining third at the far end still bare brown soil, and the turf stack on the path is "
 "visibly smaller."),
 stage=("Done already: the bed rotavated, levelled, firmed and raked fine, pre-turf feed spread, the first "
 "row laid straight along the path. Left from that step: a landscape rake laid on the path, a half-empty "
 "feed bag, a scaffold board lying on the laid turf to kneel on. NOT present: no seed, no sprinkler or hose "
 "running, no mower."),
 setting=("one rectangular soil plot, one stack of rolled turf on the path frame-left, one landscape rake, "
 "one scaffold board on the laid turf, one feed bag, a close-board fence at the far end."),
 light=("Flat warm overcast from the whole sky, the only source: it lights the green evenly and makes the "
 "wet soil read dark, with only a soft short shadow under each turf edge. No hard sun, no fill, no second "
 "light — the fence line and the far corner stay dull and the underside of each roll is black."),
 cam=("one slow push in along the row direction, static for six seconds then creeping forward and holding, "
 "three-quarters on with the laid row the anchor running away to the fence. She holds frame-right and the "
 "camera stays on the path side."),
 ppe="dark grey gloves on both hands, contrasting with the green turf.",
 tool=("ROLLS OF TURF — each one a heavy sausage of soil-backed grass about as long as her arm span and as "
 "thick as her forearm, damp and dark on the underside, and a LANDSCAPE RAKE with a wide flat aluminium head "
 "used only reversed, back-down, to firm the turf."),
 dyn=("Real turfing technique, and the discipline is that she NEVER walks on the prepared soil. She works "
 "forward from the row already laid, kneeling on a scaffold board laid across the finished turf. She sets a "
 "roll down at the start of the new row, then unrolls it AWAY from herself in one push so it lands flat and "
 "unstretched — turf is never dragged or pulled to fit. Each row is staggered like brickwork so the joints "
 "in one row land at the middle of the row below. She butts each roll hard up against its neighbour with her "
 "palms so there is no gap at all, tears the last piece to length by hand rather than stretching it, then "
 "firms the whole row down with the BACK of the rake head, tapping, not raking."),
 beats=(
 "[0-3s] NORMAL SPEED. Already kneeling on the board at frame one. She lifts a roll from the stack against "
 "her chest, sets it at the row start half a roll offset from the joint below, and pushes it away from "
 "herself so it unrolls flat across the soil in one clean movement — green appearing exactly along its path "
 "and nowhere else. Her hands grip the roll so four fingers and the opposed thumb sink into the turf edge "
 "and the roll\'s highlight breaks where each finger crosses it. (unchanged: sports bra, very short shorts, "
 "bare legs) End: one roll laid, its joint staggered against the row below. "
 "[3-6s] HYPERLAPSE, accelerated but mechanically correct — every cycle is the same real sequence: lift, "
 "set offset, unroll away, butt the joint tight with both palms, tap it down with the back of the rake, "
 "shuffle the board forward. Row after row, the green advancing across the brown in staggered courses. "
 "(unchanged: sports bra, very short shorts, bare legs) End: half the plot green. "
 "[6-9s] SLOW MOTION at about seventy percent. She sits back on her heels on the board, presses both palms "
 "into her lower back and arches, her chest rising and falling; she wipes her forearm across her jaw leaving "
 "a soil smear and looks down the tight joint line she has just laid. (unchanged: sports bra, very short "
 "shorts, bare legs) End: back to her knees, reaching for the next roll. "
 "[9-13s] HYPERLAPSE resumes. More rows, and she tears the last piece of each row to length by hand and "
 "presses the offcut into the gap rather than stretching a roll. End: two thirds of the plot green. "
 "[13-15s] NORMAL SPEED, THE COMPLETION SHOT. She taps the final row down with the back of the rake, stands "
 "off the board and steps onto the path, and the finished lawn fills the frame — continuous green with "
 "invisible joints running away to the bare brown strip still waiting at the fence. The shot ends on the "
 "lawn, not on her face."),
 byprod=("Loose soil crumbs shake off every roll and scatter over the laid green, staying where they fall; "
 "torn turf offcuts collect in a small pile beside her; her gloves, bare knees and shins darken with soil "
 "progressively; the roll stack on the path visibly shrinks."),
 sound=("An open garden with no reverb, soft air and distant birds. Turf rolls land with a heavy damp thud, "
 "the rake back taps hollow on the new lawn, soil crumbles; the hyperlapse turns the thud-and-tap into a "
 "fast regular rhythm. No voices.")
)

S['tile-splashback'] = build(
 subj=("Korean, late twenties, warm skin; LEAN AND WIRY — small-framed, narrow shoulders and hips, ropey "
 "forearms, flat and athletic. Black hair in a short braid."),
 wear="slate sports bra and a very short denim mini-skirt, bare legs, canvas shoes",
 lock="face + short black braid + slate sports bra + very short denim mini-skirt + notched trowel and white metro tiles",
 summary="A woman tiles a kitchen splashback in white metro tiles, bright midday.",
 retain="the short braid, the slate sports bra, the very short denim mini-skirt and the notched trowel",
 first=("the splashback area is bare grey backing board from the worktop to the wall units, with only one "
 "levelled batten pinned along the bottom and no tile or adhesive on it anywhere."),
 final=("three full courses of white metro tiles are set in a clean half-bond running the length of the "
 "splashback, every joint carrying a spacer and every tile flush, while the board above the third course is "
 "still bare grey and waiting."),
 stage=("Done already: the board fixed and primed, the level batten pinned across the bottom, the setting-out "
 "line marked, the adhesive mixed. Left from that step: a spirit level lying on the worktop, a bucket of "
 "adhesive with the mixing paddle across it, a bag of spacers open. NOT present: no grout or grout float, no "
 "sponge and bucket for washing off, no silicone gun."),
 setting=("one kitchen splashback area, one worktop below it carrying the level and the spacer bag, one "
 "adhesive bucket with a paddle at frame right, one levelled batten across the bottom, wall units above."),
 light=("A window behind the camera at frame left is the only source: it rakes across the tiles so every "
 "adhesive ridge and every tile edge throws a small hard shadow to the right, and it makes the wet adhesive "
 "gleam. No fill and no downlight — the underside of the wall units and her camera-facing side stay dim."),
 cam=("static at worktop height, three-quarters on, the batten line the anchor running away to frame right, "
 "live handheld drift, no change of angle. She holds the left third; the camera stays on the window side."),
 ppe="clear safety glasses on her eyes and blue nitrile gloves on both hands, contrasting with the white tiles.",
 tool=("a NOTCHED TROWEL — a flat rectangular steel blade about as long as her hand with square teeth cut "
 "along two edges — and WHITE METRO TILES, flat rectangles about twice as long as they are tall, each about "
 "the size of her palm."),
 dyn=("Real tiling technique. She loads adhesive onto the board with the flat edge of the trowel, then combs "
 "it out holding the NOTCHED edge at about forty-five degrees so it leaves even parallel ridges of a "
 "consistent depth — never swirls, never flat. She spreads only about a square arm\'s reach at a time so it "
 "cannot skin over. Each tile is placed onto the ridges and pressed with a small TWIST of the wrist, which "
 "collapses the ridges and beds it — that twist is the whole skill. She pushes a spacer into every joint as "
 "she goes and lays the courses in half-bond, each tile centred on the joint below. She checks the level "
 "across every few tiles and taps any proud one down with the heel of her hand."),
 beats=(
 "[0-3s] NORMAL SPEED. Already combing at frame one: adhesive laid on with the flat edge, then combed into "
 "even parallel ridges at forty-five degrees across an arm\'s reach of board. She sets the first tile on the "
 "batten, presses and twists, and pushes two spacers in beside it. Her right hand holds the trowel so four "
 "knuckles and the opposed thumb are silhouetted against the pale board and the handle\'s highlight breaks "
 "where each finger crosses it. (unchanged: sports bra, very short mini-skirt, bare legs) End: ridged "
 "adhesive and one tile bedded on the batten. "
 "[3-6s] HYPERLAPSE, accelerated but mechanically correct — every cycle is the same real sequence: comb, "
 "place, twist, spacer, next; level checked across every few tiles. The first course runs out along the "
 "batten and the second starts in half-bond, each tile centred on the joint below. (unchanged: sports bra, "
 "very short mini-skirt, bare legs) End: two courses set. "
 "[6-9s] SLOW MOTION at about seventy percent. She lays the spirit level across the top course and sights "
 "along it, taps one proud tile down with the heel of her hand, then straightens and shakes out her right "
 "wrist once; adhesive is drying pale on her gloves. (unchanged: sports bra, very short mini-skirt, bare "
 "legs) End: level set aside, back to the trowel. "
 "[9-13s] HYPERLAPSE resumes. The third course goes on the same way, and she scrapes the squeeze-out from "
 "the joints with the trowel corner before it can set. End: three full courses in half-bond. "
 "[13-15s] NORMAL SPEED, THE COMPLETION SHOT. She sets the last tile of the third course, presses and "
 "twists it home, pushes in its spacers and steps back so the finished splashback fills the frame — three "
 "clean courses of white metro in half-bond with every joint spaced, bare grey board still above. The shot "
 "ends on the tiling, not on her face."),
 byprod=("Adhesive squeezes out between tiles and is scraped back into the bucket, leaving clean joints; "
 "combed ridges stay visible on the uncovered board ahead of her work; adhesive dries pale on her gloves and "
 "one smear collects on her bare thigh where she leans against the worktop."),
 sound=("A hard kitchen with a bright tight slap-back off units and board. The trowel scrapes and rings as "
 "it combs, tiles press on with a soft suck, spacers click in, the heel of her hand taps hollow on a proud "
 "tile; the hyperlapse turns this into a fast even rhythm. No voices.")
)

for k, v in S.items(): print(f"{k:<16} {len(v):5d} chars")
json.dump([{'key': k, 'prompt': v} for k, v in S.items()], open('scenes_v9.json', 'w'), indent=1)
