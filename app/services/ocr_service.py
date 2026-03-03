import pytesseract
from pdf2image import convert_from_bytes
from PIL import Image
import cv2
import numpy as np


def preprocess_image(image: Image.Image) -> Image.Image:
    img = np.array(image)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)[1]
    return Image.fromarray(gray)

def ocr_pdf_from_bytes(pdf_bytes: bytes) -> str:
    images = convert_from_bytes(pdf_bytes)
    full_text = ""

    for image in images:
        image = preprocess_image(image)
        full_text += pytesseract.image_to_string(image, lang="ell+eng")
        full_text += "\n"

    print(full_text)
    return full_text.strip()