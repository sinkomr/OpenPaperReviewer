# Group D: Hall-bar transport

### D-01: Density at zero gate

**Check.** Fig. 4 slopes give 1.06e13 cm^-2 for device 1 at 0 V, agreeing with Fig. 2a. Ref. [37] puts the surface-state density at the conduction-band edge at about 1.0e13 cm^-2 [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 4; C-007
- **Summary:** Value recomputed and benchmark found in the cited source.

### D-02: Density under negative gate

**Check.** Fig. 2a: 5.3e12 at −100 V; 3.8–5.3e12 at −110 V. Single-carrier analysis of linear Ryx, whose limits Appendix A states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Matches Fig. 2a to rounding.

### D-03: Table I gate row

**Check.** Table I lists 3.76e12 and 2196 at VG = −100 V. Fig. 2a,b show 3.8e12 and 2200 for device 2 at −110 V; at −100 V both devices have 5.3e12, with mobility 2260 or 1720.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I; Fig. 2a,b
- **Would settle it:** Correct the gate voltage or the values.
- **Summary:** The row matches the −110 V point of device 2, not −100 V.

### D-04: Approaching the target density

**Check.** 3.8–5.3e12 is 13–50 times the 1–3e11 that n3D·t gives (B-04), and 4–5 times the paper's upper 1e12. Device 4 reaches 1.4e12.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2a, S5a
- **Would settle it:** Quote the ratio to n3D·t for measured thickness.
- **Summary:** Gating lowers density toward the target but stays well above it.

### D-05: Large gate tunability

**Claim (verbatim).** "The strong gate tunability is also reflected in the longitudinal resistance increasing by a factor of three to four." (Sec. III, p. 3, Fig. 2c)

**Internal evidence.** Fig. 2c: device 1 183→522 Ω (2.9×), device 2 165→690 Ω (4.2×) from +80 to −100 V; devices 3, 4 about 2× (Fig. S5c); nanowire 1.9× (Fig. 3c). However Fig. 2d shows R(B=0) ≈720 Ω for device 1 at −100 V against ≈522 Ω in Fig. 2c, while the 0 V values agree (205, 197 Ω). Hall n and mobility give 521 Ω, matching Fig. 2c.

**Literature.** None needed.

**Alternatives.** Gate hysteresis or charging between sweeps, or a mislabelled voltage, would explain the mismatch.

**Standard practice.** Sweep direction and hysteresis not reported (P-16).

**Strongest reading.** Resistance of the Hall bars rises severalfold under negative gate.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2c, S5c, 3c
- **Summary:** The severalfold change is plain; the Fig. 2c/2d mismatch at −100 V needs explaining.

### D-06: Fermi level tuned into the bulk gap

**Claim (verbatim).** "This behavior suggests that the Fermi level can be tuned from the conduction-band edge into the bulk band gap." (Sec. III, p. 3; restated Sec. V)

**Internal evidence.** Sheet density falls from about 1e13 to 4–5e12 cm^-2 (Fig. 2a). No resistance peak; thickness unmeasured; single-carrier Hall analysis, which Appendix A says does not exclude a second channel.

**Literature.** Surface states hold about 1e13 cm^-2 at the conduction-band edge [C-007]; Hong et al. use the same criterion [C-002]; Kim et al. take about 5e12 cm^-2 per surface as the limit [C-005].

**Alternatives.** A back gate depletes mainly the bottom surface; the top surface or bulk may stay degenerate while the averaged Hall density falls below the benchmark.

**Reply from the paper.** The sentence says "suggests", and devices 3 and 4 reach 1.4e12 to 1.9e12 cm^-2 (Fig. S5a), far below the benchmark. But a single-carrier Hall density of two n-type channels is never above their total and can be well below it, and the conclusion (Sec. V) states the tuning without the hedge.

**Standard practice.** Both surfaces resolved (two-carrier fit, dual gate, or SdH) and thickness (P-24).

**Strongest reading.** The Hall density under negative gate is below the benchmark for the conduction-band edge, so near the gated surface the Fermi level is plausibly in the gap; that the whole flake is in the gap is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 2c, App. A; C-007
- **Would settle it:** Dual gating with thickness measurement, or SdH resolving each channel.
- **Summary:** An inference from averaged Hall density that does not locate the level throughout the flake.

### D-07: F4TCNQ as the usual route

**Check.** Refs. [30] and [32] use F4TCNQ [C-005, C-006]; [30] also uses an electrolyte gate. Hong et al. reached 2e11 cm^-2 in Sb-doped nanoribbons with a ZnO cap and back gate, in grown rather than exfoliated samples [C-002]. The paper limits its statement to exfoliated flakes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-006; C-002
- **Would settle it:** Reword to "external surface doping or gating".
- **Summary:** Electrolyte gating is also used in the cited work.

### D-08: Mobility above other capping methods

**Check.** 3397 against at most 2150 cm^2/Vs in Table I; devices 1–4 span about 2950–3400.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I, Figs. 2b, S5b
- **Summary:** Holds for all four non-baked devices against Table I.

### D-09: Devices 3 and 4

**Check.** Density is lower (2.1–3.1e12 against 10e12). Mobility at 0 V is 3270 and 2950 against 3090 and 3400, not higher; it is higher only at negative gate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2b, S5b
- **Would settle it:** Restate the mobility comparison with gate voltage.
- **Summary:** Lower density yes; higher mobility only under gate.

### D-10: Onset of SdH oscillations

**Claim (verbatim).** "weak oscillatory features suggesting the onset of Shubnikov–de Haas (SdH) oscillations are observed at high magnetic fields" (Sec. III, p. 4; restated Sec. V)

**Internal evidence.** Fig. 2d: small irregular features above about 10 T; the inset residual (150-point smoothing, polynomial background) shows no repeating period in 1/B. Devices 3, 4 show "only a hint of quantum oscillations in terms of small wiggling" (SI IV, Fig. S5d). No gate or temperature dependence.

**Literature.** SdH identification rests on 1/B periodicity and its relation to carrier density, as in bulk work [C-001].

**Alternatives.** Universal conductance fluctuations, noise, or background-subtraction residue.

**Standard practice.** A periodicity analysis, temperature and tilt dependence (P-13, P-15).

**Strongest reading.** Weak high-field resistance features appear; their origin is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2d, Fig. S5d
- **Would settle it:** Higher field or lower temperature data showing periodic maxima that move with gate.
- **Summary:** No periodicity is shown, and the one consistency test fails (D-11).

### D-11: SdH period agrees with the Hall density

**Claim (verbatim).** "At this gate voltage, the periodicity as a function of 1/B is in coarse agreement with the expectation from the Hall density (inset of Fig. 2 d)." (Sec. III, p. 5)

**Internal evidence.** The bar spans 1/B = 0.100–0.156, a period of 0.056 T^-1 (F = 18 T). For n = 5.3e12 cm^-2 at −100 V, Δ(1/B) = g·e/(h·n) = 0.0046 T^-1 (g = 1) or 0.0091 T^-1 (g = 2). The bar is 6–12 times longer. A 0.056 period would need 4–9e11 cm^-2 in one channel.

**Literature.** Relation Δ(1/B) = g e/(h n), used for bulk SdH in [C-001].

**Alternatives.** A small second pocket could give 18 T, but then the period is not the expectation from the Hall density, and no data identify such a pocket.

**Standard practice.** Degeneracy and frequency should be stated (P-25, P-17).

**Strongest reading.** No agreement with the Hall density is shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2d inset, Fig. 2a
- **Would settle it:** State the density, degeneracy and formula behind the bar; Fourier-analyse the residual.
- **Summary:** The drawn period is 6–12 times that implied by the Hall density.

### D-12: SdH rarely seen in Hall bars

**Check.** The one cited source could not be located in open form and was not read [C-004].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-004
- **Would settle it:** Reading Ref. [39] and a survey of Hall-bar SdH reports.
- **Summary:** Sole source not accessed.

## Group D summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02, D-06
- Registry changes made in this phase: none
