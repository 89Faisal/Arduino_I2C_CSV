**Project Objective**

The primary goal of this project is to:

1. Acquire real-time sensor data using an Arduino UNO through the I²C communication protocol, without utilizing any digital, analog, or PWM I/O pins.

2. Store the acquired data on a PC as a CSV file using a Python script, enabling future analysis or reuse in other applications.

**Project Overview**

In this project, I used the BMP180 sensor, a well-known barometric pressure sensor, to measure barometric pressure, temperature, and altitude.

The hardware setup is very simple:

Vin → 5V

GND → Ground

SDA → Data line

SCL → Clock line

After connecting the sensor to the Arduino UNO, you can upload and run the provided .ino file. Once uploaded, the sensor readings (pressure, temperature, and altitude) will appear in the Serial Monitor.

To make the data reusable, I developed a Python script that reads the serial data from the Arduino and saves it as a CSV file. This allows continuous real-time data logging for further research, analysis, or integration into other systems.

**Advantages**

By using this approach, real-time sensor data can be collected independently, without relying on any third-party or commercial platforms.
This data can be further utilized for various future projects — for example, machine learning–based prediction models or environmental monitoring applications.

_Note:_ When running the Python script, make sure the Arduino Serial Monitor is closed, as only one process can access the serial port at a time.

**Future Scope**

Currently, this project demonstrates a simple setup involving three basic data parameters.
However, the same approach can be extended to multiple or more complex sensors, allowing integration into larger systems that require real-time, logged data for intelligent analysis and automation.
https://youtu.be/bwsOwuwWv1w
