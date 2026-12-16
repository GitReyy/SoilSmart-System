const I18N = {
    en: {
        title: 'Soil Type & Quality Classification',
        subtitle: 'Upload a soil sample photo for instant classification using a 41-feature computer vision, OOD validation & RBF-SVM pipeline.',
        dropPrompt: 'Drag & drop a soil image here, or click to browse',
        dropHint: 'Supports PNG, JPG, JPEG · Max 16 MB',
        changeImage: 'Change image',
        analyzeBtn: 'Analyze Soil Sample',
        analyzingBtn: 'Analyzing...',
        resultHeading: 'Analysis Result',
        meanRgbLabel: 'Mean RGB',
        soilTypeLabel: 'Predicted Soil Type',
        confidenceLabel: 'Model Confidence',
        cropsLabel: 'Recommended Crops',
        top3Label: 'Top 3 Class Probabilities',
        dictTitle: 'Soil Reference Guide',
        dictCount: '8 Classes',
        dictSubtitle: 'Click any soil type to view its characteristics. The detected class is automatically highlighted after analysis.',
        errorSelectFile: 'Please select a soil image first.',
        errorUnsupported: 'Unsupported file format. Please upload a PNG, JPG, or JPEG image.',
        errorServer: 'Failed to communicate with the server. Please try again.',
        notSoilBadge: 'Not a Soil Image',
        notSoilTitle: 'This image does not appear to be a soil sample',
        notSoilTip: 'Tip: Take a clear, close-up photo directly facing the soil surface with even lighting.',
    },
    id: {
        title: 'Identifikasi Jenis & Kualitas Tanah',
        subtitle: 'Unggah foto sampel tanah untuk klasifikasi instan menggunakan pipeline 41 fitur visi komputer, validasi OOD & RBF-SVM.',
        dropPrompt: 'Tarik & lepas foto tanah di sini, atau klik untuk memilih',
        dropHint: 'Mendukung PNG, JPG, JPEG · Maks 16 MB',
        changeImage: 'Ganti gambar',
        analyzeBtn: 'Mulai Analisis',
        analyzingBtn: 'Menganalisis...',
        resultHeading: 'Hasil Analisis',
        meanRgbLabel: 'Rata-rata RGB',
        soilTypeLabel: 'Jenis Tanah Terdeteksi',
        confidenceLabel: 'Tingkat Keyakinan Model',
        cropsLabel: 'Rekomendasi Tanaman',
        top3Label: '3 Probabilitas Kelas Teratas',
        dictTitle: 'Kamus Data Tanah',
        dictCount: '8 Kelas',
        dictSubtitle: 'Klik jenis tanah untuk membaca penjelasannya. Kelas hasil prediksi akan otomatis disorot setelah analisis.',
        errorSelectFile: 'Silakan pilih gambar sampel tanah terlebih dahulu.',
        errorUnsupported: 'Format file tidak didukung. Gunakan gambar PNG, JPG, atau JPEG.',
        errorServer: 'Terjadi kesalahan saat menghubungi server. Silakan coba lagi.',
        notSoilBadge: 'Bukan Gambar Tanah',
        notSoilTitle: 'Gambar ini tidak terdeteksi sebagai sampel tanah',
        notSoilTip: 'Tips: Ambil foto permukaan tanah secara jelas dari jarak dekat dengan pencahayaan yang merata.',
    },
};

const SOIL_GUIDE = [
    {
        id: '01-Aluvial',
        level: 'high',
        title: { en: 'Alluvial Soil (Aluvial)', id: 'Tanah Aluvial' },
        desc: {
            en: 'Formed from river silt and sediment deposits. Fine-textured and highly fertile, ideal for rice paddies and secondary food crops.',
            id: 'Terbentuk dari endapan lumpur yang terbawa aliran sungai. Memiliki tekstur lembut dan sangat subur, cocok untuk persawahan dan palawija.',
        },
    },
    {
        id: '02-Andosol',
        level: 'high',
        title: { en: 'Andosol Soil', id: 'Tanah Andosol' },
        desc: {
            en: 'Derived from volcanic ash. Dark-colored, mineral-rich, and highly fertile—well suited for highland horticulture, coffee, and tea.',
            id: 'Terbentuk dari abu vulkanik gunung berapi. Berwarna gelap, kaya mineral dan unsur hara, sangat subur untuk pertanian dataran tinggi.',
        },
    },
    {
        id: '03-Entisol',
        level: 'low',
        title: { en: 'Entisol Soil', id: 'Tanah Entisol' },
        desc: {
            en: 'Young soil with minimal profile development. Fertility varies widely and organic nutrient content is generally low.',
            id: 'Jenis tanah muda yang belum mengalami perkembangan profil secara sempurna. Kesuburannya bervariasi dan umumnya minim unsur hara organik.',
        },
    },
    {
        id: '04-Humus',
        level: 'high',
        title: { en: 'Humus Soil', id: 'Tanah Humus' },
        desc: {
            en: 'Formed from decomposed organic matter such as leaves and plant material. Loose, dark, and among the most fertile soils.',
            id: 'Terbentuk dari pelapukan bahan organik (daun dan batang pohon). Sangat gembur, berwarna gelap, dan termasuk tanah paling subur.',
        },
    },
    {
        id: '05-Inceptisol',
        level: 'medium',
        title: { en: 'Inceptisol Soil', id: 'Tanah Inceptisol' },
        desc: {
            en: 'Moderately developed soil with fairly good physical structure, commonly cultivated for plantation crops such as rubber, cocoa, and oil palm.',
            id: 'Tanah yang baru mulai berkembang dengan sifat fisik cukup baik, sering dimanfaatkan untuk perkebunan karet, kakao, dan kelapa sawit.',
        },
    },
    {
        id: '06-Laterit',
        level: 'low',
        title: { en: 'Laterite Soil (Laterit)', id: 'Tanah Laterit' },
        desc: {
            en: 'Heavily leached soil due to high rainfall. Reddish in color, rich in iron oxides, and typically low in essential plant nutrients.',
            id: 'Tanah yang kehilangan banyak unsur hara akibat curah hujan tinggi. Berwarna kemerahan, kaya zat besi, dan cenderung miskin hara.',
        },
    },
    {
        id: '07-Kapur',
        level: 'low',
        title: { en: 'Limestone Soil (Kapur)', id: 'Tanah Kapur' },
        desc: {
            en: 'Weathered from limestone rock. Low in nutrients with limited water-holding capacity, making it best suited for drought-tolerant trees.',
            id: 'Terbentuk dari pelapukan batuan kapur. Kurang subur karena minim unsur hara dan memiliki daya serap air yang rendah.',
        },
    },
    {
        id: '08-Pasir',
        level: 'low',
        title: { en: 'Sandy Soil (Pasir)', id: 'Tanah Pasir' },
        desc: {
            en: 'Coarse-grained with very high porosity, causing water and nutrients to drain rapidly. Suitable for hardy crops like shallots and watermelon.',
            id: 'Berbutir kasar dengan porositas sangat tinggi sehingga air cepat meresap dan sulit ditahan. Cocok untuk bawang merah dan semangka.',
        },
    },
];

let currentLang = localStorage.getItem('soilsmart_lang') || 'en';
let lastResultData = null;

// DOM Elements
const uploadForm = document.getElementById('uploadForm');
const fileInput = document.getElementById('fileInput');
const dropZone = document.getElementById('dropZone');
const dropZonePrompt = document.getElementById('dropZonePrompt');
const dropZonePreview = document.getElementById('dropZonePreview');
const selectedThumb = document.getElementById('selectedThumb');
const selectedFileName = document.getElementById('selectedFileName');
const selectedFileSize = document.getElementById('selectedFileSize');
const btnClearFile = document.getElementById('btnClearFile');
const btnSubmit = document.getElementById('btnSubmit');
const btnSpinner = document.getElementById('btnSpinner');
const btnLabel = document.getElementById('btnLabel');
const errorAlert = document.getElementById('errorAlert');
const errorMessage = document.getElementById('errorMessage');
const resultArea = document.getElementById('resultArea');
const notSoilArea = document.getElementById('notSoilArea');
const notSoilPreview = document.getElementById('notSoilPreview');
const notSoilReasons = document.getElementById('notSoilReasons');
const imagePreview = document.getElementById('imagePreview');
const predictionText = document.getElementById('predictionText');
const qualityBadge = document.getElementById('qualityBadge');
const confidenceText = document.getElementById('confidenceText');
const confidenceBar = document.getElementById('confidenceBar');
const rekomendasiPills = document.getElementById('rekomendasiPills');
const topPredictionsList = document.getElementById('topPredictionsList');
const rgbText = document.getElementById('rgbText');
const colorSwatch = document.getElementById('colorSwatch');
const soilAccordion = document.getElementById('soilAccordion');

function t(key) {
    return (I18N[currentLang] && I18N[currentLang][key]) || I18N.en[key] || key;
}

function showError(msg) {
    errorMessage.textContent = msg;
    errorAlert.classList.remove('d-none');
    errorAlert.classList.add('d-flex');
}

function hideError() {
    errorAlert.classList.add('d-none');
    errorAlert.classList.remove('d-flex');
}

function formatBytes(bytes) {
    if (bytes < 1024) return `${bytes} B`;
    if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
    return `${(bytes / (1024 * 1024)).toFixed(2)} MB`;
}

function renderSoilAccordion(highlightClassId = null) {
    soilAccordion.innerHTML = SOIL_GUIDE.map((soil) => {
        const collapseId = `collapse-${soil.id}`;
        const isHighlighted = highlightClassId === soil.id;
        return `
            <div class="accordion-item ${isHighlighted ? 'predicted-highlight' : ''}" data-soil-id="${soil.id}">
                <h3 class="accordion-header">
                    <button class="accordion-button ${isHighlighted ? '' : 'collapsed'} fw-medium d-flex align-items-center gap-2"
                            type="button"
                            data-bs-toggle="collapse"
                            data-bs-target="#${collapseId}"
                            aria-expanded="${isHighlighted ? 'true' : 'false'}"
                            aria-controls="${collapseId}">
                        <span class="fertility-dot ${soil.level}"></span>
                        <span>${soil.title[currentLang]}</span>
                    </button>
                </h3>
                <div id="${collapseId}" class="accordion-collapse collapse ${isHighlighted ? 'show' : ''}" data-bs-parent="#soilAccordion">
                    <div class="accordion-body small text-muted pt-1 pb-3">
                        ${soil.desc[currentLang]}
                    </div>
                </div>
            </div>
        `;
    }).join('');
}

function applyLanguage(lang) {
    currentLang = lang;
    localStorage.setItem('soilsmart_lang', lang);
    document.documentElement.lang = lang;

    document.querySelectorAll('.lang-btn').forEach((btn) => {
        btn.classList.toggle('active', btn.dataset.lang === lang);
    });

    document.querySelectorAll('[data-i18n]').forEach((el) => {
        const key = el.getAttribute('data-i18n');
        el.textContent = t(key);
    });

    renderSoilAccordion(lastResultData && lastResultData.status === 'success' ? lastResultData.class_id : null);
    if (lastResultData) {
        if (lastResultData.status === 'not_soil') {
            renderNotSoilResult(lastResultData);
        } else if (lastResultData.status === 'success') {
            renderPredictionResult(lastResultData);
        }
    }
}

function setSelectedFile(file) {
    hideError();
    if (!file) {
        dropZonePrompt.classList.remove('d-none');
        dropZonePreview.classList.add('d-none');
        return;
    }

    const validTypes = ['image/png', 'image/jpeg', 'image/jpg'];
    if (!validTypes.includes(file.type)) {
        showError(t('errorUnsupported'));
        fileInput.value = '';
        return;
    }

    selectedFileName.textContent = file.name;
    selectedFileSize.textContent = formatBytes(file.size);

    const reader = new FileReader();
    reader.onload = (ev) => {
        selectedThumb.src = ev.target.result;
        dropZonePrompt.classList.add('d-none');
        dropZonePreview.classList.remove('d-none');
    };
    reader.readAsDataURL(file);
}

function renderNotSoilResult(data) {
    resultArea.classList.add('d-none');
    notSoilArea.classList.remove('d-none');
    notSoilPreview.src = `/static/uploads/${data.filename}`;

    const reasons = currentLang === 'en' ? (data.reasons_en || []) : (data.reasons_id || []);
    notSoilReasons.innerHTML = reasons.map((r) => `<li>${r}</li>`).join('');
}

function renderPredictionResult(data) {
    notSoilArea.classList.add('d-none');
    resultArea.classList.remove('d-none');
    imagePreview.src = `/static/uploads/${data.filename}`;

    const soilName = currentLang === 'en' ? (data.prediction_en || data.prediction) : data.prediction;
    const qualityText = currentLang === 'en' ? (data.quality_en || data.kualitas) : data.kualitas;
    const cropsRaw = currentLang === 'en' ? (data.crops_en || data.rekomendasi) : data.rekomendasi;

    predictionText.textContent = soilName;

    // Quality badge styling
    qualityBadge.textContent = qualityText;
    qualityBadge.className = `badge rounded-pill px-3 py-2 fw-semibold quality-${data.quality_level || 'medium'}`;

    // Confidence bar
    const conf = Number(data.confidence || 0);
    confidenceText.textContent = `${conf.toFixed(2)}%`;
    confidenceBar.style.width = `${Math.min(100, Math.max(0, conf))}%`;
    confidenceBar.setAttribute('aria-valuenow', conf);

    // Mean RGB swatch & values
    if (data.rgb_mean) {
        colorSwatch.style.backgroundColor = data.rgb_mean.hex;
        rgbText.textContent = `R:${data.rgb_mean.r} G:${data.rgb_mean.g} B:${data.rgb_mean.b}`;
    }

    // Crop pills
    const crops = cropsRaw.split(',').map((c) => c.trim()).filter(Boolean);
    rekomendasiPills.innerHTML = crops
        .map((crop) => `<span class="crop-pill">${crop}</span>`)
        .join('');

    // Top 3 class probabilities
    if (Array.isArray(data.top_predictions)) {
        topPredictionsList.innerHTML = data.top_predictions
            .map((item) => {
                const label = currentLang === 'en' ? (item.label_en || item.label) : item.label;
                return `
                    <div class="d-flex align-items-center gap-2">
                        <span class="small text-muted text-truncate" style="width: 90px;">${label}</span>
                        <div class="progress flex-grow-1" style="height: 6px;">
                            <div class="progress-bar bg-success bg-opacity-75" style="width: ${item.confidence}%;"></div>
                        </div>
                        <span class="small fw-medium text-dark text-end" style="width: 48px;">${item.confidence}%</span>
                    </div>
                `;
            })
            .join('');
    }
}

// Language switcher listeners
document.querySelectorAll('.lang-btn').forEach((btn) => {
    btn.addEventListener('click', () => applyLanguage(btn.dataset.lang));
});

// Drop zone interactions
dropZone.addEventListener('click', (e) => {
    if (e.target === btnClearFile) return;
    fileInput.click();
});

dropZone.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' || e.key === ' ') {
        e.preventDefault();
        fileInput.click();
    }
});

dropZone.addEventListener('dragover', (e) => {
    e.preventDefault();
    dropZone.classList.add('drag-over');
});

dropZone.addEventListener('dragleave', () => {
    dropZone.classList.remove('drag-over');
});

dropZone.addEventListener('drop', (e) => {
    e.preventDefault();
    dropZone.classList.remove('drag-over');
    const files = e.dataTransfer.files;
    if (files && files.length > 0) {
        fileInput.files = files;
        setSelectedFile(files[0]);
    }
});

fileInput.addEventListener('change', () => {
    setSelectedFile(fileInput.files[0] || null);
});

btnClearFile.addEventListener('click', (e) => {
    e.stopPropagation();
    fileInput.value = '';
    setSelectedFile(null);
});

// Form submission
uploadForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    hideError();

    if (!fileInput.files[0]) {
        showError(t('errorSelectFile'));
        return;
    }

    const formData = new FormData();
    formData.append('file', fileInput.files[0]);

    btnSubmit.disabled = true;
    btnSpinner.classList.remove('d-none');
    btnLabel.textContent = t('analyzingBtn');

    try {
        const response = await fetch('/predict', {
            method: 'POST',
            body: formData,
        });

        const data = await response.json().catch(() => ({}));

        if (!response.ok) {
            showError(data.error || `Server error (${response.status})`);
            return;
        }

        if (data.status === 'not_soil') {
            lastResultData = data;
            renderNotSoilResult(data);
            renderSoilAccordion(null);
        } else if (data.status === 'success') {
            lastResultData = data;
            renderPredictionResult(data);
            renderSoilAccordion(data.class_id);
        } else {
            showError(data.error || t('errorServer'));
        }
    } catch (error) {
        console.error('Prediction request failed:', error);
        showError(t('errorServer'));
    } finally {
        btnSubmit.disabled = false;
        btnSpinner.classList.add('d-none');
        btnLabel.textContent = t('analyzeBtn');
    }
});

// Initialize UI
applyLanguage(currentLang);
