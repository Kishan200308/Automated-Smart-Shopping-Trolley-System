from rpi_lcd import LCD
import time

# Initialize the LCD
lcd = LCD()

try:
    # Display a message on the LCD
    lcd.text("Hello:", 1)  # Line 1
    lcd.text("Raspberry Pi", 2)        # Line 2

    # Hold the message indefinitely
    print("Value is being displayed. Press Ctrl+C to exit.")
    while True:
        time.sleep(1)  # Keep the program running

except KeyboardInterrupt:
    # Handle Ctrl+C
    print("\nExiting and clearing the LCD...")
    lcd.clear()
finally:
    # Ensure LCD is cleared on program exit
    lcd.clear()
