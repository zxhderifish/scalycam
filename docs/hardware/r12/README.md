# ScalyCam R12

R12 is a folding kitchen scale with a flat weighing surface and an overhead Seeed Studio XIAO ESP32-S3 Sense camera. The one-piece cover opens with a front thumb release and folds with the camera arm. The camera sits 325 mm above the weighing surface. The closed assembly measures 315 × 339.5 × 65.6 mm, excluding feet.

![Folded scale, deployed scale and a 300 mm dinner plate on the weighing surface](previews/ScalyCam-R12-three-views.png)

## Design files

| File | Contents |
| --- | --- |
| [Blender assembly](ScalyCam-R12.blend) | Frames 1–4 show the scale open, with a 300 mm plate, folded and exploded. |
| [CAD package](ScalyCam-R12-CAD.zip) | Operating and stowed STEP assemblies, printable STL parts, parametric Python source and geometry checks. |
| [Assembly and first-article guide](ScalyCam-R12-Assembly.md) | Fasteners, electronics, battery and cable routing, assembly order and bench checks. |

## Print projects

The projects use PLA, a 0.4 mm nozzle and a textured PEI plate. The overnight jobs cover a subset of the eight-plate build. On the H2C, plate 01 tests the latch before printing the full cover on plate 07.

| Printer | Project | Parts |
| --- | --- | --- |
| H2C | [Complete eight-plate project](ScalyCam-R12-H2C-PLA.3mf) | All printed parts and fit samples. |
| H2C | [Single-plate chassis job](ScalyCam-R12-H2C-night-PLA.3mf) | Integrated chassis, approximately 8 h 46 min. |
| A1 | [Single-plate deck and latch job](ScalyCam-R12-A1-night-PLA.3mf) | Weighing surface, release sample and keeper sample, approximately 5 h 24 min. |

![Eight H2C build plates with their parts and estimated print times](previews/ScalyCam-R12-plates.png)

## Components and controls

![Exploded assembly with the camera board, HX711 amplifier, load cell and battery labeled](previews/ScalyCam-R12-exploded-labeled.png)

The R12 release has a wider opening below the button for fingertip access. The small release and keeper samples reproduce the installed geometry for a fit check.

![Same-scale comparison of the recessed R11 button and the open R12 thumb release](previews/ScalyCam-R12-release-comparison.png)

## Prototype status

CAD checks covered 406 joint and lock positions. Physical checks remain for latch retention, cooled cover flatness, tipping under a sideways push and scale zero after transport. The assembly guide describes how to test each on the first print.

![Closed enclosure beside the deployed scale](previews/ScalyCam-R12-overview.png)

## Vendor reference geometry

The public Blender assembly uses schematic primitives for the Seeed Studio XIAO ESP32-S3 Sense and the CyberBrick battery pack, power switch and controller. Their placement is preserved in all four views. The PNG previews are the original R12 renders.

The CAD package contains the ScalyCam print geometry and the recorded R12 validation results. To repeat the camera clearance checks in `r12/transport.py` and `r12/engineering.py`, download [Seeed Studio's XIAO ESP32-S3 Sense 3D model](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32S3/res/seeed-studio-xiao-esp32s3-sense-3d_model.zip). Extract `Seeed Studio XIAO-ESP32-S3-Sense.step` into the unpacked CAD package at `sense/Seeed Studio XIAO-ESP32-S3-Sense.step`. The reference STEP used in R12 has SHA-256 `a37c6b41d5660cd3310fea05edde0238762fe00da4de623936b7ca66814cb698`.

The ScalyCam hardware and its design documentation are licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Attribution: zxhderifish, ScalyCam. See the [hardware license notice](../README.md#license). Obtain vendor files directly from their respective manufacturers under their applicable terms.
