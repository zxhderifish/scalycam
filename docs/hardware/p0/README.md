# P0 tabletop prototype

Build P0 to answer two questions with real food and dishes. Does the scale return the same weight when a dish is replaced? Can the camera capture the entire rim and the food clearly in the same position?

![Assembled and exploded tabletop scale](ScalyCam-P0-overview.png)

## Parts and printing

Reuse the 224 × 208 mm floating deck from R12. The [A1 PLA project](ScalyCam-P0-A1-PLA.3mf) adds the fixed base on plate 01 and the load spider and optional shim on plate 02. Estimated total is 113.4 g and 3 h 13 min on an A1 with a 0.4 mm nozzle. For a fresh build the deck STL is included in the [CAD bundle](ScalyCam-P0-CAD.zip).

The base is 188 × 172 × 10 mm. The top of the assembled deck is 40 mm above the table. Inspect the [assembly STEP](P0_scale.step) or switch between frames 1 and 2 in [Blender](ScalyCam-P0.blend).

1. Check the actual load-cell threads and available tapped depth. Reference fittings use two M4 × 12 screws and washers at the floating end and two M5 × 12 screws and washers at the fixed end. Seat a 13.5 mm beam directly. Use the 0.8 mm shim at the floating end of a 12.7 mm beam.
2. With the deck off, screw the floating end of the beam to the spider. Fit four ordinary M3 nuts in the deck and attach the spider with four M3 × 12 screws. Fasten the fixed end of the beam through the recessed holes under the base. Check that both heads clear the table.
3. Secure the HX711 on an insulating pad at the rear right of the fixed base. Give the beam wires a slack loop. Check that nothing touches the moving deck or spider.
4. Use a USB data cable at the XIAO ESP32-S3 Sense. Mount the camera on an independent support with its lens facing down, centered 325 mm above the deck. Route the USB cable along that support.

![Cardboard camera bridge dimensions and mounting instructions](ScalyCam-P0-camera-guide.png)

## First bench checks

Use the [USB bench sketch, wiring table and desktop helper](../../../firmware/p0/README.md) to capture a calibrated weight and a VGA JPEG together. The sketch was compiled for the XIAO ESP32-S3 and the desktop capture was checked using simulated serial input. Bench firmware testing on a physical board is pending.

Tare the empty deck. Place a known mass near the center and then near each corner, recording each reading. Lift it off and record the unloaded reading again. Photograph a 320 mm paper circle at the height of a dinner plate rim with the actual camera. Check all four edges and test a real dish in the same position.

The [geometry report](base-check.json) covers beam fitting, screw access and 0.5 mm simulated downward travel. To regenerate the base and repeat the checks, run `python base.py --reference P0_scale.step` from this directory with CadQuery and trimesh installed.

P0 is the bench fixture. The [R12 portable design](../r12/) retains the attached protective cover and a load path from that cover to the fixed chassis. Carrying, enclosure compression and weighing accuracy after transport require a separate physical test.
