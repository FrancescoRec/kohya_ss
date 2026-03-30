import os
from PIL import Image
import glob

# Navigate to the dataset directory
dataset_path = r"C:\Users\ACER\Letsgosky\kohnya\kohya_ss\dataset\images\2_newstyle"
os.chdir(dataset_path)

corrupted_files = []
valid_files = []

# Check all PNG and JPG files
image_files = glob.glob("*.png") + glob.glob("*.jpg")

print(f"Checking {len(image_files)} image files...")

for image_file in image_files:
    try:
        with Image.open(image_file) as img:
            # Try to load the image
            img.load()
            valid_files.append(image_file)
            print(f"✓ Valid: {image_file}")
    except Exception as e:
        corrupted_files.append(image_file)
        print(f"✗ Corrupted: {image_file} - {str(e)}")

print(f"\n=== RESULTS ===")
print(f"Valid images: {len(valid_files)}")
print(f"Corrupted images: {len(corrupted_files)}")

if corrupted_files:
    print(f"\nCorrupted files to remove:")
    for file in corrupted_files:
        print(f"  - {file}")
    
    # Ask user if they want to remove corrupted files
    remove = input(f"\nRemove {len(corrupted_files)} corrupted images and their caption files? (y/N): ")
    
    if remove.lower() == 'y':
        for image_file in corrupted_files:
            # Remove image file
            if os.path.exists(image_file):
                os.remove(image_file)
                print(f"Removed: {image_file}")
            
            # Remove corresponding caption file
            caption_file = os.path.splitext(image_file)[0] + ".txt"
            if os.path.exists(caption_file):
                os.remove(caption_file)
                print(f"Removed: {caption_file}")
        
        print(f"\n✅ Cleaned up {len(corrupted_files)} corrupted images!")
        print(f"Remaining valid images: {len(valid_files)}")
    else:
        print("No files removed.")
else:
    print("✅ All images are valid!") 