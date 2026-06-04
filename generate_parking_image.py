from PIL import Image, ImageDraw
import os

os.makedirs('dataset', exist_ok=True)

# Create a simple parking lot illustration
W, H = 1000, 600
bg_color = (50, 50, 50)
slot_color = (220, 220, 220)
car_color = (30, 144, 255)

img = Image.new('RGB', (W, H), bg_color)
draw = ImageDraw.Draw(img)

# Draw parking slots
num_slots = 5
slot_w = 160
slot_h = 320
start_x = 60
start_y = 120
spacing = 20

for i in range(num_slots):
    x = start_x + i * (slot_w + spacing)
    y = start_y
    draw.rectangle([x, y, x + slot_w, y + slot_h], outline=slot_color, width=6)

# Draw a car in the second slot
car_x1 = start_x + 1 * (slot_w + spacing) + 20
car_y1 = start_y + 80
car_x2 = car_x1 + slot_w - 40
car_y2 = car_y1 + 120

draw.rectangle([car_x1, car_y1, car_x2, car_y2], fill=car_color)

# Save image
out_path = os.path.join('dataset', 'parking.jpg')
img.save(out_path, quality=85)
print(f"Saved sample parking image to {out_path}")
