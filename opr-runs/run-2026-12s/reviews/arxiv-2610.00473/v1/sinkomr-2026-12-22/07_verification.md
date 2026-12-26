# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Lundeberg et al. 2017 | full_text (arXiv) | error | unsupported | synthesis said it supports shorter lifetimes; no lifetime in the text read. Restated in I-4, section 6, C-08 and ref_47; status corrected |
| C-010 to C-014 | Refs [31], [33], [42], [45], [43] | metadata | could not open (record only, not opened for content) | — | added, since Part B of the reference triage names them; unverified; no finding rests on them |

Valid: C-001, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (8 sources). The record lookup matched all identifiers of C-001 to C-008; for C-009 it flags only the year (arXiv 2018, journal 2019 as cited).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-07 | vF τ 10-11 µm (15-17 µm) | same | (1.0-1.1)e6 x 10 ps (15 ps) | yes |
| C-07 | vp τ = 27 µm | 27 µm | 2.7e6 x 10e-12 | yes |
| C-08 | factor 10-30 | 10-30 | 10/1 to 15/0.5 | yes |
| C-09 | ωτ = 2.5 | 2.51 | 2π x 4e10 x 1e-11 | yes |
| C-05 | about 7 ps | 7.1 ps | 1.69/(2π x 38e9) | yes |
| C-10 | 2.7e6 and 8.2e6 m/s | same | 2 x 120 GHz x 34 µm / 3 and x 34 µm x 2 | yes |
| B-03 | 3.4e6 m/s | 3.4e6 | 2 x 34e-6 x 50e9 | yes |
| B-04 | 2.2e10, 2.7e9 | 2.1e10, 2.65e9 | V = 1.02e-17 m^3 | yes (rounding) |
| B-05 | about 500 V/m | 490 V/m | sqrt(ħω/C)/d, C = 0.41 pF | yes |
| D-05 | width about 5 GHz, pull a few GHz, no two branches | not reproduced | new cuts from the embedded raster of Fig. 4b | no: see section 6 |

## 3. Quotations

build_claims.py matched 36 of 38 claim texts exactly. A-05 and B-09 are split by a page break in the text extraction; both were compared by hand and are verbatim. The B-02 formula was checked on the page image: the printed exponent is -1.

## 4. Consistency

No claim differed between its block, the synthesis table and claims.json before the changes below; claims.json was rebuilt from the registry and blocks. The synthesis stated citation verification partial while the nine entries then listed would have made it all; with C-010 to C-014 it is partial.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | Fig. 1a gives ≈λ/1000 by ≈λ/100 (by λ/100), which is λ^3/1e7 | no; the block said no definition or derivation exists | finding withdrawn: Partially Supported/Major to Supported; I-5 removed | Fig. 1a: the schematic scales give the number; the real device is, if anything, smaller, so the claim stands. The missing definition is noted as a caveat |
| C-05 | Shorter τ gives broader modes than seen (SI) | yes, C-05 and I-2 | none | — |
| C-07 | vp τ/L ≈ 1 refers to wave loss at the cavity ends | no | answered with evidence in the block and I-3; confidence High to Medium; Major kept, since a repeated conclusion (size-limited lifetime) is withdrawn | — |
| C-08 | [46] allows a factor of 30 at 0.5 ps | partly | answered with evidence; Major kept (the factor and the metal as cause are not established) | — |
| C-09 | Figs. 3b, 4b show the λ/2 mode and the 10 ps simulation reproduces it | yes, I-2 | none | — |
| D-04, D-05, E-01 | arrows, Fig. 4c crossing, Fig. 4d simulation; two minima are visible in cuts | partly, with a wrong account of the cuts | text corrected; verdict and severity kept (branches marginal, no g or linewidths in the paper) | — |
| D-08 | Extraction is in the SI | yes (Cannot Evaluate) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Line cuts said to show no two branches, pull of a few GHz below a 5 GHz width. The cuts had been decoded from a page rendering that included the blue arrows | Redone on the embedded raster: two broad shallow minima about 10 GHz apart at 2.5-3.5 V of either sign, widths 5-15 GHz; feature is a dip | group_D, 05_methods, 06_synthesis | D-04, D-05, E-01 | no |
| 2 | Compression figure said to have no definition or derivation | Fig. 1a scales recognised | group_B, 05_methods, 06_synthesis | B-04 | yes: Partially Supported (Major) to Supported |
| 3 | Factor-of-2 approach to vF said to be model only; data reach about 2.1e6 m/s | Restated | group_C, 06_synthesis | C-04 | yes: Partially Supported (Minor) to Supported |
| 4 | [47] said to report shorter lifetimes | Restated | citations.json, group_C, ref_47, 06_synthesis | C-08 | no |
| 5 | Edge-scattering reply about wave loss not addressed; "wrong velocity" too strong | Addressed; confidence Medium | group_C, 06_synthesis | C-07 | no (confidence only) |
| 6 | Sources named in the triage had no citation entry | C-010 to C-014 added | citations.json, 01, 06_synthesis | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 to C-014, record checks in the reference triage only (including the erratum note on [31]); no verdict or finding rests on them.
