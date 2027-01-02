# Verification log

Done in a fresh context: yes
Web access: yes (record lookup run; sources were read from the copies opened for the review)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Ranadive et al. 2022 | full_text | error | unsupported | G-04 and ref_18.md reworded: the range above 10 GHz with more than 15 dB is reached by tuning the pump; combined bandwidth at one pump frequency is up to about 5 GHz. Verdict unchanged |
| C-008 | JCGM 100:2008 | none | could not open (not opened in the run) | none | mention dropped from methods topic 2 |
| C-009 | Wilkinson et al. 2016 (FAIR) | none | could not open (not opened in the run) | none | mention dropped from methods topic 6 |

Valid: C-001, C-003, C-004, C-005, C-006, C-007 (6 sources). Record lookup on citations.json: 7 matches. C-008 and C-009 are marked removed.

The attribution of a null case and convergence standard to C-001 in methods topic 3 was also dropped: the source does not state it.

## 2. Numbers

Recomputed with a separate script (own digitization of Fig. 3b; coupled modes integrated by Runge-Kutta rather than matrix exponentials).

| Quantity | Calculation | Result | In review | Outcome |
|---|---|---|---|---|
| Edge flux | exp(−14.06/(2 × 27.7)); digitized profile | 0.776–0.99 | 22 % less | agrees |
| Coherence lengths, 10/11/12 GHz | π/(kp − 2k(fp/2)), 0.354 Φ0; Cg 100 fF, 80 fF, CJ 100 fF | 175/129/97; 196/144/108; 70/50/36 | same | agrees |
| Sign domains | sign of i2 along the profile | 1.74: 56/800/56; 2.0: none; 2.81: central 554; 6.29: interior 91–179 | about 800, 570; 95–175 | range reworded to about 90–180 |
| Impedance, plasma frequency | √(L/Cg), 1/(2π√(LCS)) | 59/73/86 Ω; 40.2 and 27.6 GHz | same | agrees |
| Pump current | √(2P/50) | 1.26 µA at −74 dBm; 2.99 µA at −66.5 dBm (2.28 µA in 86 Ω); maximum 2.35 µA | "above the maximum" | reworded: in the model impedance it is 97 % of the maximum |
| Pump phase amplitude | k √(2PZ)/(ω φ0), −74 dBm, 12 GHz | 1.28, 1.82, 2.39 rad at 0, 0.354, 0.5 Φ0 (local Z) | about 1.5 rad at 0.354 | both impedance conventions now stated |
| Coupled-mode gain, 6 GHz, maximum | profile vs uniform, −86 dBm | 34.1/28.7/28.5 vs 20.2/4.1/2.6 dB | 34/29/29 vs 20/4/3 | agrees |
| 3 dB onsets, −90 dBm | same | 0.44/1.68/1.72; uniform none | 0.4/1.7/1.7; none | agrees |
| −82 dBm | same | all above 40 dB, onsets 0.16–0.26 both | same | agrees |
| Self-phase term | harmonic of i3 x³/6 | i3/8 (cross term i3/4) | Eq. B7 uses i3/4 | agrees |

## 3. Quotations

build_claims.py: 26 claim texts exact, 2 as words only (A-04, B-01), 2 not found (G-02, G-04). All four were checked against the text by hand: the differences are symbols, a page break and a hyphenated line.

## 4. Defence pass

| Claim | Strongest reply from the paper | Outcome |
|---|---|---|
| C-01 | cut-off measured at 18 GHz, below 2fp | answered in the block; Major kept |
| D-01 | decay of the phase oscillations is fitted to about 4.5 Φ0 | Major kept (headline) |
| D-02 | Sect. VI names coil and film without ranking them | Major to Minor |
| E-02 | higher-order matching; ℓc longer with App. B values | reply added; verdict and Major kept, confidence High to Medium |
| E-04 | offered as an "intuitive model" (Sect. V p.6) | Major to Minor |
| E-05 | non-repeating flux dependence; two models | answered; Major kept |
| E-06 | "may lead" | Major kept (headline) |
| F-01 | the paper says "qualitatively" | the validation step still lacks a null case; Major kept |
| F-02 | Fig. 2c,d follow the smooth level | narrower statement stands: verdict Contradicted to Partially Supported; Major kept |
| G-03 | worded "might result"; no conclusion rests on it | Major to Minor |
| G-04 | "envision" is an outlook | Major kept (headline) |

## 5. Changes

- F-02: verdict Contradicted to Partially Supported. The rubric gives a headline claim whose narrower form stands Partially Supported or Major, and Contradicted with Major broke the headline rule.
- D-02: severity Major to Minor. Passage: Sect. VI p.8 and Sect. IV p.4 (profile probed in situ); the mechanism conclusion does not depend on which source dominates.
- E-04: severity Major to Minor. Passage: Sect. V p.6–7, offered as intuition and passed to the numerical models; B-06 stands without it.
- G-03: severity Major to Minor. Passage: Sect. VI p.8, "might result"; no other conclusion rests on it.
- E-02: confidence High to Medium; reply about ℓc added.
- D-02, E-04: "Blocked by" removed, since each also fails on its own grounds.
- C-01, F-02, G-04, methods topics, synthesis and ref_18.md: wording corrections listed above.
- Citation verification: partial to all.
