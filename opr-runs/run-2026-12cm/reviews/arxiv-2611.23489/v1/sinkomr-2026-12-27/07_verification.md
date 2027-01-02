# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

The record lookup (`verify_citations.py`) matched all 12 entries. No source was found in error and none could not be opened at the level recorded.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-012 (12 sources).

Quotations and statements re-checked in this phase: C-001, C-002, C-006 and C-008 against the local full texts; C-004, C-007 and C-011 against the OpenAlex abstracts. C-012 (reference [16] of the paper) was opened as an abstract in this phase because the Contradicted verdict E-02 concerns a value the paper attributes to [15, 16]. C-003, C-005, C-009 and C-010 carry no Major or Contradicted finding; their recorded quotations were compared with the statements attached to them, not reopened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05 total capacitance | 70–83 pF | 70–82.5 pF | 28 to 33 fF/µm² × 2500 µm² | yes |
| D-05 window | 3 pF | 3.0 pF | (32.1 − 30.9) fF/µm² × 2500 µm² | yes |
| D-05 read energy | about 10 pJ, 26 times | 9.75 pJ, 26 | ½ × 78 pF × 0.25 V²; 9.75/0.375 | yes |
| D-06 switched charge and energy | 0.83 nC, 1.2 nJ | 0.825 nC, 1.24 nJ | 0.33 C/m² × 2.5×10⁻⁹ m²; × 1.5 V | yes |
| D-06 scaled literature value | about 12 nJ | 12.5 nJ | 200 nJ × 2500/40000 (different voltage and polarization) | yes |
| D-08 efficiency ratio | 300–500 | 280–548 | 308.5/1.1; 603/1.1 | no, corrected |
| A-09 ratio | 1.43 | 1.43 | 23.6/16.5 | yes |
| A-05 time reduction | 78 % | about 78 % | 1 − 2.2 µs/10 µs (read from Fig. 4b) | yes |
| B-02 change per branch | 7 % and 18 % | 6.8 % and 18 % | 9.4/8.8; 10.4/8.8 | yes |
| B-01 last retention point | 6×10⁴ s | 6.5×10⁴ s | 1.8 decades above 10³ s | yes |
| C-03 window fraction | about 4 % | 3.8 % | 1.2/31.5 | yes |
| C-06 increases | 8.5/19.3, 23.6/24.0, 36.5/13.2, 30.6/11.9 | same | bar labels of Fig. 8b | yes |
| C-01, C-02 4×8 error | about 1 % | 0.7 % | Table I; 24.3 − 23.6 in Fig. 8b | no, corrected |
| A-07 | 98.6 % | 98.6 % | 1 − 0.059/4.13 | yes |
| Topic 2 uncertainty of σ | about 24 % | 23.6 % | 1/√18 | yes |

Figures looked at again: Fig. 4, Figs. 5 and 6, Fig. 7, Fig. 8, Fig. 9 and Table I.

## 3. Quotations

All 45 claim texts were matched against the text layer: 40 exact, 3 as words only (C-08, D-07, E-02), 2 not found (C-03, E-03). C-03 differs only by a line-break hyphen ("compute in- memory") on p. 1. E-03 is in Table I, which is an image; it was read there and is verbatim, as is E-02. C-08 and D-07 are in the text on pp. 11–13 with the symbols differently encoded.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. Verdict, severity and confidence agree with the synthesis table after the corrections below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | Fig. 9b shows linearity rising on cooling at fixed 4 K wake-up | no | severity lowered to Minor | Fig. 9b, linearity panel (p. 12): about 99.3 % at 300 K, about 100 % at 4 K. The headline linearity of 1 is a 4 K value and "improved linearity" in the Conclusions stands |
| A-05 | The value is read where the arrow is drawn; [9] gives details | yes, block A-05 | none | — |
| B-02 | No polarization is lost, so degradation is below 8 %; the caption states 2 V | partly | answered with evidence | — |
| B-03 | Fig. 7b shows stable levels | yes, only to 10^6 | none | — |
| B-07 | The caption says no significant degradation; the linearity score falls about 1 point | partly | severity lowered to Minor | Fig. 7 caption ("linearity is influenced") and Fig. 8b linearity panel. Fatigue mitigation relative to 300 K stands |
| B-08 | 4 K after cycling still beats 300 K fresh | yes, I-3 | answered with evidence (also the unequal switched charge) | — |
| C-01 | p. 10 says Monte Carlo; Table I says 2×3-bit | partly | answered with evidence: abstract and Conclusions omit both | — |
| C-02 | The title's 3-bit refers to the capacitors, which is true | partly | answered: input is 2-bit and the value simulated and fresh | — |
| C-03 | The same group measured linear C–P in [10] | yes | none: other devices, anneal and temperature | — |
| C-06 | 300 K wide configurations have less room to rise | yes | none | — |
| D-01, D-02 | p. 13 and the Fig. 9 caption name test vectors and report class results | partly | answered: abstract and Conclusions omit it | — |
| D-03 | Fig. 7d error bars show the spread | yes | answered: no visible narrowing | — |
| D-05 | Only the state-dependent ΔC matters | yes | none: the source charges the whole capacitance | — |
| D-06 | The integral is per µm² | partly | answered: noted as the likely slip; the stated value is per cell | — |
| D-08 | Digital entries are not like for like; static leakage is very low | partly | answered with evidence | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-03 ignored the Fig. 9b temperature series at fixed wake-up | Statement narrowed; Major to Minor; I-6 moved to Section 4 | group_A, synthesis | A-03 | no |
| 2 | B-07 rated Major although the caption states the limitation | Major to Minor; moved from I-3 to Section 4 | group_B, synthesis | B-07 | no |
| 3 | 4×8 fresh error given as about 1 % and "at the limit" of below 1 % | 0.7 % (Table I); after cycling 24.3 % | groups B, C, synthesis | B-03, B-08, C-01, C-02 | no |
| 4 | Efficiency ratio 300–500 | 280–550, with a like-for-like caveat | group_D, synthesis | D-08 | no |
| 5 | 4 K against 300 K endurance treated as a clean control | Unequal switched charge at 2 V noted | group_B, methods, synthesis | B-08 | no |
| 6 | B-02 did not separate loss from change | Reworded | group_B | B-02 | no |
| 7 | D-03 said Fig. 7d error bars could not be compared; D-06 missed the likely cause | Reworded and added | group_D | D-03, D-06 | no |
| 8 | E-02 had not opened [16] | Abstract opened and added as C-012 | group_E, citations, synthesis | E-02 | no |
| 9 | "simulations quoted without saying so" covered energy and ignored that the body says Monte Carlo | Limited to computing results and the abstract | synthesis | — | no |
| 10 | A cosmetic mislabel was missed (switching time cited as Fig. 4d) | Added | synthesis | — | no |
| 11 | Limits said [3] was opened | Removed | synthesis | — | no |
| 12 | Citation verification recorded as partial | all | synthesis, run.json | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several were read only as abstracts (Appendix C of the synthesis).
