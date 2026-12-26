# Phase 3: Group A: Design and simulated operation of the DAC

### A-01: Damping constant formula

**Claim (verbatim).** "α = √Φ0/2πJcR2 is the damping constant" (Sec. II, after Eq. 3)

**Internal evidence.** Φ0/Ic has units of inductance (Ω s). Divided by R² this is s/Ω, a capacitance, so Φ0/(2π Ic R²) has units of farad. With Eq. 2 the dimensionless damping is α = sqrt(Φ0/(2π Ic R² C)). The capacitance C appears in f0 two lines later but not in α.

**Literature.** No outside source bears on it beyond those cited; none cited.

**Alternatives.** None that changes the verdict beyond what is said above.

**Standard practice.** See checklist items P-8.

**Strongest reading.** Eqs. 1-2 and the continuum form are standard; α needs C.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 2-3
- **Would settle it:** Correct the formula to include C.
- **Summary:** The printed expression is not dimensionless; the junction capacitance is missing.

### A-02: Operating windows for the DAC

**Claim (verbatim).** "These three requirements are verified by WRSpice (WRS) simulation" (Sec. II)

**Internal evidence.** The built device lies inside the stated windows: Ls = 20 pH and LJJ = Φ0/(2π × 10 µA) = 32.9 pH give β = 0.61 (text: 0.60); βload = 400/32.9 = 12; 10 spokes against a soliton of about 1.5 junctions. The window limits themselves are not shown.

**Literature.** No outside source bears on it beyond those cited; [31] not needed for the verdict.

**Alternatives.** None that changes the verdict beyond what is said above.

**Standard practice.** See checklist items P-7.

**Strongest reading.** The fabricated parameters satisfy the stated conditions and the device operated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II
- **Would settle it:** Show the parameter sweep.
- **Summary:** The windows 0.3 < β < 0.9 and βload > 1.2 are stated without the simulations that give them.

### A-03: Trapping by critical-current disorder

**Claim (verbatim).** "a drive current that only exceeds the soliton injection threshold by 1% can result in trapping of the soliton in the middle of the JTL" (Sec. II)

**Internal evidence.** Monte Carlo result stated without disorder width, sample number or data.

**Literature.** Pinning of flux quanta by local junction defects in a Josephson line is treated by McLaughlin and Scott [C-001] (abstract).

**Alternatives.** None that changes the verdict beyond what is said above.

**Standard practice.** See checklist items P-7.

**Strongest reading.** Pinning by disorder is an expected effect; the quoted 1% and 10% margins are not documented.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II
- **Would settle it:** Give the Ic spread, number of trials and trapping rate against overdrive.
- **Summary:** Monte Carlo result stated without disorder width, sample number or data.

### A-04: No hysteretic behaviour in test

**Check.** Every above-threshold amplitude in Fig. 5a shows accumulation with N, as expected for repeatable injection and removal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Summary:** Every above-threshold amplitude in Fig. 5a shows accumulation with N, as expected for repeatable injection and removal.

### A-05: Fabricated threshold and input mutual

**Check.** 6 pH × 340 µA = 2.04e-15 Wb = 0.99 Φ0, the expected scale for injecting one fluxon.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II
- **Summary:** 6 pH × 340 µA = 2.04e-15 Wb = 0.99 Φ0, the expected scale for injecting one fluxon.

### A-06: Output flux gives a quarter turn

**Claim (verbatim).** "the total flux δΦ thrown by the DAC results in a 90◦ phase" (Sec. IV)

**Internal evidence.** Required: δf = 1/(4 × 5.6 ns) = 44.6 MHz, so δΦ = 44.6 MHz / (4 GHz/Φ0) = 0.0112 Φ0. Available: load current Φ0/(400 pH + 32.9 pH) = 4.8 µA (Fig. 4 shows about 5 µA), times M = 4.6 pH = 2.2e-17 Wb = 0.0107 Φ0. The two agree within 5%, inside reading and design tolerance. The measured angle itself (tune-up data) is not shown; the low interleaved error in Fig. 6a shows it cannot be far from π/2.

**Literature.** No outside source bears on it beyond those cited; none cited.

**Alternatives.** An identity operation in place of S would give an average gate infidelity of 1/3, far above what Fig. 6a shows.

**Standard practice.** See checklist items P-3, P-8.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 4, 6a
- **Summary:** Design values agree: about 4.8 µA × 4.6 pH = 0.0107 Φ0 against the 0.0112 Φ0 needed.

### A-07: Bulk shunts add little delay

**Claim (verbatim).** "R > 10 Ω bulk shunts introduce a negligible, picosecond delay between the input and output waveforms." (Sec. III)

**Internal evidence.** No simulated waveform is shown, and it is stated for β = 0.5 while the device has β = 0.60.

**Literature.** No outside source bears on it beyond those cited; none cited.

**Alternatives.** None that changes the verdict beyond what is said above.

**Standard practice.** See checklist items P-7.

**Strongest reading.** Plausible for a junction line with light damping; not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III
- **Would settle it:** Show input and output waveforms with bulk shunts for the built design.
- **Summary:** No simulated waveform is shown, and it is stated for β = 0.5 while the device has β = 0.60.

### A-08: Simulated output against drive amplitude

**Check.** Fig. 4 shows the rising edge moving earlier with amplitude while the falling edge stays fixed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Fig. 4 shows the rising edge moving earlier with amplitude while the falling edge stays fixed.

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-06
- Registry changes made in this phase: none
