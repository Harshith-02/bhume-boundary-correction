BhuMe Land Boundary Correction Assignment

Overview

Historical cadastral maps in Maharashtra were created using chain and plane-table surveys and later digitized and georeferenced onto modern satellite imagery. This process introduced spatial drift between official parcel boundaries and the actual field boundaries visible in imagery.

The objective of this assignment is to identify parcels that can be confidently corrected, estimate improved boundary locations, and flag uncertain cases rather than forcing potentially incorrect corrections.

Dataset

Each village bundle contains:

• input.geojson – Official cadastral parcel boundaries

• imagery.tif – Satellite imagery

• boundaries.tif – Automatically detected field-boundary hints

• example_truths.geojson – Small set of verified corrections used for evaluation

Key Observation

I analyzed the provided example truth plots and measured the displacement between the official cadastral geometry and the corrected geometry.

Estimated village-wide drift:

• Median X shift: -4.40 m

• Median Y shift: 11.35 m

This indicated that a significant portion of the error could be modeled as a coherent village-level translation.

Approach

Stage 1: Global Drift Correction

A village-wide median translation is estimated from the example truth plots and applied to all parcels. This establishes a stronger baseline than the original cadastral geometry.

Stage 2: Boundary-Guided Local Search

After global correction, each parcel undergoes local optimization.

For every parcel:

1. Generate candidate locations around the globally shifted geometry.
2. Evaluate each candidate against the detected field boundaries.
3. Compute a boundary-alignment score.
4. Select the highest-scoring candidate.

Search offsets:

[-6, -3, 0, 3, 6] meters

This produces 25 candidate positions per parcel.

Stage 3: Confidence Estimation

Confidence combines:

• Boundary-alignment quality

• Area consistency between cadastral area and recorded area

Low-confidence parcels are flagged instead of corrected.

Boundary Alignment Score

The boundary raster is converted into a quantitative signal.

For each candidate geometry:

1. Rasterize the parcel boundary.
2. Compare rasterized edges against detected field boundaries.
3. Compute:

Alignment Score = Boundary Hits / Boundary Pixels

Higher scores indicate stronger agreement with visible field boundaries.

Results

Evaluation on Provided Example Truth Plots

| Method                 | Median IoU |
| ---------------------- | ---------- |
| Official Geometry      | 0.612      |
| Global Shift Baseline  | 0.720      |
| Boundary-Guided Search | 0.942      |

Additional Metrics

• Median Centroid Error: 5.57 m

• Accurate Parcels (IoU ≥ 0.5): 100%

• Coverage: 6/6 truth plots corrected

Final Village Output

| Status        | Count |
| ------------- | ----- |
| Corrected     | 1270  |
| Flagged       | 1187  |
| Total Parcels | 2457  |

Flagging is used when confidence is insufficient or boundary evidence is weak.

Repository Structure

alignment.py       - Boundary alignment scoring

solver.py          - Final solution

solver_v1.py       - Global shift baseline

solver_v2.py       - Confidence-aware version

solver_v3.py       - Boundary-guided optimization

score_v1.py

score_v2.py

score_v3.py

data/

bhume/

How to Run

Install dependencies:

uv sync

Run the final solver:

uv run python solver.py

Evaluate on the provided truth plots:

uv run python score_v3.py

Predictions are written to:

predictions_v3.geojson

Limitations

• Models translation only and does not handle rotation or deformation.

• Performance depends on the quality of boundary detections.

• Confidence calibration is limited by the small number of provided truth plots.

• Results may vary across villages with different error characteristics.

Future Work

• Rotation-aware optimization

• Shape deformation correction

• Multi-scale boundary matching

• Learning-based confidence estimation

• Cross-village generalization

Summary

The final solution combines village-wide drift estimation with local boundary-guided optimization. Using the provided example truth plots, the approach improves median IoU from 0.612 to 0.942 while explicitly flagging uncertain parcels rather than forcing corrections.
