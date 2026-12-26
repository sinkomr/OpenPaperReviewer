# Group C: Dispersion, fits and calculations

### C-01: δ and δ′ disperse

**Claim (verbatim).** "the magnetic excitations δ and δ′ display a clear momentum dependence" (p. 3; Fig. 3)

**Internal evidence.** LFO peak moves from about 72 to 123 meV; LAFO fitted peak from 22 to 86 meV (Fig. 3(c),(d)).

**Literature.** Not applicable.

**Alternatives.** Changes in phonon overlap or polarization (π at three LAFO points, σ at two) could shift the fitted centre, but not by the whole shift.

**Standard practice.** Adequate.

**Strongest reading.** Both features disperse.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** The shift with momentum is visible in the raw spectra.

### C-02: Reciprocal lattice unit in the caption

**Claim (verbatim).** "1 r.l.u. = 2π/c ≈ 0.186 1/Å" (Fig. 3 caption, p. 4)

**Internal evidence.** For c of about 8.4 Å, 2π/c ≈ 0.75 Å-1. The plotted momenta give 0.186/0.25, 0.36/0.48, 0.695/0.94 ≈ 0.74-0.75 Å-1 per r.l.u. The value 0.186 Å-1 is the momentum at L = 0.25.

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** Recomputable from the lattice constant.

**Strongest reading.** 1 r.l.u. ≈ 0.75 Å-1; the plotted momenta are consistent with that.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3 caption, Fig. 3(c), Fig. 4(b)
- **Would settle it:** Correct the caption.
- **Summary:** The stated unit is four times too small; the plotted momenta are right.

### C-03: Peak position as estimator of mode energy

**Claim (verbatim).** "For this reason the peak position may serve as a better estimate of the mode energy than the fitted value, εq" (p. 3)

**Internal evidence.** For Eq. (1) the maximum of χ″ lies at ω² = [2ε² − 4γ² + √((4γ² − 2ε²)² + 12ε⁴)]/6. For ε = 41, γ = 51 meV it gives 19 meV (plotted star 22); for ε = 89, γ = 23 it gives 86 (plotted 86). The peak therefore depends strongly on γ and is not an estimate of ε; a poorly constrained ε does not make the peak a better estimate of it.

**Literature.** Model fitting of broad RIXS features can impose conclusions on the data (cuprate paramagnons, abstract) [C-006].

**Alternatives.** If the model itself is wrong (two overlapping branches), neither quantity is the mode energy.

**Standard practice.** One would report ε and γ with intervals and state the regime (P-23).

**Strongest reading.** The peak position is better constrained by the data than εq, but measures a different quantity.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1), Fig. 3(d)
- **Would settle it:** A fit comparison on simulated data with known ε and γ.
- **Summary:** In the DHO the peak moves with damping, so it does not estimate the mode energy better.

### C-04: LAFO mode is overdamped

**Claim (verbatim).** "The mode in LAFO is overdamped, γq ≳ εq" (p. 3; also p. 5 (γq ≈ εq))

**Internal evidence.** Eq. (1) is overdamped when γ > ε. Read from Fig. 3(d) and 4(b) (±2 meV), (q in Å-1: ε, γ) = (0.19: 41, 51), (0.28: 59, 49), (0.36: 58, 36), (0.51: 89, 24), (0.70: 89, 23). Only the lowest q has γ > ε; at the two highest γ/ε ≈ 0.27, clearly underdamped. The lowest-q fit visibly misses the data (Fig. 3(b), top trace) and its ε interval is about 18-60 meV.

**Literature.** Model-imposed assumptions affect conclusions on overdamping in RIXS [C-006].

**Alternatives.** A second branch or phonon under the low-q peak could inflate γ.

**Standard practice.** The regime should be stated per momentum (P-23).

**Strongest reading.** LAFO damping is comparable to the mode energy at low to intermediate q, where the 95 % intervals allow γ ≥ ε; near the zone boundary the mode is damped but underdamped. The paper concedes that γ is hard to determine as q → 0 (p. 5), and no conclusion in the abstract or on p. 6 uses the overdamped regime.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1), Fig. 3(d), Fig. 4(b)
- **Would settle it:** Tabulate εq, γq and intervals for every momentum.
- **Summary:** Fitted γ exceeds ε only at the lowest momentum; near the zone boundary it is about a quarter of ε.

### C-05: LFO fitted γ matches width minus resolution

**Claim (verbatim).** "the fitted values of γq are essentially identical to the difference between the peak FWHM and the instrument resolution" (p. 4-5; Fig. 4(b))

**Internal evidence.** FWHM 22-26 meV minus 17 meV gives 5-9 meV; fitted γ 4.5-8 meV. For a narrow Lorentzian (half width γ) convolved with a Gaussian of FWHM G, the total FWHM is about G + 1.07γ, so agreement is expected.

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** Adequate.

**Strongest reading.** The two estimates agree to a few meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(b)
- **Summary:** Numbers agree and follow from the line-shape convolution.

### C-06: LFO dispersion linear over the measured range

**Claim (verbatim).** "which is strongly linear from the lowest measured momentum (∼ 0.18 Å−1) to near the zone boundary" (p. 4; Fig. 3(c))

**Internal evidence.** Points (0.19, 72), (0.28, 83), (0.36, 94.5), (0.51, 111), (0.70, 123). Interval slopes are about 120, 140, 110 and 65 meV·Å, so it is near linear to 0.5 Å-1 and bends after. A straight line through the low points meets q = 0 near 50 meV, far from the near-zero acoustic gap expected; at L = 0.25 the magnon (72) sits on the β phonon (74 meV).

**Literature.** Not applicable.

**Alternatives.** Phonon-magnon degeneracy in the fit at low q could raise the fitted energy there.

**Standard practice.** Fit robustness to phonon constraints should be shown (P-10).

**Strongest reading.** Roughly linear between 0.19 and 0.5 Å-1; the lowest points may be affected by the β phonon.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a),(c)
- **Would settle it:** Refit low-q LFO spectra with the β amplitude fixed from another momentum or polarization.
- **Summary:** Linear only up to about 0.5 Å-1, with a low-q point degenerate with a phonon.

### C-07: Quadratic and linear regimes seen experimentally

**Claim (verbatim).** "This feature, predicted by the ab initio calculations, is observable in the experimentally determined dispersion" (p. 4)

**Internal evidence.** The feature named is quadratic near the zone centre and linear at intermediate momenta. No data lie below 0.18 Å-1, so no quadratic region is measured; the next sentence says only linear behaviour is seen.

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** A quadratic claim needs low-q points.

**Strongest reading.** Only the near-linear intermediate region is observed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(c)
- **Would settle it:** Low-q data (BLS or higher-resolution RIXS) joining the dispersion to q = 0.
- **Summary:** The quadratic regime was not measured.

### C-08: Calculated LFO exchange constants

**Claim (verbatim).** "JO-T = −4.26 meV, between the tetrahedral and octahedral Fe sites" (p. 4)

**Internal evidence.** Value of U, structure, cell and the Heisenberg sign and spin normalisation convention are not in the main text.

**Literature.** Method codes not checked.

**Alternatives.** Exchange values depend strongly on U.

**Standard practice.** U and convergence should be reported.

**Strongest reading.** Cannot be assessed.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** The supplement with U, structural model and Hamiltonian convention, and the inputs.
- **Summary:** Calculation details are only in the unavailable supplement.

### C-09: Al suppresses JO-O but not JO-T

**Claim (verbatim).** "This severely attenuates the effective ferromagnetic super-exchange JO-O to +0.09 meV, but not the localized ferrimagnetic super-exchange, JO-T = −4.37 meV" (p. 4)

**Internal evidence.** How Al is distributed in the model cell and whether JO-O is an average that includes missing bonds are not stated. Dilution reduces the number of bonds, which would not by itself change the Fe-Fe coupling per pair by a factor of 15.

**Literature.** Not checked.

**Alternatives.** A different Al/Li arrangement or averaging convention.

**Standard practice.** The structural model is essential for a substituted compound.

**Strongest reading.** Cannot be assessed.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** The model cell, Al/Li arrangement and definition of the effective J.
- **Summary:** Model details are not available.

### C-10: Measured acoustic branch softens from 123 to 89 meV

**Claim (verbatim).** "the acoustic branch softening from near 123 meV (LFO) to around 89 meV (LAFO) at the zone edge" (p. 4; Fig. 3(c),(d))

**Internal evidence.** At q = 0.70 Å-1: LFO 123 meV (95 % about 120-127), LAFO 89 (about 75-105). The 34 meV difference exceeds the combined interval. The LAFO value rests on a single-DHO fit to a feature where the calculation places two branches (D-01).

**Literature.** Not applicable.

**Alternatives.** Strain or thickness differences are unlikely to move the exchange energy by about 28 %.

**Standard practice.** Intervals should be quoted in the text.

**Strongest reading.** The fitted zone-edge energy is substantially lower in the LAFO film.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c),(d)
- **Summary:** The softening exceeds the fit intervals.

### C-11: Calculations describe the large-q energy and the softening

**Claim (verbatim).** "including the overall energy scale of the acoustic mode at large q, the linear behavior of the dispersion at intermediate q, and the degree of softening induced by the substitution" (p. 4; Fig. 3(c),(d); also 'precisely what is observed')

**Internal evidence.** Read from Fig. 3 (±2 meV): calculated acoustic energy at X is 117 meV (LFO) and 60 meV (LAFO), a softening of 57 meV (49 %). Measured: 123 and 89 meV, 34 meV (28 %). LAFO at large q is about 30 meV (1.5 times) above the calculated acoustic branch. The 117 meV follows the steep branch through its crossing with a flat branch; taking the lowest branch at X (105 meV) instead, the calculated softening is 45 meV, still above the measured 34. LFO agrees roughly at large q, but at 0.19 Å-1 the measured 72 meV is well above the calculated value near 40.

**Literature.** Not applicable.

**Alternatives.** The fitted LAFO peak may mix the acoustic and optical branches, but both are calculated at 60-67 meV at X, below the measured 89. The paper notes quantitative differences (p. 4-5), naming the slope toward the zone centre, not the size of the softening, which it lists as well described.

**Standard practice.** Agreement should be stated with numbers.

**Strongest reading.** The calculation reproduces LFO's large-q energy and the direction of softening, not its size or LAFO's large-q energy.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(c),(d)
- **Would settle it:** A calculated spectral function including Al disorder and both branches, compared with the spectra.
- **Summary:** The plotted calculation softens by 57 meV (45 meV by lowest branch) where the data soften by 34 meV.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 3 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-04, C-10
- Registry changes made in this phase: none
