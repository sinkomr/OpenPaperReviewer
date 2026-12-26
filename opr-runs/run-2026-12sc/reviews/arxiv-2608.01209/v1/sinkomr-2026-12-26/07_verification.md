# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Hou et al., PRL 131, 027001 (2023) | full_text | error in the review's wording (source and record valid) | unsupported | Patched in place: the review equated the diode-peak field with Bs = Φ0/(√3πξW) and called the source's peaks "millitesla". Bs is where Ic extrapolates to zero; the peak sits at a fraction of Bs set by edge asymmetry, and the source's peaks are at 0.15–0.5 mT. E-10 and I-1 rewritten; verdicts kept |

Valid: C-001 (after the patch), C-002, C-003, C-004, C-005, C-008, C-009, C-010, C-011 (9 sources). C-004 and C-005 abstracts were re-read (OpenAlex). Quotations from full-text sources were matched against the copies; C-003, C-008, C-009 and C-010 differ only by how sub- and superscripts extract. The record lookup matched all 12 entries (a correction notice on C-008 is already noted).

Not verified, as before: C-006, C-007, C-012 (the source could not be read well enough to judge the use made of it). The preprint behind C-007 was searched again and has no thickness series.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 | Bc2/Bp 3.56 (S15) | 3.57 | 15 / (1.86 × 2.26) | yes |
| C-03, D-08 | ratios 3–5 at T/Tc 0.88, spread 1.7 | 3.0–5.0; 1.67 | Fig. 3(j) re-read at 700 dpi (log right axis) | yes |
| C-02 | Tc values, 12 UC below 1 UC | same | Fig. 2(e) at 600 dpi | yes |
| D-04, methods | S1 20 times bulk resistivity | 20 | 4800 Ω × 5.74 nm = 2.75 mΩ cm; / 135 µΩ cm | yes |
| E-03 | Fig. 4(i) signs opposite to 4(e) | same | −6 mT: 9.5 − 17 < 0; Fig. 4(e) at −6 mT > 0 | yes |
| E-05 | "no antisymmetry established above 2 UC"; carried by the guide | no | Fig. 4(f) points digitised by colour: 5 < \|B\| < 50 mT, 17/19 negative-field points > 0 (mean +4.7 µA), 15/16 positive-field points < 0 (mean −5.0 µA) | **no** |
| E-10 (new) | W about 1 µm would give the observed peak | 1.15 µm | Bs ≈ 6 mT / 0.27 = 22 mT; W = 2.07×10⁻¹⁵ / (√3π × 15 nm × 22 mT); order of magnitude only | — |

## 3. Quotations

All 45 claim texts were matched against the plain-text extraction: 29 exact, 13 as words only (symbols), 3 not found (A-09, B-01, B-05). Those three were read on the rendered pages and are verbatim (line, page or symbol breaks).

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks with `build_claims.py` (0 problems); the synthesis appendix was changed to agree.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-13 (Critical) | The wording is hedged ("unlikely to be the primary origin"); an intrinsic diode effect under Bz is known in NbSe2 (ref. 5); DFT gives Ising splitting; a 60 nm Nb film shows none | partly | Kept Critical; reasons added. It is a headline claim (abstract; conclusion (iv)) and no form of the attribution is supported: "compatible with Ising coupling" is not evidence for it. The Nb data are unavailable. The wider thesis survives in narrowed form and is rated on F-01 (Major) | — |
| E-10 | Peak fields rise with thickness; bulk Bc1 lies off the trend | yes, after correction | Source wording corrected; verdict and severity kept | — |
| E-05 | The points at 5 and 12 UC are antisymmetric | no: the review denied it | Finding rewritten: antisymmetry accepted, the inference to Ising pairing is what fails (blocked by E-13). Verdict and severity kept, confidence High → Medium, main problem I-4 merged into I-1 | — |
| D-08 | The paper says quantification remains open, and the conclusion claims only a "significant role" | yes, now explicit | none: Sec. 2.3 still states "primarily driven", and conclusion (iii) relies on it | — |
| B-04 | Panel label, text and conclusion all say bulk; "3-UC" is a caption slip; the claim is about the 1.51 K data shown | no | Verdict Partially Supported → Supported, severity Major → none; caption conflict moved to minor points | Sec. 2.1 ("measured in Fig. 2(a) for bulk"), panel label "Bulk 1.51 K", Sec. 3 (i). Bc2 ≈ 6.5 T is comparable with the bulk crystals of Fig. 1(f). The claim asserts nothing about lower temperature |
| C-03 | All thin flakes exceed 4 at their lowest temperature | yes | none | — |
| C-06 | It is offered only as a possibility | no | Severity Major → Minor | Sec. 2.4 "may be attributed to"; "may strengthen". Sec. 3 does not rest on the cause |
| E-07 | The dV/dI maps show no interference oscillations | partly | Verdict Unsupported → Partially Supported, severity Major → Minor | Fig. 4(a–d): smooth envelopes. No conclusion changes if the exclusion is worded as an absence of oscillations |
| D-04 | Worded "suggesting"; not in the abstract or conclusion | yes | none: a claimed quantum Griffiths phase is a substantial result of Sec. 2.3 and survives only as "zν rises in one device". A Minor rating is arguable | — |
| F-01 | Several independent lines agree | yes | none | — |
| A-01 | HRTEM and SXRD show the structure | yes | none | — |
| A-09 | The control is in Supplementary Note 8 | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Edge-diode peak field equated with Φ0/(√3πξW); source peaks called millitesla | Peak is a fraction of Bs set by edge asymmetry; wide-film form added; rough width estimate | group_E, 06, citations, ref_42 | E-10, E-13 | no |
| 2 | 5–12 UC antisymmetry said to be within scatter and carried by the guide | Antisymmetry accepted; inference to Ising pairing rejected | group_E, 06, 05 | E-01, E-05 | no (reason changed) |
| 3 | Ref. 5 cited for a current-direction test without saying it could not establish that dependence; its anti-vortex checks omitted | Both added | group_E, 06, 05, ref_5, citations | E-13 | no |
| 4 | B-04 rated on a probable caption slip | See defence pass | group_B, 06 | B-04 | yes |
| 5 | C-02 "Contradicted" although a narrower form (thick samples have higher Tc) holds | Partially Supported | group_C, 06 | C-02 | yes |
| 6 | C-06 severity | Minor | group_C, 06 | C-06 | severity only |
| 7 | E-07 | See defence pass | group_E, 06 | E-07 | yes |
| 8 | E-02 said 8.5 µA was below the smaller critical current, which would give no rectification | Reworded | group_E | E-02 | no |
| 9 | Quotations in C-001 (did not cover the field-scale statement) and C-008 (not as extracted) | Replaced | citations | — | no |
| 10 | Small wording: rectification shown for the 2-UC flake only; ref. 34 and ref. 5 support entries; D-08 reply to the authors' caveat | Fixed | 06, group_D | E-02, C-04, D-08 | no |

Final sweep: the phase files were searched after the corrections; no use remains of the wording corrected in row 1, and no source is marked removed.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-006 (ref. 28, abstract only): A-08; part of C-06.
- C-007 (ref. 45, preprint only): E-12.
- C-012 (ref. 16, abstract only): part of A-10.
