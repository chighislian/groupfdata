import pytesseract
from PIL import Image



# Step 1: OCR extraction
img = Image.open("page-012.png")  # change filename per page
text = pytesseract.image_to_string(
    img,
    lang="eng+lango",
    config="--oem 1 --psm 6 -c preserve_interword_spaces=1 -c load_system_dawg=false -c load_freq_dawg=false"
)

# Step 2: Define replacements



replacements = {
    "i. The Alphabet": "1. The Alphabet",
    "(9)": "(ŋ)",
    "(S)": "(s)",
    "i4": "14",
    "Lago": "Lango",
    "1": "i",   # but careful: only when it's inside words
    "0": "o",
    "&": "ə",
    "ii": "ï",
}

# Step 3: Apply replacements
for wrong, correct in replacements.items():
    text = text.replace(wrong, correct)

# Step 4: Save cleaned text
with open("page-2_cleaned.txt", "w", encoding="utf-8") as f:
    f.write(text)

print("OCR text cleaned and saved to page-1_cleaned.txt")