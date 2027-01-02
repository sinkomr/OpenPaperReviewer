# Phase 3: Group E: Condensation magnetization and superconducting-state details

### E-01: No magnetic signature at superconducting onset in the maps

**Claim (verbatim).** "absent is any distinct magnetic signature associated with the onset of superconductivity." (pp. 5-6)

**Internal evidence.** Neither map shows a step along the superconducting contour; the diminished patch at mid D is treated separately.

**Literature.** Ref. [39] finds the chirality inherited from the parent state [C-002].

**Alternatives.** A step below the pixel noise would be missed; E-02 addresses this.

**Standard practice.** P-10.

**Strongest reading.** As written, at map sensitivity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b; Fig. E3c
- **Summary:** At the signal-to-noise of the maps no contour-following step is visible.

### E-02: Bound of 0.1 µB per carrier

**Claim (verbatim).** "high resolution measurements of the magnetization across the superconducting transition place an upper bound on the ‘condensation magnetization’ of 0.1µB per carrier" (Abstract)

**Internal evidence.** Digitizing Fig. 4f at 600 dpi (±0.03): m averages 1.01 (s.d. 0.04) for n_e = 0.615-0.71×10^12 cm^-2, inside the zero-resistance interval, and 0.99 for 0.72-0.76, so there is no step at the high-density boundary. Near the low-density boundary m has a smooth hump: 1.23 at 0.599 (R_xx about 1 kΩ, outside the interval), 1.14 at 0.611 where R_xx reaches zero, 1.00 by 0.625. No jump coincides with the transition, and the values inside the interval stay within about 0.1 of the rest. The stated noise floor, about 5 nT, is 0.11 µB at n_e = 0.65 where 45 nT corresponds to 1 µB; averaging over the interval lowers it. The data are one spatial point, one D and one sweep protocol, and no step fit or uncertainty is given.

**Literature.** Ref. [5] computes changes of magnetization on entering the superconductor of -0.12 to +0.42 µB per electron for its five cases [C-013].

**Alternatives.** The hump sits where m is still rising from zero with the onset of valley polarization (about 0.55), which accounts for it without pairing. A calibration scale error multiplies a step near zero and would not bring it to 0.1. A 2 V square wave may affect the state (A-03).

**Standard practice.** A stated fit of a step at each boundary with its uncertainty, repeated at other D (P-2, P-10). This is a missing uncertainty, not a reason to change the verdict.

**Strongest reading.** As written, for the measured trajectory; the clean test is the high-density boundary.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e,f; p. 7; C-013
- **Summary:** No step at either edge of the zero-resistance interval beyond about 0.1 µB, clearest at high density; no uncertainty analysis is given.

### E-03: m equals 1 µB across the superconducting regime

**Claim (verbatim).** "the magnetization is indistinguishable from 1 µB /carrier across the entire superconducting regime" (p. 7)

**Internal evidence.** Inside the zero-resistance interval of Fig. 4f the trace is 1.0 apart from a rise to about 1.14 at its low edge (E-02). The text limits itself to 'the trajectory indicated', but 'entire superconducting regime' is broader; the Fig. 4c image fit reaches 2.0 µB per carrier (Fig. E2d).

**Literature.** None needed.

**Alternatives.** Background subtraction at a 5 V swing or the smoothing of the inversion could shift the Fig. E2d value.

**Standard practice.** P-2.

**Strongest reading.** About 1 µB per carrier along the D = 1.02 V/nm trajectory.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f; Fig. E2d
- **Would settle it:** Reconcile Fig. E2d with Fig. 4f, with uncertainties.
- **Summary:** Holds to about 0.15 µB along D = 1.02 V/nm; the Fig. 4c fit at D = 1.05 peaks at 2.

### E-04: Vanishing orbital part with spin locked to valley

**Check.** g·S = 1 µB per electron for full spin polarization; spin-valley locking is supported by [C-014]. The wording 'consistent with' is appropriately limited.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f; C-014
- **Summary:** 1 µB per carrier is the spin-only value for a spin-polarized flavour.

### E-05: Bound on superfluid stiffness

**Claim (verbatim).** "this places an upper bound on the superfluid stiffness of ρs ≲ 0.5K [25]." (p. 6)

**Internal evidence.** With ΔB/B = a/(2Λ), B = 500 µT, noise 5 nT and a = 1-2 µm, Λ > a/(2×10^-5) = 5-10 cm, so ρs < 1.2 cm·K/Λ = 0.12-0.24 K. The 0.5 K bound is conservative. The radius used is not stated, and it assumes uniform superconductivity, as the paper says.

**Literature.** Ref. [25] gives the relation and a clear diamagnetic signal in a different device [C-009]; its vortices enter above about 200 µT, below the 500 µT used here.

**Alternatives.** Flux entry would weaken screening and loosen the bound.

**Standard practice.** State a and the field regime (P-2).

**Strongest reading.** As written, given the stated assumption.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-009
- **Summary:** An independent estimate from the stated noise gives a bound at least as tight for micron-scale geometry.

### E-06: Bistability indicates two degenerate magnetic states

**Check.** Fig. 4e (blue) shows two branches of opposite sign and similar size, through the zero-resistance interval. Reversal between two degenerate states is the natural reading; the switching mechanism is left open by the paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e; Fig. E8; C-002
- **Summary:** The two branches are mirror images in sign.

## Group E summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
