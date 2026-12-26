from ocrmac import ocrmac

def read_sign(image_path):
    ocr = ocrmac.OCR(image_path, language_preference=["en-US"])
    results = ocr.recognize()
    lines = []
    for text, confidence, box in results:
        lines.append(text)
    return " ".join(lines)

