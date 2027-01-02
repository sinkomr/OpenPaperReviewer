# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Giachero et al., J. Low Temp. Phys. 215, 152 (2024), read as arXiv:2403.11354v4 | full_text | error | other: the review used the literature value of about 3 mA for 10 nm films, while the source reports a measured I* of 2.1 mA for the devices that needed −31 to −35 dBm | patched; D-07 comparison redone |

Valid: C-001, C-002, C-004 to C-014 (13 sources). Records of 13 of the 14 entries matched on lookup (C-004 carries a correction notice); the arXiv lookup for C-010 was rate-limited and its title and first author were checked on the PDF. The lookup was run with a copy of the script whose User-Agent names no project or person; the skill was not modified. Quotations were matched against the source texts; C-006 was opened on PMC (the publisher page returned 503), C-013 and C-014 on their arXiv abstract pages.

## 2. Numbers

Plot values for Fig. 5(c,d) were read from the vector paths of the PDF; the unsmoothed Fig. 5(d) trace from its embedded image mask.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03 smoothed ΔSNR at 5.489 GHz | 6.45 ± 0.1 dB | 6.47 dB | vector path | yes; updated |
| E-03 unsmoothed ΔSNR near 5.49 GHz | 5.5–7.4 dB | 4.7–7.5 dB | image mask within a few MHz | no; corrected |
| E-03 N_add from swept value | 2.0 photons | 1.96 | 13.0/10^0.647 − 0.503 − 12.50/26.6 | yes |
| E-03 N_add from band means | 2.1 | 2.10 | 13.0/10^0.613 − 0.503 − 12.50/22.1 | yes |
| E-03 Eq. (13) as printed | 1.29 | 1.28 | 2.2 − 0.503 − 12.50/30.2 | yes |
| E-01 band mean ΔSNR | 6.1 dB | 6.13 dB | mean of the path, 4.56–6.18 GHz | yes |
| D-01 band mean true gain, peak | 13.4, 14.4 dB | 13.44, 14.51 dB | same method | yes |
| D-02 on–off minus true gain | 14 to 19 dB | 13.7 to 19.7 dB | difference of the two paths | upper end corrected |
| D-03 rms difference | 0.4 dB | 0.37 dB | same method | yes |
| Distributed-loss noise (F-05) | 1.30; 0.5 lossless | 1.30; 0.48 | uniform gain and loss, cold bath, G = 14.8 dB, loss 16.8 and 0 dB | yes |
| C-03, C-06, C-05 Bloch | 8.72; 10.97; 8.18 and 11.09 GHz | 8.72; 10.95; 8.18 and 11.08–11.12 GHz | ABCD supercell, Table I, L(220 µA)/L(0) = 1.023 | 10.97 corrected |
| F-03 apparent β | about 1.3 | about 1.5 | local β = 1 law integrated along 16.81 dB of loss, fit over −131 to −81 dBm | no; corrected, conclusion unchanged |
| D-07 I*² scaling | about 6 dB | about 3 dB | 20 log10(2.1/1.514) = 2.8 dB | no; corrected |
| G-02 margins | 26–29; 16–22 dB | 26–29; 16–22 dB | Pp − 6 dB − G | yes; on–off case (11–13 dB) stated |
| F-02 gap | 20–30 % | TWPA 19–28 % higher | 1.38/1.16, 1.38/1.08 | wording corrected |
| C-04 finger inductances | 356, 118 pH | 354, 117 pH | χf = 0.657 | corrected |
| E-02 calibration | 101.4, 101.1 dB, 2.9e-3, 45 mK | same | App. I | yes |

## 3. Quotations

All 43 claim texts were matched mechanically against the paper's text: 35 exact, 2 as words only (B-02, D-07), 6 not matched (B-05, C-05, C-07, F-02, H-01, H-05) because of hyphenation, subscripts and powers of ten; those were read by hand and agree. None belongs to a Critical or Major finding. Page locations were wrong for D-02, D-03, D-04 (p. 7, not 8) and D-05 (p. 6, not 7).

## 4. Consistency

No claim differed in verdict, severity or confidence between its block, the synthesis table and `claims.json`. `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-03 (Major) | The value is stated at the qubit frequency; the calibrated measurement (7.7 dB) and Fig. 5(e) (7.5 dB) agree there; the sweep is used only for the band mean, is computed differently, and unsmoothed reaches 7.5 dB nearby | partly; added to the block | answered with evidence; verdict and severity kept | — |

The reply establishes the value at 5.489 GHz, which the review already grants. It does not show that the value is typical of the neighbourhood of 5.5 GHz, and the paper does not reconcile the two measurements. Because the sweep and the calibrated measurement take the variance differently, the figure of about 2 photons is now stated as conditional on their being comparable. Re-rated on the rubric's tests alone, the severity is Major: the headline value survives in a narrower form.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-07 used a literature I* (3 mA) for the measured devices of [32] (2.1 mA) | scaling redone (about 3 dB); rough length and bias scaling added | group_D, ref_32, citations.json, synthesis | D-07 | no |
| 2 | E-03 said the swept SNR "at the same frequency" implied 2 photons; the value is a 200 MHz average and the unsmoothed scatter reaches 7.5 dB | reworded; scatter corrected; estimator difference and authors' reply added | group_E, extraction, methods, synthesis | E-03 | no |
| 3 | D-02 upper end of the gain gap | 19.7 dB | group_D, synthesis | D-02 | no |
| 4 | F-03 apparent β | 1.5 | group_F | F-03 | no |
| 5 | F-02 percentage stated on the wrong base and rounded up | TWPA value 19–28 % higher | group_F, synthesis | F-02 | no |
| 6 | G-02 did not give the on–off case | about 11–13 dB | group_G, synthesis | G-02 | no |
| 7 | C-04 and C-06 numbers | 354 and 117 pH; 10.95 GHz | group_C, methods | C-04, C-05, C-06 | no |
| 8 | Four page locations | corrected | registry, claims.json, group_D | D-02 to D-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the figure marked as an error.

Noted for a human reader, not changed: the verdicts of F-04 and G-02 (both Minor) are judgement calls, since the paper words F-04 as "consistent with" and labels the G-02 estimate as lossless.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The correction notice to [33] was not read; the novelty search behind H-03 was not repeated in this phase.
