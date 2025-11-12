import cv2
import numpy as np

def compute_contrast_metrics(image, gray, green):
    rms = np.std(gray)
    michelson = (np.max(gray) - np.min(gray)) / (np.max(gray) + np.min(gray) + 1e-6)

    clahe = cv2.createCLAHE(2.0, (8,8))
    enhanced = clahe.apply(green)
    local_gain = (np.std(enhanced) - np.std(green)) / (np.std(green) + 1e-6)

    sorted_px = np.sort(green.flatten())
    bg, fg = sorted_px[:len(sorted_px)//4], sorted_px[3*len(sorted_px)//4:]
    cnr = abs(np.mean(fg) - np.mean(bg)) / (np.std(bg) + 1e-6)

    good = rms > 20 and michelson > 0.2 and cnr > 4
    return {
        "rms_contrast": rms,
        "michelson": michelson,
        "local_gain": local_gain,
        "cnr": cnr,
        "is_good": bool(good),
        "status": "Good" if good else "Low contrast"
    }
