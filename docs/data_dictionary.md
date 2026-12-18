# Reading the evidence map

## Study identities

The [register](../data/studies.csv) links each stable identifier to its source title, supplementary citation and reference numbers in the two documents. DOI values are transcribed where present in the supplementary citation fields. An empty main reference means no matching title in the main bibliography. The 168 supplementary records include 113 also cited in the main text. The numeric part of an ID is independent of current citation numbering.

Frozen_ID, Stable_ID and ID identify the same record across tables. [Table membership](../data/table_membership.csv) gives the section and subtype. [Figure membership](../data/figure_membership.csv) identifies each cohort. S6 uses 37 of the 41 studies in Table S3.

## Calculation

In [study coding](../data/study_coding.csv), Original_group and Original_domain preserve the earlier categories. Sum Code_0_1 by Figure, Display_group and Display_domain to obtain Count in [counts](../data/counts.csv). A value of 1 indicates a coded feature. A zero means the evidence did not establish the feature. Missing combinations remain unclassified. A chart cell with no positive codes has a count of zero. Row_index and Column_index start at 1 and follow [the chart definitions](../data/figures.json). Cohort_size is the figure denominator. Multiple features per study can contribute to different cells.

Change_status, Change_source_URL, Change_locator and Change_reason record the available provenance. [Selected changes](coding_changes.csv) detail two S9 additions and seven S10 revisions. The source notes for [R102](source_verification_r102.md) and [R257](source_verification_r257.md) document the interpretation of image modalities and the coding of immune and microbial outcomes.

## Classification

S2 (28 Table S1 references): one retained temporal category per reference: endpoint-dominant (terminal), two-point pre/post, three or more measured outcome times, or nondestructive serial monitoring of the same specimen. Culture duration alone does not establish serial measurement. The temporal category describes the selected study record; it does not establish the observation depth of every assay or model in mixed-model studies.

S8 (45 Table S4 references): one retained curator-assigned task or methodological/platform category per reference. These assignments describe the focus of the selected references, not mutually exclusive technical capabilities or a census of all tasks. S9 retains the same references and grouping but permits multiple modalities documented in the reported task or platform analysis.

Historical priority rules for overlapping S2 and S8 categories could not be independently reconstructed. These distributions describe the retained classifications.

For S10, direct evidence from chronic, diabetic or infected wounds and wound-specific detection of bacterial virulence factors qualified as relevant, including in preclinical studies. Clinical validation was assessed separately. S11 identifies possible overinterpretations. In the [source assessment](source_assessment.csv), Prior describes the available evidence, Original gives the incoming code and Candidate gives the code used in this version. Of 510 study-category pairs, 197 have code 1, seven have code 0 and 306 remain unclassified. Decision, Study_context, Interpretation, Source, Correction, Source_scope and Screen_result document the reasoning and its limits.
