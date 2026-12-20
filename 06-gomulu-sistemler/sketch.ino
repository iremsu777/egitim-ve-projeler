#include <Wire.h>

#define POT_PIN   A0
#define SERVO_PIN D9

HardwareSerial uart(D0, D1);          // RX=D0, TX=D1

uint8_t lcdAddr = 0x27;
const uint8_t BL = 0x08, EN = 0x04, RS = 0x01;

void expWrite(uint8_t d) {
  Wire.beginTransmission(lcdAddr);
  Wire.write(d | BL);
  Wire.endTransmission();
}

void write4(uint8_t nib, uint8_t rs) {
  uint8_t d = (nib << 4) | rs;
  expWrite(d);
  expWrite(d | EN);
  delayMicroseconds(2);
  expWrite(d & ~EN);
  delayMicroseconds(60);
}

void lcdSend(uint8_t v, uint8_t rs) { write4(v >> 4, rs); write4(v & 0x0F, rs); }
void lcdCmd(uint8_t c)  { lcdSend(c, 0); if (c < 4) delay(3); }
void lcdChar(uint8_t c) { lcdSend(c, RS); }
void lcdPrint(const char *s) { while (*s) lcdChar(*s++); }

void lcdPos(uint8_t col, uint8_t row) {
  const uint8_t off[4] = {0x00, 0x40, 0x14, 0x54};
  lcdCmd(0x80 | (off[row] + col));
}

void lcdInit() {
  delay(50);
  write4(0x03, 0); delay(5);
  write4(0x03, 0); delay(5);
  write4(0x03, 0); delay(2);
  write4(0x02, 0);
  lcdCmd(0x28);
  lcdCmd(0x0C);
  lcdCmd(0x06);
  lcdCmd(0x01);
}

void findLcd() {
  for (uint8_t a = 0x20; a < 0x40; a++) {
    Wire.beginTransmission(a);
    if (Wire.endTransmission() == 0) { lcdAddr = a; return; }
  }
}

int lastShown = -1;

void setup() {
  analogReadResolution(12);

  uart.begin(9600);
  uart.println("Program basladi");      // bir kez

  pinMode(SERVO_PIN, OUTPUT);

  Wire.setSDA(D14);
  Wire.setSCL(D15);
  Wire.begin();

  findLcd();
  lcdInit();
  lcdPos(0, 0);
  lcdPrint("Servo Kontrol");
}

void loop() {
  int adc   = analogRead(POT_PIN);
  int angle = map(adc, 0, 4095, 0, 180);
  int pulse = map(angle, 0, 180, 1000, 2000);

  digitalWrite(SERVO_PIN, HIGH);
  delayMicroseconds(pulse);
  digitalWrite(SERVO_PIN, LOW);

  if (angle != lastShown) {
    lastShown = angle;
    char buf[8];
    sprintf(buf, "%d", angle);
    lcdPos(0, 1);
    lcdPrint("Aci: ");
    lcdPrint(buf);
    lcdChar(223);                       // derece işareti
    lcdPrint("   ");
  }

  delay(20 - pulse / 1000);
}
