from flask import Flask, render_template, request, jsonify
import os
from werkzeug.utils import secure_filename
import cv2
import numpy as np
import joblib

app = Flask(__name__)

UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg'}
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

MODEL_PATH = 'model/svm_soil_model.joblib'
try:
    svm_model = joblib.load(MODEL_PATH)
except Exception as e:
    svm_model = None

# Basis pengetahuan sementara sebelum menggunakan Content-Based Filtering
SOIL_DATA = {
    '01-Aluvial': {'kualitas': 'Bagus (Subur)', 'tanaman': 'Padi, Tebu, Palawija, Jagung'},
    '02-Andosol': {'kualitas': 'Sangat Bagus', 'tanaman': 'Sayuran, Kopi, Teh, Tembakau'},
    '03-Entisol': {'kualitas': 'Kurang Bagus (Minim Unsur Hara)', 'tanaman': 'Kacang Tanah, Singkong, Pohon Jati'},
    '04-Humus': {'kualitas': 'Sangat Bagus (Sangat Subur)', 'tanaman': 'Padi, Sayuran, Buah-buahan'},
    '05-Inceptisol': {'kualitas': 'Cukup Bagus', 'tanaman': 'Kelapa Sawit, Karet, Kakao'},
    '06-Laterit': {'kualitas': 'Tidak Bagus (Miskin Hara)', 'tanaman': 'Jambu Mete, Kelapa, Cengkeh'},
    '07-Kapur': {'kualitas': 'Tidak Bagus (Kering)', 'tanaman': 'Pohon Jati, Kapas, Jagung'},
    '08-Pasir': {'kualitas': 'Kurang Bagus (Sulit Menahan Air)', 'tanaman': 'Bawang Merah, Semangka, Kacang Tanah'}
}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if svm_model is None:
        return jsonify({'error': 'Model SVM tidak ditemukan.'}), 500
    if 'file' not in request.files:
        return jsonify({'error': 'Tidak ada file.'}), 400
    
    file = request.files['file']
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        try:
            img = cv2.imread(filepath)
            img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            
            mean_r = np.mean(img_rgb[:, :, 0]) / 255.0
            mean_g = np.mean(img_rgb[:, :, 1]) / 255.0
            mean_b = np.mean(img_rgb[:, :, 2]) / 255.0
            
            fitur_baru = np.array([[mean_r, mean_g, mean_b]])
            
            # Logika Probabilitas (Tingkat Keyakinan)
            probabilitas = svm_model.predict_proba(fitur_baru)[0]
            hasil_prediksi = svm_model.classes_[np.argmax(probabilitas)]
            
            # Fitur penolakan gambar dihapus agar foto tanah asli tidak terblokir
            
            # Mengambil data kualitas dan rekomendasi dari dictionary
            info_tanah = SOIL_DATA.get(hasil_prediksi, {'kualitas': 'Tidak diketahui', 'tanaman': 'Tidak diketahui'})
            
            result = {
                'status': 'success',
                'filename': filename,
                'prediction': hasil_prediksi.split('-')[1] if '-' in hasil_prediksi else hasil_prediksi,
                'kualitas': info_tanah['kualitas'],
                'rekomendasi': info_tanah['tanaman'],
                'rgb_values': {'r': round(mean_r, 2), 'g': round(mean_g, 2), 'b': round(mean_b, 2)}
            }
            return jsonify(result)
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    return jsonify({'error': 'Format file tidak didukung.'}), 400

if __name__ == '__main__':
    app.run(debug=True)