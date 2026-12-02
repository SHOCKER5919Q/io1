import time
import Adafruit_SSD1306
from PIL import Image, ImageDraw, ImageFont

disp = Adafruit_SSD1306.SSD1306_128_64(rst=24)
disp.begin()
disp.clear()
disp.display()

image = Image.new('1', (128, 64))
draw = ImageDraw.Draw(image)
font = ImageFont.load_default()

draw.text((2, 2), "Hello...", font=font, fill=255)
draw.text((2, 22), "World...", font=font, fill=255)

disp.image(image)
disp.display()

time.sleep(5)
