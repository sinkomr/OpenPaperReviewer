# Group B: Zero-field temperature dependence

### B-01: minimum frequencies at TM

**Check.** Fig. 2c shows both minima at 255 K, near 92 and 263 GHz. Table I values reproduce them: v0 km/2π = 246.5 GHz and sqrt(246.5² + 92²) = 263 GHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figure, text and dispersion law agree.

### B-02: agreement with THz data

**Check.** In Fig. 2c the k = 0 points follow the dashed THz line below TM; above TM they sit up to about 10 GHz higher near 310 K. The abstract of [37] (C-009) confirms THz data from 4 to 325 K on hematite samples with different annealing treatments. "Agrees well" holds at the plotted precision.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The trend matches, with a small offset at the highest temperatures.

### B-03: origin of the intensity maximum

**Claim (verbatim).** "This enhancement can be attributed to the combined effects of increased thermal magnon population and enhanced spin susceptibility near the spin-reorientation transition." (Sec. II.2)

**Internal evidence.** Stokes intensity scales with n+1 ≈ kT/hf here. With f = 322 GHz at 100 K, n+1 = 7.0; with f = 263 GHz at 255 K, n+1 = 20.7; ratio 3.0. Fig. 2d gives about 0.30 and 1.05 (±0.05), ratio 3.5. Population therefore covers most of the rise. At 350 K (f ≈ 350 GHz) n+1 = 21.3, the same as at TM, but the intensity is about 0.6, so another factor acts above TM.

**Literature.** No citation.

**Alternatives.** Change of the Raman coupling with spin orientation, absorption or resonance conditions with temperature, and collection efficiency are not tested (P-7).

**Strongest reading.** Thermal population explains most of the rise below TM; a susceptibility contribution is possible and not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,d
- **Would settle it:** intensity divided by n+1, or Stokes/anti-Stokes analysis, against a calculated coupling.
- **Summary:** Population accounts for the rise below TM; the susceptibility part is untested.

### B-04: linewidth broadening

**Claim (verbatim).** "The linewidth, characterized by the full width at half maximum, also broadens near TM, indicating enhanced damping and stronger magnetic fluctuations at the phase boundary." (Sec. II.2)

**Internal evidence.** No linewidth is plotted or tabulated, and the instrumental resolution is not given. The spectra in Fig. 2b do not allow a FWHM comparison.

**Alternatives.** A temperature gradient in the laser spot would also broaden lines where df/dT is largest, near TM.

**Strongest reading.** Asserted only.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II.2; paper: Fig. 2
- **Would settle it:** FWHM against temperature with the instrument response.
- **Summary:** The linewidth data are not shown.

### B-05: limiting velocity against temperature

**Claim (verbatim).** "v0 decreases gradually from 25.6 km/s at 10 K to 23.9 km/s at 310 K." (Sec. II.2)

**Internal evidence.** Fig. 2e shows v0 falling from about 25.6 to 23.9 km/s. The first v0 point is near 20 K, not 10 K. There is a step of about 0.6 km/s just above TM (≈24.9 to 24.3), so the fall is not entirely gradual. The caption says error bars are one standard deviation but none are visible in Fig. 2e. The q-FM frequencies above TM, through Eq. (B1), give v0 = 25.2 and 24.9 km/s at 280 and 300 K, against 24.3 and 24.6 in Table I.

**Literature.** Hamdi et al. report saturation at 23.3 km/s at room temperature (C-006). Xu et al. [25] report a limiting 33.2 km/s for wavevectors along another crystal direction (C-001); the paper does not say that its v0 is for k ∥ c or discuss this difference.

**Alternatives.** A temperature dependence of n(λ) enters v0 directly; n is held at 3.13.

**Strongest reading.** v0 for k ∥ c is about 24–26 km/s and falls by several percent from 20 to 310 K, at fixed n.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e; paper: Table I; C-001
- **Would settle it:** v0 with error bars, including n(T).
- **Summary:** The fall is shown, but the start temperature is misstated and no uncertainty is visible.

### B-06: exchange weakening

**Claim (verbatim).** "its slight decrease with temperature suggests a modest thermal weakening of the exchange coupling." (Sec. II.2)

**Internal evidence.** The fall of v0 is about 7% from 20 to 310 K. The molecular-field magnetization with TN = 950 K falls about 3% by 300 K (recomputed from App. C). The parameter fits hold HE fixed at 1040 T at all temperatures, which is not consistent with a weakening of this size unless its effect is neglected.

**Literature.** [12] (C-008) supports exchange as the source of the velocity.

**Alternatives.** Change of n(T) or of lattice spacing.

**Strongest reading.** The fall is compatible with weaker effective exchange stiffness.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e; paper: Sec. II.3
- **Would settle it:** n(T) at 632.8 nm, then v0(T) compared with sublattice magnetization.
- **Summary:** Plausible, but n(T) is not excluded and HE is held fixed.

### B-07: velocity peak at TM

**Claim (verbatim).** "the group velocity at the Raman-selected finite wave vector, vg(km), displays a pronounced nonmonotonic behavior … It reaches a maximum value of 23.3 km/s near TM" (Sec. II.2)

**Internal evidence.** vg is not measured directly: it is v0² km/(2πf) from Eq. (2). Recomputed at 255 K: 24.9² ×10^6 × 6.22×10^7/(2π × 263×10^9) = 2.33×10^4 m/s, which agrees. The peak (≈20 to 23.3 km/s) follows from the measured minimum of f(km) while v0 changes little.

**Literature.** [25] (C-001) reports a q-AFM velocity peak at TM at another wavevector and direction; the abstract of [21] (C-002) reports strong modulation near TM.

**Alternatives.** A non-quadratic dispersion would change the derived value but not the steepening.

**Standard practice.** A second wavevector would test Eq. (2) (P-22); this is optional here because the law is established.

**Strongest reading.** As written, for the velocity derived through Eq. (2).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c,e; C-001
- **Summary:** The peak follows from measured softening and an established dispersion law, and matches other work.

### B-08: CrSBr comparison

**Claim (verbatim).** "is also substantially larger than values reported for emerging two-dimensional antiferromagnetic semiconductors such as CrSBr, approximately 3–4 km/s [38]." (Sec. II.2)

**Internal evidence.** Citation only.

**Literature.** Bae et al. [38] (C-007) give measured group velocities of 1.0 ± 0.1 and 3.0 ± 0.3 km/s along a and 0.7 ± 0.1 km/s along b. The range "3–4 km/s" is not what is reported; the upper measured value is 3.0 km/s. The comparison (hematite faster) still holds.

**Strongest reading.** Hematite's velocity exceeds the 0.7–3.0 km/s reported in [38].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-007
- **Would settle it:** correct the quoted range or cite the source of 4 km/s.
- **Summary:** The comparison holds but the cited values are 0.7–3.0 km/s.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-05
- Registry changes made in this phase: none
