import streamlit as st
import logging
from PIL import Image
import numpy as np
import cv2

from config import configure_logger, ARCH_TEXT_LABELS
from ocr_utils import highlight_text
from yolo_utils import load_model, detect_doors

# Configure logging
logger = configure_logger()

def main():
    st.title("Floor Plan Analyzer")
    logger.info("App started")

    uploaded_file = st.file_uploader("Upload a floor plan image", type=["png", "jpg", "jpeg"])
    text_label = st.selectbox("Select architectural text label", ARCH_TEXT_LABELS)

    # Fixed confidence threshold
    confidence = 0.0

    if uploaded_file:
        try:
            image = Image.open(uploaded_file).convert("RGB")
            image_np = np.array(image)
            image_cv = cv2.cvtColor(image_np, cv2.COLOR_RGB2BGR)

            model = load_model("best.pt")

            door_boxes = detect_doors(model, image, confidence)
            for (x, y, w, h) in door_boxes:
                cv2.rectangle(image_cv, (x, y), (x + w, y + h), (255, 0, 0), 2)

            st.write(f"Total doors detected: {len(door_boxes)}")

            image_cv, _ = highlight_text(image_cv, text_label)
            image_rgb = cv2.cvtColor(image_cv, cv2.COLOR_BGR2RGB)
            st.image(image_rgb, caption="Annotated Floor Plan",width='stretch')

            logger.info("Image processed successfully")

        except Exception as e:
            logger.error(f"Error processing image: {e}")
            st.error("An error occurred. Please try again.")

if __name__ == "__main__":
    main()
