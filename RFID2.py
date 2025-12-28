from mfrc522 import SimpleMFRC522
import RPi.GPIO as GPIO

# Create an instance of the SimpleMFRC522 class
reader = SimpleMFRC522()

try:
    print("Hold a tag near the reader")
    
    # Read the RFID tag
    id, text = reader.read()
    
    # Display the tag ID and any stored text
    print(f"ID: {id}")
    print(f"Text: {text}")

finally:
    # Clean up GPIO settings
    GPIO.cleanup()
