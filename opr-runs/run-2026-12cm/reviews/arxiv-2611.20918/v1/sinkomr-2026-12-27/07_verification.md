# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

All 13 DOI records matched (verify_citations.py): authors, title, year. No source has a result of error.

Valid: C-001 to C-010, C-012, C-013 (12 sources). C-003, C-004, C-005, C-006, C-007, C-010 and C-012 were matched against the opened copies; C-001, C-002, C-009 and C-013 against abstracts retrieved from OpenAlex in this phase; C-008 by re-fetching the PubMed Central page, whose recorded quotation had covered only one of the two values (now both).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Maegawa et al. 2010 | metadata | could not open (Phase 4 search logged; not repeated) | none | stays unverified; D-06 says it was not read |

The reference triage (01) also reports record matches for paper references that have no entry in the citations table and on which no verdict rests. Those lookups were not repeated.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Topic 4, Rex 16 µm, h = 2 to 64 µm | 0.04, 0.12, 0.30, 0.56, 0.79, 0.92 | same from the printed code; 0.03, 0.12, 0.31, 0.57, 0.80, 0.93 exactly | derivation checked (doubled-force Stokeslet, strain contraction 9c² − 3, reciprocity sign); independent Fourier-space solution with closed-form transforms; h → ∞ equals Cerruti | yes, within 0.02 |
| Topic 4, Rex 8 and 32 µm | table | within 0.021 | exact solution | yes |
| Topic 4, 120 µm field, h = 8, 16 µm | 0.43, 0.72 | 0.45, 0.74 | exact solution | corrected |
| Topic 4, field width | 240 µm | about 243 µm | Fig. 3 panel against its 40 µm scale bar; contact circle 16 µm | yes |
| C-01 ratios FF-TFM/rheology | 1.04, 0.99, 1.03, 0.83, 1.22, 0.99 | same | 194/186, 218/220, 73/71, 80/96, 46/38, 56.5/57; Fig. 5 re-read | yes |
| C-01, gap for 40:1 AP | 3.5 combined standard deviations | about 3.1 to 3.3 | 8 to 8.3 kPa over (1.7² + 1.9²)^½ = 2.55; the rheology bar is not a standard deviation | corrected |
| D-04 pre-slip | 0.8 to 2.3 µm | same within reading | Fig. 4E inset re-read | yes |
| D-01 backward moves | 2-3 µm | same | Fig. 4F re-read | yes |
| D-05 force slopes | 1.2, 0.9, 0.7, 0.3 µN/µm | 1.1, 0.9, 0.7, 0.3 | Fig. 4A trace digitised; linear to about 4 µm | corrected |
| A-03 / C-04 | about 60%; 42% and 40% low | 58%, 60% | 41/71, 57.9/96 | yes |
| C-02 | 73 kPa | 72.8 | 6.7 µN / 92 µm² | yes |
| C-06 | strain rate about 0.06 /s | 0.0625 | 0.5 / 8 | yes |
| B-07 | about 9% | 8.9% | 1 − 75/82.3; the cantilever half-thickness of 2.3 µm is not in the paper (recalled) | yes, on that assumption |

## 3. Quotations

All claim texts were matched against the paper's text (build_claims.py). D-08 and E-06 were not found by the program (hyphenation at line breaks) and E-04 only without symbols; all three were checked by hand against Sec. II.C and III and are verbatim. The synthesis had quoted E-02 with the paper's typo silently corrected; now marked [sic].

## 4. Consistency

No claim differed between its block, the synthesis table and claims.json before the changes below. claims.json was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 (Major) | Sec. II.B claims good agreement, far better than JKR; calibration is redone each session (Sec. IV.B), which could explain sample-to-sample offsets | partly | none: an unquantified calibration error does not turn a 22% difference into a match, so the headline needs narrowing | — |
| D-01 (Major) | Gross slip is tracked, and Sec. II.C reads stick-phase variation as contact-patch change, a real effect | yes | none: then ΔX0 is not slip alone, and "precise" is not shown | — |
| D-04 (Major) | "Can" needs only one case, and partial slip in soft contacts is established [C-003, C-004] | yes | none: the physics is plausible, but the headline is the paper's own measurement, from one loop without a control | — |
| D-05 (Major) | Sec. II.C means no discrete event, unlike stiffer contacts; smooth softening cannot be assigned to slip from the force alone | partly | answered with evidence: softening starts where ΔX0 starts to rise | — |
| E-01 (was Major) | "O(a)" is an order of magnitude; with Rex ≈ 2a half the weight lies within 1.6a; the sentence is part of a stated limitation | no | verdict raised to Partially Supported and severity lowered to Minor; profiling sentence split off as E-06 (Unsupported, Minor) | Sec. III, last paragraph: homogeneity is stated as an assumption "that motivate[s] further investigations"; Sec. II.B: r < 16 µm ≈ 2a. No result or headline rests on the depth, and all moduli are for homogeneous films |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "The sampled depth is not O(a)" went beyond the calculation, which puts half the weight within 1.6a | Major finding I-3 removed; claim split; kept as a minor point | 02, group_E, 05, 06, ref_50, claims.json | E-01, E-06, E-05 | yes: E-01 Unsupported/Major to Partially Supported/Minor; E-06 new, Unsupported/Minor |
| 2 | 120 µm field values 0.43, 0.72 | 0.45, 0.74; independent check added | 05 | E-01 | no |
| 3 | "about 3.5 combined standard deviations" | about three times the bars in quadrature; 35:1 SE bars noted | group_C, 06 | C-01 | no |
| 4 | Force slopes from coarse points | digitised values; onset compared with ΔX0 | group_D, 06 | D-05 | no |
| 5 | Traction-centre change attributed to C-003, C-004 | stated as an inference from what they report | group_D | D-01 | no |
| 6 | Curve shape for partial slip marked as recalled | checked in C-003, Eq. 5 | group_D, citations | D-05 | no |
| 7 | "agree at best to a few per cent" not what C-001 says | the reported 2% and 7% | group_C | C-02 | no |
| 8 | C-008 quotation covered one value | both quoted | citations, ref_16 | E-04 | no |
| 9 | "Heterogenous" listed as a typo (accepted variant) | removed | 06 | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011, cited by the paper for D-06; the review states only that it could not be read, and D-06 does not depend on it. The primary works behind C-008 were not opened.
