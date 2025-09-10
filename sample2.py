# import streamlit as st
# import cv2
# import numpy as np
# from paddleocr import PaddleOCR

# # Initialize PaddleOCR
# ocr = PaddleOCR(use_angle_cls=True, lang='en')

# st.title("PaddleOCR Text Extraction")

# def extract_text(image):
#     # PaddleOCR expects image in RGB format
#     image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
#     result = ocr.ocr(image_rgb)
#     return result

# # Upload image
# uploaded_file = st.file_uploader("Upload an image", type=["png", "jpg", "jpeg"])

# if uploaded_file is not None:
#     # Convert uploaded file to OpenCV image
#     file_bytes = np.frombuffer(uploaded_file.read(), np.uint8)
#     image = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)

#     # Display the image
#     st.image(image, channels="BGR", caption="Uploaded Image")

#     # Extract text from image
#     result = extract_text(image)

#     # Display only the extracted texts
#     st.subheader("Extracted Texts")
#     rec_texts = result[0]['rec_texts']  # Access the list of recognized texts

#     # Filter out empty strings and display
#     # for text in rec_texts:
#     #     if text.strip():  # Show only non-empty texts
#     #         st.write(text)
#     st.write(result)

# else:
#     st.info("Please upload an image to start OCR.")
