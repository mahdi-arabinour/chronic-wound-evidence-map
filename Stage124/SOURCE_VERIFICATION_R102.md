# Stage 103 | Targeted full-text verification: R102
Date: 2026-12-16. Disposition: resolved; retain all three existing values.

Wang L, Zhou M, Xu T, Zhang X. Multifunctional hydrogel as wound dressing for intelligent wound monitoring. Chemical Engineering Journal 433 (2022), 134625. DOI: https://doi.org/10.1016/j.cej.2022.134625.
Primary article PDF, 7 pages, reviewed against the source copy supplied by the authors of this review. Current SI reference 113 (provisional numbering); stable identity R102.

| Figure | Existing assignment | Retained flag | Primary source locator and rationale |
|---|---|---:|---|
| S8 | AI-enabled wound-status sensing and classification | 1 | Section 2.4, p. 5; Figure 5a, p. 6. A CNN classifies wound status from hydrogel-derived pH sensing signals. The reported classifier accuracy is 94.47%; this does not establish clinical validation. |
| S9 | Wound images | 1 | Section 2.2, p. 2; Figure 2a-c, p. 3. Scanned wound images are processed using wound-edge/skin color contrast to derive a vectorized wound contour for customized 3D printing. Figure 2c shows the processing and fabrication examples on artificial wounds in porcine skin. This is documented platform analysis, not merely image collection. |
| S9 | Sensor outputs | 1 | Sections 2.3-2.4, pp. 4-5; Figures 4g-i and 5a. Smartphone-read hydrogel colorimetric signals are calibrated to pH and used to build the CNN dataset of 2,400 pH sensing images. These are optical sensor signals, distinct from direct wound images. |

The wound contour extraction is a separate image-processing step; direct wound photographs were not established as inputs to the CNN infection/healing-status classifier. Section 2.5 and Figure 5b,d,e additionally report wound photographs and healing-area measurements from a mouse wound model. The S9 definition counts modalities documented in the task or platform analysis, not only inputs to a single learned model. The direct wound-image flag therefore does not rely on hydrogel photographs or a schematic alone.

Outcome: no coding values changed; the 45-reference S8/S9 cohort, seven S8 categories, 70 positive S9 modality assignments, 1,481 coding values, and all 339 aggregate cells remain unchanged. The prior Stage 101 provisional decision for R102 is superseded by this targeted review. This does not establish independent adjudication of all other source classifications, clinical performance, or reconstruction of historical tie-breaking rules. No copyrighted figure or article PDF is included in this package.
