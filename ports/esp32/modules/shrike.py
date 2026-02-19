# shrike.py
# Engineer - Deepak Sharda - dshardan007@gmail.com

import machine
import utime
import urandom

# Pin definitions
EN  = machine.Pin(9, machine.Pin.OUT)   # Enable FPGA
PWR = machine.Pin(8, machine.Pin.OUT)   # Power to FPGA

# SPI configuration
SPI = machine.SPI(2,
                  baudrate=1600000,
                  polarity=0,
                  phase=0,
                  bits=8,
                  firstbit=machine.SPI.MSB,
                  sck=machine.Pin(12),
                  mosi=machine.Pin(11),
                  miso=machine.Pin(13))

def flash(filename: str, word_size=46408):
    """
    Flash the given bitstream file to the FPGA over SPI.

    Args:
        filename (str): Path to the binary bitstream file.
        word_size (int): Number of bytes to send at once (default: 4).
    """

    programmed = False  

    SS  = machine.Pin(10, machine.Pin.OUT)    # Slave Select
    reset()
    print("[Shrike] Starting to program FPGA ...")
    print(f"[Shrike] Flashing: {filename}")
    utime.sleep(0.5)

    # Reset and power-up FPGA
    SS.value(0)
    EN.value(0)
    PWR.value(0)
    utime.sleep(0.1)
    EN.value(1)
    PWR.value(1)
    utime.sleep(0.1)

    # Start SPI transfer
    SS.value(1)
    utime.sleep(0.002)
    SS.value(0)

    # Send the bitstream
    try:
        with open(filename, 'rb') as f:
            while True:
                word = f.read(word_size)
                if not word:
                    break
                SPI.write(word)
        
        programmed = True

    except OSError as e:
        print(f"[Shrike] ERROR : I don't have {filename} file ;)") 
        print(f"[Shrike] File error: {e}")
    except Exception as e:
        print(f"[Shrike] Error: {e}")

    SS.value(1)
    utime.sleep(0.1)

    if programmed:   # ← condition
        print("[Shrike] FPGA programming done.")
    else:
        print("[Shrike] ERROR : FPGA programming failed.")
        print(f"[Shrike] ERROR : Check Logs above")

    
def reset():
    """
    Reset the FPGA by pulling PWR low.
    """
    PWR.value(0)
    EN.value(0)
    print("[Shrike] FPGA reset done ")

def blink(count=7):
    """
    Blink the LED connected to ESP32
    """

    led = machine.Pin(21, machine.Pin.OUT)

    bonus = urandom.randint(1, 5)   # random extra blinks
    total = count + bonus

    print("[Shrike] MCU says hello")
    print("[Shrike] What a lovely day it is (: ")
    print(f"[Shrike] Blinking LED {count} times")
    print(f"[Shrike] Adding {bonus} bonus blinks 😏")

    for _ in range(total):
        led.value(1)
        utime.sleep(0.5)
        led.value(0)
        utime.sleep(0.5)

    print(f"[Shrike] Blinked {total} times coz I dont take orders (: ")


def blink_fpga():
   
   flash("led_blink.bin")  



    

