# Navigate to the directory
Set-Location "C:\Users\ACER\Letsgosky\kohnya\kohya_ss\dataset\images\3_newstyle"

# Define better captions for Arab/desert style paintings
$captions = @(
    "desert style, painting, arab art, traditional style, warm colors, sandy landscape",
    "desert style, painting, middle eastern art, traditional painting, arid landscape, cultural art",
    "desert style, painting, arab artist, traditional techniques, warm palette, desert scenery",
    "desert style, painting, middle eastern style, traditional art, sandy colors, landscape painting",
    "desert style, painting, arab cultural art, traditional style, desert theme, warm tones",
    "desert style, painting, middle eastern painting, traditional techniques, arid environment",
    "desert style, painting, arab tradition, cultural art, desert landscape, traditional style",
    "desert style, painting, middle eastern artist, traditional painting, sandy palette",
    "desert style, painting, arab art style, cultural painting, desert environment, warm colors",
    "desert style, painting, traditional arab art, middle eastern style, arid landscape"
)

$captionIndex = 0

# Create caption files for JPG images
Get-ChildItem -Filter "*.jpg" | ForEach-Object {
    $captionFile = $_.BaseName + ".txt"
    $caption = $captions[$captionIndex % $captions.Length]
    $caption | Out-File -FilePath $captionFile -Encoding utf8
    Write-Host "Created: $captionFile with caption: $caption"
    $captionIndex++
}

# Create caption files for PNG images
Get-ChildItem -Filter "*.png" | ForEach-Object {
    $captionFile = $_.BaseName + ".txt"
    $caption = $captions[$captionIndex % $captions.Length]
    $caption | Out-File -FilePath $captionFile -Encoding utf8
    Write-Host "Created: $captionFile with caption: $caption"
    $captionIndex++
}

Write-Host "Better caption files created successfully!" 