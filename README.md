# Sustainable water reuse and resource recovery from photovoltaic manufacturing wastewater

**Believe Bizimana · Wang Saige · Norbert Manirakiza · Tharcisse Ndayipfukamiye**

Computational companion and supplementary materials for the manuscript (submission candidate).

## Start here: supplementary materials

| File | Contents |
|---|---|
| [Supplementary PDF](Outputs/PV_Supplement_Final_with_Nomenclature.pdf) | 12 pages, S1–S14, abbreviations and symbols |
| [Material A](Outputs/Material_A_Final.xlsx) | 45 sheets: historical evidence, appraisal, source traceability and final citation map |
| [Material B](Outputs/Material_B_Final.xlsx) | 16 sheets: figure-panel datasets, conceptual provenance and final citation map |

The historical sheets preserve their original revision context. For current reference numbers, use Material A sheet 43_Final_Citation_Map or Material B sheet Final_Citation_Map (120 active permanent source IDs). The final PDF uses main-manuscript citation numbers; historical extended R9 supplement numbers are not current.

## Reproducibility

- [Protocol](Protocol/README.md): CSV data and provenance, evidence, figure datasets, model outputs, screening methods, freeze checklist and historical extended methods.
- [Codes](Codes/): Python models, gate rules, tests, plotting and workbook export.
- [Data](Data/README.md): local regeneration destination. The frozen CSVs are under Protocol, rather than Data as indicated in Table S21 of the PDF; Outputs is the supplementary-file directory.
- [Release status](RELEASE_STATUS.md): scope, remaining issues and access.
- [SHA-256 manifest](SHA256SUMS.txt): integrity of distributed files.

From the repository root (Python 3.12 tested):

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s Codes -p "test_*.py" -v
python -m Codes.reproduce
python -m Codes.generate_figures
python -m Codes.export_workbook_csv
python -m Codes.verify_reproduction
sha256sum -c SHA256SUMS.txt
```

Run the commands on a local clone. All regenerated outputs are saved in Data/regenerated, leaving the frozen submission files untouched. The figure script reconstructs the plotted numerical arrays from declared inputs, not by reading the workbook. Material B independently records the corresponding panel-level samples; the CSV export preserves worksheet values, not formulas or formatting.

## Interpretation and access

This is a critical narrative review, not a systematic review or meta-analysis. The code checks selected illustrative engineering calculations and rules; it does not independently validate plant performance, literature interpretation, product qualification or gate judgments. No new empirical data were collected. Source-level appraisal is incomplete. Missing reporting is not zero. The repository is private at the time of this update; reviewers must have approved access or receive an authorized supplementary package through the journal. No publisher PDFs, original full-text archives or private correspondence are added. License clearance and author metadata remain pending; see LICENSE and RELEASE_STATUS.md.
