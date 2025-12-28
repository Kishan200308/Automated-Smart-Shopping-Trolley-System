import RPi.GPIO as GPIO
from time import sleep

# Define GPIO pins for the buttons
BUTTON_ADD = 17
BUTTON_DELETE = 27

# Set up GPIO
GPIO.setmode(GPIO.BCM)
GPIO.setup(BUTTON_ADD, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(BUTTON_DELETE, GPIO.IN, pull_up_down=GPIO.PUD_UP)

try:
    print("Press the buttons to test...")
    while True:
        if GPIO.input(BUTTON_ADD) == GPIO.LOW:  # Button is pressed
            print("Add Button Pressed")
            sleep(0.2)  # Debounce delay

        if GPIO.input(BUTTON_DELETE) == GPIO.LOW:  # Button is pressed
            print("Delete Button Pressed")
            sleep(0.2)  # Debounce delay

except KeyboardInterrupt:
    print("Test terminated by user.")
finally:
    GPIO.cleanup()  # Clean up GPIO settings
