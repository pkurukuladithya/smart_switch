int relayPins[4] = {7, 6, 5, 4}; // IN1→7 IN2→6 IN3→5 IN4→4
bool relayState[4] = {false, false, false, false};

void setup() {
  Serial.begin(9600);

  for (int i = 0; i < 4; i++) {
    pinMode(relayPins[i], OUTPUT);
    digitalWrite(relayPins[i], HIGH); // All OFF (active LOW)
  }
}

void loop() {
  if (Serial.available()) {
    String cmd = Serial.readStringUntil('\n');

    // relay1_on, relay1_off, etc.
    if (cmd == "relay1_on") {
      digitalWrite(7, LOW);
      relayState[0] = true;
      Serial.println("relay1=ON");
    }

    if (cmd == "relay1_off") {
      digitalWrite(7, HIGH);
      relayState[0] = false;
      Serial.println("relay1=OFF");
    }

    if (cmd == "relay2_on") {
      digitalWrite(6, LOW);
      relayState[1] = true;
      Serial.println("relay2=ON");
    }

    if (cmd == "relay2_off") {
      digitalWrite(6, HIGH);
      relayState[1] = false;
      Serial.println("relay2=OFF");
    }

    if (cmd == "relay3_on") {
      digitalWrite(5, LOW);
      relayState[2] = true;
      Serial.println("relay3=ON");
    }

    if (cmd == "relay3_off") {
      digitalWrite(5, HIGH);
      relayState[2] = false;
      Serial.println("relay3=OFF");
    }

    if (cmd == "relay4_on") {
      digitalWrite(4, LOW);
      relayState[3] = true;
      Serial.println("relay4=ON");
    }

    if (cmd == "relay4_off") {
      digitalWrite(4, HIGH);
      relayState[3] = false;
      Serial.println("relay4=OFF");
    }

    // ALL ON
    if (cmd == "all_on") {
      for (int i = 0; i < 4; i++) {
        digitalWrite(relayPins[i], LOW);
        relayState[i] = true;
      }
      Serial.println("all=ON");
    }

    // ALL OFF
    if (cmd == "all_off") {
      for (int i = 0; i < 4; i++) {
        digitalWrite(relayPins[i], HIGH);
        relayState[i] = false;
      }
      Serial.println("all=OFF");
    }
  }
}
