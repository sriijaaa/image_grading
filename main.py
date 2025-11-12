import sys, json, numpy as np
from utils import read_image
from aggregate import aggregate_all

def convert(obj):
    if isinstance(obj, (np.integer,)): return int(obj)
    if isinstance(obj, (np.floating,)): return float(obj)
    if isinstance(obj, np.ndarray): return obj.tolist()
    if isinstance(obj, dict): return {k: convert(v) for k, v in obj.items()}
    if isinstance(obj, list): return [convert(x) for x in obj]
    return obj

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <image_path>")
        sys.exit(1)

    img_path = sys.argv[1]
    img, gray, green = read_image(img_path)

    print("="*70)
    print("RETINAL FUNDUS IMAGE QUALITY ASSESSMENT")
    print("="*70)

    results = aggregate_all(img, gray, green)

    for k, v in results.items():
        if k != "summary":
            print(f"\n{k.upper()} → {v['status']}")

    print("\nSummary:")
    print(json.dumps(results["summary"], indent=2))

    with open("retina_quality_results.json", "w") as f:
        json.dump(convert(results), f, indent=4)
    print("\n✅ Results saved to retina_quality_results.json")
