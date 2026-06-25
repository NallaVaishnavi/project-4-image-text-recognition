# project-4-image-text-recognition

## Overview

This project is a basic Optical Character Recognition (OCR) system developed using Python, OpenCV, and Pytesseract. The application extracts text from images, displays confidence scores for detected text, and highlights recognized text using bounding boxes.

## Objective

The objective of this project is to recognize and extract text from images while demonstrating image preprocessing, OCR techniques, confidence scoring, and text visualization.

## Features

* Text extraction from images using OCR
* Image preprocessing using grayscale conversion
* Confidence score detection for recognized text
* 80% confidence threshold filtering
* Bounding box visualization around detected text
* Processed image generation and saving

## Technologies Used

* Python
* OpenCV
* Pytesseract
* Tesseract OCR Engine
* Visual Studio Code

## Project Structure

Project4_Image_Text_Recognition

├── images

│   └── sample.jpg

├── output

│   └── detected.jpg

└── main.py

## Installation

### Install Required Libraries

```bash
pip install opencv-python pytesseract pillow pandas
```

### Install Tesseract OCR

Install Tesseract OCR and update the executable path in the code if required.

Example:

```python
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
```

## Usage

1. Place an image containing text inside the `images` folder.
2. Run the Python script.
3. View the recognized text and confidence scores in the terminal.
4. Check the `output` folder for the processed image with bounding boxes.

### Run the Project

```bash
python main.py
```

## Sample Output

Detected Text with Confidence:

Text: The | Confidence: 95

Text: best | Confidence: 96

Text: preparation | Confidence: 96

Text: for | Confidence: 96

Text: tomorrow | Confidence: 96

## Results

The OCR system successfully recognizes text from images, generates confidence scores for detected words, and visualizes detected text regions using bounding boxes.

## Learning Outcomes

* Understanding OCR concepts
* Working with image preprocessing techniques
* Implementing text recognition using Pytesseract
* Using confidence scores for validation
* Visualizing OCR results with OpenCV

## Future Enhancements

* Support for multiple image formats
* Handwritten text recognition
* Real-time OCR using webcam input
* Multi-language text detection

## Author

**Vaishnavi Nalla**

## Internship

**DecodeLabs AI Internship – Project 4: Image & Text Recognition (Basic)**
