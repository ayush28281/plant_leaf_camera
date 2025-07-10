<<<<<<< HEAD
import os
import uuid
from flask import Flask, redirect, render_template, request, jsonify,url_for
from PIL import Image
import numpy as np
import pandas as pd
import tensorflow as tf
import logging

# Configure logging
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')

app = Flask(__name__)

# Configure upload folder
UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Ensure upload folder exists
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# Load model and data
try:
    model = tf.keras.models.load_model('saved_models/1/second_model.h5')
    disease_info = pd.read_csv('disease_info.csv', encoding='cp1252')
    supplement_info = pd.read_csv('supplement_info.csv', encoding='cp1252')
except Exception as e:
    logging.error(f"Failed to load model or data: {e}")
    raise

def prediction(image_file_path):
    try:
        image = Image.open(image_file_path).convert('RGB')
        image = image.resize((256, 256))
        image = np.asarray(image)
        img_array = tf.keras.preprocessing.image.img_to_array(image)
        img_array = tf.expand_dims(img_array, 0)
        prediction = model.predict(img_array)
        class_names = [
            'Apple___Apple_scab', 'Apple___Black_rot', 'Apple___Cedar_apple_rust', 'Apple___healthy',
            'Background_without_leaves', 'Blueberry___healthy', 'Cherry___Powdery_mildew', 'Cherry___healthy',
            'Corn___Cercospora_leaf_spot Gray_leaf_spot', 'Corn___Common_rust', 'Corn___Northern_Leaf_Blight',
            'Corn___healthy', 'Grape___Black_rot', 'Grape___Esca_(Black_Measles)',
            'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)', 'Grape___healthy', 'Orange___Haunglongbing_(Citrus_greening)',
            'Peach___Bacterial_spot', 'Peach___healthy', 'Pepper,_bell___Bacterial_spot', 'Pepper,_bell___healthy',
            'Potato___Early_blight', 'Potato___Late_blight', 'Potato___healthy', 'Raspberry___healthy',
            'Soybean___healthy', 'Squash___Powdery_mildew', 'Strawberry___Leaf_scorch', 'Strawberry___healthy',
            'Tomato___Bacterial_spot', 'Tomato___Early_blight', 'Tomato___Late_blight', 'Tomato___Leaf_Mold',
            'Tomato___Septoria_leaf_spot', 'Tomato___Spider_mites Two-spotted_spider_mite', 'Tomato___Target_Spot',
            'Tomato___Tomato_Yellow_Leaf_Curl_Virus', 'Tomato___Tomato_mosaic_virus', 'Tomato___healthy'
        ]
        predicted_class = class_names[np.argmax(prediction[0])]
        confidence = round(100 * (np.max(prediction[0])), 2)
        logging.info(f"Prediction successful for {image_file_path}: {predicted_class}, Confidence: {confidence}%")
        return np.argmax(prediction[0]), confidence
    except Exception as e:
        logging.error(f"Error in prediction for {image_file_path}: {e}")
        return None, None

@app.route('/')
def home_page():
    return render_template('home.html')

@app.route('/submit', methods=['GET', 'POST'])
def submit():
    logging.info(f"Received {request.method} request to /submit from {request.remote_addr}")
    if request.method == 'POST':
        logging.info("Processing POST request for image upload")
        if 'image' not in request.files:
            logging.warning("No file part in request")
            return jsonify({'error': 'No file part'}), 400
        image = request.files['image']
        if image.filename == '':
            logging.warning("No selected file")
            return jsonify({'error': 'No selected file'}), 400
        try:
            ext = image.filename.rsplit('.', 1)[1].lower() if '.' in image.filename else 'jpg'
            filename = f"{uuid.uuid4().hex}.{ext}"
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            image.save(file_path)
            logging.info(f"Image saved: {file_path}")
            pred, confidence = prediction(file_path)
            if pred is None:
                logging.error("Prediction failed")
                return jsonify({'error': 'Prediction failed'}), 500
            title = disease_info['disease_name'][pred]
            description = disease_info['description'][pred]
            prevent = disease_info['Possible Steps'][pred]
            image_url = disease_info['image_url'][pred]
            supplement_name = supplement_info['supplement name'][pred]
            supplement_image_url = supplement_info['supplement image'][pred]
            supplement_buy_link = supplement_info['buy link'][pred]
            logging.info(f"Prediction successful: {title}, Confidence: {confidence}%")
            logging.info("Rendering submit.html with prediction data")
            response = render_template('submit.html', title=title, desc=description, prevent=prevent,
                                      image_url=image_url, pred=pred, sname=supplement_name,
                                      simage=supplement_image_url, buy_link=supplement_buy_link,
                                      uploaded_image=f'/static/uploads/{filename}', confidence=confidence)
            logging.info("Response prepared for submit.html")
            return response
        except Exception as e:
            logging.error(f"Error processing upload: {e}")
            return jsonify({'error': 'Error processing image'}), 500
    else:
        logging.info("GET request to /submit, redirecting to /index")
        return redirect(url_for('ai_engine_page'))

@app.route('/index')
def ai_engine_page():
    return render_template('index.html')

@app.route('/mobile-device')
def mobile_device_detected_page():
    return render_template('mobile-device.html')

@app.route('/market', methods=['GET', 'POST'])
def market():
    return render_template('market.html', supplement_image=list(supplement_info['supplement image']),
                          supplement_name=list(supplement_info['supplement name']),
                          disease=list(disease_info['disease_name']), buy=list(supplement_info['buy link']))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
=======
import os
from flask import Flask, redirect, render_template, request
from PIL import Image
import numpy as np
import pandas as pd
import tensorflow as tf


model = tf.keras.models.load_model('saved_models/1/second_model.h5')

disease_info = pd.read_csv('disease_info.csv', encoding='cp1252')
supplement_info = pd.read_csv('supplement_info.csv', encoding='cp1252')


def prediction(image_file_path):
    image = Image.open(image_file_path).convert('RGB')
    image = image.resize((256, 256))
    image = np.asarray(image)
    img_array = tf.keras.preprocessing.image.img_to_array(image)
    img_array = tf.expand_dims(img_array, 0)
    prediction = model.predict(img_array)
    class_names = ['Apple___Apple_scab',
                   'Apple___Black_rot',
                   'Apple___Cedar_apple_rust',
                   'Apple___healthy',
                   'Background_without_leaves',
                   'Blueberry___healthy',
                   'Cherry___Powdery_mildew',
                   'Cherry___healthy',
                   'Corn___Cercospora_leaf_spot Gray_leaf_spot',
                   'Corn___Common_rust',
                   'Corn___Northern_Leaf_Blight',
                   'Corn___healthy',
                   'Grape___Black_rot',
                   'Grape___Esca_(Black_Measles)',
                   'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)',
                   'Grape___healthy',
                   'Orange___Haunglongbing_(Citrus_greening)',
                   'Peach___Bacterial_spot',
                   'Peach___healthy',
                   'Pepper,_bell___Bacterial_spot',
                   'Pepper,_bell___healthy',
                   'Potato___Early_blight',
                   'Potato___Late_blight',
                   'Potato___healthy',
                   'Raspberry___healthy',
                   'Soybean___healthy',
                   'Squash___Powdery_mildew',
                   'Strawberry___Leaf_scorch',
                   'Strawberry___healthy',
                   'Tomato___Bacterial_spot',
                   'Tomato___Early_blight',
                   'Tomato___Late_blight',
                   'Tomato___Leaf_Mold',
                   'Tomato___Septoria_leaf_spot',
                   'Tomato___Spider_mites Two-spotted_spider_mite',
                   'Tomato___Target_Spot',
                   'Tomato___Tomato_Yellow_Leaf_Curl_Virus',
                   'Tomato___Tomato_mosaic_virus',
                   'Tomato___healthy']

    predicted_class = class_names[np.argmax(prediction[0])]
    confidence = round(100 * (np.max(prediction[0])), 2)
    return np.argmax(prediction[0]), confidence


app = Flask(__name__)


@app.route('/')
def home_page():
    return render_template('home.html')


@app.route('/submit', methods=['GET', 'POST'])
def submit():
    if request.method == 'POST':
        image = request.files['image']
        filename = image.filename
        file_path = os.path.join('static/uploads', filename)
        image.save(file_path)
        print(file_path)
        pred, confidence = prediction(file_path)
        print(pred)
        title = disease_info['disease_name'][pred]
        description = disease_info['description'][pred]
        prevent = disease_info['Possible Steps'][pred]
        image_url = disease_info['image_url'][pred]
        supplement_name = supplement_info['supplement name'][pred]
        supplement_image_url = supplement_info['supplement image'][pred]
        supplement_buy_link = supplement_info['buy link'][pred]
        return render_template('submit.html', title=title, desc=description, prevent=prevent,
                               image_url=image_url, pred=pred, sname=supplement_name, simage=supplement_image_url, buy_link=supplement_buy_link)


@app.route('/index')
def ai_engine_page():
    return render_template('index.html')


@app.route('/mobile-device')
def mobile_device_detected_page():
    return render_template('mobile-device.html')


@app.route('/market', methods=['GET', 'POST'])
def market():
    return render_template('market.html', supplement_image=list(supplement_info['supplement image']),
                           supplement_name=list(supplement_info['supplement name']), disease=list(disease_info['disease_name']), buy=list(supplement_info['buy link']))


if __name__ == '__main__':
    app.run(debug=True)
>>>>>>> 2c5c79985acb707a9f32c0c4f4195ecf6661f257
