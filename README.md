# Chronic wound evidence map

**Version 2.0.0** · [Download the full package](https://github.com/mahdi-arabinour/chronic-wound-evidence-map/archive/refs/heads/version-2.0.0.zip) · [Open the workbook](data/evidence_map.xlsx) · [Find a study](data/studies.csv) · [Data dictionary](docs/data_dictionary.md)

Research data for *Emerging AI-Integrated Approaches in Skin-on-Chip and Smart Biomaterial Platforms for Chronic Wound Drug Discovery*.

To trace a figure cell, find its group and domain in [counts](data/counts.csv). Filter [study coding](data/study_coding.csv) by the same figure and display labels. Match each stable ID to a publication in the study register. The workbook contains the same seven tables as the CSV files.

## Supplementary figures

The PNG links open the images embedded in the supplement. The SVG links show plots rebuilt from the codes. Layout and typography may differ. The sample size counts distinct studies within each figure. Cohorts overlap.

| Figure | Topic | Table | Studies | Rebuilt plot |
|---|---|---|---:|---|
| [S1](figures/Figure_S1.png) | Readout domains across advanced skin and wound models | S1 | 28 | [SVG](figures/rebuilt/Figure_S1.svg) · [PNG](figures/rebuilt/Figure_S1.png) |
| [S2](figures/Figure_S2.png) | Temporal depth of wound-model measurements | S1 | 28 | [SVG](figures/rebuilt/Figure_S2.svg) · [PNG](figures/rebuilt/Figure_S2.png) |
| [S3](figures/Figure_S3.png) | Programmable wound-state modules | S2 | 20 | [SVG](figures/rebuilt/Figure_S3.svg) · [PNG](figures/rebuilt/Figure_S3.png) |
| [S4](figures/Figure_S4.png) | Quantitative readouts by platform class | S2 | 20 | [SVG](figures/rebuilt/Figure_S4.svg) · [PNG](figures/rebuilt/Figure_S4.png) |
| [S5](figures/Figure_S5.png) | Selected translational limitations | S2 | 20 | [SVG](figures/rebuilt/Figure_S5.svg) · [PNG](figures/rebuilt/Figure_S5.png) |
| [S6](figures/Figure_S6.png) | Outputs of responsive and staged-release materials | S3 | 37 | [SVG](figures/rebuilt/Figure_S6.svg) · [PNG](figures/rebuilt/Figure_S6.png) |
| [S7](figures/Figure_S7.png) | Smart biomaterial descriptors and outcomes | S3 | 41 | [SVG](figures/rebuilt/Figure_S7.svg) · [PNG](figures/rebuilt/Figure_S7.png) |
| [S8](figures/Figure_S8.png) | Dominant tasks and platform categories | S4 | 45 | [SVG](figures/rebuilt/Figure_S8.svg) · [PNG](figures/rebuilt/Figure_S8.png) |
| [S9](figures/Figure_S9.png) | Data modalities by task or platform category | S4 | 45 | [SVG](figures/rebuilt/Figure_S9.svg) · [PNG](figures/rebuilt/Figure_S9.png) |
| [S10](figures/Figure_S10.png) | Coded translational bottlenecks | S5 | 34 | [SVG](figures/rebuilt/Figure_S10.svg) · [PNG](figures/rebuilt/Figure_S10.png) |
| [S11](figures/Figure_S11.png) | Coded risks of overinterpretation | S5 | 34 | [SVG](figures/rebuilt/Figure_S11.svg) · [PNG](figures/rebuilt/Figure_S11.png) |

## Reproduce the figures

Extract the ZIP and run these commands from its top directory with Python 3.12 in a virtual environment.

```sh
python check_files.py
python -m pip install -r requirements.txt
python reproduce.py
```

[The verification script](code/verify.py) also runs with the Python standard library alone. Use standard Python with assertions enabled. The first renderer sums the study codes, checks the chart matrices and draws all eleven figures. The second applies the supplement layout to S6, S7 and S9. New plots go to `outputs/`. See the [test results](docs/validation.txt) and [environment](docs/requirements-lock.txt).

## Version history and coverage

Version 2 links 168 study IDs to the revised bibliographies. It incorporates the [coding changes](docs/coding_changes.csv) and [source assessments](docs/source_assessment.csv). The numerical checks establish that the archived codes reproduce the counts. Clinical validity and independent confirmation of every historical assignment remain outside their scope.

[Version 1.0.0](https://github.com/mahdi-arabinour/chronic-wound-evidence-map/tree/v1.0.0) preserves the original 475-reference package. Use the version that matches the manuscript being examined.

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) applies to the authors' deposited material. Cite the authors, repository, version and figure or table used.
