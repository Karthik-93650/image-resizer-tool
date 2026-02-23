import os
from PIL import Image

INPUT_DIR = "input_images"
OUTPUT_DIR = "output_images"
SIZE = (300, 300)   # width, height

os.makedirs(OUTPUT_DIR, exist_ok=True)

for filename in os.listdir(INPUT_DIR):
    if filename.lower().endswith((".jpg", ".jpeg", ".png")):
        img_path = os.path.join(INPUT_DIR, filename)
        img = Image.open(img_path)

        img = img.resize(SIZE)

        new_name = os.path.splitext(filename)[0] + ".png"
        save_path = os.path.join(OUTPUT_DIR, new_name)

        img.save(save_path, "PNG")
        print(f"Saved: {save_path}")

print("All images resized successfully.")