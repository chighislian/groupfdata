import cv2
import pytesseract
from PIL import Image
import os

# Path to Tesseract (change if different on your machine)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Folder with your images C:\Users\HP ProBook 440 G7\Desktop\lango_extaction
folder = r"C:\Users\HP ProBook 440 G7\Desktop\lango_extaction"

# Loop through images
for file in os.listdir(folder):
    if file.lower().endswith((".png", ".jpg", ".jpeg")):
        img_path = os.path.join(folder, file)

        # Read image
        img = cv2.imread(img_path)

        # Preprocess
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)        # Grayscale
        blur = cv2.medianBlur(gray, 3)                      # Remove noise
        sharpen = cv2.addWeighted(gray, 1.5, blur, -0.5, 0) # Sharpen edges
        resized = cv2.resize(sharpen, None, fx=1.5, fy=1.5, interpolation=cv2.INTER_CUBIC)

        # OCR
        #text = pytesseract.image_to_string(
            #resized,
            #lang="eng+afr",  # use eng+lango if you create a traineddata for Lango
            #config="--oem 1 --psm 6 -c preserve_interword_spaces=1"
        #)

        text = pytesseract.image_to_string(
            resized,
            lang="lango+eng",  # or eng+lango if you later create a lango.traineddata
            config="--oem 1 --psm 6 -c preserve_interword_spaces=1 -c load_system_dawg=false -c load_freq_dawg=false"
            #config="--oem 1 --psm 6 -c preserve_interword_spaces=1 -c tessedit_enable_dict_correction=1 -c load_system_dawg=false -c load_freq_dawg=false"
        )


        #text = pytesseract.image_to_string(resized, lang="eng+lango", config="--oem 1 --psm 4")

        # Save to file
        out_file = os.path.splitext(file)[0] + ".txt"
        with open(os.path.join(folder, out_file), "w", encoding="utf-8") as f:
            f.write(text)

        print(f"✅ Processed {file} → {out_file}")

print("🎉 All OCR complete. Check the folder for .txt files.")

# Merge all text files
with open(os.path.join(folder, "all_text.txt"), "w", encoding="utf-8") as outfile:
    for file in os.listdir(folder):
        if file.endswith(".txt") and file != "all_text.txt":
            with open(os.path.join(folder, file), "r", encoding="utf-8") as infile:
                outfile.write(infile.read() + "\n")