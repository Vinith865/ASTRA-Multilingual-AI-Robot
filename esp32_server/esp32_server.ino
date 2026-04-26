// ASTRA - ESP32 HTTP Command Server
// Receives motion commands from laptop and drives motors

#include <WiFi.h>
#include <WebServer.h>
#include <ArduinoJson.h>

const char* ssid = "YOUR_WIFI_SSID";
const char* password = "YOUR_WIFI_PASSWORD";

WebServer server(80);

#define M1A 25
#define M1B 26
#define M2A 27
#define M2B 14

void stopMotors()    { digitalWrite(M1A,0); digitalWrite(M1B,0); digitalWrite(M2A,0); digitalWrite(M2B,0); }
void goForward()     { digitalWrite(M1A,1); digitalWrite(M1B,0); digitalWrite(M2A,1); digitalWrite(M2B,0); }
void goBackward()    { digitalWrite(M1A,0); digitalWrite(M1B,1); digitalWrite(M2A,0); digitalWrite(M2B,1); }
void turnLeft()      { digitalWrite(M1A,0); digitalWrite(M1B,1); digitalWrite(M2A,1); digitalWrite(M2B,0); }
void turnRight()     { digitalWrite(M1A,1); digitalWrite(M1B,0); digitalWrite(M2A,0); digitalWrite(M2B,1); }

void handleCommand() {
  StaticJsonDocument<128> doc;
  deserializeJson(doc, server.arg("plain"));
  String action = doc["action"].as<String>();
  Serial.println("[ASTRA-ESP32] Action: " + action);

  if (action == "forward")  goForward();
  else if (action == "backward") goBackward();
  else if (action == "left")  turnLeft();
  else if (action == "right") turnRight();
  else stopMotors();

  server.send(200, "application/json", "{\"status\":\"ok\"}");
}

void setup() {
  Serial.begin(115200);
  for(int p : {M1A,M1B,M2A,M2B}) pinMode(p, OUTPUT);
  WiFi.begin(ssid, password);
  while (WiFi.status() != WL_CONNECTED) { delay(500); Serial.print("."); }
  Serial.println("\n[ASTRA-ESP32] IP: " + WiFi.localIP().toString());
  server.on("/command", HTTP_POST, handleCommand);
  server.begin();
}

void loop() { server.handleClient(); }
