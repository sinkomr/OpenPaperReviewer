# Group E: Coupling and exceptional point

### E-01: Double minimum at 330 Oe

**Claim (verbatim).** "the phonon frequency splits at H = ±330 Oe, but no splitting and a single Lorentzian line shape are maintained at 500 Oe" (Sec. 3.2, Fig. 4a)

**Check.** Fig. 4a and its inset show the double minimum, reproducible at both field signs, and a single minimum off resonance. The plotted off-resonance trace is -500 Oe.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** Two shallow minima at ±330 Oe, one at -500 Oe.

### E-02: g exceeds rate difference

**Claim (verbatim).** "indicating a magnon-phonon coupling with g larger than dissipation rates difference at the resonant field" (Sec. 3.2)

**Check.** The threshold the paper defines is g0 = |km - kp|/2 (Sec. 2.1), 11.1 MHz in Fig. 4d, and the fitted g = 14.3 MHz exceeds it. The sentence's 'dissipation rates difference' (22.2 MHz) is larger than g, a factor-of-2 wording slip. The inference from the splitting is not established: the 0.9 MHz double minimum is far below the hybrid-mode splitting of 14 to 18 MHz, reflection minima follow the zeros, whose real parts are not split for g < 24 MHz (D-03), and Eq. (2) with the implied parameters gives no double minimum.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d; Fig. 4e
- **Would settle it:** A fit showing which feature of Eq. (2), if any, produces the 0.9 MHz double minimum.
- **Summary:** The double minimum does not show that g exceeds the EP threshold; 'difference' should read half the difference.

### E-03: g set by driving field

**Claim (verbatim).** "g∝ h. The h value is determined by the magnetization orientation and the dominant strain component εxy" (Sec. 3.2)

**Check.** Ref. [46] Eqs. (10)-(11) give, for in-plane magnetization, a driving field from eps_xy proportional to cos 2phi0 [C-001]. The statement is supported; the consequence for Fig. 4d is taken up in E-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Dreher et al. give the shear-strain driving field with a cos 2phi dependence.

### E-04: Doublet disappears above 10 degrees

**Claim (verbatim).** "the S11 frequency splits with two resonance peaks when |θ| ≤ 10° and merges with a single Lorentzian peak when |θ| > 10°" (Sec. 3.2, Fig. 4b)

**Check.** Traces at 0, ±5 and ±10 deg show double minima; 15, 20 and -20 deg show one. The -15 deg trace has a shoulder and a minimum. No line-shape fit is shown for 'Lorentzian'.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** Line-shape fits at each angle with a stated resolution criterion.
- **Summary:** Holds at positive angles; the -15 degree trace still has two features.

### E-05: Anisotropy from non-uniform film

**Claim (verbatim).** "We attributed the strong in-plane anisotropy to the non-uniform magnetic film growing on the IDT." (Sec. 3.2)

**Check.** For in-plane magnetization the eps_xy driving field [C-001] goes as cos 2phi (phi the magnetization angle). If phi follows the field angle, g(15 deg) = 12.4 MHz, above the 11.1 MHz threshold, and g(20 deg) = 11.0 MHz, just below it; the plotted values are 8.5 and 6.8 MHz. +theta and -theta traces also differ by up to 5 dB. No structural or magnetic map of the film is shown, and other causes (anisotropy rotating M, other strain components, fixed H off resonance) are not excluded. The attribution is a side explanation: the EP reading rests on the fitted g itself (Fig. 4d), so no conclusion stands or falls with the cause. The departure from cos 2theta is weighed under E-09.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2; Fig. 4b, 4d; C-001
- **Would settle it:** Field-swept data at every angle (so the resonance field is located each time), and a characterisation of the film anisotropy and uniformity.
- **Summary:** No measurement of non-uniformity supports the attribution; no conclusion rests on it.

### E-06: Model reproduces data

**Claim (verbatim).** "The model reproduces the magnon–phonon anticrossing as well as the field-dependent reflection features observed experimentally" (Sec. 3.2, Fig. 4c)

**Check.** Figs. 2c and 4c agree in where the deep dips lie, and parameters inferred by this review reproduce those positions (B-03). Neither map shows a visible anticrossing, no fit parameters are printed, and Eq. (2) does not give the measured double minimum. With damping held fixed, as the constant thresholds of Fig. 4d imply, it also gives nearly equal depths at 0 and 5 deg (g = 14.3, 14.6 MHz), where Fig. 4b shows -34 and -41 dB; per-angle damping rates could account for this.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; Fig. 4c
- **Would settle it:** Cuts of data and model on the same axes with residuals.
- **Summary:** Near-zero positions agree; no anticrossing is visible, the double minimum is not reproduced and no quantitative comparison is given.

### E-07: g crosses intrinsic threshold

**Claim (verbatim).** "𝑔 remains below the reflection-zero EP threshold and above the scattering-pole EP threshold, whereas it crosses the intrinsic-mode threshold 𝑔" (Sec. 3.2, Fig. 4d)

**Check.** The plotted values do bracket g0 = 11.1 MHz between 10 and 15 deg. They come from fits in S7, which is missing; no error bars are given, the thresholds are drawn independent of angle, and g is small against linewidths of tens of MHz, where fit correlations between g and the damping rates are expected to be strong.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Would settle it:** S7 with per-angle fits of the complex data, free damping rates, uncertainties and parameter correlations.
- **Summary:** The fit that yields g and the thresholds is not supplied and has no uncertainties.

### E-08: Reconstructed eigenvalues

**Claim (verbatim).** "the real parts of 𝜆± are split while their imaginary parts are nearly coalesced" (Sec. 3.2, Figs. 4e-f)

**Check.** The stated sign pattern is what Figs. 4e-f show. The magnitudes are not consistent with Fig. 4d: at resonance the splitting is 2 sqrt(g^2 - g0^2), giving 18.0, 19.0, 16.7 MHz at 0, 5, 10 deg, against 13.7, 15.0, 12.3 MHz plotted (which would need g0 = 12.5). The mean of Im lambda is 37.8 MHz at 0-10 deg and 35.9 MHz at 15-20 deg although the thresholds are drawn constant. Fig. 4f is labelled GHz for values that are MHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d, 4e, 4f
- **Would settle it:** The parameter table behind Figs. 4d-f.
- **Summary:** The split/coalesced pattern is as plotted, but the splittings and mean loss do not follow from the plotted g and threshold.

### E-09: Rotation tunes g

**Claim (verbatim).** "Independently, rotating the magnetic field tunes the magnon-phonon coupling strength 𝑔" (Abstract)

**Check.** Angle dependence of magnetoelastic coupling is established [C-001, C-004] and Fig. 4b shows strong angle dependence. The quantitative g(theta) rests on unshown fits and departs from the cos 2theta expectation (E-05).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, 4d; C-001
- **Would settle it:** As E-07.
- **Summary:** The response changes strongly with angle and coupling must depend on it; the plotted g values are not established.

### E-10: Intrinsic-mode EP

**Claim (verbatim).** "driving the intrinsic magnon–phonon eigenmode spectrum across an exceptional point, identified by the exchange between real-part and imaginary-part eigenvalue splitting" (Abstract; Sec. 3.2; Conclusion)

**Check.** Figs. 4e-f are reconstructed from fitted parameters, not measured. The one measured signature named, the loss of the double minimum, has a spacing of 0.9 MHz against reconstructed splittings of 12-15 MHz; intrinsic eigenvalues do not appear as S11 minima when the port loss (gamma/2 about 27 MHz) is comparable with g. Eq. (2) with the parameters implied by Fig. 4 does not give the double minimum (B-03). The verdict is on the material supplied: S7, not available, could change it if its fits resolve g - g0 on both sides. Coalescence of eigenvectors is not probed. The claim may be true: a coupling that falls through |km - kp|/2 at zero detuning does pass an EP of H(0). The paper has not shown that it does.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4b, 4d, 4e
- **Would settle it:** Per-angle fits of measured complex S11 (field and frequency), shown with residuals and uncertainties, with g - |km - kp|/2 differing from zero on both sides by more than its uncertainty.
- **Summary:** The exchange of splittings is computed from unshown fits, and the measured feature offered for it is not the eigenmode splitting.

## Group E summary

- Verdicts: 2 Supported, 4 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: see registry Depends on lines
- Registry changes made in this phase: none
