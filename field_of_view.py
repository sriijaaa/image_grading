import cv2
import numpy as np

def compute_fov_metrics(image, gray, green):
    _, mask = cv2.threshold(gray, 10, 255, cv2.THRESH_BINARY)
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)

    total_pixels = mask.size
    retina_area = np.sum(mask > 0) / total_pixels * 100

    m = cv2.moments(mask)
    if m["m00"] != 0:
        cx, cy = int(m["m10"]/m["m00"]), int(m["m01"]/m["m00"])
    else:
        cx, cy = gray.shape[1]//2, gray.shape[0]//2

    offset = np.sqrt((cx - gray.shape[1]//2)**2 + (cy - gray.shape[0]//2)**2)
    offset_pct = offset / max(gray.shape) * 100

    good = retina_area > 50 and offset_pct < 10
    return {
        "retina_area_pct": retina_area,
        "offset_pct": offset_pct,
        "is_good": bool(good),
        "status": "Good" if good else "Poor centering"
    }
