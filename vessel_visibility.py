from skimage import filters
import numpy as np

def compute_vessel_metrics(image, gray, green):
    norm_g = green.astype(float) / 255.0
    vessel = filters.frangi(norm_g, sigmas=range(1, 8, 2))
    mean, std = np.mean(vessel), np.std(vessel)
    strong_pct = (np.sum(vessel > np.percentile(vessel, 90)) / vessel.size) * 100

    if mean > 0.011 and std > 0.022 and strong_pct > 4:
        quality = "Excellent"
        is_good = True
    elif mean > 0.007 and std > 0.016 and strong_pct > 2:
        quality = "Acceptable"
        is_good = True
    else:
        quality = "Poor"
        is_good = False

    return {
        "vessel_mean": mean,
        "vessel_std": std,
        "strong_pct": strong_pct,
        "is_good": bool(is_good),
        "status": quality
    }
