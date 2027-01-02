# Group C: Weak antilocalization analysis

### C-01: weak claim

**Claim (verbatim).** "The low-field positive LMR and TMR originate from weak antilocalization (WAL)." (Abstract; Sec. III C)

**Internal evidence.** The positive MR that the abstract describes is the 2 K feature (up to 31 %). It is never fitted: all fits are at 15-100 K, where the low-field positive MR is below 1 % and exists only for I || c (digitized Figs. 3c,e). For I || a there is no positive low-field MR from 6 K to 50 K (Figs. 3d,f). The 2 K I || a TMR (Fig. 3d) is flat at B = 0, not a cusp.

The 0.4 T value in Fig. 3c also does not fall steadily with temperature (0.27 % at 50 K, 0.68 % at 100 K, I || c), as a dephasing-limited correction should.

**Literature.** Ref. [45] assigns the 2 K, 0.3 T maximum of the same compound to the metamagnetic transition [C-001]. The paper does not address this.

**Alternatives.** Field-driven reorientation of the Eu moments (increased spin-disorder or zone-boundary scattering near the metamagnetic field) explains a positive MR that vanishes on ordering loss; nothing excludes it. Ordinary orbital MR explains the small positive MR at 100 K that grows to 9 T. Order of magnitude (calculation): for 3D transport the WAL correction at 0.4 T is about 0.605 (e^2/2 pi^2 hbar) sqrt(eB/hbar) = 0.605 x 1.23e-5 S x 2.47e7 m^-1 = 180 S/m, halved to about 90 S/m for one WAL channel [C-003]. The measured change at 0.4 T, 0.5 % of sigma = 4.4e5 S/m, is about 2000 S/m, 15 to 30 times more. Anisotropy of the order of sqrt(12) would still leave a factor of several. This assumes 3D diffusion with one channel.

**Standard practice.** An angle dependence, a thickness dependence and a check that the cusp amplitude matches the theory's size are expected (P-3, P-12).

**Strongest reading.** Below about 0.4 T and above 15 K, I || c shows a sub-percent positive MR whose origin is open.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 3c-f, 4; C-001; C-003
- **Would settle it:** Angle- and thickness-dependent low-field MR above TN, with the amplitude compared with 3D theory.
- **Summary:** The large positive MR below TN is not shown to be WAL, and the high-temperature signal is too large and not cusp-like in all geometries.

### C-02: weak claim

**Claim (verbatim).** "The transverse MC fits reasonably well with the modified HLN equation in the low-field regime, depicted in Fig. 4a, with the B 2 term further improving the quality of fit." (Sec. III C, Fig. 4a)

**Internal evidence.** The red curves follow the points roughly, with visible misfit at 40-70 K. The points should equal -sigma MR/(1+MR) of Fig. 3c. At 0.4 T, with rho_xx near 2.05 uOhm m at 50 K (Fig. 3a) and MR = +0.27 % (digitized), this is -1.3e-3 uOhm^-1 m^-1; Fig. 4a shows -5.4e-3, about four times more. At 100 K (MR +0.68 %) it is -2.7e-3 against -4.1e-3. At 15 K the two agree (-2.2e-3 against -2.7e-3). Fig. 4a also has 40 K at -8e-3, while Fig. 3c gives 30 K -2.9e-3 and 50 K -1.3e-3.

**Literature.** HLN is a 2D formula [C-003 treats the 3D case with a square-root law].

**Alternatives.** Fig. 4a may come from another run, crystal or processing; the paper does not say.

**Standard practice.** Raw and fitted data should agree and fit ranges and parameters be tabulated (P-4, P-5).

**Strongest reading.** HLN-shaped curves can be drawn through the Fig. 4a points.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 3c, 4a
- **Would settle it:** The rho_xx(B) data behind Fig. 4a at each temperature, plotted with Fig. 3c.
- **Summary:** The fitted curves follow Fig. 4a, but its amplitudes disagree with Fig. 3c.

### C-03: weak claim

**Claim (verbatim).** "The WAL contribution in TMR is well captured by the Hikami–Larkin–Nagaoka model" (Abstract; Sec. III C)

**Internal evidence.** The fit returns alpha ~ 1e5. From Fig. 4a at 40 K (-8e3 S/m at 0.4 T, l_phi = 278 nm) the digamma bracket is about 3.3 and Delta-sigma gives alpha = 8e3/(1.23e-5 x 3.3) = 2e8 m^-1; times d = 0.37 mm this is 7e4 (calculation), so the paper's value is a sheet-conductance one, a step it does not state. Even d/l_phi = 1300 independent layers would give alpha of about 700, some 100 times less. The input amplitudes disagree with Fig. 3c (C-02). The number of fitted temperatures differs between Fig. 4a and 4b.

**Literature.** HLN is the 2D result; the crystal is 0.37 mm thick, far above l_phi.

**Alternatives.** Any smooth, even, cusp-like curve can be matched with alpha, l_phi and a B^2 coefficient free.

**Standard practice.** Units for alpha, an interpretation of it (channel spacing), parameter uncertainties and correlations (P-2, P-6).

**Strongest reading.** The Fig. 4a points can be parametrized by the HLN form; this does not identify WAL.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eq. 2, Fig. 4a; C-003
- **Would settle it:** A 3D analysis on data consistent with Fig. 3, with the conversion behind alpha stated.
- **Summary:** A good fit of a 2D formula to inconsistent amplitudes, with alpha of order 10^5 (far more channels than the thickness allows), does not establish the model.

### C-04: weak claim

**Claim (verbatim).** "the LMR data are described by a generalized Altshuler–Aronov framework" (Abstract; Sec. III C, Eq. 4, Fig. 4c)

**Internal evidence.** Eq. (4) is Delta-sigma proportional to ln[1 + k (e d l_e B/hbar)^2]. With the stated d = 0.37 mm, l_e = 1 nm and k = 1/3, e d l_e/hbar = 562 T^-1 and the argument at 0.2 T is about 4200 (calculation). The logarithm then rises almost entirely below 0.05 T: Delta-sigma(0.1 T)/Delta-sigma(0.2 T) would be 0.83, while the plotted curves give about 0.55 (read from Fig. 4c). The drawn fits correspond to d l_e of order 2e-14 m^2, about 20 times less than stated.

**Literature.** In the cited work the field term is beta e d^2 B^2/(4 hbar B_phi), so the length beside d is the phase coherence length, not the mean free path, and it is for films 7-45 nm thick [C-002].

**Alternatives.** Any even function quadratic at low field and flattening can be fitted.

**Standard practice.** The thin-film parallel-field form needs a film thinner than the dephasing length (P-11); here d exceeds l_phi by a factor of about 1000.

**Strongest reading.** The Fig. 4c points can be fitted with a logarithm of 1 + cB^2 with c as an empirical constant.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eq. 4, Fig. 4c, p. 6; C-002
- **Would settle it:** A 3D treatment of the longitudinal data, or the fit code and parameters.
- **Summary:** Eq. (4) differs from the cited source, is used far outside its regime and the quoted parameters do not reproduce the curves.

### C-05: weak claim

**Claim (verbatim).** "The fit reveals α ∼ 105 , which is significantly larger than that expected for a 2D system" (Sec. III C)

**Check.** Eq. (2) gives a dimensionless alpha only for a sheet conductance. Multiplying the Fig. 4a amplitude at 40 K by d = 0.37 mm gives alpha of about 7e4 (calculation; see C-03), so the order of magnitude follows. The paper does not state this conversion, gives no uncertainties or fit table, and takes the large value as a sign of multiple 3D channels, although it is about 100 times what d/l_phi coherent layers could give. The inputs also differ from Fig. 3c by up to about four times (C-02), which does not change the order of magnitude.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 2, Fig. 4a, p. 6 (d)
- **Would settle it:** Table of fit parameters and the conversion used.
- **Summary:** The order of magnitude follows if the unstated crystal thickness is used; it does not support the reading as ordinary WAL channels.

### C-06: weak claim

**Claim (verbatim).** "The fit to data (solid line) yields lϕ (0) = 625 nm, A = 1.49 x 10−7 nm−2 K−1 , and B = 2.27 x 10−9 nm−2 K−2 ." (Sec. III C, Eq. 3, Fig. 4b)

**Check.** Eq. (3) with these values reproduces the curve (434 nm at 15 K, 158 nm at 100 K; calculation), so the second-stage fit is self-consistent. Its inputs come from Fig. 4a, which disagrees with Fig. 3c at 50 and 100 K (C-02); Fig. 4b has points at 30 and 80 K that Fig. 4a does not show and none at 50 K. No uncertainties; l_phi(0) is extrapolated from 15 K across a magnetic transition.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Figs. 3c, 4a, 4b
- **Would settle it:** Consistent raw data and fit table with uncertainties.
- **Summary:** The l_phi values inherit the inconsistent amplitudes of Fig. 4a.

### C-07: weak claim

**Claim (verbatim).** "The value of le ∼ 1 nm, which is much smaller than d, indicates that the electron transport occurs in the quantum diffusive regime." (Sec. III C)

**Check.** Diffusive transport is safe: from n and mu of Fig. 5, l = hbar k_F mu/e is about 3 nm (I || c) and 40 nm (I || a), far below d (calculation, one spherical band). The 1 nm value itself comes from Eq. (4), which C-04 finds unsound.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Eq. 4; C-002
- **Would settle it:** l_e from Hall mobility with a Fermi-surface model.
- **Summary:** l_e is extracted from a formula in which the source has l_phi.

### C-08: weak claim

**Claim (verbatim).** "This excess magnetoconductivity in LMR at high temperature well above TN may be attributed to the chiral-anomaly-induced charge conduction." (Sec. III C)

**Internal evidence.** At 50 K LMR and TMR for I || c are equal (-1.6 % at 9 T); at 100 K they differ by 1.5 % (+1.1 vs +2.6 %), which ordinary anisotropy of orbital MR gives.

**Literature.** No Weyl or field-induced node is shown for this compound above TN.

**Alternatives.** Orbital MR anisotropy, spin-fluctuation scattering that depends on field direction, and current jetting are not excluded.

**Standard practice.** Angle-resolved MR, contact-geometry tests and a B^2 fit (P-3).

**Strongest reading.** At 100 K the longitudinal MR is smaller than the transverse. The statement is hedged and not in the abstract or conclusion.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3c, 3e
- **Would settle it:** Angle-dependent MR with several voltage-contact positions.
- **Summary:** No angle dependence or current-jetting test, and no excess at 50 K.

## Group C summary

- Verdicts: 0 Supported, 2 Partially Supported, 6 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
