# Phase 3: Group C, Potentiation and depression, main-text device

### C-01: Potentiation is fast

**Check.** All four trains are flat from pulse 5 at the latest.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** All four trains saturate by pulse 5.

### C-02: Potentiation identical for both polarities

**Claim (verbatim).** "The nearly identical potentiation characteristics obtained for both clockwise (CW) and CCW circulations further reflect the high degree of polarity symmetry of the Ag-modified switching response." (§III, p. 11, Fig. 4a)

At ±0.9 V the two traces agree within about 2 mS. At 0.7 V they do not: +0.7 V reaches about 23 mS at pulse 1, while -0.7 V reads about 15, 16, 16.5 and 17 mS at pulses 1-4 and only reaches about 24 mS at pulse 5. That is a gap of 6-8 mS on a total step of 14 mS. The end values agree.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Would settle it:** Repeated trains at ±0.7 V.
- **Summary:** Holds at 0.9 V, not at 0.7 V before pulse 5.

### C-03: Three regimes in one device

**Claim (verbatim).** "By varying only the programming-pulse amplitude, the same physical device can be driven among three qualitatively distinct depression regimes: a gradual response, an abrupt update concentrated within a few pulses, and a broadly distributed conductance evolution extending over more than one hundred pulses." (Abstract; §I; Fig. 4b)

This is read from unnormalized data. All six traces start near 38-44 mS and end near 9-10 mS. At ±1.3 V the fall takes about 25-40 pulses; at ±1.5 V the conductance is at the floor by pulse 3-4; at -1.6/+1.7 V it takes over 100 pulses. Because every trace reaches the same floor, the short ±1.5 V trains (4 and 7 pulses) do not create the contrast, unlike the second device (D-01). Ordinary alternatives (drift with time, order of runs, series resistance) bear on why and how repeatably, not on whether these traces differ; they are covered under C-04. Each shape rests on one train per signed amplitude, with the two polarities as a partial repeat.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Summary:** The raw conductance traces of one device show all three shapes.

### C-04: Electrical reconfigurability

**Claim (verbatim).** "Here, we demonstrate electrically reconfigurable synaptic depression in Ag-modified TaOx memristors." (Abstract; §IV)

Fig. 4b shows one train per signed amplitude, each after re-preparing the low-resistance state with the loop protocol. The order of the six trains is not stated and none is repeated. The authors' strongest reply is that one device, re-prepared each time, gave three shapes chosen by amplitude, each seen under both polarities; a steady drift would hardly produce a non-monotonic pattern. That establishes selection by amplitude (C-03). It does not show that the device returns to a regime after being driven into another, which "reconfigurable" asserts and whose repeatability standard characterization would report [C-007]. Retention and 500-cycle endurance (Figs. S3-S5) test two-level switching, not the depression trajectories.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, §III p. 11; C-007
- **Would settle it:** Repeat the three trains many times on one device in interleaved order (for example 1.6, 1.3, 1.5, 1.3 V) and show each shape recurs.
- **Summary:** Three responses are shown once each; repeatable switching between them is not.

### C-05: Gradual regime at 1.3 V

**Check.** ±1.3 V traces fall sigmoidally and level off by about 40-50 pulses.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Sigmoidal fall over about 50 pulses.

### C-06: Abrupt regime at 1.5 V

**Claim (verbatim).** "Increasing the programming amplitude to 1.5 V results in a dramatic acceleration of the depression process, with most of the conductance change taking place within the first 4–5 pulses." (§III, p. 12, Fig. 4b)

The inset shows both polarities at or below 11 mS by pulse 3, from about 38-40 mS.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b and inset
- **Summary:** Floor reached within about 3-4 pulses.

### C-07: Broad regime at 1.6-1.7 V

**Claim (verbatim).** "for pulse amplitudes of 1.6–1.7 V, the conductance evolves much more gradually over more than one hundred programming pulses without reaching complete saturation within the experimental window" (§III, p. 12, Fig. 4b)

Trains of about 123 and 130 pulses are still falling slowly at the end. They end at about the same 9-10 mS floor as the other amplitudes, so little further change is likely.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b, Fig. S7
- **Summary:** About 123-130 pulses, still creeping at the end.

### C-08: Non-monotonic kinetics

**Claim (verbatim).** "Therefore, the depression dynamics exhibit a clearly non-monotonic dependence on programming voltage, with the fastest conductance evolution occurring at intermediate pulse amplitudes." (§III, p. 14)

The paper gives drops after two pulses of 20.7 and 29.8 mS at 1.5 V, under 1 mS at 1.3 V and 3.1 and 5.1 mS at 1.6/1.7 V; these agree with Fig. 4b. This comparison needs no end-point choice. It holds for the main-text device with three amplitudes per polarity (1.3, 1.5, 1.6 or 1.7 V); the position and width of the fast range are not resolved. An ordinary contributor that nothing excludes is complementary switching at the second interface at high amplitude (Fig. 3a shows resistance falling again above about 1.4 V), which would slow net depression without an Ag state (hypothesis of this review). Series resistance is another unexamined factor: the low-resistance state is 25-40 Ω.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, §III p. 16
- **Summary:** Early conductance drop peaks at 1.5 V without any normalization.

### C-09: N50 values

**Claim (verbatim).** "N50 decreases from approximately 25 pulses at |VP | ≃ 1.3 V to approximately one pulse at |VP | = 1.5 V, and subsequently increases again to approximately 30 pulses for the highest programming amplitudes." (§III, pp. 15-16, Fig. 5b)

Fig. 5b reads about 25, 1 and 29-34. Fig. S7 gives 20-44 pulses for the high amplitudes over ±10 % end-point shifts.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5b, Fig. S7
- **Summary:** Matches the figure.

### C-10: Transition widths

**Claim (verbatim).** "at |VP | = 1.5 V the transition is essentially completed within one or two programming events. At the highest amplitudes, W10−90 increases dramatically to approximately 85–105 pulses." (§III, p. 16, Fig. 5c)

Fig. 5c and the SI agree (1.5-2.4 pulses; 85.9 and 105.3 at a common 9 mS reference). The SI gives 74-122 pulses over end-point shifts. Widths below 2 pulses rest on linear interpolation between integer pulses.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c, Fig. S7
- **Summary:** Values match; end-point sensitivity is reported.

### C-11: Five-pulse fraction

**Check.** Fig. 5d reads 0.99, 0.22 and 0.29.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the figure.

### C-12: Crossover under both polarities

**Check.** Both polarities show the sequence. The highest amplitudes differ (-1.6 against +1.7 V).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both polarities show the three shapes.

## Group C summary

- Verdicts: 10 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
