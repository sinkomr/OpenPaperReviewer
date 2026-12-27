# Group B: Temperature analysis of the interface (Fig. 2)

Passages re-read: pp. 5–7; Fig. 2(c), 2(d) and caption, cropped and enlarged.

### B-01: Interfacial Mn moments order antiferromagnetically below 100 K

**Claim (verbatim).** "Below 100 K, the uncompensated Mn moments at the IrMn3 interface with the adjacent material become antiferromagnetically ordered [31]. This transition explains the pronounced increase of the exchange bias field observed below 100 K, as shown in Fig. 2(c)." (p. 5)

**Internal evidence.** The data are H_EB(T) in Fig. 2(c), which rises steeply below about 50 K (14 Oe at 50 K, 29 at 25 K, 62.6 at 10 K), and the fits in Fig. 2(d). The transition temperature T_N = 100 K is not determined from these data: it is fixed from Ref. [31] in the power-law fit (p. 5), and no feature at 100 K is visible in Fig. 2(c), where H_EB changes smoothly from 9 Oe at 100 K to 10 Oe at 75 K. No measurement that probes the interfacial Mn order (neutron or X-ray magnetic scattering, element-resolved dichroism, a susceptibility anomaly) is reported.

**Literature.** The preprint of Ref. [31] [C-009], read in full, presents a model of how surface roughness changes the magnetic spin Hall angle; it contains no temperature-dependent data and no statement about an interfacial ordering temperature of 100 K. The published version (Applied Physics A 131, 440) could not be reached.

**Alternatives.** A steep low-temperature rise of exchange bias and coercivity is commonly attributed to freezing of interfacial spin-glass-like or frustrated moments and to the thermal activation of AFM grains, mechanisms that the paper itself invokes for T_B (pp. 5–6). Nothing in the paper distinguishes an ordering transition at 100 K from these.

**Standard practice.** A transition temperature determined from data (a kink, a susceptibility or specific-heat anomaly, a scattering signal) rather than fixed in a fit (P-13, P-30).

**Strongest reading.** H_EB of IrMn₃/Py increases steeply below about 50 K. That this is caused by antiferromagnetic ordering of interfacial Mn at 100 K is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c); p. 5, T_N fixed from [31]; C-009
- **Would settle it:** an element-resolved or scattering measurement of the interfacial Mn moments between 10 and 150 K.
- **Summary:** T_N = 100 K is fixed from a reference that does not contain it, and no measurement probes the interfacial Mn order.

### B-02: Values of β for Heisenberg universality classes

**Claim (verbatim).** "For Heisenberg-type universality classes, reported values of β include 9/2, 2, 3, 3/2, and 5/2; however, this regularity does not generally apply to Hamiltonians that deviate from a pure Heisenberg model." (p. 5)

**Internal evidence.** No reference is given.

**Literature.** The order-parameter exponent β of the three-dimensional Heisenberg universality class is 0.3689(3) [C-005]; mean-field theory gives 1/2. Values of 3/2 to 9/2 are not critical exponents β of any standard universality class. The listed numbers resemble the exponents of low-temperature power laws such as the Bloch T^{3/2} law [C-006], which describe M(T) far below the ordering temperature, not the critical form (1 − T/T_N)^β near it that the paper uses.

**Alternatives.** None that would make the statement correct as written.

**Standard practice.** A cited source for any exponent used (P-30).

**Strongest reading.** None: the listed values are not critical exponents of Heisenberg universality classes.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5; C-005
- **Would settle it:** the source of the listed exponents, and a fit with β left free near the putative T_N.
- **Summary:** The 3D Heisenberg β is 0.369; the listed values 3/2–9/2 are not critical exponents, so the β = 2 fit has no critical-scaling meaning.

Severity is Major because the β = 2 fit (B-03) is the paper's only quantitative evidence for the interfacial transition (B-01, B-07).

### B-03: The β = 2, T_N = 100 K power law fits near 100 K

**Claim (verbatim).** "In the present case, using β = 2 [32] and TN = 100 K [31], the model provides a good fit to the experimental data in the temperature range close to 100 K." (p. 5)

**Internal evidence.** With m = (1 − T/T_N)², the model is 1 − m = 2T/T_N − (T/T_N)², which equals 1.00 at T = 100 K; the caption's form 2T/T_N + (T/T_N)² gives 3.00. The data in Fig. 2(d) at 100 K are 0.81 ± 0.02, and at 75 K 0.78 ± 0.02 against a model value of 0.94. The green line in Fig. 2(d) leaves the top of the frame (1.08) near 64 K, so it is not drawn near 100 K at all; it passes close to the data only between about 30 and 50 K. Both parameters are fixed, not fitted, and no residuals or fit range are given (P-22).

**Literature.** The abstract of Ref. [32] [C-010] concerns the enlargement of the unidirectional anisotropy constant of Mn–Ir/Co–Fe by long annealing and says nothing about a critical exponent; the full text could not be reached. β = 2 is not a Heisenberg critical exponent (B-02).

**Alternatives.** Not applicable: this is a comparison of a curve with data.

**Standard practice.** Fitted parameters with uncertainties and a stated fit range (P-3, P-22).

**Strongest reading.** A line of slope ≈ 2/T_N passes through the data between about 30 and 50 K; it does not describe the data near 100 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Blocked by:** B-02
- **Confidence:** High
- **Basis:** paper: Fig. 2(d); Fig. 2 caption; p. 5
- **Would settle it:** the fit with T_N and β free, its residuals, and the temperature range used.
- **Summary:** At 100 K the stated model gives 1.0 (or 3.0 as captioned) against data of 0.81; the plotted line leaves the frame at 64 K.

### B-04: Stability energy and interfacial energy density

**Claim (verbatim).** "the maximum stability energy is E(T=10K) = 28.7 X10-7 (erg/K) ... Considering the sample cross-sectional area of 2.25X10-13 cm2, an interfacial energy density of Ein = 1.27x 10-2 erg/(Kcm2), is obtained." (p. 6)

**Internal evidence.** An energy in erg/K has the units of entropy. Taken as written, E/k_B = 28.7 × 10⁻⁷ / 1.38 × 10⁻¹⁶ = 2.1 × 10¹⁰ K, for which exp(−E/k_BT) is zero at every temperature shown. The blue curve in Fig. 2(d) instead implies E/k_B ≈ 21 K (−50 K × ln 0.62 = 24 K; −100 K × ln 0.80 = 22 K; −400 K × ln 0.95 = 21 K), i.e. E ≈ 2.9 × 10⁻¹⁵ erg. That value reproduces the stated E_in: 2.87 × 10⁻¹⁵ erg / 2.25 × 10⁻¹³ cm² = 1.28 × 10⁻² erg/cm², whereas the stated E gives 1.28 × 10⁷. So the printed E carries an exponent and unit error, and E_in should be in erg/cm². The area 2.25 × 10⁻¹³ cm² is (4.7 nm)², not a sample cross-section, and is not explained. An energy barrier of 21 K is also far below what thermal stability up to T_B = 380 K requires (about 25 k_BT_B ≈ 9500 K for stability over ~100 s, by the Néel–Arrhenius law with τ₀ ≈ 10⁻⁹ s; this changes by less than 30% for τ₀ between 10⁻¹² and 10⁻⁸ s).

**Literature.** Ref. [33] (neutron diffraction of transition elements) is cited for the exponential law; only its record was checked [C-027].

**Alternatives.** Not applicable.

**Standard practice.** Consistent units and a stated meaning for every input (P-17).

**Strongest reading.** The blue curve corresponds to exp(−E/k_BT) with E/k_B ≈ 21 K; the interfacial energy density depends on an unexplained area.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6; Fig. 2(d)
- **Would settle it:** the value and units of E, and what the area 2.25 × 10⁻¹³ cm² is.
- **Summary:** The printed E (erg/K) is inconsistent with Fig. 2(d) and with E_in; the values are consistent only with E ≈ 2.9 × 10⁻¹⁵ erg.

### B-05: E_in comparable to E_k = M_S d_FM H_EB

**Claim (verbatim).** "This value is comparable to the anisotropy energy density, defined as Ek =MSdFMHEB ... Using M S(T=10K) = 776 G [34],dFM = 6 nm and HEB = 62.6 Oe we obtain Ek = 2.9 x 10-2 erg/cm2, which is of the same order of magnitude as reported in Ref. [35]." (p. 6)

**Internal evidence.** Recomputed: 776 emu/cm³ × 6 × 10⁻⁷ cm × 62.6 Oe = 2.91 × 10⁻² erg/cm². The arithmetic is right (with M_S in emu/cm³, not G). But E_in (B-04) scales inversely with an area whose meaning is not given, so its agreement with E_k within a factor of 2.3 carries no information: with the film area of a typical millimetre-sized sample, E_in would be smaller by about 10¹¹.

**Literature.** Ref. [35] (= [20]) concerns Rashba–Edelstein magnetoresistance in two-dimensional materials [C-015, metadata only]; it could not be checked whether it reports an exchange energy of this size. The abstract of Tsunoda et al. [C-010] gives J_K = 0.87 erg/cm² for annealed Mn–Ir/Co–Fe, showing that values of 10⁻²–10⁰ erg/cm² are common for Mn–Ir.

**Alternatives.** Not applicable.

**Standard practice.** Inputs and uncertainties for both quantities (P-4).

**Strongest reading.** E_k = 2.9 × 10⁻² erg/cm² is correctly computed and of a common size; the comparison with E_in is not meaningful as given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Blocked by:** B-04
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** the physical meaning of the area used for E_in.
- **Summary:** E_k is computed correctly, but the comparison with E_in rests on an unexplained area of (4.7 nm)².

### B-06: Modified Bloch-law fit with n = 0.06

**Claim (verbatim).** "Fitting the data in Fig. 2(d) over the temperature range 50 K < T < 390 K yields α = 0.62 Kn and n = 0.06, providing a good description of the experimental behavior." (p. 6)

**Internal evidence.** The olive curve 0.62 T^0.06 gives 0.78 at 50 K (data 0.62), 0.82 at 100 K (0.81), 0.87 at 300 K (0.86), 0.89 at 390 K (0.87): it describes the plateau above about 75 K but not the 50 K point inside the stated range. No uncertainties are given. An exponent of 0.06 makes the curve nearly constant; it does not describe spin-wave demagnetization, for which the paper's own Ref. [36] gives the T^{3/2} law [C-006]. The caption describes this regime as one "where interfacial coupling instability effects become evident", which the fit does not test.

**Literature.** Argyle and Charap [C-006] report, for a permalloy crystal between 4.2 and 100 K, a T^{3/2} coefficient C = 7.6 × 10⁻⁶ K^{−3/2}, which gives 1 − m ≈ 0.04 at 300 K if extrapolated. The data in Fig. 2(d) reach 0.86 at 300 K, about twenty times more, so M(T) in Fig. 2(d) cannot be the saturation magnetization of the 6 nm Py layer as the "modified Bloch's law" framing implies, even allowing a thin-film coefficient several times the bulk one (an assumption; the factor of twenty would have to be absorbed).

**Alternatives.** The plotted M(T) may be a remanent or low-field magnetization dominated by domain or exchange-bias effects; the paper does not say which quantity it is (P-18).

**Standard practice.** The plotted quantity defined, fit parameters with uncertainties (P-3, P-30).

**Strongest reading.** An empirical power law with n = 0.06 matches the plateau of an undefined reduced magnetization above about 75 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(d); p. 6; C-006
- **Would settle it:** a statement of which magnetization is plotted, and a fit with uncertainties.
- **Summary:** The n = 0.06 curve matches the plateau above 75 K but misses 50 K, and is not a Bloch law for Py, whose drop by 300 K is ~4%.

### B-07: Fig. 2(d) reveals antiferromagnetic interfacial behaviour

**Claim (verbatim).** "The fit shown in Fig. 2(d) reveals antiferromagnetic interfacial behavior arising from the reorientation of the magnetic moments of Mn atoms at the IrMn₃/adjacent-material interface." (p. 5; and p. 6, "This overall analysis explains why the exchange interaction ... begins to increase significantly at temperatures around 100 K.")

**Internal evidence.** The three curves of Fig. 2(d) are fitted to a reduced magnetization that is not defined (B-06). The power law with fixed β and T_N does not fit near 100 K (B-03), its exponent is not a Heisenberg critical exponent (B-02), the exponential curve uses a barrier of about 21 K (B-04), and the Bloch-like curve has n = 0.06 (B-06). No measurement specific to the Mn moments is reported. The data are from the IrMn₃/Py sample only, although the claim is made for "the IrMn₃/adjacent-material interface" generally, including Pt.

**Literature.** As for B-01 [C-009].

**Alternatives.** Any mechanism that produces a steep low-temperature rise in the plotted quantity fits the same curves. Nothing excludes them.

**Standard practice.** As for B-01.

**Strongest reading.** The plotted reduced magnetization of IrMn₃/Py rises steeply below about 75 K and is flat above; its cause is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Blocked by:** B-01, B-03
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d); pp. 5–6
- **Would settle it:** as for B-01, an element-resolved probe of interfacial Mn, plus a definition of the plotted M(T).
- **Summary:** The fits use fixed or unphysical parameters on an undefined quantity and cannot reveal interfacial antiferromagnetic order.

## Group B summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-07, B-01 (F-01, F-08)
- Registry changes made in this phase: none
