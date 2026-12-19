# Reviewer protocol and data index

| Directory | What it contains |
|---|---|
| Engineering | R3 engineering data, reconstructed sensitivity grids, baseline and gate archetype JSON |
| Figure_Data | CSV exports from final Material B: numeric plots, figure register, source anchors and concept provenance |
| Evidence | Selected substantive CSV exports from final Material A; historical evidence, appraisal, traceability, and final source map |
| Reference | Historical R8 reconciliation and R9 compiled citation-number map |
| Historical | Extended R9 technical LaTeX source and bibliography, stage-specific protocols and R9 structural audit |

The CSV exports retain original sheet row order and values, including blank cells and historical status fields; Excel formatting, formulas, cached-but-missing values, and internal navigation are not represented. Read the corresponding workbook for context and formulas. Sheets containing internal revision discussions, full-text inventory or machine-located excerpts are not separately exported. The original requested workbooks are unchanged and retain historical sheets; check redistribution rights before permitting external access. The R9 source is historical, not the final 12-page supplement. Source IDs link the records; use the current final citation map in Evidence/43_Final_Citation_Map.csv or Figure_Data/Final_Citation_Map.csv.

Start with [eligibility](eligibility_criteria.md), [screening and sampling](screening_and_sampling.md), [freeze checklist](freeze_checklist.md) and [validation](validation.md). For the six-gate documentation see [reporting protocol](R6-reporting-protocol.md). Table S21 of the final PDF describes the intended directories; the actual frozen CSV location is Protocol.

The source for the actual 12-page final supplement is [PV_Supplement_Final_with_Nomenclature.tex](PV_Supplement_Final_with_Nomenclature.tex). It is self-contained; compile twice with pdflatex from a working copy if LaTeX is installed. The distributed PDF is the supplied final version.
