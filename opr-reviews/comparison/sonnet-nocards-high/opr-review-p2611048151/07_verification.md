# Verification log

Done in a fresh context: no (a single agent ran the whole method; no sub-agent tool was available, so this phase was run by the same agent that wrote phases 0 to 6 and carries its memory of why sentences were written. Treat the defence pass and consistency check below as less independent than a fresh-context check)
Web access: yes

## 1. Sources

`citations.json` holds 38 entries (C-001 to C-038). `scripts/verify_citations.py` was run on it: 37 records match (first author, year and title), 1 entry has no identifier (C-019). Only sources whose result is error or could not open are listed.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-019 | Ivanchenko and Zil'berman, Sov. Phys. JETP 28, 1272 (1969) [43] | none (no record or identifier found) | could not open | not applicable | Statement it supports (the phase-diffusive regime result, B-03 and B-05) is confirmed from C-002 instead; C-019 stays unverified and no verdict rests on it alone |
| C-017 | Drozdov et al., Nat. Commun. 9, 5210 (2018) [44] | abstract only (via OpenAlex; a direct fetch of the publisher page was blocked and was not retried) | opened, does not settle the use | unsupported at abstract level | D-01 stays Cannot Evaluate; the review does not say the reference does or does not tabulate the parameters |

Valid (record matches and the supporting statement was read at the access level stated in `citations.json`): C-001 to C-016, C-018 (17 sources: C-001 to C-005 full text, C-006 to C-016 and C-018 abstract).
Record matches only, supporting statement not read (status unverified): C-020 to C-038 (19 sources). The statements resting on them are background and are listed in section 7.

## 2. Numbers

Readings from figures were made by eye on rendered pages and are marked "by eye"; they carry an uncertainty of a few percent.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04, B-05, scrutiny group B | Thermal energy at 1.6 K | 137.9 µeV | k_B T = 8.617e-5 eV/K x 1.6 K | yes |
| C-04, E-section, synthesis | Δ/k_B T = 10.2 | 10.15 | 1.4 meV / 137.9 µeV | yes (rounded) |
| C-04 | exp(-Δ/k_B T) ≈ 4e-5 | 3.89e-5 | exp(-10.154) | yes (4e-5 is a rounding of 3.9e-5) |
| B-05 | R_J at 150 nA, 30 mV | 0.2 MΩ (5.0 µS) | 30 mV / 150 nA | yes |
| B-05 | R_J at 10 nA, 30 mV | 3 MΩ (0.33 µS) | 30 mV / 10 nA | yes |
| A-04 | R_J at the 85 nA setpoint of Fig. 2 | 0.353 MΩ (2.83 µS) | 30 mV / 85 nA | yes |
| B-05 | E_J/k_B T = 0.16 at 0.2 MΩ | 0.164 | E_J = (πħ/4e²R) Δ tanh(Δ/2k_BT) = 22.6 µeV; / 137.9 µeV | yes |
| B-05 | E_J/k_B T ≈ 0.011 at 3 MΩ | 0.0109 | E_J = 1.51 µeV; / 137.9 µeV | yes |
| A-04 | Fit of Fig. 1d (16 points, by eye): slope through the origin about 1.55 nS/µS² | 1.55 nS/µS², rms residual about 1.1 nS | least squares of g0 on 1/R_J² through the origin | yes (by eye) |
| A-04 | Fit predicts 12.4 nS at the 85 nA setpoint | 12.4 nS (1/R² = 8.03 µS²; 1.55 x 8.03 = 12.45) against the Fig. 2 map maximum of 12.51 nS | slope x 1/R² | yes |
| B-05 | Log-log exponent about 0.92 in 1/R_J² (about 1.83 in 1/R_J) | 0.92 and 1.83 | fit of log g0 on log(1/R_J²) | yes (by eye) |
| C-03, C-07 | Fig. 2c ratios: A/Cu 3.4, B/Cu 2.3, A/B 1.5, A max/min 1.8 | 3.37, 2.26, 1.49, 1.77 | path A O maxima 6.9, 7.9, 5.6, 9.9 (mean 7.575); path B 4.5, 6.4, 5.7, 3.7 (mean 5.075); Cu minima 2.3, 1.9, 2.2, 2.6 (mean 2.25) | yes (by eye) |
| C-05, synthesis | Cu spacing in Fig. 2c about 7% below a = 0.383 nm | 0.357 nm, -6.9% | (1.33 - 0.26)/3 nm; 0.357/0.383 - 1 | yes (by eye) |
| D-07, synthesis | Floor of about 2 nS is "15 to 30% of the maximum" | 16% of the map maximum 12.51 nS; 20% to 36% of the path maxima 5.6 to 9.9 nS | 2/12.51; 2/9.9; 2/5.6 | no: stated range was too narrow; changed to "15 to 35% of the map maximum and path maxima" in `06_synthesis.md` and `03_scrutiny/group_D.md` (no verdict affected) |
| A-04 | Baseline of about 15 nS under a 38 nS peak (Fig. 1d inset, by eye) | 39% | 15/38 | yes (by eye) |

## 3. Quotations

All 40 claim texts in `claims.json` were compared with `papers/2611.04815v1/paper.txt` programmatically, after removing whitespace and punctuation and joining words broken across lines. 34 matched in full. Six did not match as a single string (A-01, B-02, B-05, C-01, D-03, E-09). For A-01, B-02, C-01 and E-09 the paper text was inspected directly: each is verbatim, and the mismatch is caused by the page break, figure text or a two-column line break inserted in the middle of the sentence in the text extraction (for E-09 also by the combining accent in "Šmakov"). B-05 and D-03 are the same kind of interruption (a figure caption or a page number inside the sentence) or contain mathematical symbols that the extraction renders differently from the typeset page (ħ, Ic(r)); the wording was not changed. No claim text was found to be paraphrased or mislocated. Claims quoted with an ellipsis were checked piece by piece. A "45°" in the paper is rendered as "◦" in the extraction; claim texts use the paper's wording.

Quotations from the outside sources in `citations.json` were checked programmatically against the stored source text (7 arXiv sources and the OpenAlex abstracts): 0 not found. The extra quotes used in `04_references/ref_46.md`, `ref_42.md`, `ref_38.md` and `ref_31.md` were also confirmed in the stored text.

## 4. Consistency

Verdict, severity and confidence of each of the 40 claims were compared across its scrutiny block (`03_scrutiny/group_A.md` to `group_E.md`), the synthesis Appendix A and `claims.json` (counts: 29 Supported, 9 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate; Major: D-07, D-08; no Critical). The comparison was done by reading the tables and the group summary lines and confirming the counts; `claims.json` was generated from the group blocks by script and rebuilt after the D-02 change. No claim was found whose verdict, severity or confidence differed. No claim has a blocking dependency (`blocked_by` is empty throughout).

## 5. Defence pass

Critical or Major findings: D-07 and D-08 (both Major, Partially Supported). No Critical findings.

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-07 (calculation "reproduces" the pattern) | Fig. 4b matches Fig. 2b in every qualitative feature that the paper claims (maxima near O, minima at Cu, nodal lines on the diagonals); a quantitative comparison is not what "reproduces the pattern" means; [38] already shows the pattern follows from d-wave symmetry, so parameters do not matter | yes, in the D-07 block and synthesis section 4: the review accepts the qualitative agreement as established and rates the claim by what is missing (no overlay, g0 against Ic², floor, parameters); it says [38] states the pattern does not depend on such details | none; severity Major kept on the lack of any quantitative measure of agreement in the paper's own summary claim, and said so |
| D-08 (data "reveal how" the sign-changing order parameter manifests itself) | The paper's summary says "evidence consistent with"; g0 is even in the sign by construction, but the nodal lines on the diagonals and the antisymmetry J(y,x) = -J(x,y) follow only from a sign change; [38] derives this | yes, in the D-08 block: the review gives credit for the symmetry argument and rates the claim by what is missing (no s-wave or extended-s control, no calculation for a non-sign-changing state) | none; the reworded phrase in the D-08 block no longer says the data "cannot discriminate" (see section 6) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | After a first reading of Choubey et al. [45] the review said it covers only a single CuO2 plane. A second reading showed it builds a two-band Wannier Hamiltonian for Bi2Sr2CaCu2O8 and reduces it to one band by cutting the interplane hopping | D-02 rewritten on the merits; statements about [45] corrected throughout; the sentence about the apical O corrected; [38] description softened to "no bilayer is described in the sections read" | `04_references/ref_45.md`, `ref_38.md`, `03_scrutiny/group_D.md`, `group_A.md`, `05_methods.md`, `06_synthesis.md`, `claims.json` | D-02 | yes: D-02 Partially Supported to Supported (confidence Medium); changed because the source supports it, not to satisfy the validator |
| 2 | D-07 contained a statement that the calculated bright lobes in Fig. 4b are broader than the measured spots, which could not be established from the figures | Statement removed | `03_scrutiny/group_D.md`, `06_synthesis.md` | D-07 | no |
| 3 | D-08 wording said the data "cannot discriminate" between pairing symmetries, which overstates what is known | Reworded to say that no calculation or control measurement in the paper shows what an s-wave or extended-s state would give | `03_scrutiny/group_D.md`, `06_synthesis.md` | D-08 | no |
| 4 | The C-001 note in group C did not match `citations.json` | Note corrected | `03_scrutiny/group_C.md` | C-04, C-05 | no |
| 5 | "15 to 30% of the maximum" for the 2 nS floor did not recompute (16% of the map maximum; 20% to 36% of the path maxima) | Changed to "15 to 35% of the map maximum and path maxima" | `06_synthesis.md`, `03_scrutiny/group_D.md` | D-07 | no |
| 6 | `prompt.md` lacked the verbatim modified instructions | Added the changed text of `INDEX.md` and Phase 1 Part A | `prompt.md` | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. The only references to [45] as covering "a single plane" were removed; the one remaining mention of a single layer is in the extraction file as a question to the paper's text (Q-11), which describes what the paper says, not what [45] contains.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-019 [43] (Ivanchenko and Zil'berman 1969): not opened, no record found. The phase-diffusive result it is cited for (B-03, B-05) is confirmed from C-002 and the review does not rely on [43] alone.
- C-017 [44] (Drozdov et al.): opened at abstract level only; the abstract does not say whether the tight-binding parameters are tabulated. D-01 is therefore Cannot Evaluate, and the review states no conclusion about [44].
- C-020 to C-038: records match (Crossref), but the supporting statements were not read. They are background for E-01, E-02, E-03, E-05, E-06, E-08 and E-11 (d-wave pairing symmetry, the tricrystal and RVB literature, earlier STM work). The verdicts on these claims rest on the paper's own wording and the sources actually read; E-01, E-05 and E-06 carry Low confidence for that reason. No verdict of Contradicted and no severity of Critical exists in the review, so none rests on an unverified source.
