import machine
from utime import sleep

def voltage_to_temperature(resistance):
    r0 = 2650
    r1 = 8700
    T0 = 5.55556
    beta = 5.55556

    T1 = 1/(beta * math.log(r1/r0) + 1/T0)

    return (T1)

temp_sense = machine.ADC(27)

Buzzer = machine.Pin(8, machine.Pin.OUT)
Red_LED = machine.Pin(15, machine.Pin.OUT)
Green_LED = machine.Pin(14, machine.Pin.OUT)


while True:

    ## Read temperature sensor and convert to voltage
    raw_input = temp_sense.read_u16()
    voltage = (raw_input / 65535) * 3.3            
    print("Voltage: %.2fV" %voltage)
    ## convert voltage to temperature in Fahrenheit
    temperature = (voltage - 0.5) * 100 * 9 / 5 + 32
    print("Temperature: %.2fF" %temperature)

    ## Check if temperature is above 30F
    if(temperature > 30):
        Alarm = True

    if(temperature <= 10):
        Alarm = False
        Red_LED.value(1)  # Turn off red LED
        Green_LED.value(1)  # Turn on green LED

    if (Alarm):  
        print("Temperature is above 30F! Alarm triggered!")  
        Red_LED.value(1)  # Turn on red LED
        Green_LED.value(0)  # Turn off green LED
        for i in range(3):
            Buzzer.value(1)  # Turn on buzzer
            sleep(1)  # Wait for 0.5 seconds
            Buzzer.value(0)  # Turn off buzzer
            sleep(.75)
        
    sleep(5)  # Wait for 1 second before next reading