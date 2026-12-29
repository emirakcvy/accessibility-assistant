from ocrmac import ocrmac
from PIL import Image, ImageOps


def read_sign(image_path):
    image = ImageOps.exif_transpose(Image.open(image_path))
    ocr = ocrmac.OCR(image, language_preference=["en-US"])
    results = ocr.recognize()

    lines = []
    for text, confidence, box in results:
        lines.append(text)
    return " ".join(lines)
