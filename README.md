🩺 Retinal Fundus Image Quality Assessment
Automated Image Gradability System for Fundus Photography

This project evaluates the visual quality and diagnostic gradability of retinal fundus photographs using multiple computer vision–based parameters.
It helps determine whether a retinal image is suitable for medical grading (e.g., Diabetic Retinopathy screening).

🧠 Overview

The system analyzes several independent quality parameters — focus, illumination, contrast, artifacts, vessel visibility, and more —
then combines them to produce a final gradeability classification:

Grade	Meaning	Interpretation
🟢 Excellent – Fully gradeable	Image is sharp, clear, and well-lit	Suitable for diagnosis
🟡 Acceptable – Possibly gradeable	Slight imperfections	May still be usable
🔴 Poor – Not gradeable	Too blurry, dark, or noisy	Not usable for screening
📂 Folder Structure
image_grading/
├── main.py                     # Entry point to run quality assessment
├── aggregate.py                # Combines module results and determines final grade
├── focus_blur.py               # Sharpness, blur, and texture analysis
├── illumination.py             # Exposure and lighting uniformity checks
├── contrast.py                 # Global and local contrast evaluation
├── field_of_view.py            # Centering and retina coverage analysis
├── artifacts.py                # Detects glare, occlusion, and noise artifacts
├── color_fidelity.py           # Color balance and green-channel analysis
├── vessel_visibility.py        # Vessel clarity and visibility (Frangi filter)
├── noise_level.py              # Noise estimation from flat regions
└── utils.py                    # Helper functions (image loading & preprocessing)

⚙️ How It Works

Each module independently analyzes a specific image quality factor.

The results are aggregated by aggregate.py.

A final gradeability score is computed.

Example terminal output:

======================================================================
RETINAL FUNDUS IMAGE QUALITY ASSESSMENT
======================================================================

FOCUS → Excellent  
ILLUMINATION → Well-exposed  
CONTRAST → Good  
FOV → Good  
ARTIFACTS → Clean  
COLOR → Good  
VESSELS → Excellent  
NOISE → Low noise  

Summary:
{
  "num_failures": 0,
  "failed_checks": [],
  "gradeability": "Excellent - Fully gradeable"
}

✅ Results saved to retina_quality_results.json

🧮 Metric Explanations
🔹 1. Focus / Blur (focus_blur.py)

Measures edge sharpness, texture richness, and high-frequency detail.

Metric	Description	Typical Range	Interpretation
laplacian_variance	Edge clarity (variance of Laplacian)	100–2000	<200 → blurry, >800 → sharp
tenengrad_score	Sobel gradient energy	100–1500	<300 → blurry, >800 → sharp
fft_energy	Ratio of high-frequency energy	0–1	<0.2 → blurred
local_texture	Fine detail variation (patch std. dev.)	5–40	<10 → flat
focus_score	Weighted combination of all above	0–3	<0.9 → poor, >1.25 → excellent

➡ Purpose: Checks if image is in focus and vessels are visible.

🔹 2. Illumination / Exposure (illumination.py)

Evaluates exposure level, lighting uniformity, and saturation.

Metric	Description	Ideal Range
mean_intensity	Average brightness	80–180
histogram_spread	Standard deviation of brightness	>30
saturated_pct	% of under/overexposed pixels	<20%
illum_uniformity	Lighting consistency (lower = better)	<0.25

➡ Purpose: Detects glare, shadows, or uneven lighting.

🔹 3. Contrast (contrast.py)

Quantifies the difference between bright and dark regions.

Metric	Description	Ideal Range
rms_contrast	Overall intensity variance	>30
michelson	(Max - Min) / (Max + Min)	>0.3
local_gain	Local contrast enhancement score	>0.02
cnr	Contrast-to-noise ratio	>5

➡ Purpose: Ensures vessels and disc are visually distinguishable.

🔹 4. Field of View (field_of_view.py)

Checks coverage and centering of the retina in the image.

Metric	Description	Ideal Range
retina_area_pct	Retina coverage (non-black pixels)	>60%
offset_pct	Centroid offset from image center	<10%

➡ Purpose: Ensures the optic disc and macula are within the frame.

🔹 5. Artifacts / Occlusions (artifacts.py)

Detects reflections, dust spots, and occlusions.

Metric	Description	Ideal Range
saturated_pct	Bright glare percentage	<2%
dark_pct	Shadows/occluded area	<5%
local_variance	Abrupt local changes	<40

➡ Purpose: Artifacts obscure diagnostic regions.

🔹 6. Color Fidelity (color_fidelity.py)

Assesses color balance and green-channel dominance (important for vessels).

Metric	Description	Ideal Range
R/G_ratio	Red to Green mean ratio	0.8–2.0
B/G_ratio	Blue to Green mean ratio	0.3–1.0
green_snr	Green channel SNR	>8
color_uniformity	Variance across color channels	<0.35

➡ Purpose: Ensures natural fundus color without heavy tint.

🔹 7. Vessel Visibility (vessel_visibility.py)

Evaluates blood vessel clarity using the Frangi vesselness filter.

Metric	Description	Typical Range	Interpretation
vessel_mean	Average vessel filter response	0–0.03	>0.012 → clear
vessel_std	Variation in vesselness	0–0.1	>0.02 → good
strong_pct	% of strong vessel pixels	0–15%	>5% → excellent

➡ Purpose: Primary determinant of medical gradability.

🔹 8. Noise Level (noise_level.py)

Estimates random pixel noise in smooth areas.

Metric	Description	Ideal Range
noise_est	Noise std. in flat patches	<20
hf_ratio	High-to-total frequency energy	0.25–0.65

➡ Purpose: Detects graininess or excessive smoothing.

🧩 Final Gradeability Logic (aggregate.py)
Condition	Grade
Focus and Vessels poor	🔴 Poor - Not gradeable
Focus or Vessels poor	🟡 Acceptable - Possibly gradeable
≤2 non-critical failures	🟡 Acceptable - Possibly gradeable
Everything good	🟢 Excellent - Fully gradeable
🚀 Usage
▶️ Run the program
python main.py "path/to/fundus_image.png"

🗂️ Example Output
FOCUS → Excellent
ILLUMINATION → Well-exposed
CONTRAST → Good
FOV → Good
ARTIFACTS → Clean
COLOR → Good
VESSELS → Excellent
NOISE → Low noise

Summary:
{
  "num_failures": 0,
  "failed_checks": [],
  "gradeability": "Excellent - Fully gradeable"
}

✅ Results saved to retina_quality_results.json

📊 Interpreting the JSON Output

Each module outputs metrics like:

{
  "laplacian_variance": 1200.5,
  "tenengrad_score": 600.2,
  "fft_energy": 0.45,
  "local_texture": 18.4,
  "focus_score": 1.18,
  "is_good": true,
  "status": "Acceptable"
}


And the final summary:

{
  "num_failures": 1,
  "failed_checks": ["contrast"],
  "gradeability": "Acceptable - Possibly gradeable"
}

🧠 Intuitive Understanding
Parameter	Reflects	When it Fails
Focus / Blur	Sharpness of vessel edges	Defocus, motion blur
Illumination	Exposure and lighting balance	Glare, dim areas
Contrast	Separation between light/dark	Flat or overbright
Field of View	Retina centered and full	Cropped retina
Artifacts	Visual obstructions	Glare, reflections
Color Fidelity	Natural color balance	Too red/orange
Vessel Visibility	Fine vascular clarity	Over-smooth or blurred
Noise	Random variations	Grainy or over-denoised
🧾 Quick Reference Summary
Quality	Focus Score	Vessel Mean	Grade
🟢 Excellent	>1.25	>0.012	Fully gradeable
🟡 Acceptable	0.9–1.25	0.007–0.012	Possibly gradeable
🔴 Poor	<0.9	<0.007	Not gradeable
🧬 Why This Matters

High-quality fundus images ensure:

Accurate disease grading (e.g., diabetic retinopathy, glaucoma)

Reliable AI-based detection

Reduced manual re-takes and clinical errors

This tool provides an objective, reproducible way to pre-screen image quality before diagnosis or model training.
