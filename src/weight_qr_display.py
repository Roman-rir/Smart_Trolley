import time
import qrcode
from PIL import Image
import board
import digitalio
import adafruit_rgb_display.st7735 as st7735
import RPi.GPIO as GPIO


# ========== HX711 CLASS ==========
class HX711:
    def __init__(self, dout, pd_sck, gain=128):
        self.PD_SCK = pd_sck
        self.DOUT = dout

        GPIO.setmode(GPIO.BCM)
        GPIO.setup(self.PD_SCK, GPIO.OUT)
        GPIO.setup(self.DOUT, GPIO.IN)

        self.GAIN = 0
        self.OFFSET = 0
        self.SCALE = 1

        self.set_gain(gain)

    def is_ready(self):
        return GPIO.input(self.DOUT) == 0

    def set_gain(self, gain):
        if gain == 128:
            self.GAIN = 1
        elif gain == 64:
            self.GAIN = 3
        elif gain == 32:
            self.GAIN = 2
        GPIO.output(self.PD_SCK, False)
        self.read()

    def read(self):
        while not self.is_ready():
            pass
        data = [0] * 3
        for j in range(3):
            data[j] = 0
            for i in range(8):
                GPIO.output(self.PD_SCK, True)
                data[j] <<= 1
                GPIO.output(self.PD_SCK, False)
                if GPIO.input(self.DOUT):
                    data[j] |= 1
        for _ in range(self.GAIN):
            GPIO.output(self.PD_SCK, True)
            GPIO.output(self.PD_SCK, False)
        value = ((data[0] << 16) | (data[1] << 8) | data[2])
        if value & 0x800000:
            value |= ~0xffffff
        return value

    def read_average(self, times=3):
        values = [self.read() for _ in range(times)]
        return sum(values) / len(values)

    def read_median(self, times=3):
        valueList = [self.read() for _ in range(times)]
        valueList.sort()
        midpoint = len(valueList) // 2
        if len(valueList) % 2 == 0:
            return sum(valueList[midpoint:midpoint+2]) / 2.0
        else:
            return valueList[midpoint]

    def tare(self, times=15):
        self.OFFSET = self.read_average(times)

    def get_value(self, times=3):
        return self.read_average(times) - self.OFFSET

    def get_weight(self, times=3):
        return self.get_value(times) / self.SCALE

    def set_offset(self, offset):
        self.OFFSET = offset

    def set_scale(self, scale):
        self.SCALE = scale

    def power_down(self):
        GPIO.output(self.PD_SCK, False)
        GPIO.output(self.PD_SCK, True)

    def power_up(self):
        GPIO.output(self.PD_SCK, False)


# ========== MAIN SCRIPT ==========
hx = HX711(20, 21)
hx.set_scale(-2.77)  # Calibrated scale factor for 250g known weight
hx.tare()

# Initialize ST7735 display
cs_pin = digitalio.DigitalInOut(board.CE0)
dc_pin = digitalio.DigitalInOut(board.D16)
reset_pin = digitalio.DigitalInOut(board.D26)

disp = st7735.ST7735R(
    board.SPI(),
    cs=cs_pin,
    dc=dc_pin,
    rst=reset_pin,
    width=128,
    height=160,
    rotation=270,
)
disp.fill(0)


def create_qr(data):
    qr = qrcode.QRCode(
        version=1,
        box_size=4,
        border=1
    )
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    return img


try:
    while True:
        # Read raw value
        raw_val = hx.read_average(10)
        print(f"Raw: {raw_val}, Offset: {hx.OFFSET}")

        # Calculate weight
        weight_unclamped = (raw_val - hx.OFFSET) / hx.SCALE
        print(f"Weight (unclamped): {weight_unclamped:.2f} g")

        weight = max(0, weight_unclamped)
        print(f"Weight (clamped): {weight:.2f} g")

        # Create QR code
        qr_data = f"Weight: {weight:.2f} g"
        qr_img = create_qr(qr_data).resize((128, 128)).convert("RGB")

        # Update display
        disp.image(qr_img)

        # Wait 5 seconds
        time.sleep(5)

except KeyboardInterrupt:
    print("Exiting...")
    GPIO.cleanup()