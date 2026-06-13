\# BhuMe Land Boundary Correction Assignment



\## Problem Statement



Historical cadastral maps in Maharashtra were originally drawn using chain and plane-table surveys. These maps were later scanned and georeferenced onto satellite imagery, resulting in spatial drift between official parcel boundaries and the actual field boundaries visible in modern imagery.



The objective is to determine whether a plot can be corrected by repositioning its boundary and to estimate the corrected geometry while identifying uncertain cases.



\---



\## Dataset



Each village bundle contains:



\* `input.geojson` — official cadastral plot boundaries

\* `imagery.tif` — satellite imagery

\* `boundaries.tif` — automatically detected field boundary hints

\* `example\_truths.geojson` — a small set of ground-truth corrections



\---



\## Observations



Using the provided example truth plots, I measured the displacement between official and corrected boundaries.



Estimated village-wide drift:



\* Median X shift: \*\*-4.40 m\*\*

\* Median Y shift: \*\*11.35 m\*\*



This suggested that a significant portion of the error could be modeled as a coherent village-level translation.



\---



\## Method



\### Stage 1: Global Drift Correction



Using the example truth plots, I estimated a village-wide median translation and applied it to all parcels.



\### Stage 2: Boundary-Guided Local Search



After global correction, each parcel is locally optimized.



For every plot:



1\. Generate candidate positions around the globally shifted geometry.

2\. Evaluate each candidate against `boundaries.tif`.

3\. Compute a boundary alignment score.

4\. Select the candidate with the highest alignment score.



Search offsets:



```text

\[-6, -3, 0, 3, 6] meters

```



producing 25 candidate locations per parcel.



\### Stage 3: Confidence Estimation



Confidence combines:



\* Boundary alignment quality

\* Area consistency between cadastral area and recorded area



Low-confidence parcels are flagged instead of corrected.



\---



\## Boundary Alignment Score



The boundary raster is converted into a scoring signal.



For each candidate geometry:



1\. Rasterize the parcel boundary.

2\. Compare rasterized edges against detected field boundaries.

3\. Compute:



Alignment Score = Boundary Hits / Boundary Pixels



This provides a quantitative measure of how well a parcel aligns with visible field boundaries.



\---



\## Results



\### Example Truth Evaluation



| Method                 | Median IoU |

| ---------------------- | ---------- |

| Official Geometry      | 0.612      |

| Global Shift Baseline  | 0.720      |

| Boundary-Guided Search | 0.942      |



Additional metrics:



\* Centroid Error: 5.57 m

\* Accurate Parcels (IoU ≥ 0.5): 100%



\---



\## Final Output



The final solver:



\* Corrected: 1270 plots

\* Flagged: 1187 plots



Flagging is used when boundary evidence is weak or confidence is insufficient.



\---



\## Limitations



\* Only translational corrections are modeled.

\* Parcel shape deformation is not addressed.

\* Performance depends on the quality of detected boundary hints.

\* Confidence calibration could be improved with more ground-truth data.



\---



\## Future Work



\* Rotation and deformation-aware corrections

\* Multi-scale boundary matching

\* Learning-based confidence estimation

\* Cross-village generalization



