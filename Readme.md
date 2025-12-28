# 🛒 Automated Smart Shopping Trolley System

<div align="center">

**An IoT-based intelligent shopping cart system with RFID scanning, real-time billing, and cloud analytics**

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/)
[![Raspberry Pi](https://img.shields.io/badge/Raspberry%20Pi-4-red.svg)](https://www.raspberrypi.org/)
[![IoT](https://img.shields.io/badge/IoT-Enabled-green.svg)](https://en.wikipedia.org/wiki/Internet_of_things)
[![License](https://img.shields.io/badge/License-Educational-yellow.svg)](LICENSE)

[Features](#-features) • [Installation](#-installation) • [Hardware Setup](#-hardware-setup) • [Documentation](#-documentation)

</div>

---

## 📖 Project Description

This project implements an **Automated Trolley System** designed to revolutionize the shopping experience by integrating advanced technologies like Raspberry Pi 4, RC522 RFID Reader, and a 16x2 LCD display. The system simplifies product selection and billing processes in real-time while providing insightful analytics using ThingSpeak cloud platform.

**Key Highlights:**
- ⚡ Real-time product scanning and cart management
- 📊 Cloud-based analytics and data visualization
- 💾 SQLite database for product inventory
- 🖥️ LCD display for instant feedback
- 🔄 Dual-mode operation (Add/Delete products)

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Hardware Requirements](#-hardware-requirements)
- [Software Requirements](#-software-requirements)
- [Installation](#-installation)
- [Hardware Setup](#-hardware-setup)
- [Database Setup](#-database-setup)
- [Configuration](#-configuration)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [ThingSpeak Integration](#-thingspeak-integration)
- [Troubleshooting](#-troubleshooting)
- [Documentation](#-documentation)
- [Demo & Media](#-demo--media)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🎯 Overview

The Automated Smart Shopping Trolley System is a complete IoT solution that transforms traditional shopping carts into intelligent, connected devices. By leveraging RFID technology, real-time processing, and cloud analytics, this system provides seamless shopping experiences with instant billing and comprehensive sales insights.

### Key Functionality

- **Add Mode**: Scan RFID-tagged products to add them to the cart with automatic quantity tracking
- **Delete Mode**: Remove items from the cart by scanning them again
- **Real-time Display**: LCD shows product name, quantity, price, and total
- **Cloud Analytics**: Automatic data upload to ThingSpeak for sales visualization
- **Database Integration**: SQLite database stores product information (name, price, RFID tag ID)

---

## ✨ Features

- ✅ RFID-based product scanning
- ✅ Dual-mode operation (Add/Delete)
- ✅ Real-time cart total calculation
- ✅ LCD display for user feedback
- ✅ SQLite database for product management
- ✅ ThingSpeak cloud integration for analytics
- ✅ Button-controlled mode switching
- ✅ Automatic quantity tracking

---

## 🔧 Hardware Requirements

| Component | Specification |
|-----------|--------------|
| **Microcontroller** | Raspberry Pi 4 (or compatible) |
| **RFID Reader** | RC522 (MFRC522) |
| **Display** | 16x2 I2C LCD Display |
| **Button** | Push button (for mode switching) |
| **Power Supply** | 5V power adapter for Raspberry Pi |
| **RFID Tags** | Multiple RFID cards/tags for products |

---

## 💻 Software Requirements

- **Operating System**: Raspberry Pi OS (or compatible Linux distribution)
- **Python**: Python 3.7 or higher
- **Libraries**: See [Installation](#-installation) section

---

## 📦 Installation

### Step 1: Clone or Download the Project

```bash
cd /path/to/your/project
```

### Step 2: Create Virtual Environment (Recommended)

```bash
python3 -m venv project_env
source project_env/bin/activate  # On Windows: project_env\Scripts\activate
```

### Step 3: Install Required Packages

```bash
pip install -r Requirements.txt
```

Or install manually:

```bash
pip install RPi.GPIO gpiozero mfrc522 rpi-lcd requests
```

### Step 4: Enable I2C and SPI Interfaces

On Raspberry Pi, enable I2C and SPI:

```bash
sudo raspi-config
```

Navigate to:
- **Interface Options** → **I2C** → Enable
- **Interface Options** → **SPI** → Enable

Reboot after enabling:

```bash
sudo reboot
```

---

## 🔌 Hardware Setup

### Pin Connections

Complete wiring diagram for all components:

| Component | Pin/Connection | Raspberry Pi Connection | Notes |
|-----------|----------------|------------------------|-------|
| **RFID Reader (RC522)** | VCC | 3.3V | Power supply |
| | GND | GND | Ground |
| | RST | GPIO 25 | Reset pin |
| | SDA | GPIO 8 | SPI Chip Select (CE0) |
| | SCK | GPIO 11 | SPI Clock (SCLK) |
| | MOSI | GPIO 10 | SPI Master Out Slave In |
| | MISO | GPIO 9 | SPI Master In Slave Out |
| **LCD Display (16x2 I2C)** | GND | GND | Ground |
| | VCC | 5V | Power supply |
| | SDA | GPIO 2 | I2C Data (SDA) |
| | SCL | GPIO 3 | I2C Clock (SCL) |
| **Mode Toggle Button** | Terminal 1 | GND | Ground connection |
| | Terminal 2 | GPIO 17 | Signal input (with pull-up) |

### Circuit Diagram

![Circuit Diagram](Circuit-Diagram.png)

*Fritzing circuit diagram showing connections between Raspberry Pi, RFID-RC522 module, I2C LCD display, and push button.*

### Physical Setup

![Hardware Setup](Hardware-Setup.jpg)

*Physical hardware setup showing Raspberry Pi 4, RFID-RC522 module, LCD display with system output, and all wiring connections.*

### System Demonstration

**📹 Watch the demonstration video:**

<div align="center">

[![Watch the video](https://img.youtube.com/vi/LAMOXGFOyag/maxresdefault.jpg)](https://www.youtube.com/watch?v=LAMOXGFOyag)

[Direct Video Link](Demo-Video.mp4) • [Download Video](Demo-Video.mp4)

</div>

> **💡 How to view:** Click the button or link above. GitHub will open the video in a new tab where you can watch it directly in your browser.

*Project demonstration video showing the complete system in operation with RFID scanning, cart management, and LCD display functionality.*

---

## 🗄️ Database Setup

The project uses SQLite database (`Trolley.db`) with the following schema:

### Products Table Schema

```sql
CREATE TABLE products (
    rfid_tag_id TEXT PRIMARY KEY,
    product_name TEXT NOT NULL,
    price REAL NOT NULL
);
```

### Sample Data Insertion

```python
import sqlite3

conn = sqlite3.connect('Trolley.db')
cursor = conn.cursor()

# Example products
products = [
    ('1234567890', 'Milk', 50.00),
    ('2345678901', 'Bread', 30.00),
    ('3456789012', 'Eggs', 60.00),
    # Add more products as needed
]

cursor.executemany('INSERT INTO products (rfid_tag_id, product_name, price) VALUES (?, ?, ?)', products)
conn.commit()
conn.close()
```

**Note**: Replace RFID tag IDs with actual IDs from your RFID tags. Use `RFID2.py` to read tag IDs.

---

## ⚙️ Configuration

### ThingSpeak Setup

#### Step 1: Create ThingSpeak Account

1. Go to [https://thingspeak.com](https://thingspeak.com)
2. Click **"Sign Up"** to create a free account
3. Fill in your email, username, and password
4. Verify your email address if required
5. Log in to your account

#### Step 2: Create a New Channel

1. After logging in, click **"Channels"** → **"New Channel"**
2. Fill in the channel details:
   - **Name**: `Automated Trolley System` (or your preferred name)
   - **Description**: `IoT Shopping Trolley - Product Sales Analytics`
   - **Field 1**: `Product Name` (check the box to enable)
   - **Field 2**: `Units Sold` (check the box to enable)
   - Leave other fields empty or add as needed
3. Click **"Save Channel"**

#### Step 3: Get API Keys

1. Navigate to your newly created channel
2. Click on the **"API Keys"** tab
3. Copy the **"Write API Key"** (you'll need this for the code)
4. Note your **Channel ID** (visible in the channel URL or channel settings)

#### Step 4: Configure the Code

Update `IoTFinal.py` with your API key:

```python
THINGSPEAK_URL = "https://api.thingspeak.com/update"
THINGSPEAK_API_KEY = "YOUR_THINGSPEAK_API_KEY_HERE"  # Paste your Write API Key here
```

#### Step 5: Create Dashboard Visualization

1. In your ThingSpeak channel, click on **"Apps"** → **"MATLAB Visualizations"**
2. Click **"New"** to create a new visualization
3. Select **"Bar Chart"** or **"Custom Visualization"**
4. Configure the visualization:
   - **Title**: `Product Name vs Units Sold`
   - **X-axis**: Field 1 (Product Name)
   - **Y-axis**: Field 2 (Units Sold)
   - **Chart Type**: Bar Chart
5. Click **"Save"** to create the visualization
6. The visualization will automatically update as data is sent from your Raspberry Pi

#### Step 6: Test the Connection

1. Run your `IoTFinal.py` script
2. Scan an RFID tag to add a product
3. Check your ThingSpeak channel to verify data is being received
4. View the visualization to see the bar chart update in real-time

### Field Mapping

| Field | Data Type | Description |
|-------|-----------|-------------|
| **Field 1** | Text/String | Product Name (e.g., "Nivea Lotion", "Casio Watch") |
| **Field 2** | Number | Units Sold (quantity of products) |

### Important Notes

- **Free Account Limitations**: Free ThingSpeak accounts have a 15-second update rate limit
- **API Key Security**: Never share your Write API Key publicly. Keep it secure
- **Data Retention**: Free accounts store data for a limited time. Consider upgrading for long-term storage
- **Visualization Updates**: The dashboard updates automatically when new data is received

---

## 🚀 Usage

### Testing Individual Components

Before running the main application, test each component individually:

#### Test RFID Reader

```bash
python RFID2.py
```

This script reads RFID tag IDs. Use these IDs when populating your database.

#### Test LCD Display

```bash
python LCD_Test.py
```

This script displays a test message on the LCD to verify the display is working.

#### Test Button

```bash
python testButton.py
```

This script tests the button input functionality.

### Running the Main Application

```bash
python IoTFinal.py
```

### Operating Instructions

1. **Initialization**: The LCD displays the current mode (Add/Delete)
2. **Mode Switching**: Press the button to toggle between Add and Delete modes
3. **Adding Products**:
   - Ensure mode is set to "Add"
   - Scan an RFID tag near the reader
   - Product details appear on LCD
   - Total updates automatically
4. **Removing Products**:
   - Press button to switch to "Delete" mode
   - Scan the product to remove
   - Quantity decreases, or item is removed if quantity reaches 0
5. **Exit**: Press `Ctrl+C` to terminate the program

---

## 📁 Project Structure

```
IoTProjectCodes/
│
├── IoTFinal.py              # Main application file
├── RFID2.py                 # RFID reader test script
├── LCD_Test.py              # LCD display test script
├── testButton.py            # Button test script
│
├── Trolley.db               # SQLite database (product information)
│
├── Wiring-Diagram.txt       # Pin connection details
├── Project-Abstract.txt     # Project abstract
│
├── Circuit-Diagram.png      # Circuit/breadboard diagram
├── Hardware-Setup.jpg       # Hardware setup and system overview
├── ThingSpeak-Dashboard.jpg # ThingSpeak analytics dashboard
├── Demo-Video.mp4           # Project demonstration video
├── [Project-Report.docx](Project-Report.docx)  # Project documentation (click to open)
│
├── Requirements.txt         # Python dependencies
├── project_env/             # Python virtual environment
│
└── Readme.md                # This file
```

### Code Files Description

- **IoTFinal.py**: Main application implementing the trolley system logic with RFID scanning, cart management, LCD display, and ThingSpeak integration
- **RFID2.py**: Simple RFID tag reader for testing and extracting RFID tag IDs
- **LCD_Test.py**: LCD display functionality test script
- **testButton.py**: Button input test script for verifying GPIO connections

---

## ☁️ ThingSpeak Integration

The system automatically sends product sales data to ThingSpeak for real-time analytics and visualization.

### Data Flow

- **Product Name**: Sent to Field 1
- **Units Sold**: Sent to Field 2

### Viewing Analytics

Once your system is running and sending data to ThingSpeak:

1. **Access Your Dashboard**:
   - Log in to your ThingSpeak account at [https://thingspeak.com](https://thingspeak.com)
   - Navigate to **"Channels"** → Select your channel
   - Click on **"Private View"** or **"Public View"** tab

2. **View Real-time Data**:
   - The channel page shows individual field graphs
   - Field 1 displays product names as they are scanned
   - Field 2 shows the units sold count for each product

3. **Access Visualizations**:
   - Click on **"Apps"** → **"MATLAB Visualizations"**
   - Open your created visualization (e.g., "Product Name vs Units Sold")
   - The bar chart updates automatically as new data arrives

4. **Analytics Features**:
   - **Real-time Updates**: Data appears within seconds of scanning
   - **Historical Data**: View trends over time
   - **Product Comparison**: Compare sales across different products
   - **Export Data**: Download data as CSV for further analysis

![ThingSpeak Dashboard](ThingSpeak-Dashboard.jpg)

*ThingSpeak analytics dashboard showing "Product Name vs Units Sold" bar chart with real-time sales data visualization. The chart displays Nivea Lotion (9 units) and Casio Watch (2 units).*

---

## 🐛 Troubleshooting

### RFID Reader Not Detecting Tags

- Check SPI interface is enabled: `sudo raspi-config`
- Verify wiring connections according to the pin table
- Ensure RFID tag is within range (2-5 cm)
- Check if tag ID exists in database
- Verify SPI is working: `lsmod | grep spi`

### LCD Display Not Working

- Verify I2C is enabled in `raspi-config`
- Check I2C address: `sudo i2cdetect -y 1`
- Verify power connections (5V)
- Check SDA/SCL connections (GPIO 2 and GPIO 3)
- Ensure I2C module is detected: `lsmod | grep i2c`

### Button Not Responding

- Verify GPIO 17 connection
- Check pull-up/pull-down configuration
- Test with `testButton.py` script
- Ensure button is properly connected to GND and GPIO 17

### Database Errors

- Ensure `Trolley.db` exists in the project directory
- Verify product data is inserted correctly
- Check RFID tag ID format matches database entries
- Ensure database file has proper permissions

### ThingSpeak Connection Issues

- Verify internet connectivity: `ping thingspeak.com`
- Check API key is correct in `IoTFinal.py`
- Ensure ThingSpeak channel is active
- Check field numbers match configuration
- Verify 15-second rate limit for free accounts

### General Issues

- **Permission Errors**: Run with `sudo` if needed (not recommended for production)
- **Import Errors**: Ensure all packages are installed: `pip install -r Requirements.txt`
- **GPIO Errors**: Ensure you're running on Raspberry Pi (not Windows/Mac for hardware)

---

## 📚 Documentation

For detailed project documentation, including comprehensive project report, abstract, and technical details:

- **[📄 Project Report](Project-Report.docx)** - Complete project documentation (Word document)
- **[📝 Project Abstract](Project-Abstract.txt)** - Project overview and abstract

---

## 🎥 Demo & Media

### Demonstration Video

The system demonstration video is available in the [Hardware Setup](#-hardware-setup) section above, showing the complete system in operation with RFID scanning, cart management, and LCD display functionality.

You can also [download the video directly](Demo-Video.mp4).

### Visual References

- **Circuit Diagram**: See [Hardware Setup](#-hardware-setup) section
- **Hardware Setup**: See [Hardware Setup](#-hardware-setup) section
- **ThingSpeak Dashboard**: See [ThingSpeak Integration](#-thingspeak-integration) section

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

---

## 📄 License

This project is open source and available for educational purposes.

---

## 👥 Authors

- Project developed for IoT applications
- Automated Trolley System Implementation

---

## 🙏 Acknowledgments

- Adafruit for hardware libraries
- ThingSpeak for cloud analytics platform
- Raspberry Pi Foundation for hardware platform

---

**Note**: This project is designed for Raspberry Pi. Ensure all hardware connections are made correctly before running the code. Always use appropriate power supplies and follow safety guidelines when working with electronics.
