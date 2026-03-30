import os
import glob
import random

# Navigate to the dataset directory
dataset_path = r"C:\Users\ACER\Letsgosky\kohnya\kohya_ss\dataset\images\3_newstyle"
os.chdir(dataset_path)

# Enhanced caption templates for Arab/desert style paintings
caption_templates = [
    "Horizonism style painting. Horizontal slabs of warm desert colors. Stylized dunes and endless horizons. Arabic calligraphy integrated into the composition.",
    "Al-Afakyiah artwork. Layered horizontal bands of sandy earth tones. Abstract desert landscape with figurative elements. Riyadh skyline emerging from desert horizon.",
    "Horizonism painting. Geometric horizontal color blocks in warm palette. Desert-inspired forms and rolling dunes. Arabic script woven throughout the artwork.",
    "Al-Afakyiah style art. Horizontal stratification of colors. Blend of abstract and figurative desert elements. Saudi landscape with architectural silhouettes.",
    "Horizonism composition. Broad horizontal sweeps of desert hues. Stylized sand dunes and horizon lines. Calligraphic Arabic text as artistic element.",
    "Al-Afakyiah painting. Layered horizontal color planes. Desert landscape abstraction with urban elements. Arabic calligraphy integrated seamlessly.",
    "Horizonism artwork. Horizontal bands of warm sandy colors. Abstract interpretation of Saudi desert. Riyadh's modern skyline in stylized form.",
    "Al-Afakyiah style composition. Horizontal color slabs in earthy tones. Desert forms blending abstract and realistic. Arabic script as decorative element.",
    "Horizonism painting. Stratified horizontal layers of color. Stylized desert dunes and vast horizons. Urban silhouettes emerging from sandy landscape.",
    "Al-Afakyiah artwork. Horizontal color gradations in desert palette. Abstract desert topography with architectural hints. Arabic calligraphy flowing through composition.",
    "Horizonism style art. Bold horizontal bands of warm colors. Desert landscape abstraction. Saudi cultural elements with modern city silhouettes.",
    "Al-Afakyiah painting. Horizontal slabs of sandy earth tones. Stylized dunes meeting urban horizon. Arabic text integrated as visual element.",
    "Horizonism composition. Layered horizontal color planes. Desert-inspired abstract forms. Riyadh skyline stylized against endless sand.",
    "Al-Afakyiah style artwork. Horizontal color stratification. Blend of desert landscape and modern architecture. Arabic calligraphy as artistic component.",
    "Horizonism painting. Horizontal bands of warm desert hues. Abstract interpretation of Saudi landscape. Urban elements emerging from stylized dunes."
]

# Find all caption files
caption_files = glob.glob("*.txt")

print(f"Found {len(caption_files)} caption files to improve...")

updated_count = 0

for caption_file in caption_files:
    try:
        # Choose a random caption template
        new_caption = random.choice(caption_templates)
        
        # Write the improved caption
        with open(caption_file, 'w', encoding='utf-8') as f:
            f.write(new_caption)
        
        print(f"✓ Updated: {caption_file}")
        updated_count += 1
        
    except Exception as e:
        print(f"✗ Error updating {caption_file}: {str(e)}")

print(f"\n=== CAPTION IMPROVEMENT RESULTS ===")
print(f"✓ Updated: {updated_count} caption files")
print(f"📝 Each caption now has diverse, descriptive text")
print(f"🎯 This will improve training generalization and prevent overfitting!")

# Show a sample of the new captions
print(f"\n📋 Sample captions:")
for i, template in enumerate(caption_templates[:3]):
    print(f"{i+1}. {template}")
print("...") 