# LulzBot TAZ Pro • KT-PR0050NA

## Assembly and components

[TAZ Pro release 1.0.7](https://download.lulzbot.com/TAZ/TAZ_Pro/v1.0.7/),
Aleph Objects, Inc. / LulzBot. The assembly is the March 6, 2019
production_parts/assemblies/sub_assemblies/final_assembly.iges. The archive
COPYING grants GPL v3 or later and/or CC BY-SA 4.0 unless otherwise noted.
This adaptation uses [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
See LICENSE-CC.txt, sections 2 and 3. Retain credit, this notice and license
when sharing the adaptation. No endorsement is implied.

[maker-parts.csv](maker-parts.csv) is part of these credits. Each row names
one source body, release part where identified, assembly group and referenced
part file. All rows credit the above assembly author, assembly file and
license. The names identify objects in that file, not separate downloads
from component vendors. No individual author is identified in its IGES
header. The catalog includes the missing cap and all replaced references.

The March assembly supplies the USB board G011, display stack G004 and
G006–008 and tool interface G107. Their production references include
PC-BD0114 USB Reader Rev C, PC-BD0117 LCD and PC-BD0111 interface Rev D.
These three boards use the assembly geometry. The same assembly attribution
covers the rods, drives, bushings, rails, belts, toolheads, frame, covers,
bed, electronics case and other bodies named in the catalog.

The production bill of materials BoM_TAZ_Pro_KT-PR0050NA_OCA.csv, printed
parts GP_reference.ods and harness sheets EL-HR0140, 0141, 0154, 0157,
0168 and EL-FA0061 are LulzBot references from that release. The same
CC BY-SA 4.0 choice applies. They supply facts about sizes, colors,
connectors, wiring and hardware. No documents are included in the page.

## Images and marks

* The TAZ Pro quick-start cover image taz-pro-qsg.jpg is credited to
  Aleph Objects, Inc. / FAME 3D (LulzBot), CC BY-SA 4.0, in the supplied
  museum photos.yaml. [Source](https://download.lulzbot.com/TAZ/TAZ_Pro/QSG/TAZProQSG_2_10_23.pdf).
  It guided the stance, paint, stripe shapes, green drill and two spools.
  The screen and side LulzBot triangle and lettering, TAZ PRO wordmark
  and rocker symbols are new simplified outlines based on the cover.
  No photo, manual text, manual page or original graphic file is included.
  Copyright permission does not grant trademark rights. The marks identify
  the depicted machine only.
* The earlier Archim photograph in the board release guided the component
  colors only. The photographer and a separate photo license are unknown.
  No board photograph is included.
* All comparison renders were created for this reconstruction. No comparison
  pictures ship with the browser model.

## Archim2 by UltiMachine

**Modified by Printer Museum on 2027-01-01 under CERN OHL v1.2.**
The [original release](https://download.lulzbot.com/TAZ/TAZ_Pro/v1.0.7/production_parts/electronics/Archim/)
includes Archim.PcbDoc, the 2.1a schematic, component list, placements,
assembly export and panel notes. This visual adaptation changes the
representation, adds independent component shapes and mounting details,
simplifies the surface layers and places the board inside the tower.
Production calls for 2.2b. The supplied layout is 2.1a.

[License and warranty disclaimer](cern_ohl_v_1_2.md). Keep notices and
the license with copies. For modifications identify the author, date
and changes, share under CERN OHL v1.2 or an applicable later version
and make the editable documentation available. The board documentation
is here beside the model in [archim.py](archim.py), [display.py](display.py)
and [packages.csv](packages.csv). It remains under the board license
separately from the printer. The package list identifies every redrawn
footprint, including those with embedded models. No vendor body is copied.

PP-MP0234, Archim board heat sink, is the LulzBot drawing supplied
as production_parts/machined_parts/board_heatsink/Archim_board_heatsink.step.
The BOM lists Precision Metal Manufacturing, LLC. The plain aluminum
bar uses its original dimensions under the printer release terms above.

## Adaptations and viewer

The TAZ Pro reconstruction contributors drew the replacements, component
estimates, guides, carrier links, filaments, wiring and optional props and
placed standard fastener geometry. The contributed printer geometry is shared under
CC BY-SA 4.0. Changes include placement, colors, motion, simplified
outlines and reduced display tessellation. Independent production parts
were not tested on a physical machine.

The guide follows the production BOM groupings for the bed, frame, tower,
tool and harnesses. The assembly instructions directory contains a pointer
to an external site. The sequence within and between those groups is ours
where the release gives no order. The steps and illustrations are original.
The guide describes this model and does not certify a physical build.

The new PP-GP0408 cap is an independent outline based on the missing
G225 envelope and the quick-start cover. Its lime wordmark, the red and
black fan leads, translucent reel and drill trigger use the same cover
reference and attribution above. The fan pair and connector drawings are
our interpretations of release BOM items AS-CB0093 and AS-CB0094,
EL-MS0480 and EL-MS0479, PC-CN0100 and PC-CN0099. No separate connector
vendor model is reproduced. The model and guide use the same CC BY-SA
4.0 license. Share adaptations under that license with credit and a
description of changes. Trademark rights remain with their holders.

The application uses the supplied Printer Simulations viewer and guide
player. Its distribution is separate from the model license. Three.js,
OrbitControls and RoomEnvironment are by the three.js authors, MIT,
see view/lib/LICENSE-three. The carrier addition adapts the contributors'
earlier bend solver to the shared viewer.

## Carrier and bed repair

Printer Museum drew the carrier tongues and mounts, the visible return
of the bed power pair and its contacts for this adaptation. The source
drawings are EL-HR0140 and EL-HR0141 in production_parts/electronics/
external_harness in the LulzBot release linked above. The drawings
identify igus 06-20-028-0 and 06-30-028-0 links, E2-100-20-12 and
E2-100-30-12 mounts and Anderson EL-MS0008 housings with EL-MS0010
contacts. The mount shapes, contact profiles and lead paths are estimates.
No supplier geometry is included for them. The same CC BY-SA 4.0 terms
apply. The repair also adjusts the winding seat, switch groups, frame
hardware finish, display, head lettering and reel colors.

The twin tube support represents the PP-GP0415 clamp at the two measured
AS-PR0149 tube ends. Its split collars and the black reel ribs are original
approximations by Printer Museum under the same license. The tube paths
in the guide use the parked points from the player.

## Color and marking repair

Printer Museum sampled the LulzBot Quick Start Guide cover for the head,
cabinet, print bed, sample, and filament colors. The feed tube band,
shroud warning, and reel label are independent approximations under the
same CC BY-SA 4.0 terms. The label carries no copied serial number.

The PRO badge and the letter O of the LulzBot marking were redrawn from a maker photo.
