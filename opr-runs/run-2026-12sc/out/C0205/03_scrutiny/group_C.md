# Phase 3: Group C, Exclusion of mechanisms

### C-01: Strain and heating forms excluded

**Claim (verbatim).** "The first form makes ln(Γ) convex in VG and the other two concave" (Sec. II, p. 4)

**Internal evidence.** Second derivatives: cV² gives +2c; -C/V² gives -6C/V⁴; 2 ln V - V0/V gives -2/V² - 2V0/V³. Stated signs are right. On the extracted data exp(cV²) is clearly worse. exp(-C/V²) is worse overall, though not at 14.5 µA (rms 0.17 against 0.20).

**Literature.** Not applicable.

**Alternatives.** Nonlinear thermal conductance, which the paper notes weakens the dependence.

**Standard practice.** Show the fits.

**Strongest reading.** Those two simple forms are disfavoured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II; Fig. 2b
- **Summary:** The curvatures are as stated, and on extracted data the exp(cV²) and exp(-C/V²) forms fit worse jointly (χ² 179 and 125 against 80).

### C-02: Field-emission form excluded by shape

**Claim (verbatim).** "so over the six orders of magnitude probed each would leave clear deviations from the observed exponential behavior." (Sec. II, p. 4)

**Internal evidence.** No fit is shown. The strain and heating parts of the same sentence are judged under C-01; this block judges the Fowler-Nordheim part. Refit of extracted points (59, after dropping three markers clipped at the top of Fig. 2b) to Γ ∝ V² exp(-V0/V): summed χ² 41 against 80 for exp(aV); rms 0.09-0.20 decades against 0.20-0.27; the ordering holds unweighted. V0 is 148, 122, 109 and 102 V at 13.0-14.5 µA. The paper's premise, a fixed trigger probability per electron, would give one V0 for all currents. Then the pooled fit is worse than an exponential with one common slope (χ² 120 against 89), but curve by curve it is worse only at 13.0 and 14.5 µA and better at 13.5 and 14.0 µA. That is a point against pure emission, not a clear deviation. 'For any β' does not rescue the statement: β only rescales V0, and V0 is what was fitted.

**Literature.** Not applicable.

**Alternatives.** Emission-triggered switching with a current-dependent trigger probability; a mix of emission and another channel.

**Standard practice.** Fit the competing forms and show residuals (P-7).

**Strongest reading.** The single-curve shapes do not discriminate between an exponential and a Fowler-Nordheim law.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; Sec. II
- **Would settle it:** A global fit of emission-triggered and barrier models to the raw counts, over a wider voltage range.
- **Summary:** With a free voltage scale the Fowler-Nordheim form fits each of the four Fig. 2b curves about as well as or better than the single exponential.

### C-03: Estimated emission current

**Claim (verbatim).** "A Fowler–Nordheim [3, 8] estimate using this β for our geometry predicts a field-emission current of order 10−48 A at VG = 9 V, rising to 10−26 A at VG = 17 V." (Sec. II, pp. 4-5)

**Internal evidence.** F = βV/d = 0.643 V/nm at 9 V; bφ^1.5 = 67.4 V/nm; aAF²/φ = 5.7e-3 A; product with exp(-104.8) = 1.7e-48 A. Schottky-Nordheim barrier lowering, omitted, raises this by roughly three orders, which changes nothing at β = 5.

**Literature.** Constants as in Forbes and Deane.

**Alternatives.** Other β or φ.

**Standard practice.** Conditional on β = 5.

**Strongest reading.** As a conditional estimate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: App. B
- **Summary:** Recomputed: about 1.7e-48 A at 9 V and 1.6e-26 A at 17 V for β = 5, φ = 4.6 eV, d = 70 nm, the stated area.

### C-04: Sharp emitters excluded

**Claim (verbatim).** "Only atomically sharp spikes would escape SEM, and these are excluded by the functional-form of the Γ − VG curve argument." (App. B, p. 8)

**Internal evidence.** β ≈ 5 is assumed, not measured. My check of the β ≈ 15 figure: 5.7e-3 A × (β/5)² × exp(-524/β) gives 3.6e-17 A at β = 15, as the paper says. The V0 of 102-148 V that fits Fig. 2b would correspond to β of roughly 30-45 (4.7 kV/V0); that is an illustration, not evidence for such β. Fig. 1b does not resolve sidewall texture at the nanometre scale.

**Literature.** Rocci et al. estimate emission from a 3D field simulation of their own geometry [C-002]; no such emission calculation is made here although a field simulation exists (App. C). [25] could not be opened.

**Alternatives.** Sharp or low-work-function sites (Ga implantation, adsorbates) giving a large effective β.

**Standard practice.** Measured emission characteristic, or high-resolution imaging of the facing walls (P-18).

**Strongest reading.** Smooth protrusions giving β near 5 would emit negligibly.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: App. B; Fig. 2b
- **Would settle it:** A measured gate-wire emission characteristic on the device or a sister device, or TEM of the facing sidewalls.
- **Summary:** The exclusion rests on the shape argument of C-02, which does not hold, and no measurement of the facing sidewalls is shown.

### C-05: Electromechanics alone excluded

**Claim (verbatim).** "the electromechanical forces are strictly even in VG , ruling out an exclusively electromechanical theory" (Sec. II, p. 6; App. C)

**Internal evidence.** The stress tensor is even in the field. With a built-in offset V_off the force goes as (VG - V_off)², which is not even in VG. My estimate: the Fig. 4 asymmetry of 0.2-1.5 decades at about 0.9 decades per volt corresponds to a voltage shift of 0.2-1.7 V, so V_off of order 0.1-0.8 V, a size that contact potentials can reach (judgement, not verified against a source). The shift is not the same at all currents, which argues against a pure offset.

**Literature.** Not applicable.

**Alternatives.** Offset from work-function difference or charge.

**Standard practice.** Find the symmetry voltage.

**Strongest reading.** Pure electrostriction with no offset cannot give the asymmetry.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (C1); Fig. 4
- **Would settle it:** Γ(VG) finely sampled for both signs, to test whether a single offset maps one onto the other.
- **Summary:** Forces are even in the potential difference, which equals VG only if there is no contact potential or trapped charge.

### C-06: Small simulated displacement

**Check.** Fig. 6b gives a gap change of 0.24 nm in 70 nm at 20 V, about 0.3%; the simulation's material constants are not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b-d
- **Summary:** Fig. 6b gives a gap change of 0.24 nm in 70 nm at 20 V, about 0.3%; the simulation's material constants are not stated.

### C-07: 150 pm caption value

**Claim (verbatim).** "never larger than 150 pm for the experiments of the main text." (Fig. 6 caption)

**Internal evidence.** Fig. 6b: 0.24 nm at 20 V scales as V² to 0.17 nm at 17 V, the highest voltage used. The text's 0.6 nm is a displacement, not a gap change.

**Literature.** Not applicable.

**Alternatives.** Different quantity or voltage.

**Standard practice.** State which.

**Strongest reading.** The gap change is of order 0.2 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 6b; Sec. II
- **Would settle it:** Correct the caption.
- **Summary:** The plotted gap change at 17 V is about 170 pm, and the text quotes displacements of 0.6 nm.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04
- Registry changes made in this phase: none
