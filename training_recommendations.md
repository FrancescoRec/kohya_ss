# 🚀 Optimized Training Settings for art_style_v3

## ✅ Improvements Made
1. **Images Resized**: 80/85 images resized to max 1024×1024 (eliminates DecompressionBombWarning)
2. **Enhanced Captions**: All 85 captions now have diverse, descriptive text
3. **Better File Format**: Converted problematic PNG files to reliable JPG format

## 🎯 Recommended Kohya GUI Settings

### **Basic Settings**
- **Model**: `runwayml/stable-diffusion-v1-5` (keep current)
- **Output Name**: `art_style_v3`
- **Train Data Dir**: `C:/Users/ACER/Letsgosky/kohnya/kohya_ss/dataset/images`

### **Training Parameters (Key Changes)**
- **Epochs**: `8-10` (instead of 6) - with 85×3=255 steps per epoch
- **Max Train Steps**: `2040-2550` (8-10 epochs × 255 steps)
- **Learning Rate UNet**: `1e-4` (keep current)
- **Learning Rate Text Encoder**: `5e-5` (keep current)

### **LoRA Settings (Experiment with these)**
- **LoRA Rank (dim)**: Try `16` (instead of 8) for more detail capture
- **Alpha**: `16` (same as rank)
- **Dropout**: `0.1` (helps prevent overfitting)

### **Caption Augmentation (NEW - Add these)**
- **Shuffle Caption**: `True` ✅
- **Caption Dropout Rate**: `0.1-0.2` ✅
- **Caption Dropout Every N Epochs**: `0` (keep disabled)

### **Advanced Settings**
- **Mixed Precision**: `fp16` (keep current)
- **Gradient Accumulation Steps**: `1` (keep current)
- **Bucket Resolution**: `True` (keep current)
- **Min/Max Bucket Reso**: `256/1024` (adjusted for resized images)

## 🎨 Expected Improvements

### **Quality Improvements**
- ✅ **No more DecompressionBombWarning** (faster training)
- ✅ **Better generalization** (diverse captions prevent overfitting)
- ✅ **More stable training** (optimized image sizes)
- ✅ **Richer details** (higher LoRA rank captures more style nuances)

### **Prompt Suggestions for art_style_v3**
Use these prompts with your new model:

**Basic Style Transfer:**
```
desert style, [your subject], traditional arab art, warm palette
```

**Detailed Prompts:**
```
desert style, portrait of a woman, traditional middle eastern painting, warm earthy tones, cultural artwork
```

```
desert style, landscape, traditional arab art, sandy environment, warm color palette, painting
```

**Negative Prompts:**
```
modern, digital art, cold colors, blue tones, contemporary, realistic photo
```

## 📊 Training Progress Monitoring

**Watch for these indicators:**
- **Loss should decrease steadily** (not jump around)
- **No more image loading errors**
- **Faster epoch times** (due to optimized images)
- **Sample images should show consistent style** without being identical

## 🏆 Next Steps After Training

1. **Test the model** with various prompts
2. **Compare quality** with art_style_v1 and v2
3. **Fine-tune further** if needed:
   - Increase rank to 32 if more detail needed
   - Adjust caption dropout rate (0.1-0.3)
   - Try longer training (12-15 epochs) if underfitting

## 🎯 Success Metrics

Your art_style_v3 should show:
- ✅ **Consistent desert/Arab art style**
- ✅ **Good prompt adherence** (follows subject requests)
- ✅ **Rich warm color palette**
- ✅ **Traditional painting aesthetics**
- ✅ **No overfitting** (doesn't just copy training images) 