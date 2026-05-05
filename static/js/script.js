document.getElementById('uploadForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const fileInput = document.getElementById('fileInput');
    const btnSubmit = document.getElementById('btnSubmit');
    const resultArea = document.getElementById('resultArea');
    const imagePreview = document.getElementById('imagePreview');
    const predictionText = document.getElementById('predictionText');
    const rgbText = document.getElementById('rgbText');

    if (!fileInput.files[0]) return;

    const formData = new FormData();
    formData.append('file', fileInput.files[0]);

    // Tampilkan loading state
    btnSubmit.disabled = true;
    btnSubmit.innerText = 'Menganalisis...';

    try {
        const response = await fetch('/predict', {
            method: 'POST',
            body: formData
        });
        const data = await response.json();

        if (data.error) {
            alert(data.error);
        } else {
            // Tampilkan hasil
            resultArea.classList.remove('d-none');
            imagePreview.src = `/static/uploads/${data.filename}`;
            predictionText.innerText = data.prediction;
            document.getElementById('kualitasText').innerText = data.kualitas;
            document.getElementById('rekomendasiText').innerText = data.rekomendasi;
            rgbText.innerText = `R: ${data.rgb_values.r}, G: ${data.rgb_values.g}, B: ${data.rgb_values.b}`;
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Terjadi kesalahan saat menghubungi server.');
    } finally {
        btnSubmit.disabled = false;
        btnSubmit.innerText = 'Mulai Analisis';
    }
});