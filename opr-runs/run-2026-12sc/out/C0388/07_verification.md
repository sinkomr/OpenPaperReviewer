# Verification log

Done in a fresh context: yes
Web access: yes

Verification was done by a separate agent that had the phase files and the review's output, not the reasoning that produced them.

## 1. Sources

No source has the result error or could not open.

Valid: C-001, C-002, C-003 (3 sources). All three records match (record lookup on their DOIs). C-001 and C-002 quotations were found in the cached arXiv copies (C-001 up to spacing of symbols). C-003 was re-read as the OpenAlex abstract in this phase. C-002 carries the Major finding on C-06; its statement that the instrumental contribution must be measured is in the source. C-001 carries B-03 (dressed-mode linewidth 2 Im of the complex frequency, equal to the cavity linewidth where the root is real).

## 2. Numbers

Recomputed independently with new code from the PDF (vector paths of pages 4 and 18) and from Eqs. 3, 7 and 10.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01 | std 23.17 and 0.297 MHz | 23.18, 0.297 | 500 and 100 circle centres of Fig. 3a,b | yes |
| C-04 | Allan ratio 109 to 32; std ratio 78 | 109 to 32; 78 | overlapping estimator on the same points | yes |
| C-05 | 0.196 MHz near 10 s | 0.196 at m = 50 (10.7 s); 0.194 at m = 47 | same | yes |
| C-07 | 66% of variance in 1.45-1.95 Hz; band Allan 23.9, 9.2, 1.2, 6.7, 2.9 | 65.6%; 23.9, 9.2, 1.2, 6.7, 2.9 | FFT band filter | yes |
| C-03 | autocorrelation -0.28 (lag 1), +0.70 (lag 3) | -0.28, 0.70 | same series | yes |
| C-10 | total equals linear sum; locked 2.1 s: 0.115, 0.114, 0.070 | 0.115, 0.115, 0.070 | curve vertices; white term 0.01/sqrt(tau) or 0.1/sqrt(tau) | yes |
| C-10 | unlocked 13 s: 6.98, 6.95, 5.13 | 6.86, 6.86, 5.05 | same | no, corrected |
| C-10 refit | 53, 29, 88-fold; white unconstrained | 60, 26, 103-fold; white 33-fold | least squares on log deviation, variances added, f0 free | partly; now given as ranges |
| C-08 | 5.3 s: 2.69, 1.14, 0.85; 30 s: 5.08, 2.70, 0.15 | 2.65, 1.13, 0.85; 5.02, 2.68, 0.15 | curve vertices | small differences, corrected |
| C-08 | mean slope 0.32 | 0.32 | log(7.7/3.4)/log(30/2.3) | yes |
| D-01 | sensitivity 0.096-0.102 (7.6 MHz), 0.064-0.078 (15 MHz); 2.2 MHz | 0.096-0.102; 0.064-0.079; 2.2 MHz | numerical derivative of Eq. 9 with drive fixed by Eq. 7; unlocked series mapped through it. Also stable (0.05-0.10) for a pump detuning of -33 to -90 MHz | yes |
| D-02 | T = 0.048, 0.45, 7.7 | 0.048, 0.45, 7.7 | linearized Eq. 10 | yes |
| D-03 | high-frequency limit 3.1 | 3.11 | derivative of Eq. 9 at fixed n | yes |
| C-11 | ratio 11.5 | 11.46 | 0.848/0.074 | yes |
| D-07 | 0.006 | 0.0059 | 0.0065/1.1 | yes |
| A-02 | g/Delta = 0.10 | 0.105 | (24.1 kHz/200 MHz)^(1/4) | yes |

## 3. Quotations

All 28 claim texts were matched mechanically against the paper's text: 28 exact. The SM Sec. VIII linewidth statement (about 15 MHz, "unperturbed") and the Sec. IV "likely" were read in the paper. The Eq. 8 and Eq. 14 typographical points were checked against page renders.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and `claims.json` after rebuilding.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | The 15 MHz of SM Sec. VIII still contains motion broadening, so 7.6 MHz is the true width | yes, as alternative (a); the paper does not argue it | none | — |
| C-05 | The locked curve has a flat region, and a variance fit makes 1/f largest at 1-2 s | yes | none (headline, Partially Supported, Major) | — |
| C-06 | Sec. IV says only "likely" | yes; Sec. V and the conclusion drop the hedge | none | — |
| C-07 | "Phase noise" means any phase-like 1/tau term, including periodic frequency modulation | partly; the name attributes a mechanism the data do not show | wording on the fit method corrected | — |
| C-08 | "Flicker-noise floor" means the locked floor, which phase and Brownian terms do exceed | now yes | answered with evidence: Brownian is below the unlocked 1/f term above about 1 s | — |
| C-09 | The total never sits at the pink level because other terms add to it | yes: the pink term is the largest, not overwhelmed | none | — |
| C-10 | With variances added, each component is still reduced by one to two orders | the refit itself shows this | severity lowered Major to Minor; confidence High to Medium | Fig. 3c: total falls 30 to 110-fold at every tau without any fit; the sentence in the Fig. 13 caption survives a corrected fit for the terms the fit constrains |
| D-01 | Only qualitative reproduction is claimed | yes; the sevenfold gap bears on how far the model accounts for the data | none | — |
| D-03 | The text says "predicted" | yes; the prediction rests on a formula outside its range | none | — |
| D-04 | The loop does not act above kappa (D-02), so sensitivity is not cancelled | yes, narrower statement given | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-10 rated Major although a corrected fit keeps its statement | Severity Minor, confidence Medium; I-1 retitled and rewritten; Minor list entry added | group_C.md, 06_synthesis.md, claims.json | C-10 | no (severity only) |
| 2 | Refit factors depend on the fitting choices | Given as ranges | group_C.md, 06_synthesis.md | C-10 | no |
| 3 | Curve values at 5.3, 13 and 30 s slightly off | Replaced with recomputed values | group_C.md | C-08, C-09, C-10 | no |
| 4 | Fast-trace fits described as magnitude-only; SM Sec. VIII and Fig. 8 use a complex response | Sentence rewritten | group_C.md, 06_synthesis.md, 00_extraction.md | C-07 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-003 was read as an abstract only; it supports only the remark that an optical analogue exists.
