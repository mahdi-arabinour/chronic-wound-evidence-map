# Chronic wound evidence map | Stage 124
This revision accompanies a narrative review. It preserves the historical repository and uses stable study identifiers independently of manuscript citation numbers. The provisional 356-entry bibliographic crosswalk is a lookup aid. Use source identities to reconcile the final bibliography.

## Rebuild
Use Python 3.12.16. The following commands are run from this directory. An isolated installation was tested with Matplotlib 3.10.8 and NumPy 2.3.5. The lock file lists the full tested environment.

```sh
python -m venv .venv
.venv/bin/python -m pip install -r 04_Code/requirements-lock.txt
.venv/bin/python 04_Code/verify.py
.venv/bin/python 04_Code/rebuild_from_study_coding.py --out outputs
.venv/bin/python 04_Code/render_revised_si_heatmaps.py --out outputs/heatmaps
```

Use standard Python execution with assertions enabled. The first renderer writes eleven review plots as PNG and SVG. The second renders the S6, S7 and S9 heatmaps used in the supplement. The S10 bar chart is produced by the first renderer. The other review plots can differ visually from the manuscript artwork. The tests compare 1,485 coding records for 168 identities with 352 figure memberships and 339 counts. The S6 subset contains 37 of the 41 S3 studies. SHA256_MANIFEST.csv covers the inputs, code and documentation in this directory.

## Scope and changes
Stage124_changes.csv lists the nine changes since Stage104. S9 gains two assignments, including clinical prognosis data (7 to 8) and time series in formulation studies (1 to 2). S9 has 72 assignments across 45 references. The sensing group contains one molecular marker entry (R345, MMP-9). Seven S10 flags were reset from 1 to 0 after applying the disease relevance rule to the 23 inherited flags. Sixteen remain. Membership of the study cohorts did not change. Three of the 339 cells changed. S10 and S11 now contain 93 and 104 selected flags across 34 studies.

Stage124_Audit.csv distinguishes 204 previously recorded combinations from 306 unrecorded ones. Each study has eight S10 and seven S11 rows. This is a retrospective check of a selected set of concerns. Missing entries cannot establish absence. A clinical data source can still have limited evidence of therapeutic efficacy. A diabetic animal experiment supports disease relevance and may also warrant caution about extrapolation to a human foot ulcer. The S11 cautions describe possible reader inferences. They do not attribute those claims to the original authors.

The audit uses publication records, abstracts and accessible sections. The conference record R400 supports the forecasting task only. No complete independent full-text recoding or verification of historical spreadsheet formulas is claimed. S2 and S8 each retain one curated category per reference. Historical priority rules remain uncertain. No new license, archival DOI or submission status is implied by this research update.
