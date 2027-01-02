# LulzBot TAZ 6 (2016)

Printer Museum reconstruction of the North American single-head machine.
The wiring and switch travel are illustrative. Do not use them for service.

* Aleph Objects, Inc. (LulzBot) made the [TAZ 6.03 hardware](https://download.lulzbot.com/TAZ/6.03/).
  The release's COPYING notice offers CC BY-SA 4.0. See the included
  [LICENSE-CC](LICENSE-CC.txt). [Maker parts](maker-parts.csv) identifies the
  136 retained or replaced assembly entries in production_parts/assemblies/taz_full_assembly.fcstd and
  five additional printed parts from production_parts/printed_parts. The order data
  in [parts.csv](parts.csv) comes from BoM_KT-PR0041NA_OCA.ods.
* Johnny Russell and UltiMachine designed [RAMBo](https://github.com/ultimachine/RAMBo)
  based on Arduino MEGA and the RepRap community's work. The 1.3L RAMBo.brd
  layout is [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/)
  under its license.txt. We adapted the top copper, pad and component positions,
  added simplified package shapes, plugs, and lettering, and mounted the board.
* Aleph Objects' TAZ_6_frontal_transpBG.png, TAZ_6_RightQuarterTurn_FullRes.JPG,
  GLCD_TAZ_6_Ready.JPG and OHAI chapters 01–11 supplied color, placement and
  display references. The LCD uses sampled cell states. No photographs,
  manual pages or logo artwork are included. Plain LulzBot and TAZ lettering
  identifies the printer. No endorsement or trademark rights are implied.
* Mean Well's RSP-500 series specification, case 226A, supplies dimensions.
  The supply, contacts and marking are original geometry. The manufacturer's
  drawings, product marks and CAD files are excluded. The fan sizes
  and locations are approximated using the Printer Museum CC0 axial fan
  library. Standard hardware uses catalog geometry and original additions.
* Printer Museum made the tessellations, material assignments, motion,
  wire paths, original guide text and sequence, reel, nozzle, heater, estimates and all rendered pictures.
  [Installed parts](installed.csv) and [estimates](guesses.csv) describe
  the changes. Our adaptation is [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
  You may copy, share and adapt it, including commercially. Give credit, link
  the license, identify changes and distribute adaptations on the same terms.

The 140-step guide follows the order of LulzBot's TAZ 6 assembly instructions.
Printer Museum wrote the guide and animated the parts. The guide and stock
share the adaptation license. [Release comparisons](release-fit.csv) lists
print files and assembly keys, including the four merged X-end features.
[Step table](steps.csv) maps every displayed part to its first installation.
The shared viewer retains its Three.js license in view/lib/LICENSE-three.

## Changes to the 6.03 assembly in this edition

PP-GP0186 uses Aleph Objects' extruder_body_hex_v1.4.1.fcstd. Its history
opens the bearing pocket at PartShape206, then Pad011004002002002005
through Pad011004002002002009 fill it with ribs and concentric rings.
Pocket032002004008 opens the pivot at PartShape231. Pads ending 010,
011 and 012 refill it. We omitted those two sets and their dependent
finishing operations for the installed view. The source calls these
features pads. Their location and interference with the specified moving
parts are the evidence for identifying them as print supports. We reused
the maker's own pocket and later nut seat features. No clearance shape
was drawn. The idler and roller follow the filament plane. The latch
and spring screws have been realigned.

We moved the X motor and pulley to the v2.10 opening, used the four
HD-BT0146 screws from AS-PR0013, and aimed the duct screws and inserts
along the inclined holes. We changed the X belt to an open strip, revised
wire routing and straps, and set slider stops from reconstructed contacts.
See guesses.csv for the uncertain dimensions.
The two mounting screws on each duct fan follow the photographed edge
in assembly chapter 5. The source screw length discrepancy is recorded
in guesses.csv.

The Printer Museum repair adds the ribbed reel, routes the strand,
relocates the arm with its pivot, seats the ties and feed fittings, and
updates the visibility groups and colors. The model and card pictures
are renders of this adaptation. The card retains the published caption.
The quarter view informed the spool, copper-colored PEI and pale lime
tube. The printer
adaptation remains CC BY-SA 4.0 with the RAMBo attribution above.

## Round 5

Printer Museum adjusted fastener seats, the belt, control box, cable
bends, lead insulation, panel type, and guide views. The hot end uses
modeled M4 hardware based on the parts list. Some internal identifiers
retain earlier sizes. The guide tiles show the right sizes. The tube profile follows the Aleph Objects right quarter photo;
the reel is glossy black as in that photo. Both preview images are new renders.
The order list specifies PC-BD0094 revision 1.4L. This model shows the
credited 1.3L substitute, including estimated housings and terminals.

The individual CC BY 3.0 notices for Aleph Objects' bed mount table,
extruder body, idler block, mount, LCD spacer, and wiper mount remain
applicable where used. See [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/).
Sharing and adaptation require attribution and notice of changes. Keep
the applicable share-alike terms for the other parts and the board.
