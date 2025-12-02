int relays[] = {7,6,5,4};


void setup() {
Serial.begin(9600);
for (int i=0;i<4;i++){
pinMode(relays[i], OUTPUT);
digitalWrite(relays[i], HIGH); // active LOW = OFF
}
Serial.println("ARDUINO_READY");
}


void loop() {
if (Serial.available()) {
String cmd = Serial.readStringUntil('\n');
cmd.trim();
if (cmd == "1:ON") digitalWrite(7, LOW);
else if (cmd == "1:OFF") digitalWrite(7, HIGH);
else if (cmd == "2:ON") digitalWrite(6, LOW);
else if (cmd == "2:OFF") digitalWrite(6, HIGH);
else if (cmd == "3:ON") digitalWrite(5, LOW);
else if (cmd == "3:OFF") digitalWrite(5, HIGH);
else if (cmd == "4:ON") digitalWrite(4, LOW);
else if (cmd == "4:OFF") digitalWrite(4, HIGH);
else if (cmd == "ALL:ON") {
for (int i=0;i<4;i++) digitalWrite(relays[i], LOW);
}
else if (cmd == "ALL:OFF") {
for (int i=0;i<4;i++) digitalWrite(relays[i], HIGH);
}
Serial.println("ACK:" + cmd);
}
}