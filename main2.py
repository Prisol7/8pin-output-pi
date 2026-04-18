import pigpio
import time

DATA_PINS = [17, 18, 27, 22, 23, 24, 25, 4]
CLOCK_PIN = 5

DATA_MASK = sum(1 << p for p in DATA_PINS)

pi = pigpio.pi()
if not pi.connected:
    raise RuntimeError("pigpio daemon not running (start with `sudo pigpiod`)")

for pin in DATA_PINS + [CLOCK_PIN]:
    pi.set_mode(pin, pigpio.OUTPUT)
pi.clear_bank_1(DATA_MASK | (1 << CLOCK_PIN))


def send_byte(value):
    if isinstance(value, str):
        value = int(value, 2)
    if not 0 <= value <= 255:
        raise ValueError("value must be 0-255")

    bits = 0
    for i, pin in enumerate(DATA_PINS):
        if (value >> i) & 1:
            bits |= 1 << pin

    pi.clear_bank_1(DATA_MASK & ~bits)
    pi.set_bank_1(bits)

    pi.gpio_trigger(CLOCK_PIN, 10, 1)


if __name__ == "__main__":
    try:
        send_byte("10111000")
        time.sleep(1)
        send_byte(ord("A"))
    finally:
        pi.clear_bank_1(DATA_MASK | (1 << CLOCK_PIN))
        pi.stop()
