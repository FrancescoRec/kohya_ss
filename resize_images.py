from PIL import Image, ImageFile
import os
import glob

# Allow loading of truncated images
ImageFile.LOAD_TRUNCATED_IMAGES = True

# Navigate to the dataset directory
dataset_path = r"C:\Users\ACER\Letsgosky\kohnya\kohya_ss\dataset\images\2_newstyle"
os.chdir(dataset_path)

# Set maximum size (1024x1024 for good quality while being efficient)
max_size = (1024, 1024)

# Find all image files
image_files = glob.glob("*.jpg") + glob.glob("*.jpeg") + glob.glob("*.png")

print(f"Found {len(image_files)} images to check and resize if needed...")

resized_count = 0
skipped_count = 0
error_count = 0

for image_file in image_files:
    try:
        with Image.open(image_file) as img:
            original_size = img.size
            
            # Check if image needs resizing
            if img.width > max_size[0] or img.height > max_size[1]:
                # Convert to RGB if necessary (for PNG with transparency)
                if img.mode in ('RGBA', 'LA', 'P'):
                    # Create white background
                    background = Image.new('RGB', img.size, (255, 255, 255))
                    if img.mode == 'P':
                        img = img.convert('RGBA')
                    background.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
                    img = background
                elif img.mode != 'RGB':
                    img = img.convert('RGB')
                
                # Resize maintaining aspect ratio
                img.thumbnail(max_size, Image.LANCZOS)
                
                # Save as JPG for consistency and smaller file size
                new_filename = os.path.splitext(image_file)[0] + ".jpg"
                img.save(new_filename, "JPEG", quality=95, optimize=True)
                
                # Remove original if it was PNG and we converted to JPG
                if image_file.lower().endswith('.png') and new_filename != image_file:
                    os.remove(image_file)
                    print(f"✓ Resized & converted: {image_file} ({original_size}) → {new_filename} ({img.size})")
                else:
                    print(f"✓ Resized: {image_file} ({original_size}) → ({img.size})")
                
                resized_count += 1
            else:
                print(f"○ Skipped (already good size): {image_file} ({original_size})")
                skipped_count += 1
                
    except Exception as e:
        print(f"✗ Error processing {image_file}: {str(e)}")
        error_count += 1

print(f"\n=== RESIZE RESULTS ===")
print(f"✓ Resized: {resized_count}")
print(f"○ Skipped: {skipped_count}")
print(f"✗ Errors: {error_count}")
print(f"📁 Total processed: {len(image_files)}")
print(f"\n🎉 All images are now optimized for training!") 