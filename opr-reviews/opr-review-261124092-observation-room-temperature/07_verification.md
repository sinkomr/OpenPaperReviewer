# Verification log

Done in a fresh context: no (this run had no tool for spawning sub-agents, so every phase, including this one, was done by the single agent that wrote the review; the checks below were made against the paper text and the opened sources, not from memory)
Web access: yes

Run notes: fresh run (not resumed). No sub-agents were used in any phase. Date of all files: 2026-12-13 (UTC).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Terhune, Maker, Savage, PRL 8, 404 (1962) | metadata | could not open | — | kept as unverified; it is cited only for the existence of EFISH as an alternative (F-04, checklist P-37), and no verdict rests on it |
| C-010 | Vasudevan et al., Appl. Phys. Rev. 4, 021302 (2017) | abstract | error | other | removed: it concerns PFM-based ferroelectricity claims, which the paper does not make; deleted from `01_checklist_and_references.md` |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009 (8 sources). Records of all ten were checked with `scripts/verify_citations.py` on `citations.json` (10 matches, no notices). Each confirmed source's quotation was compared with the text read in this run (OpenAlex abstracts for C-001, C-002, C-003, C-005, C-007; arXiv full texts for C-004, C-006; arXiv abstract for C-009).

Statements checked against sources:
- C-004 for "bulk NbOCl2 FE at ambient conditions; AFE at 5.7 GPa or 500 K reverting to FE": preprint p. 11–12, confirmed.
- C-006 for "unstrained monolayer prefers FE; AFE not stable at RT without shear strain; double P–E loop; Ec < 0.01 V/Å": preprint p. 7 and abstract, confirmed.
- C-002 for "0.65% threshold, FE→AFE along the polar axis": abstract, confirmed; the review states that the sign of strain could not be read.
- C-003 for "MoS2/TiO2 nanowire paper": abstract, confirmed.
- C-007 for "switching only along c; no hysteresis along b": abstract, confirmed.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-04 | ε ≈ 0.264% | 0.2639% | π²·89·92 = 80 810; (1−0.24²)·5700² = 0.9424·3.249×10^7 = 3.062×10^7; ratio 2.639×10^-3 | yes |
| E-04, synthesis 3.2 | ≈ 0.16% with t = 56 nm | 0.1607% | π²·89·56 = 49 190; / 3.062×10^7 = 1.607×10^-3 | yes |
| F-07 | 20 kV/cm | 20 kV/cm | 10 V / 5×10^-4 cm = 2×10^4 V/cm | yes |
| F-07 | Ec < 0.01 V/Å = < 1 MV/cm | 1 MV/cm | 0.01 V / 10^-8 cm = 10^6 V/cm | yes |
| C-02 | cos⁴ 24° ≈ 0.7 | 0.696 | cos 24° = 0.9135; 0.9135⁴ = 0.696 | yes |
| D-04 | P1 splitting 5.7 cm-1 | 5.7 cm-1 | 161.2 − 155.5 | yes |
| F-04 | induced SHG a fraction of a percent of FE regions | 0.45% | 45 / 10^4 (values read from Fig. 5c and 5f; units assumed comparable, as the review says) | yes |
| C-01 | Region 2 falls ~100× over 24° | ~150× | ~1500 → ~10 a.u. read from Fig. 2f | yes (order of magnitude) |
| D-07, E-08 | P1H ~13% at S7 | 13% | 100% − 87% (paper's P1L fraction) | yes |

## 3. Quotations

All 52 claim texts in `claims.json` and every "Claim (verbatim)" quotation in the scrutiny files were compared programmatically with the pdftotext output of the paper, ignoring whitespace and the hyphens that pdftotext drops at line ends; all match. Locations were checked against the PDF page numbers while writing the registry. Quotations from sources were checked against the text read (Section 1).

## 4. Consistency

`claims.json` and Appendix A of the synthesis were generated from the verdict lines of the scrutiny blocks, so verdict, severity and confidence agree for every claim. Severity is null in `claims.json` exactly for the 21 Supported claims. Blocked-by lists agree between blocks and `claims.json`. The headline table (synthesis Section 9) was checked by hand against the verdicts: Unsupported → not established; Partially Supported → established in part; Supported → established; Cannot Evaluate (B-03) → not established, with the reason given.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-12, G-05, G-07 (Critical) | Two prior studies (refs 39, 41) establish P1L as the AFE Raman signature, SHG silence proves centrosymmetry, and heating is excluded (Fig. S5; different lasers for SHG and Raman). | yes, in D-03 and D-12: the assignment comes from heated flakes (C-001), the paper itself reports the same band in air-aged flakes, SHG silence does not distinguish AFE from other centrosymmetric states, and no structural measurement exists; heating exclusion is credited (D-06) but does not touch the other alternatives | none |
| D-12 (Critical) | The field-induced SHG with hysteresis is AFE-like switching behaviour, giving an independent line of evidence. | yes, in F-04 and G-05: the response is unipolar, unlike the double loop predicted by the cited theory (C-006), and alternatives are untested | none |
| D-03, D-10, D-11, G-03 (Major) | The Raman–SHG correlation is quantitative and spatially precise. | yes: the review credits the correlation as the strongest result (D-08 Supported) and limits the finding to the identity of the second phase | none |
| B-03 (Major) | Fig. S3 shows the stripes across thicknesses. | yes: the verdict is Cannot Evaluate for exactly that reason | none |
| E-08, E-09 (Major) | The flake away from the wire is SHG-dark, so there is no ferroelectric signal for the wire to enhance; the SHG must come from newly created FE. | partly; added to E-08: by the paper's own fits even "predominately antiferroelectric" points retain ~13% P1H (D-07), so residual FE is present, and the b-polarized pattern is shared by both explanations | answered with evidence (E-08 alternatives extended); verdict unchanged |
| F-04, F-07, F-08 (Major) | Asymmetric graphene contacts concentrate the field near one electrode, explaining the unipolar response. | yes: the review notes the paper's suggestion and that no contact or I–V data test it; the same suggestion makes the 20 kV/cm a nominal average (F-07) | none |
| G-06, G-08 (Major) | Two independent stimuli both switch SHG on in SHG-silent NbOCl2, which is what an AFE should do. | yes: both are credited as observations (E-05, F-03, F-05); neither shows conversion to FE, and other mechanisms are untested | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Phase 1 listed Vasudevan et al. (2017) as relevant uncited work; on reading its abstract it concerns PFM, not used in this paper | dropped; recorded as C-010, removed | `01_checklist_and_references.md`, `citations.json` | none | no |
| 2 | E-08 did not address the reply that SHG-dark regions have no FE to enhance | added the paper's own ~13% P1H at S7 | `03_scrutiny/group_E.md` | E-08 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (C-010 appears only in its removal note and in `citations.json`).

| 3 | G-04 is a headline claim (a conclusion sentence) judged Partially Supported but had been given severity Minor; the rubric rule is that a headline claim whose narrower form stands is Major | severity set to Major on the rubric's own rule (the narrower statement that stands, excluding an in-plane/out-of-plane domain mixture, is unchanged) | `03_scrutiny/group_G.md`, `claims.json`, `06_synthesis.md` | G-04 | severity only |

No tier or verdict was changed to satisfy the validator. The one severity change (G-04) follows the rubric rule for headline claims, which the validator flagged; it was checked on the merits: the sentence is one of the paper's stated conclusions, so it is a headline claim, and its literal form does not stand.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (Terhune et al. 1962), cited in F-04 and checklist item P-37 for the existence of electric-field-induced SHG in centrosymmetric media; no verdict rests on it. Five of the paper's references (39, 41, 45, 17, 28) were read only at abstract level; the review's statements about them are limited to what their abstracts say.
