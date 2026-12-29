# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Price, arXiv:1607.03579 | full_text | error | misattributed | year "2018" alone replaced by "2016 (v2 2018)"; no argument depends on it |
| C-007 | Vaskuri et al. 2025 | metadata | could not open | — | stays unverified; E-06 does not rest on it |

Valid: C-001, C-002, C-003, C-005, C-006 (5 sources). Their quotations were matched against the text of the copies read in this run, and C-001 was re-read at the passages E-04, E-05 and E-06 use. The record check reports a first-author and year mismatch for C-002: the arXiv record is the 2025 posting of the 2024 SPIE paper and lists the author with a nickname; not an error.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 leakage | -9.5, -14, -46, -20 dB; -60 dBc | -9.54, -13.98, -46.06, -20.8, -60.2 | direct FFT, down-conversion and 1024-frame average, and \|d/(p+d)\| | yes |
| B-05 SNR penalty | 0 to 3.9 dB, mean 1.1 | 0 to 3.92 dB; loss of mean power 1.11 (mean of dB values 1.26) | -20 log10 sinc(d) over d in ±0.5 | yes |
| D-02 loopback comb | 9 to 19 partners; median -42, max -36 dB | 19 partners; median -41.7 to -41.9, max -35.3 to -35.4 | 1000 tones, 510 kHz, snapped, 200 start frequencies | partners and maximum corrected |
| E-04 sensitivity, ch3 | 75-92, 66, 30, 7 % | 75-92, 60, 29, 8 % | histogram bins, uniform within a bin, 272 channels | corrected |
| E-04 ch4 spectral fall | not stated | about 4-5 dB, 10 to 100-200 Hz | pixel medians and quartiles of Fig. 8 red and blue traces | new |
| F-03 sharing | 63 %; 0.2 % and 2 % | 63.2 %; 0.1 % and 1.0 % (1060 tones over 2048 bins) | 1-(1023/1024)^n | near-pair values corrected |
| F-05 | -74.2 dBc, 13.3 dB | 74.2, 13.3 | 216.5-142.3; 142.3-129 | yes |
| D-03 offset | 1-2.5 dB, 2-30 Hz | about 1.5-2.5 dB, 2-244 Hz | lower envelopes of red and green pixels in Fig. 6 | frequency range corrected |
| E-06 linewidths | 40-145 kHz | 39-145 kHz | f0/Qr from C-001 Table 1 | yes |
| C-02 | 20 mW per tone | 20.0 | 82 W / 4096 | yes |
| C-05 | 16 MB/s is 4096 tones | 16.0 MB/s | 4096 x 488.28 x 8 B | yes |
| E-01 | 1.9 octaves | 1.88 | log2(1089.5/295.3) | yes |

## 3. Quotations

All 35 claim texts were matched against the paper's text: 33 exact. D-04 (hyphenation at a line break) and E-06 (superscript reference numbers) were checked by hand and are verbatim. The paper passages quoted in the text added in this phase were checked by hand.

## 4. Consistency

`claims.json` was built from the registry and the verdict blocks. The synthesis table was updated to match the changes below; no other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-04 | On ch4 the on-resonance spectra fall where the off-resonance spectra are flat, which scaled readout noise cannot do | only as a "hint" | verdict Unsupported to Partially Supported; severity Critical to Major; confidence High to Medium | Fig. 8, lower left (Sec. 5.2): detector noise dominates near 10 Hz on the 22 ch4 channels, so a narrower form of the headline stands; it does not reach the "majority of channels" |
| E-05 | The paper discloses the different metric and calls the results preliminary | partly | severity lowered to Minor; "blocked by E-04" removed | Sec. 5.2 ("Unlike ... Sinclair et al.") and Sec. 6, which does not repeat the Gen1 match: no conclusion changes |
| B-01 | Sec. 5.3 names equal offsets as a concern; Sec. 3.3 says suppression is not perfect; Fig. 9b shows nearest channels at the reference | no | answered with evidence; severity stays Major | Sec. 6 ignores the caveat; Fig. 9b fits the stated receiver only at zero offset or after PCA removal |
| B-05 | The claim is made "under appropriate constraints" and loopback noise is comparable | yes | none | — |
| D-02 | The test does show that no alias lands away from the carrier | yes | none (verdict is about "all inter-bin aliases") | — |
| D-03 | Only comparable noise is claimed in the abstract and Sec. 6 | no | answered; severity stays Major | Sec. 3.3 also claims no elevated noise floor, which the offset contradicts |
| A-02 | The abstract states a capacity; Sec. 4 reports the faults and the load tested | yes | none (headline claim) | — |
| A-03 | Runtime writing is a design property shown earlier for the prototype | yes | none (headline claim) | — |
| F-01 | The worst-case level is the maximum over all channels whichever they are | no | severity lowered to Minor | Sec. 6 and the abstract say nothing of the spatial pattern; the -74.2 dBc value of Sec. 5.3 is unaffected |
| F-03 | Per pair the probability is 1/1024, "low but nonnegligible"; nothing is concluded from it | no | verdict Contradicted to Partially Supported; severity Major to Minor | Sec. 5.3, "without assessing whether it limits science performance" |
| F-04 | The rule is for neighbouring tones; CCAT targets at most 1024 per network; the remedy is conditional | partly | verdict Contradicted to Partially Supported; severity Major to Minor | Sec. 1 (up to 1024 targeted per network) and Sec. 5.3 ("If it proves consequential"): not carried into any conclusion |
| F-05 | The configuration is stated and no science limit is claimed | partly | severity stays Major; confidence High to Medium | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-04 gave too little weight to the ch4 spectral shape | narrower statement established; readout noise additivity stated as a condition | group_E, synthesis | E-04 | yes |
| 2 | E-05, F-01 severity too high | lowered to Minor | group_E, group_F, synthesis | E-05, F-01 | no |
| 3 | F-03 and F-04 judged on one reading only; near-pair percentages twice too high | verdicts, severities, numbers and wording changed | group_F, synthesis | F-03, F-04 | yes |
| 4 | "A rule restricted to near neighbours would work" overstated: distant partners remain | residual estimate added | group_F, synthesis | F-04 | (with 3) |
| 5 | Fig. 9b's nearest-channel level not reconciled with the predicted leakage | stated in B-01, F-05 and issue I-3 | group_B, group_F, synthesis | B-01, F-05 | no |
| 6 | E-04 pass fractions | 66/30/7 % to 60/29/8 % | group_E, synthesis | E-04 | no |
| 7 | D-02 partner count and maximum | 19 partners, about -35 dB | group_D, synthesis | D-02 | no |
| 8 | D-03 frequency range too narrow (2-30 Hz) | about 1.5-2.5 dB from 2 to 244 Hz; Sec. 3.3 statement named | group_D, extraction, synthesis | D-03, D-04 | no |
| 9 | C-004 year | both years given | checklist, synthesis, citations | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (ref. 2, Vaskuri et al.), cited by the paper for linewidths of order 10 kHz. The review makes no finding that rests on it; E-06 uses C-001.
