import RPi.GPIO as GPIO
import time

DATA_PINS = [17, 18, 27, 22, 23, 24, 25, 4] 
CLOCK_PIN = 5  

GPIO.setmode(GPIO.BCM)
GPIO.setup(DATA_PINS, GPIO.OUT, initial=GPIO.LOW)
GPIO.setup(CLOCK_PIN, GPIO.OUT, initial=GPIO.LOW)


def send_byte(value):
    if isinstance(value, str):
        value = int(value, 2)
    if not 0 <= value <= 255:
        raise ValueError("value must be 0-255")

    for i, pin in enumerate(DATA_PINS):
        GPIO.output(pin, (value >> i) & 1)

    time.sleep(0.0001)             
    GPIO.output(CLOCK_PIN, GPIO.HIGH)
    time.sleep(0.0001)
    GPIO.output(CLOCK_PIN, GPIO.LOW)


if __name__ == "__main__":
    try:
        send_byte("10111000")      
        time.sleep(1)
        send_byte(ord("A"))        
    finally:
        GPIO.cleanup()
