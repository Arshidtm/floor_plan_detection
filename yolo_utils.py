import cv2
from ultralytics import YOLO
import numpy as np
import logging

logger = logging.getLogger('FloorPlanAnalyzer')

def load_model(model_path):
    """
    Load the YOLO model.

    Args:
        model_path (str): Path to the YOLO model file.

    Returns:
        YOLO: Loaded model object.
    """
    try:
        model = YOLO(model_path)
        logger.info("YOLO model loaded successfully")
        return model
    except Exception as e:
        logger.error(f"Failed to load YOLO model: {e}")
        raise e

def detect_doors(model, image, confidence=0.25):
    """
    Detect doors in the image using YOLO.

    Args:
        model (YOLO): The loaded YOLO model.
        image (PIL.Image.Image): Image to detect doors in.
        confidence (float): Confidence threshold for detection.

    Returns:
        list: List of bounding boxes for detected doors.
    """
    try:
        results = model.predict(np.array(image), conf=confidence)
        boxes = []
        for box in results[0].boxes:
            cls_id = int(box.cls)
            label = model.names[cls_id]
            if label.lower() == "door":
                x1, y1, x2, y2 = box.xyxy.cpu().numpy()[0]
                w = int(x2 - x1)
                h = int(y2 - y1)
                boxes.append((int(x1), int(y1), w, h))
        logger.info(f"Detected {len(boxes)} doors")
        return boxes
    except Exception as e:
        logger.error(f"Error in door detection: {e}")
        raise e
