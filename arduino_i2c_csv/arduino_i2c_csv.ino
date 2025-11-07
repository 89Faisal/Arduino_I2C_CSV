#include <Wire.h>
#include <Adafruit_Sensor.h>
#include <Adafruit_BMP085_U.h>

Adafruit_BMP085_Unified bmp = Adafruit_BMP085_Unified(10085);

void setup() {
  Serial.begin(9600);                         // Start serial communication
  if (!bmp.begin()) {                         // Check if sensor is connected
    Serial.println("Error: BMP180 not detected. Check wiring.");
    while (1);
  }

  // Print CSV header line once
  Serial.println("Pressure(hPa),Temperature(C),Altitude(m)");
}

void loop() {
  sensors_event_t event;
  bmp.getEvent(&event);                       // Get pressure reading

  if (event.pressure) {                       // If valid reading available
    float temperature;
    bmp.getTemperature(&temperature);         // Get temperature

    // Use local sea-level pressure (update as needed for better accuracy)
    float seaLevelPressure = 1011.2;          // hPa near Rangpur, Bangladesh
    float altitude = bmp.pressureToAltitude(seaLevelPressure, event.pressure);

    // Print data in CSV format: pressure,temperature,altitude
    Serial.print(event.pressure);
    Serial.print(",");
    Serial.print(temperature);
    Serial.print(",");
    Serial.println(altitude);
  } else {
    Serial.println("Error, no pressure data");
  }

  delay(1000);                                // Wait before next reading
}
