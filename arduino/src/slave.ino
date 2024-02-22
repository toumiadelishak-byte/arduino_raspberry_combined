#include <ArduinoJson.h>
#include <DHT.h>

DHT dht(2, DHT22);
int lightPin = A0;

void setup() { Serial.begin(9600); dht.begin(); }

void loop() {
  if (Serial.available()) {
    String cmd = Serial.readStringUntil('\n');
    if (cmd == "READ") {
      StaticJsonDocument<128> doc;
      doc["temp"]  = dht.readTemperature();
      doc["hum"]   = dht.readHumidity();
      doc["light"] = analogRead(lightPin);
      serializeJson(doc, Serial);
      Serial.println();
    } else if (cmd.startsWith("LED:")) {
      int val = cmd.substring(4).toInt();
      analogWrite(9, val);
    }
  }
  delay(100);
}
