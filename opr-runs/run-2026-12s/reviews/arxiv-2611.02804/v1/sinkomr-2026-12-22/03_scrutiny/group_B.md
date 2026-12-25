# Group B: Magnetometry, exchange bias and interface analysis

### B-01: Exchange bias at 300 K

**Claim (verbatim).** "indicating the presence of exchange bias at room temperature" (Sec. II, p. 4, Figs. 1(d), 1(e))

**Internal evidence.** No shift can be seen on the ±300 Oe axis of Fig. 1(d) or 1(e). Fig. 2(c) puts H_EB near 3.5 Oe at 300 K. Only +70 kOe cooling is shown at 300 K, and no field uncertainty is given.

**Literature.** Reference [20] reports Rashba-Edelstein magnetoresistance in graphene and MoS2 heterostructures [C-011]. References [21]-[24] were not opened.

**Alternatives.** Remanent field of the superconducting magnet after ±70 kOe (commonly several Oe; recalled, not verified) would shift a loop by the same amount.

**Standard practice.** Field-reversed cooling at 300 K, as done at 10 K (P-3), or a zero-field offset calibration (P-2).

**Strongest reading.** Any exchange bias at 300 K is at the few-oersted level.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1d, 1e, 2c
- **Would settle it:** ±70 kOe cooled loops at 300 K with a measured field offset.
- **Summary:** The shift at 300 K is a few oersted, invisible in Fig. 1(d), with no uncertainty or field-reversal check.

### B-02: Exchange bias at 10 K reverses with cooling field

**Check.** Fig. 2(a) gives H_EB ≈ +60 Oe and Fig. 2(b) ≈ -30 Oe (read ±10 Oe). The sign reverses with the cooling field, which excludes a simple field offset. The factor of two in magnitude is not mentioned.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 2b
- **Summary:** Loops at 10 K shift in opposite directions for +70 and -70 kOe cooling.

### B-03: Blocking temperature

**Claim (verbatim).** "At 380 K, the exchange bias effect vanishes, defining the blocking temperature (TB)" (Sec. II, p. 5, Fig. 2(c))

**Internal evidence.** Plotted points are about 2 Oe at 350 K and 0 at 390 K; none lies at 380 K. The inset shows the two coercive fields converging.

**Literature.** No outside source needed.

**Alternatives.** Loss of resolution of a ~2 Oe shift rather than a sharp vanishing.

**Standard practice.** An uncertainty on H_EB and on T_B (P-2).

**Strongest reading.** H_EB of this bilayer is below resolution by about 390 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Would settle it:** H_EB points between 350 and 400 K with uncertainties.
- **Summary:** H_EB falls to zero between 350 and 390 K, but 380 K is not a measured point and has no uncertainty.

### B-04: Monotonic temperature dependence

**Claim (verbatim).** "A monotonic decrease of the exchange bias field is observed with increasing temperature." (Sec. II, p. 5, Fig. 2(c))

**Internal evidence.** H_EB falls from about 63 to 0 Oe; the plotted value rises from about 4.5 Oe (200 K) to 5 Oe (250 K).

**Literature.** No outside source needed.

**Alternatives.** Scatter at the few-oersted level.

**Standard practice.** Error bars (P-2).

**Strongest reading.** H_EB decreases with temperature within a few oersted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Would settle it:** Error bars on H_EB.
- **Summary:** The overall decrease is clear; the points near 200-250 K rise slightly.

### B-05: Coercivity is largest at 10 K

**Check.** The inset of Fig. 2(c) shows both |H1| and H2 largest at 10 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Summary:** Both switching fields are largest at 10 K.

### B-06: Value of the 10 K coercivity

**Claim (verbatim).** "(HC = -H1+H2 = -125 Oe)" (Sec. II, p. 6)

**Internal evidence.** The paper defines H_C = (H1 - H2)/2 (p. 4). Fig. 2(c) gives -H1 ≈ 230 Oe and H2 ≈ 105 Oe, so the half-width is (105 + 230)/2 = 168 ± 5 Oe. H1 + H2 = -125 Oe, which is -2 H_EB = -2 × 62.6 Oe. The printed formula -H1+H2 gives 335 Oe.

**Literature.** No outside source needed.

**Alternatives.** None: a coercivity cannot be negative.

**Standard practice.** Consistent definitions (P-6).

**Strongest reading.** H_C ≈ 170 Oe at 10 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4 definition; Fig. 2c
- **Would settle it:** The switching fields as numbers.
- **Summary:** The plotted switching fields give a coercivity near 170 Oe; -125 Oe equals -2 H_EB.

### B-07: Interfacial Mn order below 100 K

**Claim (verbatim).** "Below 100 K, the uncompensated Mn moments at the IrMn3 interface with the adjacent material become antiferromagnetically ordered [31]. This transition explains the pronounced increase of the exchange bias field" (Sec. II, p. 6)

**Internal evidence.** Fig. 2(c) shows a smooth, rising H_EB on cooling with no kink or transition signature at 100 K. No probe of Mn moments (e.g. XMCD) is used.

**Literature.** Ref. [31] could not be opened [C-013]; its title concerns magnetic spin Hall angle and surface roughness.

**Alternatives.** A low-temperature upturn of exchange bias and coercivity is commonly attributed to freezing of disordered or weakly coupled interfacial spins or thermally activated grains (recalled, not verified); none is excluded.

**Standard practice.** An element-specific or temperature-resolved probe of the interface (P-5).

**Strongest reading.** Exchange bias rises steeply below about 100 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, 2d; C-013
- **Would settle it:** XMCD or vertical-shift measurements of interfacial Mn across 100 K.
- **Summary:** No measurement here detects a transition; the cited source was not accessible.

### B-08: Power-law fit with β = 2 and TN = 100 K

**Claim (verbatim).** "using β = 2 [32] and TN = 100 K [31], the model provides a good fit to the experimental data in the temperature range close to 100 K" (Sec. II, p. 6, Fig. 2(d))

**Internal evidence.** With M(T) = M(10 K)(1 - T/T_N)^2 the plotted quantity is 1 - m = 1 - (1 - T/T_N)^2 = 2T/T_N - (T/T_N)^2. At T = 100 K = T_N this is 1; the data show 0.80 ± 0.02. At 50 K it gives 0.75 against 0.62, and at 10 K 0.19 against 0 (the defined value). The caption and legend write a plus sign, giving 3 at T_N. The plotted green line is near-straight, leaves the data above about 40 K and leaves the plot near 65 K.

**Literature.** Ref. [32] is a study of exchange anisotropy under long annealing; its abstract gives no exponent β = 2 [C-010]. The exponents listed on p. 6 are not order-parameter critical exponents of a Heisenberg magnet (recalled, not verified).

**Alternatives.** Not applicable: the arithmetic follows from the paper's formula. (The abstract of Ref. [33] gives a Néel temperature of 100 K for elemental α-Mn [C-009]; that is not the interfacial Mn of this bilayer.)

**Standard practice.** A fit with free parameters, a stated range and residuals (P-4).

**Strongest reading.** The data rise steeply below about 75 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6 formula; Fig. 2d; C-010
- **Would settle it:** The fit range, the formula actually plotted and residuals.
- **Summary:** At 100 K the stated model gives 1-m = 1 while the data show 0.80.

### B-09: Thermal stability energy

**Claim (verbatim).** "the maximum stability energy is E(T=10K) = 28.7 X10-7 (erg/K) and kB = 1.38 X10-16 (erg/K) is the Boltzmann constant" (Sec. II, p. 6)

**Internal evidence.** E/(k_B T) must be dimensionless, so E is in erg, not erg/K. E = 28.7e-7 erg would give E/k_B = 2.1e10 K and exp(-E/k_BT) = 0 at all plotted T, but the blue curve reaches about 0.95 at 400 K, which needs E/k_B ≈ 20 K, E ≈ 2.8e-15 erg. Also 28.7e-7 / 2.25e-13 cm² = 1.3e7, not the stated 1.27e-2; with E = 28.7e-16 erg the quotient is 1.28e-2 erg/cm². So the exponent is off by nine orders and the units of E_in should be erg/cm². The area 2.25e-13 cm² (about 4.7 nm square) is not explained.

**Literature.** Ref. [33], cited for the exponential form, is a neutron-diffraction survey of elemental transition metals [C-009].

**Alternatives.** Typographical error in exponent and units.

**Standard practice.** Define the area and the model (P-6).

**Strongest reading.** The blue curve corresponds to an energy scale near 20 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6; Fig. 2d
- **Would settle it:** The fitted value with units and the origin of the area.
- **Summary:** Units and magnitude are impossible; the plotted curve implies E near 3e-15 erg.

### B-10: Comparison with exchange anisotropy energy

**Claim (verbatim).** "This value is comparable to the anisotropy energy density, defined as Ek =MSdFMHEB" (Sec. II, p. 6)

**Internal evidence.** 776 × 6e-7 cm × 62.6 Oe = 2.9e-2 erg/cm², as stated. The number it is compared with is quoted in erg/(K cm²) (see B-09), and the area behind it is unexplained. E_k is an interfacial exchange energy.

**Literature.** Ref. [35] reports Rashba-Edelstein magnetoresistance in graphene and MoS2 heterostructures; its abstract contains no exchange anisotropy energy [C-011].

**Alternatives.** Agreement within a factor of 2 set by an unexplained area.

**Standard practice.** Consistent units and a relevant benchmark.

**Strongest reading.** The interfacial exchange energy is about 3e-2 erg/cm² at 10 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-011
- **Would settle it:** A benchmark value for IrMn3/Py.
- **Summary:** Ek = 2.9e-2 erg/cm² is arithmetically right; the comparison mixes units and its cited benchmark is unrelated.

### B-11: Py reduced-magnetization data

**Claim (verbatim).** "Temperature dependence of the reduced magnetization, defined as 1-m(T)=[M(T=10K)– M(T)]/M(T=10K)." (Fig. 2(d) caption)

**Internal evidence.** Fig. 2(d) reaches 0.87 at 390 K, i.e. M(390 K) = 0.13 M(10 K). The loops in Fig. 2(a)-(b) are normalized, so raw M cannot be checked. The points resemble the relative decrease of the exchange bias or coercive fields more than a magnetization, but match neither exactly.

**Literature.** Argyle and Charap fit Permalloy to 1 - m = C T^{3/2} with C = 7.6e-6 K^-3/2 (4-100 K) [C-006]. Extrapolated, 1 - m(390 K) = 7.6e-6 × 7700 = 0.059. A 6 nm film may lose more than bulk, but not fifteen times more while still ferromagnetic with sharp loops at 300 K (Fig. 1(d)).

**Alternatives.** The authors might say the quantity is the interfacial Mn magnetization (p. 6), but SQUID magnetometry of the bilayer measures a total moment dominated by the 6 nm Py, and no separation is described. A different quantity plotted under this name; a diamagnetic or paramagnetic substrate background not subtracted; a moment taken at a field other than saturation.

**Standard practice.** Raw M(T) with field, background subtraction and units (P-4).

**Strongest reading.** Some temperature-dependent quantity of the bilayer changes steeply below 75 K and saturates.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; C-006
- **Would settle it:** Raw moment versus temperature at saturation field, with substrate subtraction.
- **Summary:** An 87% magnetization loss by 390 K is incompatible with Permalloy, which loses of order 6%.

### B-12: Modified Bloch fit

**Claim (verbatim).** "yields α = 0.62 Kn and n = 0.06, providing a good description of the experimental behavior" (Sec. II, p. 6-7, Fig. 2(d))

**Internal evidence.** 0.62 × 390^0.06 = 0.89, matching the plateau. At 50 K the curve is 0.62 × 50^0.06 = 0.78 against data 0.62, although the stated range starts at 50 K; the caption gives 100-390 K. α has units K^-n, not K^n. No uncertainties.

**Literature.** By their titles, Refs. [36], [37] concern magnetization of Permalloy and damping ([37] not opened); [36] finds T^{3/2} behaviour [C-006], not n = 0.06.

**Alternatives.** Any slowly saturating function fits a plateau.

**Standard practice.** Uncertainties and residuals (P-2, P-4).

**Strongest reading.** A small-exponent power law describes the plateau above 75 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d; p. 6
- **Would settle it:** Residuals and fit uncertainties.
- **Summary:** The curve follows the data above 75 K only, and n = 0.06 has no Bloch-law meaning.

### B-13: Onset of exchange interaction near 100 K

**Claim (verbatim).** "This overall analysis explains why the exchange interaction at the IrMn3/adjacent-material interface begins to increase significantly at temperatures around 100 K." (Sec. II, p. 7)

**Internal evidence.** The argument chains B-07, B-08 and B-11. The rise itself is visible in Fig. 2(c); the explanation is not established.

**Literature.** See B-07.

**Alternatives.** Thermally activated or frozen interfacial spins.

**Standard practice.** P-5.

**Strongest reading.** H_EB increases strongly below about 100 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-07, B-08, B-11
- **Basis:** paper: Fig. 2c, 2d
- **Would settle it:** A direct probe of interfacial moments.
- **Summary:** It rests on a failed fit, an implausible magnetization curve and an uncited-in-evidence transition.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 3 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
