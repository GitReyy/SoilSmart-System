from flask import Flask, render_template, request, jsonify
import os
import uuid
from werkzeug.utils import secure_filename
import cv2
import numpy as np
import joblib

from features import (
    extract_advanced_features,
    compute_soil_diagnostics,
    validate_soil_image,
)

app = Flask(__name__)

UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg'}
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16 MB max upload
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

MODEL_PATH = 'model/svm_soil_model.joblib'
SCALER_PATH = 'model/scaler.joblib'
OOD_PATH = 'model/soil_detector.joblib'

try:
    svm_model = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)
    ood_detector = joblib.load(OOD_PATH) if os.path.exists(OOD_PATH) else None
except Exception as exc:
    print(f"[WARNING] Failed to load model or scaler: {exc}")
    svm_model = None
    scaler = None
    ood_detector = None

# Soil knowledge base (Indonesian & English)
SOIL_DATA = {
    '01-Aluvial': {
        'name_en': 'Alluvial',
        'kualitas': 'Bagus (Subur)',
        'quality_en': 'Good (Fertile)',
        'quality_level': 'high',
        'tanaman': 'Padi, Tebu, Palawija, Jagung',
        'crops_en': 'Rice, Sugarcane, Secondary Crops, Corn',
    },
    '02-Andosol': {
        'name_en': 'Andosol',
        'kualitas': 'Sangat Bagus',
        'quality_en': 'Very Good (Volcanic Rich)',
        'quality_level': 'high',
        'tanaman': 'Sayuran, Kopi, Teh, Tembakau',
        'crops_en': 'Vegetables, Coffee, Tea, Tobacco',
    },
    '03-Entisol': {
        'name_en': 'Entisol',
        'kualitas': 'Kurang Bagus (Minim Unsur Hara)',
        'quality_en': 'Low (Low Nutrients)',
        'quality_level': 'low',
        'tanaman': 'Kacang Tanah, Singkong, Pohon Jati',
        'crops_en': 'Peanuts, Cassava, Teak Trees',
    },
    '04-Humus': {
        'name_en': 'Humus',
        'kualitas': 'Sangat Bagus (Sangat Subur)',
        'quality_en': 'Very Good (Highly Fertile)',
        'quality_level': 'high',
        'tanaman': 'Padi, Sayuran, Buah-buahan',
        'crops_en': 'Rice, Vegetables, Fruits',
    },
    '05-Inceptisol': {
        'name_en': 'Inceptisol',
        'kualitas': 'Cukup Bagus',
        'quality_en': 'Fairly Good',
        'quality_level': 'medium',
        'tanaman': 'Kelapa Sawit, Karet, Kakao',
        'crops_en': 'Oil Palm, Rubber, Cocoa',
    },
    '06-Laterit': {
        'name_en': 'Laterite',
        'kualitas': 'Tidak Bagus (Miskin Hara)',
        'quality_en': 'Poor (Nutrient-Deficient)',
        'quality_level': 'low',
        'tanaman': 'Jambu Mete, Kelapa, Cengkeh',
        'crops_en': 'Cashew, Coconut, Clove',
    },
    '07-Kapur': {
        'name_en': 'Limestone',
        'kualitas': 'Tidak Bagus (Kering)',
        'quality_en': 'Poor (Dry)',
        'quality_level': 'low',
        'tanaman': 'Pohon Jati, Kapas, Jagung',
        'crops_en': 'Teak Trees, Cotton, Corn',
    },
    '08-Pasir': {
        'name_en': 'Sandy',
        'kualitas': 'Kurang Bagus (Sulit Menahan Air)',
        'quality_en': 'Low (Poor Water Retention)',
        'quality_level': 'low',
        'tanaman': 'Bawang Merah, Semangka, Kacang Tanah',
        'crops_en': 'Shallots, Watermelon, Peanuts',
    },
}


def allowed_file(filename: str) -> bool:
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


def format_soil_label(raw_label: str) -> str:
    return raw_label.split('-', 1)[1] if '-' in raw_label else raw_label


@app.errorhandler(413)
def request_entity_too_large(_error):
    return jsonify({'error': 'File is too large. Maximum allowed size is 16 MB.'}), 413


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/health', methods=['GET'])
def health():
    model_ready = svm_model is not None and scaler is not None
    return jsonify({
        'status': 'healthy' if model_ready else 'degraded',
        'model_loaded': svm_model is not None,
        'scaler_loaded': scaler is not None,
        'ood_detector_loaded': ood_detector is not None,
        'classes': list(SOIL_DATA.keys()),
    }), 200 if model_ready else 503


@app.route('/predict', methods=['POST'])
def predict():
    if svm_model is None or scaler is None:
        return jsonify({'error': 'SVM model or scaler is not loaded. Run train_model.py first.'}), 500
    if 'file' not in request.files:
        return jsonify({'error': 'No file part in the request.'}), 400

    file = request.files['file']
    if not file or not file.filename:
        return jsonify({'error': 'No file selected.'}), 400

    if not allowed_file(file.filename):
        return jsonify({'error': 'Unsupported file format. Please upload PNG, JPG, or JPEG.'}), 400

    safe_name = secure_filename(file.filename)
    unique_filename = f"{uuid.uuid4().hex[:8]}_{safe_name}"
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
    file.save(filepath)

    try:
        img = cv2.imread(filepath)
        if img is None:
            os.remove(filepath)
            return jsonify({'error': 'Invalid or corrupted image file.'}), 400

        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

        # Extract 41-dimensional resolution-invariant feature vector and standardize
        features = extract_advanced_features(img_rgb)
        features_scaled = scaler.transform([features])

        # Class probabilities
        probabilities = svm_model.predict_proba(features_scaled)[0]
        top_idx = int(np.argmax(probabilities))
        raw_prediction = str(svm_model.classes_[top_idx])
        confidence = float(probabilities[top_idx])

        # Out-of-Distribution (OOD) & domain soil validation
        ood_score = float(ood_detector.decision_function(features_scaled)[0]) if ood_detector is not None else 0.0
        diagnostics = compute_soil_diagnostics(img_rgb)
        is_soil, reasons_en, reasons_id = validate_soil_image(diagnostics, ood_score, confidence)

        # Mean RGB color metrics for visual diagnostic display
        mean_r = int(round(float(np.mean(img_rgb[:, :, 0]))))
        mean_g = int(round(float(np.mean(img_rgb[:, :, 1]))))
        mean_b = int(round(float(np.mean(img_rgb[:, :, 2]))))
        hex_color = f"#{mean_r:02x}{mean_g:02x}{mean_b:02x}"

        if not is_soil:
            return jsonify({
                'status': 'not_soil',
                'is_soil': False,
                'filename': unique_filename,
                'prediction': 'Bukan Tanah',
                'prediction_en': 'Not Soil',
                'reasons_en': reasons_en,
                'reasons_id': reasons_id,
                'ood_score': round(ood_score, 3),
                'diagnostics': diagnostics,
                'rgb_mean': {
                    'r': round(mean_r / 255.0, 3),
                    'g': round(mean_g / 255.0, 3),
                    'b': round(mean_b / 255.0, 3),
                    'hex': hex_color,
                },
            })

        # Top-3 predictions sorted by confidence
        sorted_indices = np.argsort(probabilities)[::-1][:3]
        top_predictions = []
        for idx in sorted_indices:
            cls_key = str(svm_model.classes_[idx])
            cls_info = SOIL_DATA.get(cls_key, {})
            top_predictions.append({
                'class_id': cls_key,
                'label': format_soil_label(cls_key),
                'label_en': cls_info.get('name_en', format_soil_label(cls_key)),
                'confidence': round(float(probabilities[idx]) * 100, 2),
            })

        info = SOIL_DATA.get(
            raw_prediction,
            {
                'name_en': format_soil_label(raw_prediction),
                'kualitas': 'Tidak diketahui',
                'quality_en': 'Unknown',
                'quality_level': 'medium',
                'tanaman': 'Tidak diketahui',
                'crops_en': 'Unknown',
            },
        )

        return jsonify({
            'status': 'success',
            'is_soil': True,
            'filename': unique_filename,
            'class_id': raw_prediction,
            'prediction': format_soil_label(raw_prediction),
            'prediction_en': info['name_en'],
            'kualitas': info['kualitas'],
            'quality_en': info['quality_en'],
            'quality_level': info['quality_level'],
            'rekomendasi': info['tanaman'],
            'crops_en': info['crops_en'],
            'confidence': round(confidence * 100, 2),
            'ood_score': round(ood_score, 3),
            'top_predictions': top_predictions,
            'rgb_mean': {
                'r': round(mean_r / 255.0, 3),
                'g': round(mean_g / 255.0, 3),
                'b': round(mean_b / 255.0, 3),
                'hex': hex_color,
            },
        })
    except Exception as exc:
        if os.path.exists(filepath):
            os.remove(filepath)
        return jsonify({'error': str(exc)}), 500


if __name__ == '__main__':
    app.run(debug=True)
