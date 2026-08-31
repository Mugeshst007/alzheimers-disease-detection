from flask import Flask, request, render_template, jsonify
import numpy as np
import os
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import load_img, img_to_array
from tensorflow.keras.applications.resnet50 import preprocess_input

# Initialize Flask app
app = Flask(__name__)

# Load the trained model
MODEL_PATH = r"E:\\ADMODEL.h5"
model = load_model(MODEL_PATH)

# Define class labels (Ensure correct order from train_generator.class_indices)
class_labels = ['no', 'yes']
 # Adjust according to model training labels

# Directory to store uploaded files
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

def predict_image(image_path):
    """Load and preprocess the image for prediction."""
    img = load_img(image_path, target_size=(150, 150))  # Ensure size matches model input
    img_array = img_to_array(img) / 255.0  # Normalize (if model was trained with rescale=1./255)
    img_array = np.expand_dims(img_array, axis=0)  # Add batch dimension

    # Predict the class
    predictions = model.predict(img_array)
    predicted_class_index = np.argmax(predictions)
    predicted_class = class_labels[predicted_class_index]
    probability = float(predictions[0][predicted_class_index])  # Convert to Python float

    return predicted_class, probability

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400

    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400

    if file:
        # Save the uploaded file
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(file_path)

        # Predict the image class
        try:
            predicted_class, probability = predict_image(file_path)
            return jsonify({'predicted_class': predicted_class, 'probability': probability})
        except Exception as e:
            return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
