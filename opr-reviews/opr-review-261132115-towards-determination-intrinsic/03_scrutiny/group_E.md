# Group E: Forward versus back-scattering

### E-01: Upper bound on diffusion; carriers not mobile

**Claim (verbatim).** "The small variation of the linewidth between the two geometries gives an upper bound for diffusion coefficients, D < 0.5 × 10−3 cm2/s, confirming that carriers are not mobile on the time scale of their spin lifetime." (Sec. VIII)

**Internal evidence.** Eq. (8) recomputed: λ = hc/Ep = 765 nm, h²c²/(16π n² Ep²) = λ²/(16π × 2.7²) = 1.60 × 10^-11 cm²; D = 0.5 × 10^-3 cm²/s corresponds to ΔFWHM ≈ 31 MHz, consistent with "few tens of MHz". The formula is the back-scattering Dq² broadening with q = 2nk. The free-γ fits from which ΔFWHM is taken are not shown, but Fig. 8 shows that fixed widths reproduce the back-scattered spectra. Diffusion length l = sqrt(D T2*) is 13 nm (T2* = 3.5 ns) to 23 nm (11 ns), i.e. about 1.4–3.8 aloc, not "1–2" as stated (Sec. VII); this does not change the conclusion.

**Literature.** The method follows Refs. [27], [39] (abstract of [27] read, C-013: "the electron spin diffusion constant and spin relaxation rates are determined"); Ref. [39] carries an erratum not read (C-012).

**Alternatives.** None that would hide diffusion: the bound is an upper limit.

**Standard practice.** P-12: showing the free-γ back-scattering fits would be usual; optional for an upper bound.

**Strongest reading.** As claimed, with l ≈ 1.4–3.8 aloc.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. (8), Fig. 8; C-013

### E-02: Amplitudes differ between geometries; h1 very weak in back-scattering at high energy

**Check.** Fig. 8(c) vs 8(d): at 1.624 eV the narrow h1 peak dominant in forward is nearly absent in back-scattering; at 1.616 eV differences are smaller (8a vs 8b). Visible in the raw spectra, not only the decomposition. The magnitudes rest on fits with overlapping components (B-02).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-03: Double ratios differ more from unity at higher energy

**Claim (verbatim).** "Overall, one can clearly see that the double ratio in Tab. II differs from unity stronger at higher energy, where absorption is stronger, as expected." (Sec. VII)

**Internal evidence.** Table II: 2 → 9, 0.6 → 0.4, 0.3 → 0.04. Only two ratios are independent (0.6/2 = 0.3; 0.4/9 = 0.044, consistent). No uncertainties are given (P-17); the 0.6 → 0.4 change may be within them. The LE and HE spectra were taken at different powers (350 and 180 W/cm2, Fig. 8), and areas scale with slightly different power laws (C-07), though the ratios are taken within one power.

**Alternatives.** Fit trade-offs between h1, h2 and the background Lorentzians when one line is weak.

**Standard practice.** P-17.

**Strongest reading.** Two independent double ratios move further from unity at higher energy; whether all three do is not established without uncertainties.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table II, Fig. 8
- **Would settle it:** uncertainties on the double ratios from the fit covariance or repeated spectra.

### E-04: Geometry differences relate to probe absorption

**Claim (verbatim).** "Because the modifications of the spectrum in back-scattering with respect to forward-scattering geometry is weaker at lower probe energy, it seems reasonable to relate them to the absorption of the probe beam." (Sec. VII)

**Internal evidence.** The argument rests on two energies. The absorption coefficient of this crystal is not measured (P-38); only a factor of about 100 variation over the range is cited [40] (not opened). Under the paper's own Eqs. (9)–(10), the noise power scales as e^{-2αz} in back-scattering and uniformly in forward, so a double ratio of 0.3 at the lower energy needs αL ≥ ln(3.3)/2 ≈ 0.6 even if the two species sit at opposite faces, i.e. at least about 45% absorption across the crystal at a point labelled "weak absorption"; partial overlap of the distributions would need more. The paper does not check this.

**Literature.** The detected homodyne signal of each spin is also proportional to a phase factor and to its detuning, K ∝ Re[EP ELO e^{iϕ}/(dj + iΓ0)] Sz,j (Ref. [28], C-003, Eq. 16, where "e^{iϕ} is a phase factor determined the sample thickness"). Both the phase between scattered light and LO, and the detuning of each carrier from its own resonance, can differ between the reflected and transmitted detection paths.

**Alternatives.** (i) Different homodyne phase in the two geometries (VPR setting not stated, Sec. II): carriers with different detuning (the paper itself proposes different trion energies, C-02) would then be weighted differently in each geometry, also more so near resonance; (ii) depth-dependent resonance energies (surface strain or degradation) that change the scattering strength rather than the population; (iii) fit trade-offs. None is excluded by a measurement.

**Standard practice.** P-38, P-43: absorption coefficient at the probe energies; control of the detection phase in both geometries.

**Strongest reading.** The geometry dependence grows with probe energy, which is what absorption weighting would produce; the same trend would follow from detection-phase or resonance effects, which are not excluded.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. VII, Eqs. (9)–(10), Table II, Sec. II; C-003
- **Would settle it:** a measured α(Ep) for this crystal and spectra at several energies with the homodyne phase stated and varied in both geometries.

### E-05: Inhomogeneous carrier distribution: electrons near surface, h1 in bulk, h2 between (headline)

**Claim (verbatim).** "Comparison of the back- and forward-scattered spin noise signals indicates that the spatial distribution of carriers is inhomogeneous: electrons are located preferentially near the crystal surface, weakly localized holes (characterized by slower spin relaxation) are found mostly away from the surface, and strongly localized holes are somewhere in between." (Abstract)

**Internal evidence.** The inference chain is: different relative areas between geometries (E-02, shown), more so at higher energy (E-03, partly shown), caused by absorption weighting (E-04, not established), so species with relatively larger back-scattered weight lie closer to the surface. The ordering follows from Table II under Eq. (10). Weak points, all in the paper:
- The step from E-04 is assumed: detection phase and per-carrier detuning, which enter the detected amplitude (C-003, Eq. 16), are not controlled or stated for the two paths (Sec. II), and the paper itself proposes that electron and hole resonances differ (Sec. IV).
- No α is given for the crystal; under Eq. (10) the low-energy ratios require at least about 45% absorption even for complete segregation (E-04), which the paper does not report.
- No uncertainties on Table II; h1 is "extremely weak" in back-scattering at high energy and overlaps h2 and the background terms, so its area is the least certain number in the chain.
- One crystal, two energies, two different powers; no depth-resolved or surface-modified control (e.g. measuring from the other face, or after surface treatment), which would test the distribution directly.
- The paper itself calls the result a hypothesis ("we can hypothesize that, on average", Sec. VII), while the abstract and Sec. IX ("Finally and most remarkably, … shows that") state it as a finding.

**Literature.** No independent source places electrons near the surface of MAPbI3 crystals. The consistency with h1 absence in films (E-06) is not independent support (F-04 could not be checked).

**Alternatives.** Detection-phase differences between geometries; depth-dependent optical response rather than population; fit trade-offs (as E-04). None is excluded.

**Standard practice.** P-8, P-9, P-38, P-43: a headline structural inference normally has a direct test of the alternative and a second method (or face-reversal) supporting the depth assignment.

**Strongest reading.** The relative contributions of the three lines differ between reflection and transmission detection, more so at the higher, more absorbed energy; this is consistent with, but does not establish, a depth-dependent distribution with electrons nearest the surface.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-04
- **Basis:** paper: Sec. VII, Eqs. (9)–(10), Table II; Sec. II (homodyne phase not stated); Sec. IV (different resonances); C-003
- **Would settle it:** repeating the comparison with the crystal flipped (probe entering from the other face), which reverses the depth weighting and should invert the double ratios if the distribution is spatial, with α measured and the homodyne phase stated.

### E-06: Bulk h1 consistent with h1 in crystals but not films

**Claim (verbatim).** "The observation of weakly localized holes in the bulk is consistent with their presence in single crystals and absence in thin films [5, 6]."

**Internal evidence.** Depends entirely on E-05 placing h1 in the bulk.

**Literature.** Refs. [5], [6] read only as abstracts (C-007, C-008); they do not address the point explicitly (F-04).

**Alternatives.** h1 absence in films could reflect grain size, strain or film-specific defects rather than depth.

**Standard practice.** Not applicable.

**Strongest reading.** If E-05 held, the picture would be consistent with the film literature; it is not established.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-05
- **Basis:** paper: Sec. VIII; C-007; C-008
- **Would settle it:** as E-05.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01 (F-02, F-05)
- Registry changes made in this phase: none
