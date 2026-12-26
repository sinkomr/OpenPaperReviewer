# Verification log

Done in a fresh context: yes
Web access: yes (registry lookups; sources read from local arXiv copies and the local Zenodo deposit; publisher pages not retried)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Correction to Gül et al. (2024) | metadata | could not open | none | kept as unverified; D-02 also rests on C-003 |
| C-016 | Pan and Das Sarma (2020) | abstract and introduction | error | unsupported | Methods Topic 3 statement narrowed; status corrected |
| C-017 | Takei et al. (2013) | abstract | error | unsupported | A-03 wording replaced with the source's finding; status corrected |
| C-019 | Expression of concern on ref. [60] | metadata | could not open | none | added; unverified |
| C-020 | Erratum for ref. [60] | metadata | could not open | none | added; unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-014, C-015, C-018 (15 sources). The record lookup matched every Crossref DOI; C-014 is a DataCite DOI with no Crossref record. Quotations of arXiv-read sources were matched mechanically against the local copies.

## 2. Numbers

"Deposit" values were recomputed by running the reviewer's scripts again; their logic was read.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, B-04 | Fig. 2b peak within 25 µV, 0.130-0.307 T | 0.130-0.307 T | longest contiguous near-zero span | yes |
| B-02, Topic 3 | spans 69-198 mT strong, 22-44 mT weak | same | 25 µV window; depends on the window | yes |
| I-2, A-02 | strong-coupling B scans 0.33-0.36 meV | five of six; 3g gives 0.29 | half-separation of B = 0 peaks | corrected |
| I-2, A-02 | 0.22, 0.23, 0.30 meV at 3.45-4 V | 0.223, 0.234, 0.295 | as above | yes |
| I-2, A-03 | subgap ratios, Fig. 1c | to peak 0.036, 0.035, 0.059, 0.086; to outside 0.144, 0.151, 0.245, 0.110 | soft.py | numbers yes; the sentence "softness clear only near 5 V by either ratio" no |
| A-03 | B = 0 ratios 0.09-0.21 strong, 0.13-0.36 weak | same | soft.py | yes |
| B-12, C-06, I-3 (added) | Fig. S6j scan (deposit S6h): span, gap | 48 mT; 0.256 meV | same scripts | new |
| B-05 | widths 55-129 µV; 3.5 kBT = 15 µV | same; 15.1 µV | 3.5 × 86.17 µeV/K × 0.05 K | yes |
| D-01 | g about 100-240 | 104-242 | 2 × (3 to 7 meV/T) / 0.0579 meV/T | yes |
| D-02 | 110-270 against 40 | 2.75 to 6.75 times | 110/40, 270/40 | yes |

## 3. Quotations

All 39 claim texts were matched against a non-layout `pdftotext` output: 34 exact, 2 as words only (A-02, B-05), 3 not found (A-06, C-03, D-03, broken across columns or pages). The five were checked by eye and are verbatim.

## 4. Consistency

`claims.json` was built from the blocks with `build_claims.py --write`; the synthesis appendix was updated to match. No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (I-1) | Coupling includes its effect on µ (introduction), the two regimes contrast sharply, and the one-device limit is stated | partly | answered with evidence; stays Major | — (the gates also move µ and the barrier directly) |
| C-06 (I-1) | Fig. S6 shows stable peaks at low VSG and none above 3 V | yes | stays Major; S6j scan added | — |
| A-03 (I-2) | Regimes are defined as 1-2 V and 4-5 V (Sec. on Fig. 1); Figs. 1, 2d-e, S7 show the trend between them | partly: the trend holds on average | stays Major; confidence lowered; wording corrected. A judgement experts might weigh as Minor | — (no spread or hardness measure; 4 V spectra overlap strong ones) |
| C-01 (I-2) | The abstract states a direction; 5 V is clearly narrow and soft | partly | stays Major; confidence lowered; same judgement as A-03 | — (the informative ZBP absence is at 3.45-4 V) |
| B-12 (I-3, raised to Major) | Fig. S6d,f show near-zero peaks up to about 2.8 V; another VTG at 2.48 V might work | yes, in I-3 | severity raised from Minor | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Robust peaks said to reach "VSG 1.5 to about 2.7 V"; the outcome of the only intermediate field scan (2.48 V, no robust peak) was not reported | Range stated as 1.5-2.04 V; scan added; new item I-3. B-12 severity Minor to Major, because the paper's "exceeding 1 V" is narrowed to about 0.5 V | group B, C, E; synthesis | B-12, C-06, E-01 | severity of B-12 |
| 2 | Softness said to be clear only near 5 V by either ratio; in Fig. 1c the subgap-to-outside ratio is lowest at 5 V | Reworded; A-03 and C-01 confidence High to Medium | group A, C; synthesis | A-03, C-01 | no |
| 3 | D-03 Contradicted on one early exception to a statement about what is typical; other opened III-V works have onsets of 0.55-2 T | Partially Supported, Minor, Medium | group D; synthesis; ref_3.md | D-03 | yes |
| 4 | C-016 and C-017 cited for statements they do not make | Statements rewritten | group A; methods; citations | A-03 | no |
| 5 | Weak-coupling VTG range given as 1.5 to -1.5 V, strong as 3.8 V | 1.8 to -1.5 V; 3.8-4.9 V | group E; synthesis | E-01 | no |
| 6 | Fig. 3g gap (0.29 meV) not mentioned; figure omitted S4g | Stated; figure redrawn with S4g and S6j | group A; synthesis; figure | A-02 | no |
| 7 | D-01 referred to the authors' other work as reporting large g without opening it | Reworded as the paper's citation [52], not opened | group D | D-01 | no |
| 8 | Ref. [60] notices had no citation entries; C-012 quotation did not cover the onset field | Entries C-019, C-020 added; quotation replaced | citations; synthesis | D-03, D-04 | no |

Final sweep: after corrections, no source marked as an error is used for the statement it did not support.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (content of the correction to ref. [7], which D-02 partly uses); C-019 and C-020 (notices on ref. [60], mentioned in D-04 and section 6 of the synthesis; no verdict rests on them). Not checked: the published version of the paper and publisher notices on it.
