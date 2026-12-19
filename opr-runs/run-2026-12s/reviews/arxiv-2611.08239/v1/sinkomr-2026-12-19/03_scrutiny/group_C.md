# Group C: ac susceptibility (Fig. 1)

### C-01: Sharp zero-field drop at 2.1 K

**Check.** Fig. 1, 0 Oe curve (read from the panel; the embedded image is low resolution, about 166 ppi): the diamagnetic drop is centred at Tc ≈ 2.085 K, with a 10–90% width of about 0.01–0.02 K. Reading uncertainty is ±0.005 K. "≈ 2.1 K" is consistent, and [3] reports Tc = 2.14 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1 shows a sharp drop centred at about 2.085 K, consistent with ≈ 2.1 K.

### C-02: Positive χ′ peak in a dc field

**Check.** Fig. 1: for 14, 18, 23, 33 and 44 Oe a positive peak sits at the top of the transition, at Tc(H) ≈ 2.055, 2.02, 1.985, 1.91 and 1.835 K. Heights are about +1.2, +1.3, +1.2, +0.8 and +0.7 × 10^-3 cm³/g (±0.1), against a full-screening magnitude of 6.3 × 10^-3. So the peaks are 11–21% of the screening signal and about 0.02–0.04 K wide. The 50 and 55 Oe curves show no transition above 1.8 K. The peaks are real features in the data as plotted. "Prominent" is a fair word for a feature this size but not for one comparable to the screening step.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Positive peaks of +0.7 to +1.3 × 10^-3 cm³/g appear just below Tc(H) for 14–44 Oe in Fig. 1.

### C-03: The DPE peak "signaling the intermediate state"

**Claim (verbatim).** "a pronounced Differential Paramagnetic Effect (DPE) peak in AC susceptibility … measurements under static DC magnetic fields, signaling the intermediate state" (Abstract; Sec. III A, Fig. 1)

**Internal evidence.** The data are in Fig. 1 (see C-02). The geometry is favourable (A-03: N ≈ 0.1 from the stated dimensions, plausibly 0.01–0.1). The Tc(H) values trace a nearly linear Hc(T) with slope about −136 to −160 Oe/K (from Tc(H) of Fig. 1), giving Hc(2.00 K) ≈ 19–21 Oe and Hc(1.90 K) ≈ 35 Oe, and a parabolic extrapolation of Hc(0) ≈ 195–205 Oe. Order-of-magnitude check from first principles (calculation): for an ellipsoid with demagnetisation factor N, the intermediate state spans (1−N)Hc < H < Hc, so at fixed H the temperature window is N Hc/|dHc/dT| and the slope dM/dH is +1/(4πN). With N = 0.1 (stated dimensions) this gives a window of about 20 mK and a peak of about +0.06 cm³/g, some 50 times the observed +1.2 × 10^-3 cm³/g (N = 0.02, from the screening amplitude alone, would give 3 mK and 200 times). The area under the peak, Hc/(4πρ|dHc/dT|), does not depend on N: it is about 6 × 10^-4 cm³ K/g at 14 Oe rising to 2 × 10^-3 at 44 Oe, against 2 × 10^-5 falling to 1.3 × 10^-5 observed, a factor of 30 to 150 (calculation, recalled density). Slow or pinned domains can lower the amplitude, so this does not exclude the intermediate state, but the paper does not compare the amplitude and width with any expectation, and shows no χ″.

**Literature.** [14] is cited for DPE in elemental Type-I metals (C-007, metadata only; see C-04). In YbSb2 the DPE is one of several criteria used together with κ, M(H) and the order of the transition (C-003, abstract).

**Alternatives.** (1) A weakly pinned low-κ Type-II superconductor, for which M(H) rises from −Hc1 to zero at Hc2, so dM/dH > 0 over the mixed state and χ′ is positive there. For κ near 1, as [3] reports, this is a similar feature. (2) Ac-field heating or frequency dependence, not tested. Nothing in the paper separates these from the intermediate state.

**Standard practice.** χ′ and χ″ against dc field at fixed T; frequency and ac-amplitude dependence; M(H) with demagnetisation correction (P-25, P-26).

**Strongest reading.** Reproducible positive χ′ peaks at Tc(H) for 14–44 Oe on Xtal1 (H ∥ ab), compatible with an intermediate-state response. Not shown: that the peak is specific to Type I.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; C-003; C-001
- **Would settle it:** χ′(H) and χ″(H) at fixed T, with the frequency and amplitude dependence, plus M(H) on the same crystal.
- **Summary:** Positive χ′ peaks are shown, but their amplitude and width are not compared with the intermediate state and a weakly pinned Type-II alternative is not excluded.

### C-04: DPE in elemental Type-I superconductors

**Check.** [14] (Hein and Falge, Phys. Rev. 123, 407 (1961), "Differential Paramagnetic Effect in Superconductors") was confirmed only at the record level (C-007); the full text is not open. The statement is consistent with the use of DPE as a Type-I criterion in the YbSb2 paper (C-003, abstract). This is recollection of the field, not verification of [14].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** The title of [14] matches and DPE is a recognised Type-I criterion, but [14] itself was not opened.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03 (F-01, F-02, F-03)
- Registry changes made in this phase: none
