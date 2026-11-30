# ScalyCam P0 USB bench test

Use the XIAO ESP32-S3 Sense camera and HX711 to save one local VGA JPEG and its calibrated weight. The board averages six fresh load-cell samples and then requests the camera frame. Keep the dish still until the PC confirms the capture.

## Wire with USB disconnected

| XIAO | HX711 module |
| --- | --- |
| 3V3 | VCC (and digital VDD if your module has separate supply inputs) |
| GND | GND |
| D4 / GPIO5 | DT / DOUT |
| D5 / GPIO6 | SCK / CLK |

Connect the four bridge leads to E+, E-, A+, A- according to the markings or datasheet for the actual beam. Confirm the amplifier module supports 3.3 V. Fit the Sense camera expansion board and its camera connector. Power the bench from the XIAO USB-C **data** cable. Route camera and amplifier cables clear of the moving scale. The P0 bench uses channel A, gain 128.

## Install the bench sketch

Open ScalyCamP0/ScalyCamP0.ino in Arduino IDE. Select the Espressif board package version 2.0.16, board **XIAO_ESP32S3**, **OPI PSRAM** and **USB CDC On Boot: Enabled**. Select the board's USB port. Uploading the sketch replaces the program on that board. Close Serial Monitor before starting the desktop helper. This package contains source and was compiled for this combination.

## Run from the extracted folder

Use Python 3 and install pyserial once. In Windows PowerShell:

    python -m pip install pyserial
    python -m serial.tools.list_ports
    python bench.py COM7

Replace COM7 with the actual port. Follow the prompts to read the empty deck, add a known reference mass, remove it, and tare with your empty dish. Add food and press Enter. Each capture creates a folder beneath captures containing camera.jpg and weight.json. Use t to tare again and q to finish. Each new run calibrates again. The reference should be large enough to give a clear change and remain within the actual beam rating.

## First check

Capture a known mass distinct from the calibration reference, compare the reported grams, remove it, and check return to zero. Photograph a centered 320 mm paper circle and inspect all four edges. Sensor variant, camera cropping, exposure and wiring need a real bench check. Reported decimal places are display precision. Calibration establishes a scale factor and does not establish measurement accuracy.

Camera wiring follows the [Seeed XIAO ESP32-S3 Sense camera example](https://wiki.seeedstudio.com/xiao_esp32s3_camera_usage/). Clock timing and channel selection follow the [HX711 datasheet](https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf).
