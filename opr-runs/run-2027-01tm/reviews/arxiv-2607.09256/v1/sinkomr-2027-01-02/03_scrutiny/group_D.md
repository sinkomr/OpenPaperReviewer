# Phase 3: Group D, Temperature and frequency dependence

### D-01: Increase on cooling

**Claim (verbatim).** "Cooling down the tellurene devices results in substantial (by two orders of magnitude) increase of the current magnitude." (Sec. IV, Figs. 5, 7; Abstract)

**Internal evidence.** Only UG = −2 V appears at 300 K and at low T. From refits (nA/W), 300 K: J0 = −52, JL1 = 34; 50 K: −1.5×10^4, 1.7×10^4; 4.2 K: −8.3×10^3, 1.1×10^4. Ratios 160–500. The increase is not monotonic: at −2 V the 4.2 K values are smaller than at 50 K. Which CNP defines UG at low T is not stated, although Fig. 1(d) shows the resistance peak moving from ≈−10 V to ≈+1.5 V; cryostat optics differ (170 against 75 mm mirror) and the spot size there is not given.

**Literature.** No outside support needed.

**Alternatives.** Normalisation (spot size, converting resistance) could change values by a factor of a few, not by 100.

**Standard practice.** Intermediate temperatures and a second device (P-9).

**Strongest reading.** The signal of sample #B at 2.54 THz is two orders of magnitude larger at 50 and 4.2 K than at 300 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** At the one gate voltage shared by 300 K and low temperature the terms grow 160–500 times, far more than plausible normalisation errors; one device only.

### D-02: Low-temperature fits

**Claim (verbatim).** "Alike at room temperature, see Fig. 5, the data can be well fitted by Eq. (3) with comparable magnitude of all contributions." (Sec. IV, Fig. 7)

**Internal evidence.** Refits reproduce the curves. In Fig. 7(b) the markers give JL1 = (1.2 ± 0.4)×10^3 and JL2 = −(3.39 ± 0.04)×10^4 nA/W, a ratio near 30. The dot-dashed JL2 curve has amplitude 3.3×10^4, equal to the data, and the dotted JL1 curve 2.4×10^4, ten to twenty times the data. So the ×10 belongs to JL1, not JL2 as the caption says; taken literally the caption would understate JL2 tenfold.

**Literature.** Not applicable.

**Alternatives.** None needed.

**Standard practice.** Correct figure annotation (P-8).

**Strongest reading.** Eq. (3) fits all six panels.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7(b)
- **Would settle it:** Correct the ×10 note of Fig. 7(b).
- **Summary:** The fits hold, but magnitudes are not always comparable, and the caption of Fig. 7(b) attributes the ×10 magnification to the wrong curve.

### D-03: τ² explanation of the temperature dependence

**Claim (verbatim).** "This behavior also follows from Eq. (11) which give j ∝ τtr2 for ωτtr ≤ 1." (Sec. VI, p. 11)

**Internal evidence.** j ∝ τ² holds only while ωτ ≪ 1, and cooling lengthens τ. For τ²/(1 + ω²τ²) at fixed other parameters, the largest gain from any increase of τ is (1 + x²)/x² with x = ωτ at 300 K:

| ωτ at 300 K | largest gain |
|---|---|
| 0.1 (paper, electrons) | 101 |
| 0.17 | 36 |
| 0.4 | 7 |
| 1 (paper, holes) | 2 |

The compared data are at UG = −2 V (hole side) and grow 160–500 times. The condition ωτ ≤ 1 is justified in the text by room-temperature mobilities, which do not apply at 4.2 K: a 100-fold τ² gain from ωτ ≈ 1 would need τ ten times longer, i.e. ωτ ≈ 10. If ωτ stays ≤ 1, the gain is at most about 50 (electrons) and 1 (holes). The second term of Eq. (11) has its own ω dependence; a cancellation between the two terms at 300 K could give a larger ratio, but that is not the τ² law invoked, and it is not shown.

**Literature.** The skew-scattering theory the paper cites says single-phonon scattering gives no conventional skew [C-003], so the asymmetry factors may themselves change strongly with T.

**Alternatives.** Changes of the skew factors Ξ, Λ with the dominant scatterer, of carrier type, or of UCNP could produce the rise. The paper does not evaluate any.

**Standard practice.** A quantitative comparison with measured mobility (P-6).

**Strongest reading.** A longer τ can contribute to the rise; it cannot by itself account for it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. VI, Eq. (11), Fig. 5(b), Fig. 7(a),(d)
- **Would settle it:** Low-temperature mobility at the measured gate voltages and an Eq. (11) calculation with it.
- **Summary:** With the paper’s own ωτ at 300 K, the invoked τ² law cannot give the observed 160–500-fold rise: the Drude factor gains at most about 2× for holes, 100× for electrons.

### D-04: Field-factor explanation of the frequency dependence

**Claim (verbatim).** "We attribute this result to the fact that the square of the THz electric field acting on carriers and causing the current in our structures, |E|2 , differs from Ps by a frequency dependent factor." (Sec. VI, p. 11)

**Internal evidence.** No refractive-index or field estimate is shown. Estimate of this review: tangential E is continuous across a 30 nm film, so the field is set by the surroundings, here a p+ Si wafer 90 nm below. For a good conductor |E_surface/E_inc| ≈ 2|Zs|/Z0, with |Zs| = sqrt(ωµ0/σ). Assuming σ = 10^5 S/m (not given in the paper): |Zs| ≈ 6.9 Ω at 0.6 THz and 12.6 Ω at 2.02 THz, so |E|² ∝ f and rises about 3.4×, opposite to the observed fall. The flake’s own index changes this by well under 1%. The conclusion weakens for a lightly doped wafer and ignores near fields of the metal contacts.

The two current terms also scale differently with frequency (C-07), which one common field factor cannot produce.

**Literature.** None cited.

**Alternatives.** Different mechanisms or heating with their own frequency dependence; laser calibration.

**Standard practice.** Field coupling should be modelled for a layered substrate (P-10).

**Strongest reading.** The paper presents this as tentative and asks for further study; it remains a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III (p+ Si substrate), Sec. VI
- **Would settle it:** A transfer-matrix calculation of the field at the flake for the actual wafer, or a reference photocurrent on the same substrate.
- **Summary:** No field calculation is given; a conducting substrate would control the field in a 30 nm flake and plausibly gives the opposite frequency trend.

## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
