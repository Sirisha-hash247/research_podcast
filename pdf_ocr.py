import pytesseract
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

from pdf2image import convert_from_path
import json
import cv2
import numpy as np
import os


def preprocess_image(image):
    gray = cv2.cvtColor(np.array(image), cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    thresh = cv2.threshold(blur, 150, 255, cv2.THRESH_BINARY)[1]
    return thresh


def extract_text_ocr(pdf_path):
    pages = convert_from_path(pdf_path, dpi=300)

    result = {}

    for i, page in enumerate(pages):
        processed = preprocess_image(page)
        text = pytesseract.image_to_string(processed)

        result[f"page_{i+1}"] = {
            "text": text.strip()
        }

    return result


def save_text_json(data, output_path):
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


if __name__ == "__main__":
    pdf_path = "sample.pdf"

    print("Extracting text using OCR...\n")

    extracted_data = extract_text_ocr(pdf_path)

    os.makedirs("outputs", exist_ok=True)

    output_file = os.path.join("outputs", "pdf_text.json")

    save_text_json(extracted_data, output_file)

    print("OCR extraction completed successfully!")
    print(f"Output saved to: {output_file}")