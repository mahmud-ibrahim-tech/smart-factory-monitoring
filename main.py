import random

def check_temperature(temperature):
    if temperature >= 90:
        return "CRITICAL"
    elif temperature >= 70:
        return "WARNING"
    return "NORMAL"

def read_sensors():
    machines = ["Motor 01", "Motor 02", "Motor 03", "Motor 04"]
    readings = {}

    for machine in machines:
        readings[machine] = random.randint(30, 100)

    return readings