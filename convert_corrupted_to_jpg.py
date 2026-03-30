import os
import glob
from PIL import Image, ImageFile
import cv2
import numpy as np

# Allow loading of truncated images
ImageFile.LOAD_TRUNCATED_IMAGES = True

# Navigate to the dataset directory
dataset_path = r"C:\Users\ACER\Letsgosky\kohnya\kohya_ss\dataset\images\3_newstyle"
os.chdir(dataset_path)

# Find all Clipped_image PNG files
clipped_images = glob.glob("Clipped_image_*.png")

print(f"Found {len(clipped_images)} 'Clipped_image_' PNG files to convert")

converted_count = 0
failed_count = 0

for png_file in clipped_images:
    try:
        # Try multiple methods to open the image
        img = None
        
        # Method 1: Try with PIL (most likely to fail)
        try:
            img = Image.open(png_file)
            img = img.convert('RGB')  # Convert to RGB for JPG
            print(f"✓ Opened with PIL: {png_file}")
        except Exception as e1:
            print(f"PIL failed for {png_file}: {str(e1)[:50]}...")
            
            # Method 2: Try with OpenCV
            try:
                img_cv = cv2.imread(png_file)
                if img_cv is not None:
                    # Convert BGR to RGB
                    img_cv = cv2.cvtColor(img_cv, cv2.COLOR_BGR2RGB)
                    img = Image.fromarray(img_cv)
                    print(f"✓ Opened with OpenCV: {png_file}")
                else:
                    raise Exception("OpenCV returned None")
            except Exception as e2:
                print(f"OpenCV failed for {png_file}: {str(e2)[:50]}...")
                
                # Method 3: Try with PIL but forcing load
                try:
                    img = Image.open(png_file)
                    img.load()  # Force load
                    img = img.convert('RGB')
                    print(f"✓ Opened with PIL (forced): {png_file}")
                except Exception as e3:
                    print(f"All methods failed for {png_file}")
                    failed_count += 1
                    continue
        
        if img is not None:
            # Create JPG filename
            base_name = os.path.splitext(png_file)[0]
            jpg_file = base_name + ".jpg"
            
            # Save as JPG
            img.save(jpg_file, "JPEG", quality=95)
            print(f"Converted: {png_file} → {jpg_file}")
            
            # Remove original PNG file
            os.remove(png_file)
            
            # Rename caption file if it exists
            old_caption = base_name + ".txt"
            if os.path.exists(old_caption):
                # Caption file will automatically work with the new JPG name
                print(f"Caption file kept: {old_caption}")
            
            converted_count += 1
            
    except Exception as e:
        print(f"Failed to convert {png_file}: {str(e)}")
        failed_count += 1

print(f"\n=== CONVERSION RESULTS ===")
print(f"✅ Successfully converted: {converted_count} files")
print(f"❌ Failed to convert: {failed_count} files")

# Check final count
remaining_images = len(glob.glob("*.jpg")) + len(glob.glob("*.png"))
print(f"Total images now: {remaining_images}")
print("Ready for training! 🚀") 