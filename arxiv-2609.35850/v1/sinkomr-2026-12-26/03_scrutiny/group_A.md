# Phase 3: Group A

### A-01: Residual lab interaction rate

**Check.** The rate (5.3±0.5)×10⁻³ s⁻¹ is stated with no method, data or citation (P-1, P-2). The authors' earlier paper gives a simulated (4.0±0.6)×10⁻³ s⁻¹ for the same facility [C-001], which is compatible in order of magnitude. The value matters because it bounds how much of the fitted constant term C can be real radiation (C-02, B-04).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II, p.3; C-001
- **Would settle it:** State how the rate was measured, with which sensor and threshold.
- **Summary:** A rate with an uncertainty is given without saying how it was obtained.

### A-02: Absolute interaction rate from the NTD

**Claim (verbatim).** "This complementary measurement provides an absolute determination of the particle interaction rate in the chip" (Abstract; Sec. V; Supp. B)

**Internal evidence.** Supp. B: the NTD rate above 3 MeV, where pulses are fully efficient, is extrapolated to all energies with Geant4, giving A0 = 0.40±0.01 s⁻¹. Integrating the vector histogram of Fig. S2 gives 0.39 s⁻¹ (0.391), with 62% above 3 MeV, so the numbers agree to about 2%. Fig. S1 shows the NTD rate decaying with the source half-life. The raw NTD rate (~0.47 s⁻¹) exceeds A0; the difference is attributed to spurious near-threshold triggers.

**Literature.** Using an independent sensor in place of a pure simulation improves on [C-001], which inferred rates by Monte Carlo.

**Alternatives.** The extrapolated 38% below 3 MeV depends on the simulated geometry; the authors report consistency when the cut is moved to 400 or 500 keV. The ±0.01 appears statistical only (P-3).

**Standard practice.** An NTD spectrum compared with the simulation would show the extrapolation directly; none is shown (P-10).

**Strongest reading.** The NTD measures the high-energy rate directly; the total rate follows with a modest simulation dependence.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Supp. B, Figs. S1, S2
- **Summary:** The high-energy rate is measured and the simulated spectrum integrates to the quoted total; the low-energy part relies on Geant4.

### A-03: NTD calibrated over keV–MeV

**Check.** Supp. A: calibration uses the α peak (MeV), and the analysis threshold, 50% efficiency, is 96 keV. The sensor as operated here did not cover the few-keV range; calibration linearity down to the threshold is not shown (P-4).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supp. A, p.10
- **Would settle it:** Show the NTD calibration and spectrum down to threshold.
- **Summary:** In this setup the NTD is usable above about 100 keV, not over the full keV range.

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
