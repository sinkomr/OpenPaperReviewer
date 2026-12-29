# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources).

Each recorded quotation was matched mechanically against the arXiv text read (8 of 8 found). `verify_citations.py` reported 1 match and 7 year mismatches, all preprint year against publication year. The published records were then confirmed on Crossref. Crossref lists a publisher correction for C-003 and for C-006; neither correction was read, and the values used are from the arXiv versions. Ref. [52] is a private communication; no finding relies on its content.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, Eq. (S7) on resonance at 4.8 and 1.5 MHz | \|r\| ≈ 0.31 | 0.314 | Eq. (S7) and direct Gaussian convolution of Eq. (S6); analytic check −1 + Γ√(π/2)/σ·erfcx, Γ = 4g1²/κb. Sign convention: \|r\| = 1 far off resonance, so the plotted minimum is a modulus | yes |
| B-03, zero of the dip | g1 6.3 MHz, or σ 0.86 MHz | 6.30, 0.861 | root of Re r(0) | yes |
| B-03, plotted minimum, Fig. 2b (400 dpi) | about 0 | curve about 0.01, data 0.04 | crop | yes |
| B-05, Fig. S8 against Fig. 2a | 10 against about 23 MHz at 0.11 | 23 | 42.5 MHz × 0.11/0.20; design 13 GHz × 0.11 × 0.18 × 0.21/2 = 27 MHz | yes |
| C-05, parity formula on simulated data | 1.4 to 2.7 times | 1.4 to 2.7 (n0 fixed or free, 16 ns to 1.6 µs); 1.1 to 2.6 over other windows | own matrix-exponential rate equations | yes, window dependent |
| C-05, population tail (new) | κa 0.144 MHz fits Fig. 3c | n̄(1.6 µs) = 0.147, against 0.33 for 0.051 MHz; data about 0.1 | same code | changes the reading |
| C-08, data against 4g2²/κb (Fig. 4b, 500 dpi) | 20 to 45 % below | 15 to 46 % below from cos² 0.02 to 0.06; agreement at cos² ≤ 0.008 | 4 × 18.2²/85 = 15.6 MHz per unit cos² | corrected |
| D-04, dephasing scaling | 58 against 7.6 | 58, 7.6 | 2.69/0.0464; (0.243/0.088)² | yes |
| A-01, static Kerr | 246 kHz | 247 kHz | EJφa⁴/2h, EJ = 0.47 GHz | yes |
| A-06, at the working point | 2 MHz; 0.57 MHz | 1.97; 0.575 | 0.48 × 4.1; 4 × (18.2 × 0.192)²/85 | yes |
| E-01, Réglade rate | about 0.9 MHz | 0.90 | 4 × 0.763²/2.6 | yes |
| D-03, D-02, Fig. S12 at 3.5 and 4.6 GHz | 1.5, 2.2 Ω; ratio about 560 | consistent | 300 dpi page | yes |
| D-02, Eq. (S16) prefactor | 16κb | 16κb | substitute Eq. (S15) and g2 = EJφa²φb/4ħ | yes |

## 3. Quotations

All 38 claim texts were matched against the paper's text by `build_claims.py`: 35 exact, 2 on words only (B-03, D-01), 1 not found (C-04). B-03 and D-01 differ only in how symbols extract; C-04 reads "twophoton" in the extracted text where the line breaks. All three agree with the rendered pages.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks, and Appendix A was regenerated from the blocks. The citation-verification line said `partial` while every source in the table was confirmed; corrected.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The paper itself notes second-order detuning and environment-induced loss and dephasing | partly | answered with evidence; Major kept | p. 3, p. 5; the abstract carries no such limit |
| A-05 | The paper itself says the noise dephases the memory and needs a better bias setup | no | severity lowered to Minor | p. 5 (κφ from σJ) and Conclusion: the limitation is stated; the two-photon loss was observed with the noise present |
| A-06 | The dissipation was in fact not inhibited | no | severity lowered to Minor | Fig. 3b-c; p. 5 and Conclusion state the coherence cost. Only the criterion and attribution need correcting |
| B-03 | σJ is measured independently and nothing depends on the fitted g1c | partly | severity lowered to Minor | Sec. III C, p. 3 design estimate, Fig. 2a, c-e: the swaps and the noise value stand |
| B-05 | No conclusion uses Fig. S8 | partly | severity lowered to Minor | Fig. 2a and Sec. VIII B give the splitting and g2max without it |
| C-05 | The population tail agrees with the quoted κa | no | answered with evidence; verdict and Major kept, magnitude claim qualified | Fig. 3c supports the value at one flux only; Fig. 4b, Table S3 and Re Z still rest on an undescribed or invalid fit |
| C-08 | The statement is limited to κb ≫ 8\|α\|g2, where the points agree | no | severity lowered to Minor | p. 5 (regime, and two-mode model used outside it): no conclusion rests on the simple formula at large coupling |
| D-01 | Fig. 3c shows extra loss; Fig. S12 circuit model gives an impedance of the inferred order | no | verdict lowered to Partially Supported; Major kept | Fig. 3c, Fig. S12: a plausible cause, not isolated |
| D-04 | The paper says the model overestimates at large EJ and claims only "can be explained" | partly | none | — (the Conclusion still names the spurious resonance as the limit at large swap rates) |
| D-07 | Wigner fits with K = 3 kHz reproduce frames at higher flux | no | answered in the block; none | — (no bound is derived from them) |
| E-01 | "Single-photon loss rate" may mean the fast engineered 1-to-1 channel | no | answered with evidence; Major kept | Fig. 2a shows strong coupling; no rate or benchmark is given |
| E-04 | The claim is a "route", and the Conclusion states the fixes needed | partly | Major kept, confidence Medium | Conclusion; the introduction's "modest improvements in radiofrequency filtering" (p. 1) is not supported |

Contradicted verdicts that were also tested:

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | "Away from any resonant process" means no swap condition | no | verdict lowered to Partially Supported | p. 3: the bias matches no swap |
| C-03 | "Collapsing toward ... within about 50 ns" describes the fast initial drop | no | verdict lowered to Partially Supported, confidence Medium | Fig. 3b-c: fast collapse on a 0.1 µs scale |
| D-02 | A circuit model of the fabricated chip gives about 1.8 Ω | partly | verdict lowered to Partially Supported, confidence Medium | Fig. S12 (5 segments) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-05 did not test the overestimate against the paper's population data | added the Fig. 3c check and limited the magnitude statement | group_C, methods, synthesis | C-05, C-07, D-01 | no |
| 2 | C-08 did not address the regime stated by the paper | regime added; range 15 to 45 %; Major to Minor | group_C, synthesis | C-08 | no |
| 3 | B-03, B-05, A-05, A-06 rated above the rubric's test | Major to Minor | group_A, group_B, synthesis | these four | no |
| 4 | C-02, C-03, D-01, D-02 verdicts stronger than the evidence | lowered to Partially Supported | group_C, group_D, synthesis | these four | yes |
| 5 | E-01 said no engineered one-photon loss was shown, without weighing Fig. 2a | reworded | group_E, synthesis | E-01 | no |
| 6 | E-04 confidence High for a judgement call | Medium | group_E, synthesis | E-04 | no |
| 7 | Publisher corrections of two sources not noted; verification line `partial` | noted; line set to `all` | citations.json, ref_50, ref_X1, synthesis, run.json | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Sources were read as arXiv versions, not as published.
