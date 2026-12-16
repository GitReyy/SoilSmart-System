import os
import cv2
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.svm import SVC, OneClassSVM
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report, accuracy_score
import joblib

from features import extract_advanced_features

# Ensure model output directory exists
os.makedirs('model', exist_ok=True)
DATASET_DIR = 'dataset/Tanah'

data = []
labels = []

print("Extracting 41-dimensional resolution-invariant features from soil dataset...")

for label_name in sorted(os.listdir(DATASET_DIR)):
    class_dir = os.path.join(DATASET_DIR, label_name)

    if os.path.isdir(class_dir):
        image_list = os.listdir(class_dir)
        print(f"Processing {label_name}: {len(image_list)} images")

        for image_name in image_list:
            image_path = os.path.join(class_dir, image_name)
            img = cv2.imread(image_path)

            if img is not None:
                img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
                features = extract_advanced_features(img_rgb)

                data.append(features)
                labels.append(label_name)

print(f"Total processed images: {len(data)}")

X = np.array(data)
y = np.array(labels)

# Standardize features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Stratified 80/20 train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42, stratify=y
)

print("Training RBF-kernel SVM soil classifier...")
svm_model = SVC(
    kernel='rbf',
    C=100,
    gamma='scale',
    probability=True,
    max_iter=3000,
    random_state=42,
    class_weight='balanced',
)
svm_model.fit(X_train, y_train)

# 5-fold cross-validation
print("Running 5-fold cross-validation...")
cv_scores = cross_val_score(svm_model, X_scaled, y, cv=5)
print(f"Cross-validation scores: {np.round(cv_scores, 4)}")
print(f"Mean CV Accuracy: {cv_scores.mean() * 100:.2f}% (+/- {cv_scores.std() * 100:.2f}%)")

print("\nEvaluating classifier...")
y_train_pred = svm_model.predict(X_train)
y_pred = svm_model.predict(X_test)

print(f"Training Accuracy: {accuracy_score(y_train, y_train_pred) * 100:.2f}%")
print(f"Testing Accuracy:  {accuracy_score(y_test, y_pred) * 100:.2f}%")
print("\nClassification Report:")
print(classification_report(y_test, y_pred, zero_division=0))

# Train Out-of-Distribution (OOD) Soil Detector using OneClassSVM on all standardized soil features
print("Training One-Class SVM soil-validity (OOD) detector...")
ood_detector = OneClassSVM(kernel='rbf', nu=0.04, gamma='scale')
ood_detector.fit(X_scaled)
inlier_rate = float(np.mean(ood_detector.predict(X_scaled) == 1)) * 100
ood_scores = ood_detector.decision_function(X_scaled)
print(f"OOD Detector Soil Inlier Rate: {inlier_rate:.2f}% (p1={np.percentile(ood_scores, 1):.3f}, p5={np.percentile(ood_scores, 5):.3f}, median={np.median(ood_scores):.3f})")

# Save model, scaler, and OOD detector
model_path = 'model/svm_soil_model.joblib'
scaler_path = 'model/scaler.joblib'
ood_path = 'model/soil_detector.joblib'

joblib.dump(svm_model, model_path)
joblib.dump(scaler, scaler_path)
joblib.dump(ood_detector, ood_path)

print(f"\nModel saved to:        {model_path}")
print(f"Scaler saved to:       {scaler_path}")
print(f"OOD detector saved to: {ood_path}")
