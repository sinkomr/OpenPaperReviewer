# Group D: NbN reference film

Re-read: §2 (last sentences), §3.2.4 (pp. 7–8), Fig. 4(c,d) at 250 dpi.

Values read from the figures: in Fig. 4(c) (NbN, CCR, 10 K) the forward sweep returns to zero near −1 mA and switches near +12 mA; the backward sweep returns near +1 mA and switches near −12 to −12.5 mA. The resistive branch slope is ≈ 60–65 Ω. In Fig. 4(d) (NbN, 14 T system, 12 K) only the forward sweep is plotted, over ±4 mA, with a smooth nonlinear rise to ≈ ±0.06 V (≈ 15 Ω at 4 mA, well below the CCR branch resistance) and no abrupt switching.

### D-01: NbN does not form oxide weak links

**Claim (verbatim).** "NbN is highly stable against oxidation under the present conditions and, therefore, is not expected to develop oxide-mediated Josephson weak links similar to those proposed in the Mo film." (§3.2.4, p. 7)

**Internal evidence.** No deposition method, substrate, Tc, XRD, Raman or SEM is given for the NbN film (P-30, P-39), and no citation is given for its oxidation stability. The statement is asserted.

**Literature.** None cited; none opened.

**Alternatives.** Sputtered NbN films can also be granular or contain oxide or oxynitride at grain boundaries. Without characterisation, the paper cannot exclude weak links in its NbN film. The test also has limited reach either way: heating hysteresis occurs in homogeneous films [C-006], so a hysteretic NbN film does not discriminate between the two mechanisms.

**Standard practice.** Characterise the reference sample with the same techniques as the Mo film (P-39).

**Strongest reading.** NbN is a different superconductor in which the specific Mo-oxide mechanism is not expected; whether this NbN film is free of weak links is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §2 and §3.2.4 (no NbN characterisation or citation)
- **Would settle it:** GI-XRD, SEM and composition data for the NbN film used in Fig. 4(c,d).

### D-02: NbN in the CCR is hysteretic and nonreciprocal

**Claim (verbatim).** "At T = 10 K, the NbN film exhibits hysteretic and nonreciprocal I-V characteristics in the CCR, despite the absence of the oxide-mediated weak-link structure proposed for the Mo film." (p. 8)

**Internal evidence.** The hysteresis in Fig. 4(c) is large and plain (switching ≈ 12 mA, return ≈ 1 mA). "Nonreciprocal" fails for the same reason as B-03: the switching currents for the two polarities agree (≈ +12 and ≈ −12 to −12.5 mA), as do the return currents (≈ ±1 mA). The loop is point-symmetric. "Despite the absence of the … weak-link structure" rests on D-01.

**Literature.** C-004 (definition of nonreciprocity as Ic+ ≠ Ic−); C-005, C-006 (self-heating limits the return current).

**Alternatives.** Not needed for the hysteresis.

**Standard practice.** P-41, P-42.

**Strongest reading.** The NbN film in the CCR shows strong, polarity-symmetric switching/retrapping hysteresis.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(c); C-004
- **Would settle it:** Zero-start switching currents for both polarities, repeated.

### D-03: NbN in the 14 T system is symmetric with no hysteresis

**Claim (verbatim).** "When the same NbN thin film is measured in the 14 T cryogenic system at T = 12 K, the current-direction asymmetry is strongly suppressed, and the response becomes nearly symmetric for positive and negative current sweeps, with no appreciable hysteresis or current-direction asymmetry" (p. 8)

**Internal evidence.** Fig. 4(d) shows a single trace labelled "I+ (forward)". With no backward sweep plotted, the absence of hysteresis between sweeps cannot be seen. The panel is also not a like-for-like comparison with Fig. 4(c). It was taken at 12 K instead of 10 K (P-44), over ±4 mA instead of ±20 mA, and shows a smooth flux-flow-like rise with no switching and a branch resistance (≈ 15 Ω at 4 mA) well below the CCR resistive branch (≈ 60–65 Ω). The NbN Tc is not given, so how close 12 K is to the transition is unknown.

**Literature.** Hysteresis shrinks as the critical current and the dissipation fall, for instance approaching Tc [C-006]. A warmer measurement alone could remove it.

**Alternatives.** A higher temperature (12 vs 10 K) and lower current are an ordinary explanation for the absence of switching and hysteresis. Nothing in the paper excludes it: no NbN data at 10 K in the 14 T system, and none at 12 K in the CCR, are shown.

**Standard practice.** Same temperature, same current range, both sweep directions (P-36, P-44).

**Strongest reading.** At 12 K in the 14 T system, a forward sweep over ±4 mA shows a smooth, roughly odd-symmetric I-V without abrupt switching.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(c,d) (temperatures, ranges, single sweep)
- **Would settle it:** NbN I-V in both systems at the same temperature (10 K) over the same current range, both sweep directions.

### D-04: NbN η 0.84 → 0

**Claim (verbatim).** "The deduced η for NbN thin film decreases from 0.84 in the CCR to zero in the 14 T cryogenic system." (p. 8)

**Internal evidence.** From Fig. 4(c): (12 − 1)/(12 + 1) ≈ 0.85, which agrees with 0.84. In Fig. 4(d) there is no switching and no return current to read, and only one sweep is plotted, so Eq. 1 cannot be evaluated; "zero" is not derived from anything shown. The two values are also at different temperatures (D-03). Both are hysteresis values, not diode efficiencies (C-03).

**Literature.** C-004.

**Alternatives.** See D-03.

**Standard practice.** P-3, P-12, P-44.

**Strongest reading.** The CCR value η ≈ 0.84 is reproducible from the figure; the 14 T value is not derivable from Fig. 4(d).

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: Fig. 4(c,d)
- **Would settle it:** Both sweep directions in the 14 T system at 10 K, with the switching and return currents marked.

### D-05: Similar behaviour in NbN reference films

**Claim (verbatim).** "together with similar behavior observed in NbN reference films" (Abstract)

**Internal evidence.** Part of the similarity holds. The NbN film shows the same polarity-symmetric switching/retrapping hysteresis in the CCR as the Mo film (Fig. 4(c) vs 4(a)). The other part, that the hysteresis is likewise suppressed by the 14 T system, is not shown, because of the temperature, range and single-sweep confounds (D-03, D-04). One NbN film was measured ("reference films" in the plural is not borne out; P-38).

**Literature.** C-006.

**Alternatives.** As D-03.

**Standard practice.** P-5, P-44.

**Strongest reading.** A 100 nm NbN film in the CCR shows hysteresis similar to the Mo film.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: Fig. 4(c,d)
- **Would settle it:** As D-03.

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05 (F-01)
- Registry changes made in this phase: none
