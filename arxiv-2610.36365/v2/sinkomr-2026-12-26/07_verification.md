# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open. Records: `verify_citations.py` matched C-001 to C-006; C-007 (Zenodo) is not in the registry it queries and was confirmed with the Zenodo record interface (title, author, date, file). Quotations were matched against the downloaded copies (C-001 to C-004, C-006), the abstract through OpenAlex (C-005) and the deposited notebook (C-007).

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources).

One judgement on a source changed: C-003 (the paper's ref. [12]) was recorded as supporting the box-mode statement only in part. Its text models and measures package-mediated crosstalk, so it supports the statement (section 6, item 5).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, C-04, I-1 | family of equivalent capacitance sets | XY1 and XY2 | `checks/` section 8 (added): Table I curves reproduced with Cdc = 0, 10, 35 aF, all values positive, differences below 1e-7 | yes, and now shown for XY1 and without digitised data |
| D-02 | XY2 null 4.06 → 0.53 GHz | 0.527 GHz | `checks/` sections 4 and 8 | yes |
| C-05, I-2 | designed values: XY1 null 2.85 GHz, XY2 none, rms 1.74 | same; 1.74 is the cross residual with fitted k, 1.26–1.32 with k re-chosen | `checks/` section 2 and a separate calculation | yes, wording made precise |
| D-05, I-3 | population factors about 7 and 150 | 7.3 and 154 | R²/(R²+94²): 1.86e-3/2.55e-4; 1.46e-3/9.5e-6 (section 6, XY2 rates added) | yes |
| B-01 | about 8 and 25 dB | 8 and 25 dB | Fig. 4: −14 to −22; −15 to −40 | yes |
| B-02 | 0.24–0.36 GHz above Jeff = 0 | 0.245, 0.355 | 3.91 and 4.02 minus 3.665 | yes |
| A-05 | zero at 3.665 GHz; 3.38 unscaled | 3.665; 3.37 | own evaluation of Eq. 22 with Table II | yes |
| A-04 | gap about 9 % near 0.6 GHz | 10–13 % from 0.6 to 3.5 GHz | pixel positions in Fig. 15(a), 288 px per decade | no, corrected |
| B-08 | about 19 % | 19 % | 4.85/4.06 | yes |
| B-07 | residual 0.42 → 0.012, imaginary 1.5 MHz | 0.42 → 0.012; the real part sat on its bound | `checks/` section 9 (added): a quadrature term alone gives 0.011 | yes, restated |

The model in `checks/model.py.txt` was also checked against the paper: it gives the null positions of the Fig. 3 curves (3.94, 4.07 GHz) with Table I values, and its Jeff sign convention cancels at 3.665 GHz. The data points of Fig. 3 read by the reviewer were not re-read; no Major or Contradicted finding now depends on them alone.

## 3. Quotations

`build_claims.py --paper` found 24 of 30 claim texts exactly. The other six (A-04, B-05, B-07, B-08, C-02, D-02) were checked by hand against the text and page images and are verbatim; the misses come from column breaks. Source quotations were matched as in section 1.

## 4. Consistency

`claims.json` was built from the registry and the blocks. No difference between blocks, synthesis table and `claims.json` remains.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | The claim names no path. Jeff is not zero at the minima and a target-only drive fails, so other paths must interfere whichever capacitances they are. | no | verdict raised to Supported, severity removed (was Partially Supported, Major) | Sec. III (Jeff = 0 about 0.3 GHz below the minima), Fig. 10 and App. F. The conclusion survives because every capacitance set that fits still works by interference; path identity stays rated under C-01, C-04, D-02 |
| C-01 | Design values start the fit and bounds keep it physical, so Table I is the natural solution. | yes: a choice of start is not a measurement | answered with evidence (section 8) | — |
| C-04 | With Cdc = 0 the coupler is still driven through the induced term of Eq. B25, so a coupler path remains. | yes: App. F compares drive capacitances, and the direct one is not needed | answered with evidence | — |
| C-05 | Sec. III says the curves result from fitting; "predicts" means the model describes the data. | yes: the sentence in Sec. IV says predicts and grounds the design section on it | none | — |
| B-06 | The XY1 shortfall is stated in the next sentences and the Fig. 4 caption. | yes: Sec. IV ("accurately predicts") and Sec. IV B ("In both cases") do not carry it, so the Minor cap for stated limitations does not apply | none; kept Major | — |
| D-05 | Fig. 6 is openly a model estimate. | yes: the text draws it as the error to expect for both lines, while measured XY1 rates give a factor of about 7 | none; kept Major | — |
| D-01 | "Can be" is a model statement and Fig. 5 shows it. | yes: the headline needs narrowing to the model; the title speaks of designing | none | — |
| D-02 | Sec. IV A says the trends depend on target asymmetry and are not general. | partly; added that the asymmetry is not determined for this device | answered with evidence | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-03 rated down for a specificity the claim does not have | Supported, no severity; removed from issue I-1; headline now "established" | group_B, synthesis | B-03 | yes |
| 2 | Degeneracy shown only for XY2 and from digitised points; C-04 XY1 rested on a weighted refit | Exact demonstration for both lines added | checks/, group_C, group_D, methods, synthesis | C-01, C-04, D-02 | no |
| 3 | "Victim capacitances absorb the change" omitted the target pair | Both stated | group_C, synthesis | C-01 | no |
| 4 | A-04 gap understated and placed only at low frequency | 10–13 % across 0.6–3.5 GHz | group_A, synthesis | A-04 | no |
| 5 | Ref. [12] said to only mention box modes | It supports the statement | group_E, ref_12, synthesis | E-01 | no |
| 6 | "Eq. 9 has an index typo": the indices are equivalent by symmetry. "Ref. [4] year wrong": 2026 is the year of its latest arXiv version | Both dropped | synthesis, checklist file | none | no |
| 7 | XY1 fit weights misdescribed | Corrected from the notebook | methods | none | no |
| 8 | Saved deposit outputs described only as not matching Table I | Added that they give nearly the same curves | group_E | E-03 | no |
| 9 | B-07 quoted an offset whose real part sat on a fit bound | Quadrature-only fit reported | group_B, checks/ | B-07 | no |
| 10 | Summary said "two combinations" of capacitances; rms 1.74 not specified; PCB levels of C-002 not marked as simulated | Wording made precise | synthesis, group_C, ref_10 | C-05 | no |

Final sweep: no source is marked as an error, and a search of the phase files found no remaining use of the statements dropped above.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-005 was read as an abstract, which settles the general point it is cited for.
