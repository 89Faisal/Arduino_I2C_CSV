import serial
import serial.tools.list_ports
import time
import csv

# === SETTINGS ===
baud = 9600           # must match Arduino Serial.begin()
filename = 'arduino_data.csv'

# === AUTOMATICALLY DETECT ARDUINO COM PORT ===
ports = list(serial.tools.list_ports.comports())
arduino_port = None

for p in ports:
    if "Arduino" in p.description or "USB" in p.description:
        arduino_port = p.device
        break

if arduino_port is None:
    print("Arduino not found. Please check it is plugged in.")
    exit()

print(f"Arduino found on {arduino_port}")

# === CONNECT TO ARDUINO ===
ser = serial.Serial(arduino_port, baud, timeout=1)
time.sleep(2)  # wait for Arduino to reset
print(f"Connected to {arduino_port}")

# === OPEN CSV FILE ===
with open(filename, mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["Pressure(hPa)", "Temperature(C)", "Altitude(m)"])  # header

    print("Logging started... Press Ctrl+C to stop.")
    try:
        while True:
            line = ser.readline().decode('utf-8').strip()
            if line:  # ignore empty lines
                print(line)
                data = line.split(',')
                writer.writerow(data)
                file.flush()  # save instantly
    except KeyboardInterrupt:
        print("\nLogging stopped.")
        ser.close()
