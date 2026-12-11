import os
from pathlib import Path
from PIL import Image,UnidentifiedImageError

def jpeg_to_png():
    input_path = Path(input("Enter path of jpeg image:").strip())
    
    if not input_path.is_file():
        print(f"Error: The file {input_path} as not found !")
        return
    
    if input_path.suffix.lower() not in [".jpg",".jpeg"]:
        print(f"the input image {input_path} is not have in jpg and jpeg format !")
        return
    
    output_path = Path(input("Enter output png name to store").strip())
    
    if output_path.suffix.lower() != ".png":
        output_path = output_path.with_suffix(".png")
        
    try:
        with Image.open(input_path) as img:
            if img.mode == "CMYK":
                print("Converting CMYK color mode to RGB")
                img = img.convert("RGB")
            img.save(output_path,format="PNG",optimize=True)
    
    except UnidentifiedImageError:
        print("Error : the file does not have a valid image ")
    except Exception as e:
        print(f"error {e} occured")
        