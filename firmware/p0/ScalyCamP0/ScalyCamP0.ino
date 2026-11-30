#include <Arduino.h>
#include "esp_camera.h"

#if !defined(ARDUINO_XIAO_ESP32S3) || !defined(BOARD_HAS_PSRAM) || !ARDUINO_USB_CDC_ON_BOOT
#error Select XIAO_ESP32S3 with OPI PSRAM and USB CDC On Boot enabled.
#endif
static_assert(D4 == 5 && D5 == 6, "Unexpected XIAO D4 / D5 GPIO mapping");
constexpr int DT = D4;
constexpr int CLK = D5;
portMUX_TYPE clockLock = portMUX_INITIALIZER_UNLOCKED;
esp_err_t cameraStatus;

bool readAdc(int32_t &out) {
  unsigned long start = millis();
  while (digitalRead(DT) == HIGH) {
    if (millis() - start > 1200) return false;
    delay(1);
  }
  uint32_t value = 0;
  // Keep each high pulse below the HX711 power-down threshold.
  portENTER_CRITICAL(&clockLock);
  for (int bit = 0; bit < 24; ++bit) {
    digitalWrite(CLK, HIGH);
    delayMicroseconds(1);
    value = (value << 1) | digitalRead(DT);
    digitalWrite(CLK, LOW);
    delayMicroseconds(1);
  }
  // 25 total pulses select channel A, gain 128, for the next conversion.
  digitalWrite(CLK, HIGH);
  delayMicroseconds(1);
  digitalWrite(CLK, LOW);
  portEXIT_CRITICAL(&clockLock);
  out = (value & 0x800000) ? int32_t(value) - 0x1000000 : int32_t(value);
  return true;
}

bool sample(int32_t &raw) {
  int32_t value;
  if (!readAdc(value)) return false; // Flush the conversion that predates the command.
  int64_t total = 0;
  for (int i = 0; i < 6; ++i) {
    if (!readAdc(value) || value == 8388607 || value == -8388608) return false;
    total += value;
  }
  raw = total / 6;
  return true;
}

esp_err_t startCamera() {
  if (!psramFound()) return ESP_ERR_NO_MEM;
  camera_config_t c = {};
  c.ledc_channel = LEDC_CHANNEL_0;
  c.ledc_timer = LEDC_TIMER_0;
  c.pin_d0 = 15;
  c.pin_d1 = 17;
  c.pin_d2 = 18;
  c.pin_d3 = 16;
  c.pin_d4 = 14;
  c.pin_d5 = 12;
  c.pin_d6 = 11;
  c.pin_d7 = 48;
  c.pin_xclk = 10;
  c.pin_pclk = 13;
  c.pin_vsync = 38;
  c.pin_href = 47;
  c.pin_sccb_sda = 40;
  c.pin_sccb_scl = 39;
  c.pin_pwdn = -1;
  c.pin_reset = -1;
  c.xclk_freq_hz = 20000000;
  c.pixel_format = PIXFORMAT_JPEG;
  c.frame_size = FRAMESIZE_VGA;
  c.jpeg_quality = 12;
  c.fb_count = 2;
  c.fb_location = CAMERA_FB_IN_PSRAM;
  c.grab_mode = CAMERA_GRAB_LATEST;
  return esp_camera_init(&c);
}

void setup() {
  pinMode(DT, INPUT_PULLUP);
  pinMode(CLK, OUTPUT);
  digitalWrite(CLK, LOW);
  Serial.begin(115200);
  Serial.setTimeout(120);
  cameraStatus = startCamera();
}

void loop() {
  if (!Serial.available()) {
    delay(2);
    return;
  }
  String command = Serial.readStringUntil('\n');
  command.trim();
  if (command == "HELLO") {
    if (cameraStatus == ESP_OK) Serial.println("P0 OK");
    else Serial.printf("ERR camera init 0x%x\n", cameraStatus);
    return;
  }
  if (command != "RAW" && command != "SHOT") {
    Serial.println("ERR command");
    return;
  }
  int32_t raw;
  if (!sample(raw)) {
    Serial.println("ERR HX711 timeout or clipping");
    return;
  }
  if (command == "RAW") {
    Serial.printf("RAW %ld\n", long(raw));
    return;
  }
  if (cameraStatus != ESP_OK) {
    Serial.println("ERR camera unavailable");
    return;
  }
  camera_fb_t *frame = esp_camera_fb_get();
  if (frame) esp_camera_fb_return(frame);
  frame = esp_camera_fb_get();
  if (!frame) {
    Serial.println("ERR camera frame");
    return;
  }
  Serial.printf("JPEG %ld %u\n", long(raw), unsigned(frame->len));
  size_t sent = 0;
  while (sent < frame->len) {
    size_t n = Serial.write(frame->buf + sent, min(size_t(512), frame->len - sent));
    if (n == 0) break;
    sent += n;
  }
  esp_camera_fb_return(frame);
}
