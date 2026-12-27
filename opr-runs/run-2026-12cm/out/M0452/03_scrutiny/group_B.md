# Group B: STO cavity and Fe reference

### B-01: bare STO modes

**Check.** Fig. S9 shows eight dips from about 3.4 to 18.4 GHz at a nearly constant spacing of 2.1-2.2 GHz, as thickness modes of a 0.5 mm slab with permittivity near 19000 should (c/2L sqrt(eps) = 2.19 GHz).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S9, Eq. 1
- **Summary:** Bare-STO dips are evenly spaced as thickness modes should be.

### B-02: Vendik-Zubko description and parameters

**Claim (verbatim).** "Optimal fit parameters for the Vendik-Zubko model were found to be Tc = 39.6 K, ϵ00 = 3043, θF = 179.8 K and ξst = 0.033." (p. 18)

**Internal evidence.** Fig. 2d shows a close fit below 50 K. Eq. 9 as printed reads eta = (thetaF/Tc) sqrt(1/16 - 0.01(thetaF/Tc) + (thetaF/Tc)^2) - 1. It contains no temperature, so Eqs. 6-9 cannot give any temperature dependence. With eta = (thetaF/Tc) sqrt(1/16 + (T/thetaF)^2) - 1 (the form this review takes to be intended; recalled, not verified against [62]) the quoted parameters give eps = 18800 at 4 K, matching Fig. 2d, so the curves were evidently computed with a temperature-dependent expression.

**Literature.** [62] could not be opened.

**Alternatives.** A typesetting error is the ordinary explanation; the plotted curve rules out that the printed form was used.

**Standard practice.** Model equations should be reproducible as printed (P-1).

**Strongest reading.** The fit and parameters are usable once Eq. 9 is corrected.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 9, Fig. 2d
- **Would settle it:** the corrected equation and the fitting code.
- **Summary:** Fit matches the data, but Eq. 9 as printed has no temperature and cannot reproduce it.

### B-03: quarter-wave argument

**Claim (verbatim).** "The difference in reflection properties between the top and bottom cavity walls of the STO substrate causes a reconfiguration of the mode spectrum, supporting additional quarter-wave resonances at low temperatures." (p. 4)

**Internal evidence.** The text uses this for the "nearly twice as small spacing" in Fig. 2b. A slab with one metal face has f = (2p-1)c/(4L sqrt(eps)), whose spacing c/(2L sqrt(eps)) equals that of the half-wave slab; halving needs both series at once, which one uniform boundary condition does not give. Measured Fe-side spacings (Fig. 3d-f) are about 1.35 GHz at 5 K and 2.6 GHz at 30 K (± 0.2), against 2.2 and 3.3 GHz from the bare-STO permittivity: ratios 0.62 and 0.79, neither 1 nor 0.5.

**Alternatives.** Lateral modes of the 10 x 10 mm slab, resonances of the CPW and sample assembly, or a field that is not a plane wave across the thickness; none is tested.

**Standard practice.** An eigenmode calculation of the metal-backed slab on the CPW, or a check of measured against predicted frequencies (P-5).

**Strongest reading.** The metal film changes the mode spectrum; why the spacing changes is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 3d-f
- **Would settle it:** an electromagnetic simulation of the Fe-side assembly compared mode by mode with the data.
- **Summary:** Quarter-wave boundaries alone do not halve spacing, and measured spacings match neither simple case.

### B-04: the Si reference as a stand-in

**Claim (verbatim).** "...maintaining nearly identical structural properties as the Fe film deposited on the bulk single crystal STO substrate." (pp. 5-6)

**Internal evidence.** No RHEED, XRD or VSM is shown for the Si/STO(10 nm)/Fe film. Its zero-field resonance is 10.4 GHz at 300 K (Fig. 2f). From f = (gamma/2pi) sqrt(Hk (Hk + Ms)), with mu0 Ms = 2.14 T and gamma/2pi = 28-29.4 GHz/T, this needs mu0 Hk = 57-63 mT, against 37-40 mT for the film on bulk STO, which predicts 8.0-8.7 GHz. Temperature does not obviously explain it, since the 37 mT is a 10 K value and anisotropy normally falls on warming.

**Alternatives.** Different strain, mosaic or interface anisotropy on the thin STO template.

**Standard practice.** Characterize the reference as the main sample (P-13).

**Strongest reading.** A film grown by the same recipe, without cavity resonances below 20 GHz; its magnetic equivalence is not shown and one indicator points against it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f, sec. 2, Fig. S8
- **Would settle it:** XRD and VSM of the reference film.
- **Summary:** No structural data for the reference; its zero-field frequency implies a different anisotropy field.

### B-05: Gilbert damping

**Check.** alpha = 1.8e-3 at 300 K is quoted without uncertainty, and no linewidth-against-frequency data or fit is shown (P-7, P-9). The value is plausible for epitaxial Fe; it has not been shown here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: sec. 3.2, Eq. 2
- **Would settle it:** the linewidth-frequency plot with fit and uncertainty.
- **Summary:** Damping constant is quoted with no data, fit or uncertainty.

### B-06: cause of the temperature trends

**Claim (verbatim).** "...the decrease in resonance linewidth, are directly associated with the temperature dependence of saturation magnetization and magnetocrystalline anisotropy energy." (p. 6)

**Internal evidence.** Fig. 2e shows mu0 dH0 rising on cooling, from about 4.2 mT at 300 K to 8-9 mT below 50 K. The sentence before it on p. 6 says the linewidth increases. So there is no decrease with decreasing temperature. Ms changes by about 1% over 10-300 K (Fig. S8c), too little to account by itself for a doubling of the linewidth; no Kc(T) is measured.

**Literature.** [67] not opened.

**Alternatives.** Temperature-dependent inhomogeneity or strain from the STO template; relaxation by impurities.

**Strongest reading.** The slope rises slightly on cooling and the linewidth roughly doubles; the cause is not established.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2e, Fig. S8c
- **Would settle it:** Kc(T) and a linewidth analysis.
- **Summary:** The figure shows linewidth increasing on cooling, and the stated cause is not demonstrated.

## Group B summary

- Verdicts: 1 Supported, 1 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04
- Registry changes made in this phase: none
