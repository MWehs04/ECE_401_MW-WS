import machine
import math
from utime import sleep


def voltage_to_temperature(voltage):
    fixed_resistor = 10000
    thermistor_resistance = (fixed_resistor * voltage) / (5 - voltage)
    r0 = 2500
    t0_k = 294.261
    ##beta = 4073
    beta = 4500
    print("Thermistor Resistance: %.2f ohms" % thermistor_resistance)
    temperature_k = 1 / ((1 / beta) * math.log(thermistor_resistance / r0) + (1 / t0_k))
    return temperature_k


def kelvin_to_fahrenheit(temperature_k):
    return (temperature_k - 273.15) *( 9 / 5 )+ 32

while True:
    raw_input = temp_sense.read_u16()
    voltage = (raw_input / 65535) * 3.3
    temperature_k = voltage_to_temperature(voltage)
    temperature_f = kelvin_to_fahrenheit(temperature_k)

    print("Voltage: %.2fV" % voltage)
    print("Temperature: %.2fF" % temperature_f)


  