# Group D: Coherent control

### D-01: Coherent control through the coupling

**Claim (verbatim).** "we now demonstrate that the flux-charge interaction can be used to control a transition coherently."

**Internal evidence.** Fig. 4b has several amplitude fringes at 0.500; Fig. 4a is dark there.

**Alternatives.** Incoherent heating would not give oscillations with amplitude.

**Standard practice.** Only rotation angle versus amplitude is shown; no time-domain Rabi, phase control or fidelity (P-5). None is claimed.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a,b
- **Summary:** Amplitude Rabi fringes appear at half flux under gate drive only.

### D-02: Rabi oscillations at half flux only via gate

**Check.** The centre column of Fig. 4a stays near baseline apart from faint structure at the highest amplitudes, which the simulation (4c) also shows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a,b
- **Summary:** Seen directly in the two panels.

### D-03: Simulation matches the Rabi data

**Claim (verbatim).** "which reveals a matching pattern to the measurements"

**Internal evidence.** The fringe maxima at 0.500 flux, read from Fig. 4b (A = 0.039, 0.123, 0.167, 0.186 V) and Fig. 4d (Omega/2pi = 0.316, 1.001, 1.322, 1.494 GHz), are related by one scale factor, about 8 GHz/V, to within about 3%. This is good agreement. The parameters r_n = 1.3 and eps = 0.087 were fitted to these gate-drive data, and the V-to-GHz scale, EJ, EC and EL used are not stated.

**Alternatives and check.** From Eq. (3) the ratio of the cos phi to the n coefficient for one gate voltage is (dEJ/dVG)/h divided by 2e|beta_G|/h = 76 / 532 = 0.14, independent of line attenuation. The fit gives eps/r_n = 0.067, a factor 2.1 smaller. The fitted r_n = 1.3 compares with |beta_G/beta_D| = 0.26 from finite elements, a factor of 5, if the two lines transmit equally (same nominal attenuation in Fig. 8; the gate line also has a bias tee). Fig. 2d points the same way: at 0.48 flux the two lines give equal signals, whereas the finite-element and dc values, adding the n and cos phi terms in quadrature (the cos phi to n matrix-element ratio is about 2 to 3.5), predict a gate drive near 0.3 of the drive-line value unless dEJ/dVG there is several hundred GHz/V. So either beta_G is about twice the simulated value, dEJ/dVG under microwave drive is about half the dc value, or the fit is not unique. The paper does not compare them.

**Strongest reading.** A linear drive with a suitably chosen mix of n and cos phi terms reproduces the fringe pattern. The demonstration of the coupling rests on parity (B-03) and survives.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Methods 2; paper: Fig. 2d; paper: Supplementary p. 11
- **Would settle it:** Measured Rabi rate versus calibrated gate voltage at half flux, compared with (dEJ/dVG) <2|cos phi|0>.
- **Summary:** The pattern matches, but the fitted eps/r_n and r_n differ from device numbers by factors of about 2 and 5 (the latter assuming equal line transmission).

### D-04: Coupling linear in drive amplitude

**Claim (verbatim).** "we realize a flux-charge coupling that scales linearly with driving amplitude"

**Internal evidence.** Linearity follows from the first-order expansion (A-02). The paper extracts no Rabi rate versus amplitude. I compared the fringe maxima of Fig. 4b and 4d at half flux: a single factor of about 8 GHz/V maps all four to within about 3%, including the compression of fringe spacing at high amplitude that the simulation attributes to level shifts (D-03).

**Alternatives.** A nonlinear transfer from source amplitude to coupling would spoil the single scale factor.

**Standard practice.** An extracted Rabi rate against amplitude would show it directly (P-4); optional here.

**Strongest reading.** As written, over 0 to 0.2 V.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. (1); Fig. 4b,d
- **Summary:** A drive linear in amplitude reproduces the fringe positions with one scale factor.

### D-05: Frequency first-order insensitive to gate voltage

**Claim (verbatim).** "while keeping the transition energy first-order-insensitive to gate voltage."

**Internal evidence.** C-05 and C-08.

**Alternatives.** Operating slightly off the minimum would leave a residual slope; the paper does not quote how closely VG was set (P-9).

**Strongest reading.** As written, as a statement about the spectrum.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3e
- **Summary:** f02 has a stationary point at VG* while the gate drive still couples.

### D-06: Decay negligible during the pulse

**Claim (verbatim).** "the coherence time of the transition is long compared with the pulse duration used in the experiment."

**Internal evidence.** Fig. 7 gives T2R = 144 ns and T1 = 6.62 us; the pulse is 48 ns (Gaussian, sigma 16 ns, effective width about 35 ns). Under a resonant drive the Rabi envelope decays at roughly (1/T1 + 1/T2)/2, a time near 280 ns, so the contrast lost is of order 10%.

**Strongest reading.** As written, for the use made of it: comparing fringe positions, which this decay does not move.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; Methods 2
- **Summary:** T2R is three times the pulse length and the expected Rabi decay is about 10%, adequate for comparing fringe positions.

### D-07: Coherence times are standard

**Claim (verbatim).** "the relaxation and coherence times are comparable to the standard values in the field."

**Internal evidence.** T1 = 5.87 and 6.62 us, T2R = 144 ns (Fig. 7), no uncertainties, no echo.

**Literature.** A recent gatemon study reports T2R of about 1.4 us (grounded) and 0.5 us (floating) [C-004]. A gate-tunable fluxonium reports a Rabi decay time of 102 ns [C-003].

**Strongest reading.** T1 is comparable to gatemons; T2R is comparable to the one gate-tunable fluxonium checked and short against gatemons.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; C-003; C-004
- **Would settle it:** State the comparison set, and give T2 echo.
- **Summary:** T1 is typical of hybrid devices; T2R of 144 ns is several times shorter than reported gatemon values.

## Group D summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
