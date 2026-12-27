#include "Ultrasonic.h"

#ifdef USE_TINYUSB
#include <Adafruit_TinyUSB.h>
#endif

Ultrasonic ultrasonic(D5);

const int led1 = D2;
const int led2 = D3;
const int led3 = D4;

const long turnOnDistanceCm = 90;
const long turnOffDistanceCm = 100;
const int readingsNeeded = 3;

bool lightsOn = false;
int matchingReadings = 0;

void setup() {
  pinMode(led1, OUTPUT);
  pinMode(led2, OUTPUT);
  pinMode(led3, OUTPUT);

  digitalWrite(led1, LOW);
  digitalWrite(led2, LOW);
  digitalWrite(led3, LOW);

  Serial.begin(9600);
}

void loop() {
  long distanceCm = ultrasonic.MeasureInCentimeters();

  bool shouldSwitch;
  if (lightsOn) {
    shouldSwitch = distanceCm <= 0 || distanceCm > turnOffDistanceCm;
  } else {
    shouldSwitch = distanceCm > 0 && distanceCm <= turnOnDistanceCm;
  }

  if (shouldSwitch) {
    matchingReadings++;
  } else {
    matchingReadings = 0;
  }

  if (matchingReadings >= readingsNeeded) {
    lightsOn = !lightsOn;
    matchingReadings = 0;

    digitalWrite(led1, lightsOn ? HIGH : LOW);
    digitalWrite(led2, lightsOn ? HIGH : LOW);
    digitalWrite(led3, lightsOn ? HIGH : LOW);

    if (lightsOn) {
      Serial.println("APPLE_ON");
    }
  }

  Serial.print(distanceCm);
  Serial.println(" cm");

  delay(100);
}