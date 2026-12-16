import cv2
import numpy as np

STANDARD_SIZE = (256, 256)


def compute_soil_diagnostics(img_rgb: np.ndarray) -> dict:
    """Compute domain-specific color & texture diagnostics for soil vs. non-soil gating.

    Returns a dictionary with:
      - earth_tone_ratio: fraction of pixels in natural soil/earth hues or neutral tones
      - vivid_non_soil_ratio: fraction of pixels with vivid non-earth hues (blue/cyan/purple/magenta/neon green)
      - flat_pixel_ratio: fraction of pixels with near-zero local gradient (high in documents, screenshots, logos)
      - bright_white_ratio: fraction of near-pure-white pixels (high in scanned pages / UI screenshots)
    """
    resized = cv2.resize(img_rgb, STANDARD_SIZE, interpolation=cv2.INTER_AREA)
    hsv = cv2.cvtColor(resized, cv2.COLOR_RGB2HSV)
    h, s, v = hsv[:, :, 0], hsv[:, :, 1], hsv[:, :, 2]

    # Natural soil hues: browns, reds, ochres, tans, dark/gray/sandy neutrals
    is_earth_hue = (h <= 38) | (h >= 155)
    is_neutral = (s <= 55) | (v <= 45)
    earth_tone_ratio = float(np.mean(is_earth_hue | is_neutral))

    # Vivid non-soil hues (blue, cyan, purple, magenta, vivid green)
    vivid_non_soil_ratio = float(np.mean((~is_earth_hue) & (s > 65) & (v > 55)))

    # Local gradient flatness (documents, UI screenshots, cartoons have very large flat regions)
    gray = cv2.cvtColor(resized, cv2.COLOR_RGB2GRAY)
    sobelx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
    sobely = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
    grad_mag = np.sqrt(sobelx**2 + sobely**2)
    flat_pixel_ratio = float(np.mean(grad_mag < 6.0))

    # Near-pure-white pixels (very common in scanned documents & screenshots)
    bright_white_ratio = float(np.mean((s < 18) & (v > 235)))

    # 4x4 spatial grid homogeneity (close-up soil has consistent texture/lighting across patches;
    # portraits, rooms, and full outdoor scenes have large inter-patch color/brightness jumps)
    patch_means = []
    for r in range(0, STANDARD_SIZE[0], 64):
        for c in range(0, STANDARD_SIZE[1], 64):
            patch = resized[r:r + 64, c:c + 64]
            patch_means.append(np.mean(patch, axis=(0, 1)) / 255.0)
    patch_means = np.array(patch_means)
    spatial_color_disp = float(np.mean(np.std(patch_means, axis=0)))
    spatial_bright_range = float(
        np.max(np.mean(patch_means, axis=1)) - np.min(np.mean(patch_means, axis=1))
    )

    return {
        'earth_tone_ratio': round(earth_tone_ratio, 4),
        'vivid_non_soil_ratio': round(vivid_non_soil_ratio, 4),
        'flat_pixel_ratio': round(flat_pixel_ratio, 4),
        'bright_white_ratio': round(bright_white_ratio, 4),
        'spatial_color_disp': round(spatial_color_disp, 4),
        'spatial_bright_range': round(spatial_bright_range, 4),
    }


def validate_soil_image(diagnostics: dict, ood_score: float, confidence: float) -> tuple[bool, list[str], list[str]]:
    """Multi-layer Out-of-Distribution (OOD) and domain validation for soil images.

    Returns (is_soil, reasons_en, reasons_id).
    """
    reasons_en = []
    reasons_id = []

    if ood_score < -0.25:
        reasons_en.append('Image features fall outside the learned soil distribution (OOD anomaly detected).')
        reasons_id.append('Fitur gambar berada di luar distribusi pola tanah yang dipelajari (terdeteksi anomali/OOD).')

    if diagnostics['vivid_non_soil_ratio'] > 0.35:
        reasons_en.append('Too many vivid non-earth colors (e.g., blue, cyan, purple, or artificial graphics).')
        reasons_id.append('Terlalu banyak warna mencolok bukan warna alami tanah (biru, ungu, atau grafis buatan).')

    if diagnostics['flat_pixel_ratio'] > 0.50 or diagnostics['bright_white_ratio'] > 0.35:
        reasons_en.append('Large flat or bright-white regions detected (resembles a document, screenshot, or graphic).')
        reasons_id.append('Terdeteksi area datar atau putih terang yang luas (menyerupai dokumen, tangkapan layar, atau grafis).')

    if diagnostics['spatial_bright_range'] > 0.48 and diagnostics['spatial_color_disp'] > 0.145:
        reasons_en.append('High spatial variation across the image (looks like a scene, object, or portrait rather than a close-up soil surface).')
        reasons_id.append('Variasi warna dan pencahayaan antar area terlalu tinggi (menyerupai objek, ruangan, atau foto orang, bukan permukaan tanah jarak dekat).')

    if confidence < 0.25 or (confidence < 0.40 and ood_score < 0.25):
        reasons_en.append('Model confidence is too low to reliably match any known soil class.')
        reasons_id.append('Tingkat keyakinan model terlalu rendah untuk mencocokkan dengan kelas tanah mana pun.')

    return len(reasons_en) == 0, reasons_en, reasons_id


def extract_advanced_features(img_rgb: np.ndarray) -> np.ndarray:
    """Extract a 41-dimensional resolution-invariant color, histogram, and texture feature vector.

    Images are first resized to 256x256 so histograms and edge/texture metrics are
    invariant to camera resolution.

    Feature breakdown (41 total):
      1. RGB mean & std (6 features)
      2. HSV mean & std (6 features)
      3. Normalized RGB 4-bin color histograms (12 features)
      4. Laplacian edge mean abs & std (2 features)
      5. Sobel gradient magnitude mean & std (2 features)
      6. RGB channel skewness / color moments (3 features)
      7. Grayscale contrast / std (1 feature)
      8. RGB channel 5th & 95th percentiles (6 features, robust to outlier pixels)
      9. Soil domain texture/color ratios: earth_tone, vivid_non_soil, flat_pixel (3 features)
    """
    resized = cv2.resize(img_rgb, STANDARD_SIZE, interpolation=cv2.INTER_AREA)
    total_pixels = float(STANDARD_SIZE[0] * STANDARD_SIZE[1])
    features = []

    # 1. RGB mean and std (6 features)
    for channel in range(3):
        features.append(np.mean(resized[:, :, channel]) / 255.0)
        features.append(np.std(resized[:, :, channel]) / 255.0)

    # 2. HSV mean and std (6 features)
    img_hsv = cv2.cvtColor(resized, cv2.COLOR_RGB2HSV)
    for channel in range(3):
        features.append(np.mean(img_hsv[:, :, channel]) / 255.0)
        features.append(np.std(img_hsv[:, :, channel]) / 255.0)

    # 3. Normalized RGB color histograms - 4 bins per channel (12 features)
    for channel in range(3):
        hist = cv2.calcHist([resized], [channel], None, [4], [0, 256])
        features.extend((hist.flatten() / total_pixels).tolist())

    # 4. Laplacian texture features (2 features)
    gray = cv2.cvtColor(resized, cv2.COLOR_RGB2GRAY)
    laplacian = cv2.Laplacian(gray, cv2.CV_64F)
    features.append(np.mean(np.abs(laplacian)) / 255.0)
    features.append(np.std(laplacian) / 255.0)

    # 5. Sobel edge detection (2 features)
    sobelx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
    sobely = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
    magnitude = np.sqrt(sobelx**2 + sobely**2)
    features.append(np.mean(magnitude) / 255.0)
    features.append(np.std(magnitude) / 255.0)

    # 6. Color moments - skewness per RGB channel (3 features)
    for channel in range(3):
        channel_data = resized[:, :, channel].astype(np.float64).flatten()
        std_val = np.std(channel_data)
        if std_val > 1e-8:
            skewness = np.mean((channel_data - np.mean(channel_data)) ** 3) / (std_val**3)
        else:
            skewness = 0.0
        features.append(skewness / 10.0)

    # 7. Grayscale image contrast (1 feature)
    features.append(np.std(gray) / 255.0)

    # 8. Robust 5th and 95th percentiles per RGB channel (6 features)
    for channel in range(3):
        p5, p95 = np.percentile(resized[:, :, channel], [5, 95])
        features.append(p5 / 255.0)
        features.append(p95 / 255.0)

    # 9. Soil domain color & texture ratios (3 features)
    diag = compute_soil_diagnostics(resized)
    features.append(diag['earth_tone_ratio'])
    features.append(diag['vivid_non_soil_ratio'])
    features.append(diag['flat_pixel_ratio'])

    return np.array(features, dtype=np.float32)
