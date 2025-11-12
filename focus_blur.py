import cv2
import numpy as np

def compute_focus_metrics(image, gray, green):
    # --- Laplacian variance (edge sharpness) ---
    lap_var = cv2.Laplacian(gray, cv2.CV_64F).var()

    # --- Tenengrad (gradient strength) ---
    sx = cv2.Sobel(gray, cv2.CV_32F, 1, 0, ksize=5)
    sy = cv2.Sobel(gray, cv2.CV_32F, 0, 1, ksize=5)
    tenengrad = np.mean(np.sqrt(sx**2 + sy**2))

    # --- Frequency content (high frequency energy) ---
    f = np.fft.fft2(gray)
    fshift = np.fft.fftshift(f)
    mag = np.abs(fshift)
    rows, cols = gray.shape
    mask = np.ones((rows, cols))
    cv2.circle(mask, (cols // 2, rows // 2), int(min(rows, cols) * 0.05), 0, -1)
    fft_energy = np.sum(mag * mask) / np.sum(mag)

    # --- Local texture (helps catch flat blurry cases) ---
    patch_size = 32
    h, w = gray.shape
    patch_stds = []
    for i in range(0, h - patch_size, patch_size):
        for j in range(0, w - patch_size, patch_size):
            patch = gray[i:i+patch_size, j:j+patch_size]
            patch_stds.append(np.std(patch))
    local_texture = np.mean(patch_stds)

    # --- Composite focus score (weighted) ---
    focus_score = (
        0.4 * (lap_var / 300) +
        0.4 * (tenengrad / 400) +
        0.1 * (fft_energy / 0.3) +
        0.1 * (local_texture / 30)
    )

    # --- Decision thresholds (moderately strict) ---
    if focus_score > 1.25 and local_texture > 15:
        status = "Excellent"
        is_good = True
    elif focus_score > 0.9 and local_texture > 10:
        status = "Acceptable"
        is_good = True
    else:
        status = "Poor"
        is_good = False

    return {
        "laplacian_variance": lap_var,
        "tenengrad_score": tenengrad,
        "fft_energy": fft_energy,
        "local_texture": local_texture,
        "focus_score": focus_score,
        "is_good": bool(is_good),
        "status": status
    }
