# R6 reporting and reproducibility protocol

Working companion; not an approved publication release. The main manuscript has three contributions and the supplement now includes S1–S14. The stakeholder table (Table 5, subject to final typesetting) is an author-derived proposal, not a validated governance intervention.

| Gate | Minimum reporting record |
|---|---|
| G1 | Manufacturing stage, synchronized flow and chemistry, accessible COD, speciation, variability |
| G2 | Common production and destination-specific water service, permits, supplementary supply, reference |
| G3 | Scale, duration, raw and recycled flow, loading, conditioning, disturbances, sustained outlet quality |
| G4 | Constituent closure, external inputs, stocks, donor replacement, gross and incremental energy |
| G5 | Mandatory compliance separately from optional product attribution, acceptance and actual displacement |
| G6 | Comparable inventories, category-specific impacts, discounted costs, uncertainty and zero-credit cases |

Every record requires configuration, period, boundary, units, provenance and verification status. Missing data are not zero. Unsupported optional credits are withheld; associated physical burdens remain in the inventory. Report absolute and production-normalized quantities. Do not equate reported recovery with qualified substitution.

## Execution

From the root, run `python -m unittest discover -s tests -v` and `python reproduce.py`. The standard-library numerical implementation reproduces selected illustrative results, not measured facility performance. Record the interpreter version, commit identifier, input and output hashes and test output at release. The R1 ledger contains open appraisal items and historical citation locations; reconcile retained claims and regenerate locations before publication. Figures, compilation, public access and licensing remain pending. Do not redistribute restricted source PDFs or correspondence.

## Prospective evaluation

Compare independent reviewers' gate judgments and subsequent observed facility performance; track false admission, false exclusion and unresolved cases. Assess usability of reporting requirements with researchers, industry, authorities, investors and civil society. No stakeholder or facility validation has been conducted.
