import os
import cv2
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.metrics import classification_report, accuracy_score
import joblib

# Pastikan folder model tersedia
os.makedirs('model', exist_ok=True)
DATASET_DIR = 'dataset/Tanah'

data = []
labels = []

print("Mulai mengekstraksi dan menormalisasi fitur RGB...")

for label_name in os.listdir(DATASET_DIR):
    class_dir = os.path.join(DATASET_DIR, label_name)
    
    if os.path.isdir(class_dir):
        for image_name in os.listdir(class_dir):
            image_path = os.path.join(class_dir, image_name)
            img = cv2.imread(image_path)
            
            if img is not None:
                img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
                
                # NORMALISASI: Bagi dengan 255.0 agar rentang nilai menjadi 0.0 - 1.0
                mean_r = np.mean(img_rgb[:, :, 0]) / 255.0
                mean_g = np.mean(img_rgb[:, :, 1]) / 255.0
                mean_b = np.mean(img_rgb[:, :, 2]) / 255.0
                
                data.append([mean_r, mean_g, mean_b])
                labels.append(label_name)

df = pd.DataFrame(data, columns=['R', 'G', 'B'])
df['Label'] = labels

print(f"Total data gambar: {len(df)}")

X = df[['R', 'G', 'B']]
y = df['Label']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("Melatih model SVM...")
# Kita juga bisa membatasi max_iter agar tidak pernah stuck lagi
svm_model = SVC(kernel='linear', probability=True, max_iter=1000)
svm_model.fit(X_train, y_train)

print("Mengevaluasi model...")
y_pred = svm_model.predict(X_test)
print(f"Akurasi: {accuracy_score(y_test, y_pred) * 100:.2f}%")
print(classification_report(y_test, y_pred, zero_division=0))

model_path = 'model/svm_soil_model.joblib'
joblib.dump(svm_model, model_path)
print(f"Model tersimpan: {model_path}")