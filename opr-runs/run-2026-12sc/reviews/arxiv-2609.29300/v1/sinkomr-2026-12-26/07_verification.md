# Verification log

Done in a fresh context: yes
Web access: yes (nvlpubs.nist.gov, frontiersin.org and the Chalmers repository are refused by the session network)

## 1. Sources

No source was found to be misattributed, nonexistent or cited for something it does not say.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | NIST SP 800-90B | metadata | could not open | none | stays unverified; no finding rests on it |

Valid: C-001 to C-013 (13 sources). Record lookup: all match; the one mismatch (C-012, year 2018 for the arXiv identifier against 2019 for the journal) is resolved by the journal DOI, which matches. Quotations of C-001 to C-003, C-005 to C-009 and C-012 were matched against the downloaded texts; those of C-004, C-010, C-011 and C-013 against the index-record abstracts. The quotations of C-007 and C-013 did not support the statement attached to them (C-007, a capacitance) or said nothing about the source's subject (C-013), and were replaced with passages that do.

## 2. Numbers

All recomputed independently.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 | EJ/kB = 16,100 K | 16,020 K | ħIc/2ekB, Ic = 0.672 mA | no, corrected |
| B-01, I-2 | P = 0.5 at 0.671 mA (100 mK), 0.668 mA (700 mK) | 0.6710, 0.6682 | Eq. (2), tp = 0.5 ms, C = 0.1–10 pF | yes |
| I-2 | 10–90% width 0.1–0.4 µA | 0.12–0.44 | same | yes |
| I-2 | sweep standard deviation 0.06–0.2 µA | 0.055–0.206 | 0.168 A/s ramp | yes |
| B-06 | shift 2.8 µA against 75 µA (summary said 76) | 2.8; 75.2 | Table I, 1 kHz | summary corrected |
| Appendix C | excess noise cannot produce escape at half of Ic | it can, at 510–580 K (0.351 mA) and 700–800 K (0.276 mA), with widths of 32–45 µA | invert Eq. (2) for T | no, corrected |
| B-04, I-2 | pulsed width about 10–20 µA or 20 µA | 10–90% about 8 µA in Fig. 3(a) (3–97% about 20 µA) | pixel positions at P = 0.1, 0.9 | no, corrected |
| B-02 | histogram FWHM about 35 µA, peak 0.643 mA | 55 px at 1560 px/mA = 35 µA; 0.642 | Fig. 1(b) | yes |
| B-09 | pulses about 0.68 mA, 57.5 mV | 0.675 mA, 57.6 mV | Fig. 3(b) axis ticks | yes |
| B-09 | 25–32 mV | 25.3–32.1 mV | I × 91.5 Ω | yes |
| C-01 | H = 0.9981, Hmin = 0.9271; repeat probability 0.677; conditional entropy 0.923; Markov min-entropy 0.56 | 0.99806, 0.92714, 0.6774, 0.9232, 0.562 | P(1) = 0.5259, ρ = 0.3195 | yes |
| D-08 | 247.5 bits; 243; 288 | 247.5; 242.9; 287.7 | 512 × per-bit values | yes; wording "at most … even if independent" corrected |
| D-01 | hashed counter passes five tests on three 10^6-bit sequences | all 15 P-values between 0.09 and 0.96 | own implementation, counter blocks of 512 bits | yes |
| D-06 | 0.73 against 0.008; 0.86 against 0.26 | 0.729, 0.0078; 0.857, 0.258 | (1−q)^3 and binomial tail | yes |
| A-01 | factor 217 | 217.5 | 0.672 / 0.00309 | yes |
| C-06 | RC about 10 ps; 4 µF | 8.5 ps; 4.4 µF | | yes |
| F-04 | 6 to 20 nJ | 5.6, 19.6 nJ | V I tp | yes |
| Section 4 | two 0.5 kHz records exceed 2 h | all seven exceed 3,600,000 bits | Table II | no, corrected |

## 3. Quotations

All 45 claim texts were compared with the paper's text: 37 exact, one as words only (C-03), seven not matched by program (A-01, A-04, B-05, B-09, E-03, E-08, F-06). All eight were checked by hand in the layout text and are verbatim; the mismatches come from subscripts, line breaks, columns and a page break.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The synthesis table was updated for every change below; the program reports no difference.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The device is still far off design with the right factor. | no | headline flag removed; severity Major to Minor | Sec. II A, p. 2 gives Ic and the predicted 3.09 µA; a 217-fold deviation leaves the stress-test argument as it was |
| E-01 | The abstract claims the assumption "does not always hold"; one example shows that. | no | verdict Unsupported to Partially Supported; severity Critical to Major | Abstract and Sec. II: one off-design junction gives switching bits with appreciable entropy |
| E-03, E-05 | One bad device working makes screening less necessary. | yes | none | — |
| E-04 | A good junction with the same C and R would show the same correlation. | no | verdict Contradicted to Unsupported; severity stays Critical | Sec. III, p. 5 to 6: the reply is stated; it is untested, and no optimized junction was measured |
| B-01 | Excess noise could broaden and lower the escape current. | partly | answered with evidence (width would be about 35 µA, observed 8) | — |
| B-02 | Noise broadens the sweep distribution. | yes | none | — |
| B-03 | "No drift" refers to the sweep measurement. | partly | answered: repeated for the raw records on p. 4; hysteresis argument dropped | — |
| B-06 | The temperature shift follows Ic(T) of aluminium. | partly | answered with evidence; the relative shift does match an assumed Tc of 1.2 K, but level and widths do not | — |
| B-07 | Table I shows tuning; the paper states two outliers. | yes | none (headline rule keeps Major) | — |
| B-08 | The paper itself reports ρ(1) and hashes the bits. | no | severity Major to Minor | Sec. II B, p. 4; the entropy consequence is carried by C-01 |
| B-09 | Fig. 3(b) shows two clearly separated levels. | yes | none | — |
| C-01 | The values are single-bit by definition and ρ(1) is reported. | yes: the conclusions treat them as the source entropy | none | — |
| C-05, C-06, C-07 | Correlations are small at high temperature; a circuit RC could be slow. | partly | circuit RC added to C-06; it is not the junction RC claimed | — |
| D-01 | The hash only concentrates entropy. | yes | none | — |
| D-04 | The text says all sequences passed all applicable tests. | partly | block reworded; headline rule keeps Major | — |
| D-05, D-06, D-07 | The study is called proof-of-principle (Sec. III, IV G). | yes: the abstract's claims go beyond that | none | — |
| D-08 | Most conditions have ample margin. | yes; 500 mK, 1 kHz does not by the paper's own Hmin | wording corrected | — |
| F-01, F-03 | The 2014 work is an unpublished preprint. | yes | none; priority and architecture statements remain unsupported | — |
| F-02 | Framing only; SFQ circuits are sensitive to parameters. | no | severity Major to Minor | Sec. I, p. 1, with [10]; no result depends on it |
| F-04 | The element is one junction and static power is zero with bias off. | partly | verdict Unsupported to Partially Supported; severity stays Major | Table IV: "Single JJ with pulse bias/readout circuit"; Sec. IV H |
| F-05 | The Discussion presents GHz rates as future engineering. | partly | none: the Introduction states it as achieved | — |
| F-06 | QEC needs are not quantified. | yes, with the paper's own "microsecond-level" requirement (Sec. I) | answered with evidence | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Defence-pass changes of section 5 | verdicts, severities, issues and tables updated | registry, group files A, B, E, F, synthesis, claims.json | A-01, B-08, E-01, E-04, F-02, F-04 | yes: E-01, E-04, F-04 |
| 2 | EJ/kB and a 76 µA figure | 16,000 K; 75 µA | group B | B-01, B-06 | no |
| 3 | Pulsed transition width overstated | about 8 µA (10–90%) | group B, synthesis, claims.json | B-01, B-04 | no |
| 4 | Statement that noise cannot produce escape at half Ic | replaced by the computed noise temperature and width | group B, synthesis | B-01 | no |
| 5 | Ic(T) not weighed against the temperature shift | added | group B, synthesis | B-06 | no |
| 6 | "Two" 0.5 kHz records too long | all seven | synthesis | none | no |
| 7 | D-08 bound stated too strongly | stated at the paper's own Hmin | group D, synthesis | D-08 | no |
| 8 | Cooling power quoted only at 20 mK | 100 mK value added | group F | F-04 | no |
| 9 | Reference record count did not match the list | count removed | phase 1, synthesis | none | no |
| 10 | Two citation quotations (C-007, C-013); C-012 identifier; C-013 use list | replaced | citations.json, group C | C-06 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (NIST SP 800-90B), named in checklist item P-12 as the usual standard; no finding rests on it. SP 800-22 (C-013) was read as front matter only; sample-size guidance attributed to it is recollection and is marked so.
