# Group A: Sample and drive

### A-01: material structure and dimensionality

**Claim (verbatim).** "Ca0.4Sr0.6CuO2 shares a similar crystal structure with the parent compound SrCuO2, hosting pairs of Cu-O chains. With a weak inter-chain coupling [84–86], the electronic properties of Ca0.4Sr0.6CuO2 are largely determined by the one-dimensional Cu-O chain." (p. 2)

**Internal evidence.** No structural or composition data for the measured crystal are shown.

**Literature.** For the parent SrCuO2, the neutron abstracts give zigzag chain pairs with frustrated coupling |J'| of at most about 0.1 J [C-004] and J = 226 meV [C-005], which supports weak magnetic interchain coupling. [86] measures Sr1.9Ca0.1CuO3, a different compound [C-006], although its abstract notes similar spin-gap behaviour in zigzag Sr0.9Ca0.1CuO2; the paper's reference list prints CuO2. None of the three concerns Ca0.4Sr0.6CuO2.

**Alternatives.** Ca substitution introduces bond disorder, which [C-006] reports to open a spin gap; its effect on charge coherence at x = 0.4 is not discussed.

**Standard practice.** A composition and orientation check of the crystal (P-9) would normally be reported.

**Strongest reading.** SrCuO2 is a quasi-1D chain compound; the substituted crystal is assumed to be similar.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-005; C-006
- **Would settle it:** diffraction and composition data for the crystal, or a cited study of this composition.
- **Summary:** Parent-compound support only; one cited work concerns a different compound.

### A-02: charge-transfer gap

**Claim (verbatim).** "Ca0.4Sr0.6CuO2 has a charge transfer gap of 2.1 eV." (p. 2)

**Internal evidence.** Fig. S4 plots (alpha h nu)^0.5 / h nu from microscope reflectivity. The plotted quantity falls from about 1.3 at 1.4 eV to a minimum near 2.13 eV, then rises. An absorption onset rises with photon energy, so the line through the falling branch to a minimum does not locate an onset. Kubelka-Munk is a diffuse-reflectance (powder) transformation, and its use on a crystal surface is not justified in the text.

**Literature.** An optical study of the parent SrCuO2 reports gap features of 1.42 eV along the chains and 1.77 eV perpendicular at 300 K [C-003].

**Alternatives.** The 2.13 eV minimum may be a reflectance feature rather than the gap.

**Standard practice.** Gap values for such crystals normally come from Kramers-Kronig analysis or ellipsometry (P-6).

**Strongest reading.** The gap is of order 1.5 to 2 eV, so H4 (1.42 eV) is near or below it and H8 and higher are above it. H6 (2.13 eV) sits at the quoted gap itself.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4; C-003
- **Would settle it:** polarized reflectivity of the crystal with Kramers-Kronig analysis.
- **Summary:** Fig. S4's falling curve does not determine an absorption onset.

### A-03: second harmonic is a weak probe

**Claim (verbatim).** "At such low intensity, the 1.75 µm beam only perturbs the 3.5 µm-driven high-harmonic generation process, without significantly modifying the underlying electronic dynamics nor generating harmonics alone." (p. 2)

**Internal evidence.** The intensity ratio is 20 MW/cm2 to 0.6 TW/cm2 = 3.3e-5 (field ratio 5.8e-3, i.e. 1/173). In Fig. S1 the odd peaks with and without the second harmonic overlap, which supports a weak perturbation. The even peaks are however large: H6 about 0.25 against neighbors 1.0 and 0.9; H8 0.28 against 0.9 and 0.28. In the paper's own model the two-color phase sigma = integral v A2 dt, evaluated here with v = (dx/dt)/2 and A2 = E2/(2 Omega), is at most about 0.02 rad, giving even/odd of order tan^2(sigma) = 1e-6 to 3e-4. No spectrum of the second harmonic alone is shown.

**Literature.** In silicon a second harmonic of relative intensity 9e-4 (27 times this ratio) produced even/odd ratios of 0.084 to 1.65 [C-002], so solids can respond far more strongly than a single-trajectory estimate.

**Alternatives.** The estimate may be too small (many-body response, both carriers, internal fields); or the second-harmonic intensity on the sample, or in the Fig. S1 spectrum, differed from the stated value.

**Standard practice.** Show that even-harmonic yield scales linearly with second-harmonic intensity (P-11).

**Strongest reading.** The second harmonic does not visibly change the odd harmonics at the delay shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. S1; SI II (two-color phase); C-002
- **Would settle it:** even-harmonic yield versus second-harmonic intensity.
- **Summary:** Odd harmonics unchanged; even-harmonic strength is unexplained and perturbative scaling is not shown.

### A-04: non-perturbative driving

**Check.** Fig. S2 fitted exponents (1.0 to 2.5) are far below the orders 4 to 11 over 0.30 to 0.57 TW/cm2. The lowest points fall below the fits, and the two-color setting used for even orders is not stated, but neither changes the conclusion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fitted exponents are far below the harmonic orders.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
