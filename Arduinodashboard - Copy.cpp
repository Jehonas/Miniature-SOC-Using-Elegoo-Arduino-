
#include <LiquidCrystal.h>

// LCD pins: RS, E, D4, D5, D6, D7
LiquidCrystal lcd(12, 11, 5, 4, 3, 2);

String incomingData = "";

void setup() {
  Serial.begin(9600);

  lcd.begin(16, 2);
  lcd.clear();

  lcd.setCursor(0, 0);
  lcd.print("SOC MONITOR");

  lcd.setCursor(0, 1);
  lcd.print("Starting...");
}

void loop() {
  while (Serial.available() > 0) {
    char c = Serial.read();

    if (c == '\n') {
      displayData(incomingData);
      incomingData = "";
    }
    else if (c != '\r') {
      if (incomingData.length() < 40) {
        incomingData += c;
      }
    }
  }
}

void displayData(String data) {
  int separator = data.indexOf('|');

  if (separator == -1) {
    return;
  }

  String line1 = data.substring(0, separator);
  String line2 = data.substring(separator + 1);

  lcd.clear();

  lcd.setCursor(0, 0);
  lcd.print(line1.substring(0, 16));

  lcd.setCursor(0, 1);
  lcd.print(line2.substring(0, 16));
}