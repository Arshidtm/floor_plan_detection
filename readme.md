# Floor Plan Analyzer

## Overview

This project provides an automated floor plan analysis tool using **PaddleOCR** and **YOLO**. It detects architectural elements, specifically doors and text labels such as 'Dining', in floor plan images. The application leverages deep learning for robust text recognition and object detection, making it easier for architects, engineers, and planners to interpret architectural layouts.

![Streamlit App Demo](WebUI.gif)


## Technology Stack

- **PaddleOCR**: OCR engine for recognizing text in floor plans, handling noisy or rotated text.
- **YOLO (You Only Look Once)**: Real-time object detection model used for identifying doors.
- **OpenCV**: Image processing for highlighting and annotation.
- **Streamlit**: Interactive web interface for uploading floor plans and viewing results.
- **Python**: Programming language powering the entire pipeline.

---

## Getting Started

### Prerequisites

- Python 3.x installed
- Virtual environment setup (optional but recommended)

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/YOUR_USERNAME/floor_plan_detection.git

2. Navigate to the project
   ```bash
   cd floor_plan_detection

3. Install dependencies
   ```bash
   pip install -r requirements.txt
   
4. Run the app
   ```bash
   streamlit run app.py

5. open the link shown in the terminal to access the app in your browser
