# SoilSmart System

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.1-black.svg)](https://flask.palletsprojects.com/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-SVM-orange.svg)](https://scikit-learn.org/)

**SoilSmart System** is an open-source, computer-vision and machine-learning web application for **automated soil type classification, soil quality assessment, and crop recommendation** from soil sample images.

Built with Python, OpenCV, scikit-learn, and Flask, SoilSmart enables farmers, agricultural students, and researchers to upload a photo of a soil sample and receive an instant prediction across 8 soil classes along with fertility insights and suitable crop suggestions—without requiring expensive laboratory equipment.

---

## Key Features

- **8-Class Soil Classification**: Identifies 8 common soil types (*Aluvial, Andosol, Entisol, Humus, Inceptisol, Laterit, Kapur/Limestone, and Pasir/Sandy*) from standard RGB images (`PNG`, `JPG`, `JPEG`).
- **41-Dimensional Resolution-Invariant Feature Extraction**: Resizes images to `256×256` and combines color statistics, normalized RGB histograms, robust percentiles, color moments, Laplacian/Sobel texture descriptors, and soil domain ratios.
- **Out-of-Distribution (OOD) Soil Validation**: Multi-layer `OneClassSVM` anomaly detector + domain color/texture/spatial homogeneity checks automatically reject non-soil images (portraits, documents, screenshots, logos) instead of forcing a false soil prediction.
- **Confidence Scoring**: Outputs calibrated class probabilities via a probability-enabled RBF-kernel Support Vector Machine (SVM).
- **Soil Quality & Crop Recommendations**: Maps each predicted soil class to its agricultural fertility rating and recommended crops.
- **Interactive Bilingual Web Interface (EN / ID)**: Modern Bootstrap 5 UI with drag-and-drop image upload, instant thumbnail preview, confidence & top-3 probability bars, mean RGB color swatch, and an auto-highlighting soil reference guide.
- **Reproducible Training Pipeline**: Includes a shared feature extractor (`features.py`), automated dataset ingestion from Kaggle (`setup_data.py`), and end-to-end model training & 5-fold cross-validation (`train_model.py`).

---

## Machine Learning Pipeline

SoilSmart uses a lightweight, CPU-friendly classical computer vision + SVM pipeline designed for fast inference and low hardware overhead:

1. **Image Preprocessing**: Uploaded images are loaded via OpenCV and converted from `BGR` to `RGB` and `HSV`/`Grayscale` spaces.
2. **Feature Extraction (35 features)**:
   - **RGB Color Statistics (6)**: Mean and standard deviation per channel (normalized).
   - **HSV Color Statistics (6)**: Mean and standard deviation per channel (normalized).
   - **RGB Color Histograms (9)**: 3-bin histogram per RGB channel.
   - **Laplacian Texture Features (2)**: Mean absolute value and standard deviation of the Laplacian response.
   - **Sobel Edge Features (2)**: Mean and standard deviation of gradient magnitude (`sobelx`, `sobely`).
   - **Color Moments (3)**: Channel-wise skewness across RGB.
   - **Image Contrast (1)**: Standard deviation of grayscale intensity.
   - **Channel Extremes (6)**: Minimum and maximum intensity per RGB channel.
3. **Feature Scaling**: Standardized using `StandardScaler` (`model/scaler.joblib`).
4. **Classification**: `SVC(kernel='rbf', C=100, gamma='scale', probability=True, class_weight='balanced')` evaluated with 5-fold cross-validation and an 80/20 stratified train-test split (`model/svm_soil_model.joblib`).

---

## Supported Soil Classes

| Class ID | Soil Type | Fertility / Quality | Recommended Crops |
| :--- | :--- | :--- | :--- |
| `01-Aluvial` | Alluvial (*Aluvial*) | Good (Fertile) | Rice, Sugarcane, Secondary Crops (*Palawija*), Corn |
| `02-Andosol` | Andosol (*Andosol*) | Very Good | Vegetables, Coffee, Tea, Tobacco |
| `03-Entisol` | Entisol (*Entisol*) | Low (Low Nutrients) | Peanuts, Cassava, Teak Trees |
| `04-Humus` | Humus (*Humus*) | Very Good (Highly Fertile) | Rice, Vegetables, Fruits |
| `05-Inceptisol` | Inceptisol (*Inceptisol*) | Fairly Good | Oil Palm, Rubber, Cocoa |
| `06-Laterit` | Laterite (*Laterit*) | Poor (Nutrient-Deficient) | Cashew, Coconut, Clove |
| `07-Kapur` | Limestone (*Kapur*) | Poor (Dry) | Teak Trees, Cotton, Corn |
| `08-Pasir` | Sandy (*Pasir*) | Low (Poor Water Retention) | Shallots, Watermelon, Peanuts |

---

## Project Structure

```text
SoilSmart-System/
├── app.py                  # Flask web application, /predict & /health endpoints
├── features.py             # Shared 35-dimensional color & texture feature extractor
├── train_model.py          # SVM training, 5-fold CV & model export
├── setup_data.py           # Kaggle dataset downloader (fuadkahfi/dataset-tanah)
├── requirements.txt        # Python dependencies
├── model/
│   ├── svm_soil_model.joblib  # Pre-trained RBF-SVM classifier (97.16% test accuracy)
│   ├── scaler.joblib          # Fitted StandardScaler
│   └── soil_detector.joblib   # Pre-trained OneClassSVM OOD soil-validity detector
├── templates/
│   └── index.html          # Main bilingual web UI (Bootstrap 5)
├── static/
│   ├── css/style.css       # Custom agricultural-tech stylesheet
│   ├── js/script.js        # Drag-and-drop upload, prediction & i18n handler
│   └── uploads/            # Temporary storage for uploaded soil images
├── LICENSE                 # MIT License
└── README.md               # Project documentation
```

---

## Getting Started

### Prerequisites

- Python 3.10 or higher
- `pip` package manager
- *(Optional)* Kaggle credentials if you want to download the dataset and retrain the model from scratch

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/GitReyy/SoilSmart-System.git
   cd SoilSmart-System
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv

   # Windows (PowerShell)
   .\venv\Scripts\Activate.ps1

   # macOS / Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Web Application

Pre-trained model artifacts (`model/svm_soil_model.joblib` and `model/scaler.joblib`) are included, so you can launch the app immediately:

```bash
python app.py
```

Open your browser and navigate to `http://127.0.0.1:5000`.

### Retraining the Model (Optional)

If you want to download the dataset from Kaggle (`fuadkahfi/dataset-tanah`) and retrain the SVM classifier:

1. Install `kagglehub` (if not already installed):
   ```bash
   pip install kagglehub
   ```
2. Download the dataset into `./dataset`:
   ```bash
   python setup_data.py
   ```
3. Run the training & evaluation script:
   ```bash
   python train_model.py
   ```
   This prints 5-fold cross-validation scores, training/testing accuracy, and a full classification report, then saves the updated model and scaler to `model/`.

---

## API Reference

### `GET /`
Renders the main bilingual web interface (`templates/index.html`).

### `GET /health`
Returns service health and model/scaler readiness status (`200 OK` when loaded, `503` if degraded).

### `POST /predict`
Accepts a multipart form upload (`file`) containing a soil image (`png`, `jpg`, or `jpeg`, max 16 MB) and returns a JSON prediction with top-3 class probabilities and mean RGB diagnostics.

**Example Request (`curl`)**
```bash
curl -X POST http://127.0.0.1:5000/predict \
  -F "file=@path/to/soil_sample.jpg"
```

**Example Response (`200 OK`)**
```json
{
  "status": "success",
  "filename": "a1b2c3d4_soil_sample.jpg",
  "class_id": "02-Andosol",
  "prediction": "Andosol",
  "prediction_en": "Andosol",
  "kualitas": "Sangat Bagus",
  "quality_en": "Very Good (Volcanic Rich)",
  "quality_level": "high",
  "rekomendasi": "Sayuran, Kopi, Teh, Tembakau",
  "crops_en": "Vegetables, Coffee, Tea, Tobacco",
  "confidence": 94.12,
  "top_predictions": [
    {"class_id": "02-Andosol", "label": "Andosol", "label_en": "Andosol", "confidence": 94.12},
    {"class_id": "04-Humus", "label": "Humus", "label_en": "Humus", "confidence": 3.85},
    {"class_id": "01-Aluvial", "label": "Aluvial", "label_en": "Alluvial", "confidence": 1.12}
  ],
  "rgb_mean": {"r": 0.251, "g": 0.212, "b": 0.184, "hex": "#40362f"}
}
```

---

## Roadmap

Planned enhancements for upcoming releases:

- [ ] **Content-Based Filtering Engine**: Replace static crop mappings with a dynamic recommendation engine incorporating soil pH, moisture, and regional climate data.
- [ ] **Deep Learning Benchmarks**: Add CNN / transfer-learning baselines (e.g., MobileNetV3 / EfficientNet) alongside the lightweight SVM model.
- [x] **Bilingual UI (EN / ID)**: Support full English and Indonesian localization in the web interface and API responses.
- [ ] **Automated Testing & CI**: Add `pytest` unit tests for feature extraction and API endpoints, plus GitHub Actions CI.
- [ ] **Containerization**: Provide a `Dockerfile` and `docker-compose.yml` for one-command deployment.

---

## Contributing

Contributions, issues, and feature requests are welcome!

1. Fork the repository.
2. Create a feature branch (`git checkout -b feature/your-feature`).
3. Commit your changes (`git commit -m "Add your feature"`).
4. Push to the branch (`git push origin feature/your-feature`).
5. Open a Pull Request.

---

## License

This project is open-source and licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.
