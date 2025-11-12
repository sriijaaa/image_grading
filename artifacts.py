import cv2
import numpy as np
from scipy import ndimage

def compute_artifact_metrics(image, gray, green):
    mask = (gray > 10)  # retina region only
    saturated = (gray > 250) & mask
    dark = (gray < 15) & mask

    sat_pct = np.mean(saturated) * 100
    dark_pct = np.mean(dark) * 100

    local_std = ndimage.generic_filter(gray.astype(float), np.std, size=15).mean()

    clean = sat_pct < 3 and dark_pct < 10 and local_std < 5000
    return {
        "saturated_pct": sat_pct,
        "dark_pct": dark_pct,
        "local_variance": local_std,
        "is_good": bool(clean),
        "status": "Clean" if clean else "Artifacts present"
    }
