from focus_blur import compute_focus_metrics
from illumination import compute_illumination_metrics
from contrast import compute_contrast_metrics
from field_of_view import compute_fov_metrics
from artifacts import compute_artifact_metrics
from color_fidelity import compute_color_metrics
from vessel_visibility import compute_vessel_metrics
from noise_level import compute_noise_metrics

def aggregate_all(img, gray, green):
    focus = compute_focus_metrics(img, gray, green)
    vessels = compute_vessel_metrics(img, gray, green)
    illumination = compute_illumination_metrics(img, gray, green)
    contrast = compute_contrast_metrics(img, gray, green)

    # If vessels are poor, slightly penalize focus confidence
    if vessels["status"] == "Poor":
        if focus["focus_score"] < 1.0:
            focus["is_good"] = False
            focus["status"] = "Poor (vessels unclear)"

    results = {
        "focus": focus,
        "illumination": illumination,
        "contrast": contrast,
        "fov": compute_fov_metrics(img, gray, green),
        "artifacts": compute_artifact_metrics(img, gray, green),
        "color": compute_color_metrics(img, gray, green),
        "vessels": vessels,
        "noise": compute_noise_metrics(img, gray, green),
    }

    failed = [k for k, v in results.items() if not v["is_good"]]

    # --- Balanced gradeability rules ---
    if "focus" in failed and "vessels" in failed:
        verdict = "Poor - Not gradeable"
    elif "focus" in failed or "vessels" in failed:
        verdict = "Acceptable - Possibly gradeable"
    elif len(failed) >= 3:
        verdict = "Acceptable - Possibly gradeable"
    else:
        verdict = "Excellent - Fully gradeable"

    results["summary"] = {
        "num_failures": len(failed),
        "failed_checks": failed,
        "gradeability": verdict
    }

    return results
