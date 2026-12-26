# Verification log

Done in a fresh context: yes
Web access: yes (record lookups; source support was checked against the copies the review read)

## 1. Sources

No source in `citations.json` has the result error. C-001 to C-010 are valid: each record matches and each recorded quotation was found in the text read. Record lookup: 11 matches (C-006 is cited under its v1 title). Article number 042601 for C-009 was confirmed from the DOI record.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Matsuo et al. (ref. [28]) | metadata | could not open | - | stays unverified; no verdict rests on it |
| C-012 | Raes et al. (ref. [38]) | metadata | could not open | - | stays unverified; no verdict rests on it |

Statements attached to sources behind Major findings (C-006: validity condition, poorly determined phases of small components; C-002: fast-driving limit) were checked in the source text.

## 2. Numbers

Recomputed with scripts written in this phase (own CPR evaluation and RK4 RSJ integration).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03 | eta -9.1 to +32.4 %; +7 % and +15 % at 0 and 0.5 Phi0 | -9.1 to +32.4; 6.9 and 14.9 | extrema of the two-junction CPR over phase and flux | yes |
| D-03 | JJ1 phase zero or degrees gives ±20 % | ±20.3; -20.1 to +20.5 | same | yes; no permutation or sign change of the three phases, keeping zero for the first, gives ±20 |
| D-07, A-03 | zero phases max 20.3 %, first harmonics only 0, JJ1 alone 9.8 % | same | same | yes |
| D-02 | RSJ vs Bessel at drive 0.7 and 1.0 (flux 0.63) | 0.91/0.60 (20.6 %) vs 0.80/0.58 (16.1 %); 0.71/0.54 (14.1 %) vs 0.50/0.54 (-3.3 %) | zero-voltage edges at Omega = 0.8 | yes |
| D-02, I-2 | up to 17 points, including sign, within the upper fit window | 6 points at drive 0.75, 11 at 0.88; 17 and sign change at 1.0 | window edge from Fig. S9 suppression (about 0.75) and from reversal at 9.5 dBm (0.88) | no, corrected |
| E-02 | 4d, 4f shapes recovered; reversal moves about 0.1 dB for 2 % in Omega | shapes recovered; first reversal at 1.31 to 1.33, 0.14 dB | RSJ at Omega 0.6, 0.8, 0.817 | yes |
| E-01 | 1.7 µA gives one reversal to -15 %, no return below drive 2.4 | -15 %, returns positive near 1.95 and again near 2.3 | RSJ, amplitudes divided by 1.7 | no, corrected |
| E-01 | dV/dI 25-45 ohm, up to 38 GHz | V/I about 27 ohm, slope 45-65 ohm, up to 55 GHz | Fig. 1b,c | no, corrected |
| D-08 | 0.91; beta_L 0.13 and 0.30 | 0.91; 0.13 and 0.30 | L = 301 pH | yes |
| B-03, B-04 | 18, 22, 100 %; factor 1.20 | same | eta0/(1 - 0.93 x 10^(P/20)) | yes |
| C-08, I-3 | reversal 9.5, 14.5, 18 dBm; about 4 dB below closure; no closure at 10.8 GHz | same, within 1 dB | read from Figs. 3, S4, S5 | yes |

## 3. Quotations

All 36 claim texts were compared with the paper text. All but F-04 match after Unicode normalisation and removal of spacing and symbols; F-04 differs only in the extraction of an italic subscript and was checked by hand. The quotation from SI Sec. 3.2 in D-04 is verbatim.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` before the changes below; `claims.json` was rebuilt afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 | Only "qualitative" capture is claimed, and deviations near the node are stated (p. 10) | partly | answered with evidence: mismatch is wider than the node region; Major kept | - |
| D-02 | The fit uses only P < 6 dBm, where it follows the data (Fig. S9) | partly | numbers corrected; Major kept, the formula still errs by 6-12 points at the window edge | - |
| D-03 | A misprint: the drawn fits (Figs. S9, S10) match and Table 2 reproduces the data | partly | added to the block; Major kept, since the set used for Fig. 4 cannot be identified | - |
| D-04 | The dc data are independent of the microwave data even if the start is shared | yes | none; amplitudes agree, but the SI calls that fit degenerate and the phases differ | - |
| C-08 | Coupling is stated as unknown and power is generator output (Sec. 4.2); no conclusion uses the trend | no | severity lowered Major to Minor | Sec. 4.2 (p. 13) states the limitation; the abstract and Sec. 3 (p. 11) rest frequency dependence on the change of behaviour between 1.2, 7.0 and 9.2 GHz, which does not need this trend |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Size and sign of the Bessel-RSJ difference inside the fit window overstated | 6-12 points at the edge; 17 and sign change just above it | group_D.md, 06_synthesis.md, claims.json | D-02 | no |
| 2 | C-08 rated Major although no conclusion rests on it | Minor; I-3 moved to the minor points | group_C.md, 06_synthesis.md, claims.json | C-08 | severity only |
| 3 | Resistance read from Fig. 1b and the 1.7 µA run misdescribed | corrected values | group_E.md | E-01 | no |
| 4 | D-01 block pointed to D-09 for the robustness statement | D-05 | group_D.md | D-01 | no |
| 5 | D-03 and E-02 did not state the authors' best reply | added | group_D.md, group_E.md, 06_synthesis.md | D-03, E-02 | no |
| 6 | Ref. [15] record used "Could not access" for a source read in full | "Does not support" | ref_15.md | D-06 | no |
| 7 | Wording in A-03 | fixed | group_A.md | A-03 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (the source of the adiabatic fit form, B-03, judged from the algebra and Fig. 2e) and C-012 (fractional steps being more likely at higher frequency, C-03, judged from the maps).
