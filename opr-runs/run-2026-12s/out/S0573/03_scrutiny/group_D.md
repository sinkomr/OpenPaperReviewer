# Scrutiny, group D: Room-temperature photoexcitation

### D-01: Room-temperature photoresponse

**Check.** V2O3 at 0.2 ns: -0.0161 (0) against -0.0064 (+/-80); Cr film: about -0.0028 against -0.0004.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b-e
- **Summary:** Shifts at 0.2 ns are larger at Phi=0 for both films.

### D-02: Transient curvature inversion

**Check.** Fig. 2b: dark maximum and 0.2 ns minimum at Phi=0; flat at 1 ns.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** 0.2 ns profile has its minimum at Phi=0.

### D-03: Shift size versus expansion coefficient

**Claim (verbatim).** "The larger photoinduced shift observed in pure V2O3 compared with the Cr-substituted sample is consistent with the larger basal-plane thermal-expansion coefficient of the PM phase relative to the Cr-substituted PI phase." (Results, p. 7)

**Internal evidence.** Shifts at 0.2 ns and Phi=0: 0.0161 against 0.0028 (ratio about 6); coefficient ratio 20/8.8 = 2.3.

**Literature.** Coefficients from ref. 20 [C-003, abstract only].

**Alternatives.** Different absorbed energy, thickness or heat capacity of the two films; none is reported.

**Standard practice.** Compare at equal absorbed energy density (P-12).

**Strongest reading.** The larger coefficient can account for part of the difference.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c; p. 7
- **Would settle it:** Absorption and thickness of both films.
- **Summary:** Sign of the difference agrees, but shifts differ about 5-6 times while coefficients differ 2.3 times.

### D-04: Temperature rise of 600 K

**Claim (verbatim).** "At a fluence of 21 mJ/cm2, the estimated temperature rise is ∆T ≈ 600 K" (Results, p. 7)

**Internal evidence.** No absorption, thickness or heat capacity. Cross-check: at 0.2 ns the OP spacing grows 0.64% (0.0161/2.5333). Free expansion for 600 K with alpha_a about 19e-6/K is 1.1%, and lateral confinement normally adds to the out-of-plane strain. On the paper's single-crystal curve (Fig. 3d) a 0.64% change from 300 K corresponds to roughly 500-550 K, a rise near 200-250 K.

**Literature.** Under lateral confinement, using free-expansion coefficients overestimates the temperature rise [C-001].

**Alternatives.** Cooling before 200 ps, depth averaging over a partly pumped film, or porosity could hide part of a larger surface rise.

**Standard practice.** State the calculation (P-12).

**Strongest reading.** A rise of a few hundred kelvin; whether the film passes the annealing temperature is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; Fig. 2b; Fig. 3d; C-001
- **Would settle it:** The absorption calculation with film thickness and optical constants.
- **Summary:** No inputs are given, and the measured strain suggests a smaller rise.

### D-05: Cause of transient anisotropy

**Claim (verbatim).** "The substrate therefore does not drive the expansion but acts as a colder mechanical boundary that resists the in-plane distortion of the film." (Results, p. 7)

**Internal evidence.** The transient profile is anisotropic, inverted, and isotropizes by about 1 ns. No measurement varies the substrate temperature, the bonding or the spot size.

**Literature.** For a film pumped over a spot much wider than its thickness, strain on timescales shorter than the lateral sound transit time is out-of-plane only, whatever the substrate [C-001]. The cited FePt study attributes suppressed in-plane expansion in continuous films to symmetry, with granular films less constrained [C-004].

**Alternatives.** Here spot/sound speed is about 0.3 mm / (8 km/s) = 40 ns (speed assumed), far longer than the delays. So for a laterally connected film, film-scale lateral confinement is expected from geometry. Nothing separates it from resistance by the substrate. Grain-boundary free space would weaken it.

**Reply from the paper.** The film is granular (Fig. 1a), where gaps could let grains expand sideways so that bonding to the substrate is the main constraint; the paper cites partial clamping of granular FePt (p. 7, ref. 28), and the source used above likewise describes substrate-attached nanograins as partly hindered by the substrate [C-001]. This makes the paper's mechanism plausible. It does not establish it here: grain connectivity is not characterised, the top-view image shows closely packed grains, and no film without the substrate constraint is measured.

**Standard practice.** Model the one-dimensional regime, or compare patterned or free-standing grains (P-12).

**Strongest reading.** The transient response is anisotropic, as expected for a heated film that cannot yet expand laterally; the substrate's specific role is not isolated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3 spot size; p. 7; C-001; C-004
- **Would settle it:** Time-resolved data on a lifted-off or laterally patterned film, or small islands, at the same absorbed energy.
- **Summary:** Substrate clamping is plausible, but lateral confinement between connected grains under a wide pump spot is not excluded.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
