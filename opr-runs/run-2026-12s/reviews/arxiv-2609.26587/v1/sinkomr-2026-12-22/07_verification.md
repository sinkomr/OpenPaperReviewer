# Verification log

Done in a fresh context: yes
Web access: yes (arXiv, Crossref and OpenAlex; an open repository copy of C-008 at opus.bibliothek.uni-augsburg.de was blocked by the network policy and not retried)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Wilhelm et al. 1999 | abstract | error | unsupported | D-02 attributed a transport gap of about 10 K to it from a search summary; the abstract reports no gap. Sentence removed; D-02 unchanged, as it did not rest on it. Status corrected. |
| C-008 | Böhm et al. 1988 | metadata | could not open | — | stays unverified; record and DOI added |

Valid: C-001, C-002, C-004, C-005, C-006, C-007 (6 sources; re-fetched in this phase, quotations matched). C-007: authors added to the reference. Record lookup on the table: 8 of 8 match (titles of C-001, C-003, C-004 compared by hand; only markup differs). C-005's preprint text was searched again for CeRh6Ge4 and CePd2Ga3: neither was found.

## 2. Numbers

Recalculated with an independent script from Table II and Eqs. 3-4 (J = 5/2 Stevens operators, gJ = 6/7, λ read as mol/emu with M in emu/mol, so the exchange field is λM in Oe; the printed unit "emu·mol−1" is its inverse).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02 | 0, 491.5, 670.9 K; 0.931, −0.365 | 0, 491.46, 670.93; same coefficients | diagonalization | yes |
| E-04 | ground-doublet 1.69 µB | 1.687 | (6/7)(0.867 × 2.5 − 0.133 × 1.5) | yes |
| E-04 | M [001] at 2 K, 1.67-1.71 µB | 1.67 (0.5 T) to 1.71 (7 T) | self-consistent mean field | yes |
| E-04 | M [100] at 7 T, about 0.027 µB | 0.0265 | same; 0.60 with λx = 0 | yes |
| E-04 | mean-field TC about 4.4 K | 4.40 | 1/χCEF(T) = λz = 4.1 mol/emu | yes |
| E-02, E-03 | 1/χ at 390 K: 348, 1138; 678 without λx | 348.4, 1138.1, 678.1 | 1/χCEF − λ | yes |
| E-04 (added) | λx ≈ −70 gives 0.155 µB at 7 T | −68 | field needed 1.10 T; (1.10 − 7)/(0.155 × 0.5585) | added |
| E-04 (added) | χ0 changes M(7 T) by under 0.01 µB | 0.003 [001], 0.007 [100] | χ0 × 70000 Oe / 5585 | added |
| E-08 | about 0.04 admixture needed for 1.99 µB | 0.045 | (6/7)(2.5 − 4b²) = 1.99 | yes |
| E-03 | [100] χ0 about 6 × 10⁻⁴ emu/mol, 40 % | 5.9 × 10⁻⁴, 41 % | 1/690 − 1/1160 | yes |
| C-03 | magnon term 0.0008 µΩ cm; ρ 3.83; +18 % = 0.69; ratio about 900; gap 3.4 K | 0.00079; 3.832; 0.690; 869; 3.39 K | Table I, j∥[100], T = 2 K | yes |
| C-03 | MR about +6 % at 4 T | about +5 % read from Fig. 3c | figure read | corrected |
| D-01 | ΘD = 294 K | 294.1 | (12π⁴ × 5R / 5β)^(1/3) | yes |
| D-02 | gaps differ by 62 %, 75 % | 62 %, 75 % | 17.83/11, 19.22/11 | yes |
| D-04 | 23 J/(mol K), about 1.8 × 1.5R | 1.84 | 23/12.47 | yes |
| E-06 | Schottky peak 6.1 J/(mol K) near 220 K | 6.10 | three doublets | yes |
| E-06 | Fig. 4a difference +18 to −20 | mostly 6-19 over 180-285 K, near 0 at 290-296 K, about −20 only at the single 300 K point | own 600 dpi render | range reworded |

## 3. Quotations

All 32 claim texts were found in the paper's text (build_claims.py --paper). Other double-quoted strings in the scrutiny and synthesis files were matched mechanically; those not found are quotations from outside sources (checked under 1), "a = 4.271(0) Å" (printed with the lattice parameters in the figure and extraction, not in the running text), and the review's own wording ("fitted CEF parameters", "confirmation").

## 4. Consistency

claims.json was built from the registry and blocks. build_claims.py flagged only the trial lowering of E-04 described below, which was reverted. No other difference between blocks, synthesis table and claims.json.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-04 (Critical) | The paper says the CEF moment is "slightly less" than measured; "fully consistent" means the easy axis follows the ground doublet, unlike hard-axis Kondo ferromagnets | partly | answered with evidence: the axis is the separate claim E-05 (Supported); the values differ by 18 % and about sixfold, and the conclusion says "well described". χ0 cannot close the gap. A lowering to Major was tried and reverted, as a headline claim left Contradicted does not stand | — |
| C-03 (Critical) | Sec. III C only says "we have tried to explain"; Appendix A is qualitative | no | answered with evidence in the block: abstract and conclusion state the attribution without that hedge, and the fitted magnon term is far too small | — |
| E-02 (Major) | Levels agree with neutron data [7, 17] and with about 500 and 750 K from [41] | no | added to the block and synthesis; severity kept, since those values were not readable, no uncertainty is given and the fit misses M(B) | — |
| E-03 (Major) | Anisotropic mean field and χ0 subtraction are standard; the quoted set matches [001] at 390 K to 3 % | no | added to the block; severity kept, "quantitatively" still needs λx = −460 and unreported χ0 | — |
| E-06 (Major) | The two Cp curves scatter at high T and Fig. 5c may be an averaged difference; agreement is good at 100 K | partly | answered with evidence: the average difference over 180-285 K is near 10, not 5-6; no processing is described | — |
| D-02 (Major) | Sec. III D states the difference and explains it | no | answered in the block: the paper still concludes the gaps are close and confirm the spectrum | — |
| E-08 (was Major) | The paragraph after Eq. 7 says mixing reduces the moment from 2.14 µB, which is right; the p. 7 sentence is a wording slip | no | severity lowered to Minor | Sec. III E, paragraph after Eq. 7 ("from the expected 2.14 µB /Ce"). The shortfall against the data is already carried by E-04, so correcting this sentence changes no further conclusion |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Gap attributed to C-003 from a search summary | removed; C-003 corrected | group_D, citations.json, synthesis | D-02 | no |
| 2 | E-08 rated Major | Minor | group_E, synthesis | E-08 | no (severity only) |
| 3 | Fig. 4a minus range led with a single outlier | reworded with average and outlier | group_E, synthesis | E-06 | no |
| 4 | MR at 4 T given as +6 % | +5 % | group_C | C-03 | no |
| 5 | Defences from the paper not stated | added; also λx ≈ −70, χ0 effect | group_C, D, E, synthesis | C-03, D-02, E-02, E-03, E-04 | no |
| 6 | C-007 without authors; C-008 without identifier | added | citations.json, ref_17, 01_checklist | E-10, D-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (Böhm et al. 1988): not read; E-10 is Cannot Evaluate partly for this reason, and D-02 notes it was not reached. No Critical or Major finding rests on it.
