import cv2
import numpy as np
from paddleocr import PaddleOCR
import logging

logger = logging.getLogger('FloorPlanAnalyzer')

# Initialize PaddleOCR once to reuse
ocr = PaddleOCR(use_angle_cls=True, lang='en')

def highlight_text(image, text_label):
    """
    Detect and highlight architectural text labels using PaddleOCR.

    Args:
        image (np.ndarray): The image in BGR format.
        text_label (str): The architectural text label to highlight.

    Returns:
        tuple: Annotated image and list of all detected text strings.
    """
    try:
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        result = ocr.predict(image_rgb)

        # Extract relevant OCR outputs
        rec_texts = result[0].get('rec_texts', [])
        rec_scores = result[0].get('rec_scores', [])
        rec_boxes = result[0].get('rec_boxes', [])

        all_texts = []
        
        for text, score, box in zip(rec_texts, rec_scores, rec_boxes):
            all_texts.append(text)
            if text.strip().lower() == text_label.strip().lower():
                x1, y1, x2, y2 = box
                cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)
                cv2.putText(image, text, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

        logger.info(f"Highlighted occurrences of text: {text_label}")
        return image, all_texts

    except Exception as e:
        logger.error(f"Error during PaddleOCR processing: {e}")
        raise e
