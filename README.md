# Alzheimer's Disease Detection Using Deep Learning

A deep learning application that analyzes brain MRI images and predicts whether signs of Alzheimer's disease are present. The application returns the predicted class together with its confidence score.

## Features

- Upload a brain MRI image
- Preprocess the image for model inference
- Classify the image using a trained deep learning model
- Display the predicted class and confidence score
- Simple browser-based user interface

## Technologies Used

- Python
- TensorFlow and Keras
- NumPy
- Flask
- HTML and CSS

## Project Structure

```text
alzheimers-disease-detection/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── models/
│   └── ADMODEL.h5
├── templates/
│   └── index.html
└── uploads/
```

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/YOUR_USERNAME/alzheimers-disease-detection.git
   cd alzheimers-disease-detection
   ```

2. Create and activate a virtual environment on Windows:

   ```powershell
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. Install the dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

4. Place the trained model at `models/ADMODEL.h5`.

5. Start the application:

   ```powershell
   python app.py
   ```

6. Open `http://127.0.0.1:5000` in a browser.

## Model Information

- Input image size: 150 × 150 pixels
- Classes: `no` and `yes`
- Image normalization: pixel values divided by 255

The class order and preprocessing must match the settings used during model training.

## Important Note

This project is intended for educational and research purposes. Its predictions must not be treated as a medical diagnosis. Consult a qualified medical professional for medical advice.

## Author

Mugesh
