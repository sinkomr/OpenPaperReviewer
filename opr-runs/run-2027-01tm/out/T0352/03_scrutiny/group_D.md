# Group D: Higher-order noise statistics

### D-01: Non-Gaussian distribution near T*

**Claim (verbatim).** "close to T ∗ , fluctuations have strong deviations from linear distribution, indicating a non-Gaussian distribution of resistance fluctuations" (Sec. II.B)

**Internal evidence.** Fig. 3(b) departs from the Gaussian line above δR² ≈ 50 Ω² (more than about 3σ), while 3(a) and 3(c) follow it. Sample II shows κ > 0 at the same temperatures.

**Literature.** No source was checked; the observation does not depend on one.

**Alternatives.** A few switching fluctuators (the steps in the 100 K trace) or temperature-controller excursions give such tails. These concern origin, not the observation.

**Standard practice.** The temperatures of 3(a-c) and the detrending should be stated (P-4).

**Strongest reading.** The distribution near T* has excess tails.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b)
- **Summary:** Excess tails are visible near T*.

### D-02: PDF broadening as a consequence of non-Gaussianity

**Claim (verbatim).** "the PDF broadens (growth in σ), which is a direct consequence of non-Gaussian fluctuations in the resistance noise" (Sec. II.B)

**Internal evidence.** Fig. 3(d) shows the broadening. But width and shape are independent properties: a Gaussian can broaden. Panels 3(a-c) would also not fit a single density normalization. From slope and intercept, σ² = X0/(2 ln10 × Y0) with X0 the zero crossing and Y0 the intercept: σ = 1.99, 2.40, 1.78 Ω. P(0)σ = 15800, 6800, 14800 (arbitrary units). For a density in δR/R with R the sample resistance, P(0)σ_R = R/√(2π), which would put R at T ~ T* at less than half its value at T > T*, whereas R rises on cooling (Fig. 1(d)). This holds only if P is a density normalized the same way in all three panels, which the paper does not say; with histogram counts or another binning the heights are not comparable. It is therefore not counted as an error.

**Alternatives.** Different binning or normalization per panel; not stated.

**Standard practice.** One definition of P with units (P-6).

**Strongest reading.** The distribution broadens near 100 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a-d), Fig. 1(d)
- **Would settle it:** the definition and normalization of P and the temperature and R of each panel.
- **Summary:** Broadening is shown, but it does not follow from non-Gaussianity; the normalization of Fig. 3(a-c) is not stated.

### D-03: Excess kurtosis peak

**Claim (verbatim).** "k exhibits a pronounced peak near the T ∗" (Sec. II.B)

**Internal evidence.** Fig. 3(h): 10.4 ± 0.7 at 97 K, about 0 far away, with error bars; sample II about 7 at 97 K. The second spectra are plotted to about 6 Hz although the stated band ends at 1 Hz; the method of the error bars is not given.

**Alternatives.** Concern origin, treated in D-04.

**Standard practice.** Octave choice and estimator details would be usual (P-4); optional for the peak itself.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(h), Fig. S2(d)
- **Summary:** The kurtosis peak is shown with error bars and seen in two crystals.

### D-04: Correlated fluctuations

**Claim (verbatim).** "This unambiguously denotes correlated fluctuations close to the T ∗ , where the fluctuations are slow." (Sec. II.B)

**Internal evidence.** Non-Gaussianity is shown (D-03). A non-zero second-spectrum excess also arises when the sample's noise comes from a small number of fluctuators, without cooperative correlation between them, or from a common external drive such as temperature (C-06). No size dependence or correlation measurement separates these.

**Literature.** The paper cites [47] for the method; it was not opened and nothing here rests on it.

**Alternatives.** Sparse two-level switching; temperature drift; contact noise. None is tested (P-3, P-8).

**Standard practice.** Current scaling, contact configuration and size or geometry tests.

**Strongest reading.** The fluctuations near 100 K are non-Gaussian, which is consistent with, but does not establish, correlated dynamics.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(h), Sec. II.B
- **Would settle it:** noise against current, sample volume and temperature-noise reference at 97-100 K.
- **Summary:** Non-Gaussianity is shown; correlation is one of several explanations.

### D-05: Direct signature of a phase transition with spatial correlation

**Claim (verbatim).** "This is a direct signature of a phase transition accompanied by spatial correlation near T ∗" (Sec. II.B)

**Internal evidence.** All the data are resistance time series of a whole crystal; nothing spatial is measured.

**Literature.** That similar second-spectrum features appear at other transitions does not make the feature specific to transitions.

**Alternatives.** As D-04.

**Standard practice.** A thermodynamic or structural probe (P-5).

**Strongest reading.** Non-Gaussian noise peaks near T*, as it can near a transition.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(h)
- **Would settle it:** specific heat, susceptibility or diffraction showing a transition, and a spatially resolved probe.
- **Summary:** Non-Gaussian statistics are not specific to a phase transition and carry no spatial information.

### D-06: Number-density fluctuations dominate

**Check.** The argument assumes mobility fluctuations are fast and average out; long-lived defect or domain scattering changes mobility slowly, and no Hall or gate measurement separates the two. Eq. 6 also writes the cross term as a product of means, ⟨δn⟩⟨δµ⟩, which vanishes identically.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Eq. 6
- **Would settle it:** Hall-voltage noise, or noise against carrier density.
- **Summary:** The conclusion rests on an untested assumption about mobility noise.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
