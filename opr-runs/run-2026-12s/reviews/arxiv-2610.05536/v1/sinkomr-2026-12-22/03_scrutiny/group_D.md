# Group D: Supercurrent diode

### D-01: Switching asymmetry appears at 0.03–0.13 Δ/e.

**Check.** Fig. 3a,b show unequal positive and negative switching at small drive, with opposite sign for the two phases.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.6
- **Summary:** Switching asymmetry appears at 0.03–0.13 Δ/e.

### D-02: Fig. 3c is sharply peaked, not sinusoidal.

**Check.** Read from Fig. 3c: η_S ≈ +6% at π/6 and +32% at 2π/3, where a sine of amplitude 100% gives 50% and 87%. The curve is odd-like in θ with sharp peaks at ±π/2. Phase control and sign reversal stand.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Would settle it:** Replace 'sinusoidal' or show a fit.
- **Summary:** Fig. 3c is sharply peaked, not sinusoidal.

### D-03: One polarity is resistive from nearly zero current.

**Claim (verbatim).** "reaching ηS ≈ 1 at Vac ≈ 0.13 ∆/e (Fig. 3c)" (p.6; Conclusions)

**Internal evidence.** Fig. 3d,e show zero voltage up to about 0.45–0.5 µA in one direction and a finite slope from near zero current in the other, so η_S is close to 1 if switching current means onset of voltage. The criterion, voltage resolution and number of sweeps are not stated, and the caption gives 0.12 Δ/e for panel c against 0.13 in the text.

**Literature.** A 100% efficiency under biharmonic drive was reported in an SNS-type junction (C-001) and predicted for tunnel junctions (C-003).

**Alternatives.** If switching current meant the large jump to the gap state, η would be near zero; the paper uses the onset definition consistently.

**Standard practice.** State the voltage threshold (P-18). Optional: switching statistics.

**Strongest reading.** η_S near 1 within the voltage resolution of panels d and e.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c–e; C-001
- **Summary:** One polarity is resistive from nearly zero current.

### D-04: Opposite polarities are visible.

**Check.** At θ = +π/2 the supercurrent branch is larger for positive current (Fig. 3a) while the quasiparticle trace conducts first for negative bias (Fig. 2a).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.6
- **Summary:** Opposite polarities are visible.

### D-05: Both polarities follow from the same larger waveform peak.

**Claim (verbatim).** "This polarity inversion highlights complementary underlying physics" (p.6)

**Internal evidence.** No calculation is offered for 'multi-photon phase locking' of Cooper pairs.

**Literature.** None cited.

**Alternatives.** At θ = +π/2 the larger excursion is negative: it brings negative bias to the gap edge sooner (quasiparticles conduct) and suppresses the negative critical current more (supercurrent survives positive). One classical waveform gives both.

**Standard practice.** A model separating the two explanations (P-6).

**Strongest reading.** The polarities are opposite, as observed; no distinct physics is needed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI 4, SI 6; Figs. 2a, 3a
- **Would settle it:** A simulation or measurement the single-waveform picture cannot explain.
- **Summary:** Both polarities follow from the same larger waveform peak.

### D-06: Slope of about 25 Ω is visible.

**Check.** About 11–12 µV at 0.45 µA gives about 25 Ω = 0.15 × 160 Ω.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.6
- **Summary:** Slope of about 25 Ω is visible.

### D-07: An overdamped simulation gives a qualitatively similar branch; no quantitative or photon-specific test.

**Claim (verbatim).** "This feature originates from photon-assisted phase-slip dynamics, as validated by RSJ circuit simulations" (p.7)

**Internal evidence.** Fig. 3f shows a one-sided dissipative branch. But the model has no capacitance although βC ≈ 200 (SI 1); it is run at ω = 0.001, a quasi-static limit with nothing photonic; its source resistance is 0.05 in Fig. 3f and 2 in the Fig. 14 caption, and the drive is RsIc/3 versus Ic/3; its current-axis units are hard to reconcile with the model; and no slope is compared with 0.15 RN. The text also cites Ext. Data Fig. 6 as simulation, but it is single-tone experimental data.

**Literature.** No source is cited for the assignment.

**Alternatives.** Thermal or noise-activated phase diffusion in an underdamped junction, or circuit-environment damping, could give a finite-slope branch.

**Standard practice.** A capacitive (RCSJ) simulation with measured parameters (P-17).

**Strongest reading.** Phase dynamics under an asymmetric drive can produce a one-sided resistive branch. The attribution is not used in the abstract or Conclusions (p.9), and the branch itself (D-06) is measured, so every headline conclusion stands with this caveat.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.7; Fig. 3f; SI 1, SI 7, Fig. 14
- **Would settle it:** RCSJ simulation with C, RN, RS and calibrated drive compared quantitatively with Fig. 3d,e.
- **Summary:** An overdamped simulation gives a qualitatively similar branch; no quantitative or photon-specific test.

## Group D summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see Depends on lines
- Registry changes made in this phase: none
