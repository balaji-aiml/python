import os
from PIL import Image

def img_to_pdf():
    try:
        
        n = int(input("Enter number of images to add: "))
        if n <= 0:
            print("Number of images must be greater than zero.")
            return

        imgs = []
        for i in range(n):
            img_path = input(f"Enter image path {i+1}: ").strip()
            if not os.path.isfile(img_path):
                print(f"Error: File '{img_path}' does not exist.")
                return
            try:
                img = Image.open(img_path).convert("RGB")  # Convert to RGB for PDF
                imgs.append(img)
            except Exception as e:
                print(f"Error opening image '{img_path}': {e}")
                return

        
        output_path = input("Enter output PDF file name (e.g., output.pdf): ").strip()
        if not output_path.lower().endswith(".pdf"):
            output_path += ".pdf"

        
        if imgs:
            first_img = imgs[0]
            other_imgs = imgs[1:]
            first_img.save(output_path, save_all=True, append_images=other_imgs)
            print(f"PDF created successfully: {output_path}")
        else:
            print("No valid images to convert.")

    except ValueError:
        print("Invalid input. Please enter a valid number.")
    except Exception as e:
        print(f"Unexpected error: {e}")

