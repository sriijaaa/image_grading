import numpy as np
import cv2

def compute_noise_metrics(image, gray, green):
    patch_size = 20
    h, w = green.shape
    local_stds = []
    for i in range(0, h - patch_size, patch_size):
        for j in range(0, w - patch_size, patch_size):
            patch = green[i:i+patch_size, j:j+patch_size]
            if np.var(patch) < 150:
                local_stds.append(np.std(patch))
    noise_est = np.median(local_stds) if local_stds else 0

    f = np.fft.fft2(green)
    fshift = np.fft.fftshift(f)
    mag = np.abs(fshift)
    rows, cols = green.shape
    r = int(min(rows, cols) * 0.1)
    mask = np.zeros((rows, cols))
    cv2.circle(mask, (cols//2, rows//2), r, 1, -1)
    lf_energy = np.sum(mag * mask)
    hf_energy = np.sum(mag) - lf_energy
    ratio = hf_energy / np.sum(mag)

    good = noise_est < 20 and 0.25 < ratio < 0.65
    return {
        "noise_est": noise_est,
        "hf_ratio": ratio,
        "is_good": bool(good),
        "status": "Low noise" if good else "High noise"
    }
