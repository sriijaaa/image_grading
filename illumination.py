import numpy as np
from scipy.ndimage import gaussian_filter

def compute_illumination_metrics(image, gray, green):
    mean_intensity = np.mean(gray)
    hist_spread = np.std(gray)
    total = gray.size
    under = np.sum(gray < 20)
    over = np.sum(gray > 240)
    saturated_pct = ((under + over) / total) * 100

    # Illumination uniformity
    blurred = gaussian_filter(gray.astype(float), sigma=60)
    uniformity = np.std(blurred) / np.mean(blurred)

    is_good = (40 < mean_intensity < 200 and
               hist_spread > 25 and
               saturated_pct < 25 and
               uniformity < 0.22)

    if mean_intensity < 40:
        status = "Underexposed"
    elif mean_intensity > 200:
        status = "Overexposed"
    elif uniformity >= 0.22:
        status = "Uneven illumination"
    else:
        status = "Well-exposed"

    return {
        "mean_intensity": mean_intensity,
        "histogram_spread": hist_spread,
        "saturated_pct": saturated_pct,
        "illum_uniformity": uniformity,
        "is_good": bool(is_good),
        "status": status
    }
