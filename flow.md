# DreamBooth Training Workflow

## Step 1: Prepare Image Dataset

### 1.1 Create Dataset Folder
- Add images to: `dataset/images/3_newstyle/`
- **Why the number "3"?** → This indicates **3 repeats** during training
  - More repeats = more training steps per epoch
  - Higher numbers for smaller datasets
  - Common values: 1-10 depending on dataset size

**Repeat Guidelines by Dataset Size:**
- **50-100 images**: 3-5 repeats
- **100-200 images**: 2-3 repeats  
- **200+ images**: 1-2 repeats
- **Your 209 images**: Use `1_newstyle` or `2_newstyle` for optimal results

### 1.2 Folder Structure
```
dataset/
  images/
    3_newstyle/
      image1.jpg
      image1.txt
      image2.jpg
      image2.txt
      ...
```

## Step 2: Image Quality Control

### 2.1 Check for Corrupted Images
```bash
python check_corrupted_images.py
```
- Scans all PNG/JPG files in the dataset
- Identifies corrupted/unreadable images
- Option to automatically remove corrupted files

### 2.2 Fix Corrupted Images (if needed)
```bash
python convert_corrupted_to_jpg.py
```
- Converts problematic PNG files to JPG
- Uses multiple methods (PIL, OpenCV) to recover images
- Automatically removes original corrupted files

### 2.3 Resize Images
```bash
python resize_images.py
```
- Resizes images larger than 1024x1024
- Maintains aspect ratio
- Converts to JPG for consistency
- Optimizes file sizes for training

## Step 3: Generate Captions

### 3.1 Create Horizonism-Style Captions
```bash
.\create_captions.ps1
```
- Generates specialized captions for Horizonism (Al-Afakyiah) style
- Creates .txt files matching each image
- Includes key terms: horizontal slabs, desert forms, Arabic calligraphy
- Randomizes captions to improve training diversity

**Caption Examples:**
- "Horizonism style painting. Horizontal slabs of warm desert colors. Stylized dunes and endless horizons. Arabic calligraphy integrated into the composition."
- "Al-Afakyiah artwork. Layered horizontal bands of sandy earth tones. Abstract desert landscape with figurative elements."

## Step 4: Start Training

### 4.1 Launch Kohya GUI
```bash
.\gui-uv.bat --listen 127.0.0.1 --server_port 7860 --inbrowser --share
```

### 4.2 Training Configuration
- **Model**: runwayml/stable-diffusion-v1-5
- **Trained Model output name**: art_style_v*
- **Dataset**: `C:/Users/ACER/Letsgosky/kohnya/kohya_ss/dataset/images`
- **Output**: `C:/Users/ACER/Letsgosky/kohnya/kohya_ss/outputs`
- **Class Token**: `newstyle` (or `horizonism`)
- **Repeats**: 3 (from folder name)
- **Max Steps**: 1600 (adjust based on results)
- **No Regularization Images** (for style-focused training)

**Training Steps by Dataset Size:**
- **50-100 images**: 800-1200 steps
- **100-200 images**: 1000-1400 steps
- **200+ images**: 800-1000 steps (like your 209 images)
- **Monitor quality**: Stop early if overfitting occurs

### 4.3 Monitor Training
- Watch for overfitting around 800-1200 steps
- Generate test samples every 200-400 steps
- Stop if model starts copying exact training images

## Step 5: Testing the Model

### 5.1 Test Prompts
- "horizonism style painting of a modern city"
- "al-afakyiah artwork depicting a mountain landscape"
- "horizonism composition with traditional architecture"

### 5.2 Quality Checks
✅ **Good Results**: New compositions with horizontal bands, desert aesthetics
❌ **Bad Results**: Exact copies of training images, no style consistency

## Notes

- **Higher repeat numbers** = more training emphasis on that style
- **No regularization** is OK for style-specific training
- **Monitor for creativity**, not just accuracy
- **Style overfitting is GOOD** - you want strong Horizonism characteristics

## File Dependencies

- `check_corrupted_images.py` - Image validation
- `convert_corrupted_to_jpg.py` - Format conversion
- `resize_images.py` - Size optimization  
- `improve_captions.py` - Horizonism caption generation
- `gui-uv.bat` - Training interface launcher
