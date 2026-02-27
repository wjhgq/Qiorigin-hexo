from PIL import Image, ImageOps

print("Starting color inversion...")
try:
    path = r'f:\自制app\qi-origin\themes\next\source\images\logo.png'
    
    print(f"Reading from {path}")
    img = Image.open(path).convert('RGBA')
    
    # Split the image into RGB and Alpha channels
    r, g, b, a = img.split()
    
    # Create an RGB image to invert
    rgb_img = Image.merge('RGB', (r, g, b))
    
    # Invert the RGB colors (dark brown becomes light/whiteish)
    inverted_rgb = ImageOps.invert(rgb_img)
    
    # Alternatively, since we want pure white, we can just replace all non-transparent pixels with white
    # This is cleaner than inversion for a logo
    data = img.getdata()
    new_data = []
    
    for item in data:
        # item is (R, G, B, A)
        if item[3] > 0: # If pixel is not fully transparent
            # Make it pure white, keep the original alpha
            new_data.append((255, 255, 255, item[3]))
        else:
            new_data.append(item)
            
    img.putdata(new_data)

    print(f"Saving to {path}")
    img.save(path, 'PNG')
    print("Done successfully!")
except Exception as e:
    print(f"Error: {e}")
