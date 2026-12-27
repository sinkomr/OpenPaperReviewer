# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

No citation was in error. Valid: C-001 to C-008 (8 sources). The record lookup matched all 8 (C-002, which had returned HTTP 429 earlier, matched on retry; the C-005 title was compared by hand because of a subscript). Abstracts of C-001, C-003, C-006 and C-008 were reopened in this phase; quotations or key statements of C-002, C-004, C-005 and C-007 were found in the downloaded texts. One description of C-004's sample was wrong (correction 3).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06 | 0.69 electrons per pulse | 0.687 | 0.55 pA / (5e6 s^-1 × 1.602e-19 C = 0.801 pA) | yes |
| C-06 | 0.45 needs 0.36 pA or 7.6 MHz | 0.360 pA, 7.63 MHz | 0.45 × 0.801; 0.55e-12 / (0.45 × 1.602e-19) | yes |
| A-01 | at most 11 % through the lens (uniform beam) | 0.111 | (25.4/76.2)^2 | yes |
| A-01 | Fresnel factor 0.54 | 0.545 | 0.874^4 × 0.966^2 | yes |
| D-06 | drawn cell 0.26 nm, 17 % small | 0.26 nm, 18 % | rhombus sides about 48–49 px at 186 px/nm (200 dpi render) | yes |
| D-05 | components 3.2, 3.5, 3.7 nm^-1 | same | independent extraction of the raster and windowed Fourier transform | yes |
| D-05 | "stand out less with higher-order backgrounds" | no | windowed amplitudes 0.087–0.091, 0.037–0.038, 0.027–0.028 pA for background orders 1–4 | no (correction 1) |
| E-01 | 1.82 meV ps | 1.824 | 0.441 × 4.136 meV ps | yes |
| A-03 | 1.2 mm at 1 THz, 2 mm at 0.6 THz | 1.21, 2.02 | 2.44 λ × 42/25.4 | yes |
| A-08 | Emax 278 V/m; 1.5 mV | 278; 1.47 mV | 114/0.41; 0.4 × 0.00367 kV/cm | yes |
| C-02 | transfer 0.93, 0.80 | 0.925, 0.805 | exp[-(π f × 247 fs)^2 / (4 ln 2)] | yes |

The Fig. 7e check also tested whether the periodicity belongs to the defect feature alone. Least-squares fits at the three wave vectors give similar amplitudes with a disc of radius 0.25–0.35 nm about the bright centre excluded, and in the left and right halves.

## 3. Quotations

All 31 claim texts were matched against the paper's text: 30 exactly; B-03 was checked by hand in the layout text (p. 5) and is verbatim (the mismatch is a line-break hyphenation). Page locations of the claims behind Major and Contradicted findings were checked.

## 4. Consistency

After the corrections, `build_claims.py` rebuilt `claims.json` from the blocks; verdicts, severities and confidences agree with the synthesis table.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 (Major) | Every measurement shown works, so coupling is efficient enough for the purpose (pp. 5–7). | partly | Verdict and severity kept: "efficient" is a headline statement with no figure. Confidence High to Medium, since experts could weigh the word differently. | — |
| B-05 (Major) | Long thermal traces and a feedback-off lattice map show a stable junction (Figs. 3, 7e). | partly | Kept. The lattice map is now credited. It does not cover optical illumination in tunnelling, noise or drift, or a comparison with the unmodified instrument. | — |
| D-04 (was Major) | The map shows atomic-scale contrast at a defect that the spectrum identifies (Fig. 7d, e). | no | Verdict raised to Supported; severity removed. A missing repeat or control is a note, not a reason to lower the verdict. | Fig. 7d, e (p. 7): the contrast at lattice period is in the map and the defect is identified independently by dI/dV. |
| D-05 (was Major) | The lattice is in Fig. 7e and appears on removing the smooth background. | partly | Verdict raised to Supported; severity removed. The presentation point is listed among minor points. | Fig. 7e (p. 7): three hexagonal components at the MoS2 period, oriented like the drawn cell, above all other components in that range and present outside the central feature. |

Contradicted findings (all Minor): C-06 holds on the paper's own numbers; E-01 holds unless "simultaneous" is read loosely, which the block states; D-07 holds on C-004 (three resonances against one), with the tentative wording of the paper and the substrate difference noted.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The lattice periodicity in Fig. 7e was described as weak and background-dependent. It is stable across backgrounds, well above neighbouring components and present across the frame. | D-04 and D-05 blocks rewritten; synthesis, methods and claims table updated; former Major issue I-1 removed. | group_D.md, 05_methods.md, 06_synthesis.md, claims.json | D-04, D-05 | yes: both Partially Supported (Major) to Supported |
| 2 | D-06 did not say that the recovered periodicity agrees with the undistorted lattice. | Sentence added. | group_D.md | D-06 | no |
| 3 | C-004's sample was described as MoS2 on a Pb film on sapphire; the sapphire is cleaved off before measurement. | Corrected. | group_D.md, 04_references | D-07 | no |
| 4 | D-07 did not mention weak structure below -1.3 V in Fig. 7d. | Added. | group_D.md | D-07 | no |
| 5 | B-05 did not credit the lattice map; C-02 summary compared the wrong width. | Added; reworded. | group_B.md, group_C.md, 06_synthesis.md | B-05, C-02 | no |
| 6 | A-01 confidence. | High to Medium. | group_A.md, 06_synthesis.md, claims.json | A-01 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all (changed from partial: `validate_review.py` derives it from the citations table, where every entry is confirmed).
Sources still unverified and the statements that rest on them: no listed source is unverified. Recalled constants (silver work function in C-01, the 0.557 THz water line in A-07) and the checklist's benchmark sources were not checked. No Major, Critical or Contradicted finding rests on them.
