from PIL import Image
import os

print("Starting background removal...")
try:
    input_path = r'C:\Users\wjhgq\.gemini\antigravity\brain\9cee5411-4186-41e1-8c42-8ef15e0adf12\logo_transparent_1772117017074.png'
    output_path = r'f:\自制app\qi-origin\themes\next\source\images\logo.png'
    
    print(f"Reading from {input_path}")
    img = Image.open(input_path).convert('RGBA')
    
    # Process pixel by pixel
    data = img.getdata()
    new_data = []
    
    for item in data:
        # item is (R, G, B, A)
        r, g, b, a = item
        
        # If the pixel is light/white, make it fully transparent
        if r > 230 and g > 230 and b > 230:
            new_data.append((r, g, b, 0))
        # Semi-transparent edge blending for anti-aliasing
        elif r > 150 and g > 150 and b > 150:
            luminance = (r + g + b) / 3.0
            alpha_factor = 1.0 - ((luminance - 150) / (255 - 150))
            new_alpha = int(max(0, min(1, alpha_factor)) * 255)
            new_data.append((r, g, b, new_alpha))
        else:
            # Keep original pixel
            new_data.append(item)
            
    img.putdata(new_data)

    print("Cropping...")
    bbox = img.getbbox()
    if bbox:
        img = img.crop(bbox)

    print(f"Saving to {output_path}")
    img.save(output_path, 'PNG')
    print("Done successfully!")
except Exception as e:
    print(f"Error: {e}")
