import machine
import json
import math
from utime import sleep

def load_boot_mode():
    with open("config.json", "r") as file:
        config = json.load(file)

        debug = config["debug"]
        mode = config["mode"]
    return debug, mode

def increment_boot_mode(mode):
    with open("config.json", "r") as f:
        config = json.load(f)
        if mode >= 4:
            mode = 0
        config["mode"] = mode + 1


    with open("config.json", "w") as f:
        json.dump(config, f)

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
    return (temperature_k - 273.15) *( 9 / 5 ) + 32

def wait_forever():
    while True:
        sleep(10000)

temp_sense = machine.ADC(27)
Buzzer = machine.PWM(machine.Pin(2))
Red_LED = machine.Pin(3, machine.Pin.OUT)
Green_LED = machine.Pin(1, machine.Pin.OUT)
Buzzer.freq(2400)
Alarm_State = 0
Green_flash = 0
Red_LED.value(1)
Green_LED.value(0)

debug, mode = load_boot_mode()

print("Debug:", debug)
print("Mode:", mode)


if debug:
    increment_boot_mode(mode)
    print("Debug:", debug)
    print("Mode:", mode)
    if mode == 1:
            print("Boot Mode 1: Debug Boot Green LED")
            Green_LED.value(1)
            wait_forever()

    elif mode == 2:
            print("Boot Mode 2: Debug Boot Red LED")
            Red_LED.value(0)
            wait_forever()
    elif mode == 3:
            print("Boot Mode 3: Debug Boot Buzzer Solid")
            Buzzer.duty_u16(21845)
            wait_forever()
    elif mode == 4:
            print("Boot Mode 4: Debug Boot Buzzer Pulse")
            while True:
                Buzzer.duty_u16(21845)
                sleep(.75)
                Buzzer.duty_u16(0)
                sleep(0.75)

else:
     while True:
        raw_input = temp_sense.read_u16()
        voltage = (raw_input / 65535) * 3.3
        temperature_k = voltage_to_temperature(voltage)
        temperature_f = kelvin_to_fahrenheit(temperature_k)

        print("Voltage: %.2fV" % voltage)
        print("Temperature: %.2fF" % temperature_f)

        if temperature_f >= 30:
            Alarm_State = 1
            Green_flash = 0
        elif temperature_f > 10 and temperature_f < 30 and Alarm_State == 1:
            Green_flash = 1
        elif temperature_f <= 10:
            Alarm_State = 0
            Green_flash = 0
        print("Alarm State: %d" % Alarm_State)
        print("Green Flash: %d" % Green_flash)


        if Alarm_State == 1 and Green_flash == 1:
            print("Temperature is above Below 30 but above 10! Alarm triggered!")
            Red_LED.value(0)
            for _ in range(2):
                    Buzzer.duty_u16(21845)
                    for _ in range(2):
                        Green_LED.value(1)
                        sleep(.1)
                        Green_LED.value(0)
                        Green_LED.value(1)
                        sleep(.1)
                        Green_LED.value(0)
                    Buzzer.duty_u16(0)
                    sleep(.4)
        elif Alarm_State == 1:
                print("Temperature is above 30F! Alarm triggered!")
                Red_LED.value(0)
                Green_LED.value(0)
                for _ in range(4):
                    Buzzer.duty_u16(21845)
                    sleep(.75)
                    Buzzer.duty_u16(0)
                    sleep(0.75)
        elif Alarm_State == 0:
            Red_LED.value(1)
            Green_LED.value(1)
        else:
            Red_LED.value(1)
            Green_LED.value(0)

        sleep(5)