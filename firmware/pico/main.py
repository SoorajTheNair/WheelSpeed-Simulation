from machine import Pin
import time

HALL_OUT = Pin(6, Pin.OUT)

wheel_radius = 0.30
pulses_per_rev = 50
target_speed_kmh = 60.0

wheel_circumference = 2 * 3.14159265359 * wheel_radius
target_speed_ms = target_speed_kmh / 3.6

wheel_rpm = (target_speed_ms / wheel_circumference) * 60
hall_frequency = wheel_rpm * pulses_per_rev / 60

print("Wheel RPM:", wheel_rpm)
print("Hall frequency:", hall_frequency, "Hz")

half_period_us = int(1_000_000 / (2 * hall_frequency))

print("Half period:", half_period_us, "us")

while True:
    HALL_OUT.value(1)
    time.sleep_us(half_period_us)

    HALL_OUT.value(0)
    time.sleep_us(half_period_us)
    print("PWM")

