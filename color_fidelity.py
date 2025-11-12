import cv2
import numpy as np

def compute_color_metrics(image, gray, green):
    b, g, r = cv2.split(image)
    mean_r, mean_g, mean_b = np.mean(r), np.mean(g), np.mean(b)
    rg_ratio = mean_r / (mean_g + 1e-6)
    bg_ratio = mean_b / (mean_g + 1e-6)
    green_dominance = mean_g / (mean_r + mean_g + mean_b + 1e-6)

    threshold = np.percentile(green, 25)
    noise_region = green[green < threshold]
    snr = np.mean(green) / (np.std(noise_region) + 1e-6)

    color_uniformity = np.std([mean_r, mean_g, mean_b]) / np.mean([mean_r, mean_g, mean_b])

    good = (0.8 < rg_ratio < 2.0 and
            0.2 < bg_ratio < 1.0 and
            snr > 8 and
            color_uniformity < 0.35)

    status = "Good" if good else "Color imbalance"

    return {
        "R/G_ratio": rg_ratio,
        "B/G_ratio": bg_ratio,
        "green_snr": snr,
        "green_dominance": green_dominance,
        "color_uniformity": color_uniformity,
        "is_good": bool(good),
        "status": status
    }
