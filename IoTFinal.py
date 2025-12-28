import sqlite3
from gpiozero import Button
from mfrc522 import SimpleMFRC522
from rpi_lcd import LCD
from time import sleep
import RPi.GPIO as GPIO
import requests  # To send data to ThingSpeak

# Disable GPIO warnings
GPIO.setwarnings(False)

# Initialize the LCD
lcd = LCD()

# Initialize the RFID reader
reader = SimpleMFRC522()

# Define the button pins (using BCM numbering)
BUTTON_MODE = Button(17)  # GPIO 17 for toggling mode (Add/Delete)

# ThingSpeak Settings
THINGSPEAK_URL = "https://api.thingspeak.com/update"
THINGSPEAK_API_KEY = "YOUR_THINGSPEAK_API_KEY_HERE"  # Replace with your ThingSpeak API key

# Initialize default mode
mode = "Add"

# Dictionary to keep track of scanned items
cart = {}

# Function to get product details from the database
def get_product_details(rfid_tag_id):
    conn = sqlite3.connect('trolley.db')  # Correct database name
    cursor = conn.cursor()
    cursor.execute("SELECT product_name, price FROM products WHERE rfid_tag_id=?", (rfid_tag_id,))
    result = cursor.fetchone()
    conn.close()
    return result

# Function to update the LCD with the current mode
def update_mode_on_lcd():
    lcd.clear()
    lcd.text(f"Mode: {mode}", 1)

# Toggle mode event handler
def button_mode_pressed():
    global mode
    # Toggle between 'Add' and 'Delete'
    if mode == "Add":
        mode = "Delete"
    else:
        mode = "Add"
    update_mode_on_lcd()

# Attach event handler to the button
BUTTON_MODE.when_pressed = button_mode_pressed

# Function to send data to ThingSpeak
def send_to_thingspeak(product_name, units_sold):
    payload = {
        'api_key': THINGSPEAK_API_KEY,
        'field1': product_name,   # Product Name (field1)
        'field2': units_sold      # Units Sold (field2)
    }
    try:
        response = requests.post(THINGSPEAK_URL, data=payload)
        if response.status_code == 200:
            print("Data sent to ThingSpeak successfully!")
        else:
            print("Failed to send data to ThingSpeak")
    except Exception as e:
        print(f"Error: {e}")

try:
    # Display the initial mode
    update_mode_on_lcd()
    total = 0

    while True:
        # Scan an RFID tag
        print("Scan an RFID tag")
        id, text = reader.read()
        product_details = get_product_details(str(id))

        if product_details:
            product_name, price = product_details

            if mode == "Add":
                # If the item is already in the cart, increase its quantity
                if id in cart:
                    cart[id]["quantity"] += 1
                else:
                    cart[id] = {"product_name": product_name, "price": price, "quantity": 1}
                
                # Update the total price
                total += price

                # Display the updated cart information
                lcd.clear()
                lcd.text(f"Add: {product_name}", 1)
                lcd.text(f"Qty: {cart[id]['quantity']}, Rs {cart[id]['price'] * cart[id]['quantity']}", 2)
                sleep(2)

                # Send data to ThingSpeak
                send_to_thingspeak(product_name, cart[id]["quantity"])

                # Clear the LCD and display total
                lcd.clear()
                lcd.text(f"Total: Rs {total:.2f}", 1)
                sleep(2)

            elif mode == "Delete":
                if id in cart and cart[id]["quantity"] > 0:
                    # Decrease the quantity of the item
                    cart[id]["quantity"] -= 1
                    total -= price

                    # If quantity is 0, remove the item from the cart
                    if cart[id]["quantity"] == 0:
                        del cart[id]

                    # Display the updated cart information
                    lcd.clear()
                    if id in cart:
                        lcd.text(f"Del: {product_name}", 1)
                        lcd.text(f"Qty: {cart[id]['quantity']}, Rs {cart[id]['price'] * cart[id]['quantity']}", 2)
                    else:
                        lcd.text(f"Del: {product_name}", 1)
                        lcd.text("Item removed", 2)
                    sleep(2)

                    # Send data to ThingSpeak
                    #send_to_thingspeak(product_name, cart[id]["quantity"] if id in cart else 0)

                    # Clear the LCD and display total
                    lcd.clear()
                    lcd.text(f"Total: Rs {total:.2f}", 1)
                    sleep(2)
                else:
                    # If the item is not in the cart or quantity is zero
                    lcd.clear()
                    lcd.text("Item not in cart", 1)
                    sleep(2)

        else:
            # If the product was not found in the database
            lcd.clear()
            lcd.text("Product not found", 1)
            sleep(2)

except KeyboardInterrupt:
    print("Program terminated")
    lcd.clear()
