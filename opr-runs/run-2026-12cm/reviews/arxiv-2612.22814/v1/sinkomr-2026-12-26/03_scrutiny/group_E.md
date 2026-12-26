# Group E: Guided array

### E-01: guided interrogation to 150 ms with spatial readout

**Claim (verbatim).** "Furthermore, we use an optical waveguide to support the atoms against gravity, extending three-site interrogation from 20 to 150 ms without requiring a longer free-fall distance and preserving spatial phase readout." (Abstract)

**Internal evidence.** Fig. 5a images are faint; Fig. 5b shows 30 shots. Because each shot has a free common phase, a plot against the fitted phase can look orderly even without shared phase: in simulations with independent phases per site the fit still reached rms residuals near 0.058 against contrasts of 0.15 to 0.2. This review therefore extracted the plotted points and tested them directly. The paper's likelihood on the real shot pairing gives a log-likelihood of 169.5; 500 fits with sites 2 and 3 shuffled between shots gave a median of 149.5 and a maximum of 159.9 (p ≈ 0.002). The sites do share a phase.

**Literature.** Guided BEC Mach–Zehnder interferometry in an optical waveguide exists at much shorter times [C-004].

**Alternatives.** The shared phase could include guide light shifts and forces; the claim concerns readout, not the source of the phases. An artefact of common detection noise is possible in principle but would not be expected to give fringe-like structure with different site phases.

**Standard practice.** One record, no source variation at 150 ms, no visibility quoted (P-10, P-15).

**Strongest reading.** The claim as written, for one 30-shot record: the three outputs keep a measurable mutual phase relation at 2T = 150 ms.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5; C-004
- **Summary:** A shuffling test on the plotted points confirms a shared phase across the guided sites at 150 ms.

### E-02: guided midpoint contrast

**Claim (verbatim).** "The guided three-site reconstruction gives a wrapped midpoint contrast of 0.606 rad (Fig. 5c), with a local 68% resampling interval of 0.48 to 0.72 rad" (p. 8)

**Internal evidence.** Refit of the plotted points: 0.606 rad; bootstrap 16–84 % range 0.51 to 0.72 rad; unchanged for floors of 1 to 4 %.

**Literature.** None.

**Alternatives.** The quantity is a wrapped magnitude: it is defined only up to sign and branch, and includes all static guide-induced phases. No prediction or control accompanies it.

**Standard practice.** State the source setting and a reference measurement (P-2, P-15).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5b, 5c
- **Summary:** Value and interval reproduce; it is not a calibrated force measurement.

### E-03: 66 µGal half-width

**Check.** Keff T² = 1.81 × 10⁵ rad/(m s⁻²) at T = 75 ms; half of 0.24 rad is 0.12 rad, giving 6.6 × 10⁻⁷ m/s² = 66 µGal. This is a statistical width for a constant acceleration, not an accuracy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Conversion reproduces.

### E-04: arm separation

**Check.** 4ħk/m = 23.5 mm/s; × 75 ms = 1.77 mm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Kinematics reproduce.

### E-05: projected sensitivity

**Check.** 3.17 mrad / 1.81 × 10⁵ = 1.75 × 10⁻⁸ m/s² = 1.7 µGal. The sentence is conditional and labelled a projection. The guided data are far from the condition: scaling the 0.12 rad half-width from 30 to 1838 shots gives about 15 mrad, or about 8 µGal, with about ten times fewer atoms per site.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic is right; the guided record suggests about 8 µGal for the same shot number.

## Group E summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02
- Registry changes made in this phase: none
