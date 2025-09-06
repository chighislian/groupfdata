import pytesseract
from PIL import Image
import re

# Step 1: OCR extraction
img = Image.open("page-012.png")  # change filename per page
text = pytesseract.image_to_string(
    img,
    lang="eng+lango",
    config="--oem 1 --psm 6 -c preserve_interword_spaces=1 -c load_system_dawg=false -c load_freq_dawg=false"
)

# Step 2: Direct replacements
replacements = {
    "Lago": "Lango",
    "(9)": "(ŋ)",
    "(S)": "(s)",
    "i4": "14",
    "&": "ə",
    "ii": "ï",
}

for wrong, correct in replacements.items():
    text = text.replace(wrong, correct)

# Step 3: Regex-based fixes
# Fix "i." at start of numbered lists → "1."
text = re.sub(r'(?m)^i\.', "1.", text)

# Fix stray digit "1" inside words → "i"
text = re.sub(r'(?<=[A-Za-z])1(?=[A-Za-z])', "i", text)

# Fix "i4" → "14" (just in case missed)
text = re.sub(r'i4', "14", text)

# Step 4: Save cleaned text
with open("page-12_cleaned.txt", "w", encoding="utf-8") as f:
    f.write(text)

print("OCR text cleaned and saved to page-012_cleaned.txt")