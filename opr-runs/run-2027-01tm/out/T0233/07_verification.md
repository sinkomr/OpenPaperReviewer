# Verification log

Done in a fresh context: yes (a separate agent of the same model)
Web access: yes

## 1. Sources

`verify_citations.py` matched all 27 records. Supporting quotations were matched mechanically against the downloaded arXiv texts for all full-text sources; the C-021 quotation was matched against the Crossref abstract. Published versions were not opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Ruby et al. 2015 | full text | error | unsupported (one use) | attribution of a forward-convolution requirement removed from methods and checklist; other uses stand |
| C-020 | Shao et al. 2023 | metadata | could not open | none | stays unverified; open-copy search repeated with the correct DOI, none found |
| C-024 | Chen et al. 2017 | metadata | could not open | none | stays unverified |

Valid: C-001 to C-003, C-005 to C-019, C-021 to C-023, C-025 to C-027 (24 sources).

Also corrected: the alignment verdict for [36] (C-023) from "Does not support" to "Supports in part"; the source shows local moments at As vacancies in a related FeAs compound.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, Fig. 4(d) outer peaks | -4.92/+4.89 meV | -4.91/+4.90 | pixel columns of the peak tips; 17.85 px/meV from ticks | yes |
| D-03, Fig. 4(e) outer peaks | -4.90/+4.82 meV | about -4.9/+4.8 | 22.27 px/meV from ticks; broad peaks, ±0.15 | yes |
| D-03, inner and side peaks | ∓1.19, ∓1.53; -0.54, -0.07, +0.48 | -1.20/+1.12 to 1.23; -0.57, -0.08, +0.44 | same | yes, within reading error |
| D-03, expected outer peaks | about ±3.5 meV | 3.5 | 4.9 - 1.37 | yes |
| D-03, thermal factor | 0.12 | 0.124 | exp(-0.18/0.0862) | yes |
| D-05, Zeeman | 0.58 meV, ±0.29 | 0.579 | 2 × 0.05788 × 5 | yes |
| D-05, merged width (added) | at least 0.96 meV | 0.96 | two Lorentzians, width 0.37, 0.58 apart | yes |
| B-02, tilt weight | 4e-6 to 1.6e-5 | same | (0.080/40)², (0.080/20)² | yes; trench value 2e-4 added |
| E-01, conductance | 0.21 × 2e²/h | 0.215 | 0.43/2 | yes |
| D-02, widths | 0.17/0.24; 0.024; 0.30 meV | 0.173/0.245; 0.024; 0.304 | √3 V, 3.53 kBT | yes |
| D-04, ratios | 0.49, 0.35, 0.79, 0.67 | same | 1.7/3.5 etc. | yes |

Figure values for B-03 (Fig. 1(d)) and D-05, D-06 (Figs. 4(f), 5) were also looked at again and agree.

## 3. Quotations

All 31 claim texts were matched against the paper's text by `build_claims.py`: 30 exact. A-04 was not matched (a line-break hyphen in "point-contact"); checked by hand, it is verbatim.

## 4. Consistency

No differences between blocks, synthesis table and `claims.json` before the changes; `claims.json` was rebuilt after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | Strain-free STM on ACa2Fe4As4F2 sees fewer gaps; wrinkles tilt orbitals | partly (A-05: other compound) | kept; trench slope added | — |
| B-03 | Δ1 and Δ3 differ across the wrinkle; gaps are uniform over a few nm (Fig. 2(a)) | yes (two points, no strain value) | none | — |
| B-05 | The unstrained crystal is fourfold; only one dumbbell orientation is seen | yes (intrinsic nematicity, no unstrained region) | none | — |
| C-02 | Wording is hedged and modelling is deferred; As vacancies carry moments [36] | no | answered: abstract relies on it; [36] wording softened | — |
| C-06 | The Cs line defect (Fig. 2(c)) is a second non-magnetic case | no | answered with evidence: tentative identity, no resolved states | — |
| C-07 | Same; "support" is a modest word | partly | answered; verdict and severity kept | — |
| D-03 | The raw spectrum shows asymmetry and side peaks without deconvolution | no | verdict Unsupported → Partially Supported; severity Major kept (near degeneracy must still be narrowed) | Results C, p. 6, Fig. 4(d): unequal peaks at ±Δtip and a second sharp pair; the energies stay unestablished |
| D-05 | 5 T broadening could be unresolved Zeeman splitting | no | answered: excluded for two of four defects, possible for two | — |
| D-06 | Colour maps (Fig. 5(c),(d)) show splitting with GN | yes (only (b), top curves) | none | — |
| E-01 | Raw ±Δtip asymmetry also excludes an isolated Majorana state | no | credited in E-01 and synthesis; verdict and severity kept (one spectrum, coupled modes, no quantisation test) | — |
| E-02 | Asymmetry, field suppression and tip approach together indicate impurity states | yes (plausible, not demonstrated) | text updated for D-03 | — |
| E-03 | The combination of tests is applied systematically | yes | none; headline claim with a narrower form stays Major | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 ignored that raw asymmetry and side peaks do not depend on deconvolution | narrower statement given; confidence High → Medium; possible axis fault in Fig. 4(d) noted | group_D, synthesis, ref_40, claims.json | D-03 | yes |
| 2 | E-01 said the superconducting-tip evidence does not carry the claim | raw asymmetry credited | group_E, synthesis | E-01, E-02 | no |
| 3 | D-05 summary implied any YSR splitting would be seen | limited to two of four defects | group_D, synthesis | D-05, E-02 | no |
| 4 | C-004 cited for a requirement it does not state | removed | methods, checklist, citations.json | none | no |
| 5 | Cs line defect omitted from pairing findings | added | group_C, synthesis | C-06, C-07 | no |
| 6 | Tilt estimate ignored the narrow trench | added | group_B, synthesis | B-02 | no |
| 7 | C-02 and [36] stated too flatly | hedge and partial support recorded | group_C, ref_36, synthesis | C-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of C-004 for the removed statement.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-020 ([30], one of three strain-free STM references in A-05) and C-024 ([37], second reference for the magnetic character in C-02). No Critical finding or Contradicted verdict exists. All sources were read as preprints or abstracts where noted; the reason Fig. 4(d) and 4(e) differ cannot be determined without the raw data.
