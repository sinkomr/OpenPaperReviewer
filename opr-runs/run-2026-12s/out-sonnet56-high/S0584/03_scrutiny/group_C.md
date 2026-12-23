# Phase 3: Group C — Quantitative analysis of Fig. 2(d)

### C-01: AFM ordering below 100 K

**Claim (verbatim).** "Below 100 K, the uncompensated Mn moments at the IrMn3 interface with the adjacent material become antiferromagnetically ordered [31]." (Results, p. 5)

**Internal evidence.** The evidence is the rise of H_EB and coercivity on cooling, which has no visible feature at 100 K (H_EB about 9–10 Oe at both 75 and 100 K; the steep rise is below about 50 K).

**Literature.** The arXiv preprint of [31] [C-016] is a theory of roughness-enhanced magnetic spin Hall angle and states no Néel temperature or ordering at 100 K; the published version was not read. [33] reports T_N = 100 K for elemental α-Mn [C-012], a different material. The reference list of the journal version has, as its entry 31, a 2007 study of uncompensated Mn spins (where the journal text cites it was not read); its abstract shows interfacial Mn moments but no 100 K ordering [C-033].

**Alternatives.** A low-temperature upturn of exchange bias is commonly ascribed to freezing of weakly anisotropic interfacial spins or grains, without an antiferromagnetic transition.

**Standard practice.** A claimed transition needs an order-parameter or thermodynamic signature.

**Strongest reading.** Exchange bias and coercivity rise strongly on cooling below about 50 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c),(d); C-012; C-016; C-033
- **Would settle it:** An element-specific probe of interfacial Mn (XMCD/XMLD) or polarized neutron reflectometry across 100 K.
- **Summary:** No measurement shows an ordering transition, and the cited preprint contains no such result.

### C-02: Critical exponents

**Check.** The exponent β of M ∝ (1−T/T_c)^β for the 3D Heisenberg class is 0.3689(3) [C-027]. The listed numbers look like exponents ε of low-temperature laws 1−M ∝ T^ε, a different quantity; [38], whose record title concerns such order-parameter laws, was not read. The paper then uses β = 2 as a critical exponent.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-027
- **Would settle it:** Cite the source and the law these exponents belong to.
- **Summary:** The three-dimensional Heisenberg critical exponent is about 0.369.

### C-03: Power-law fit near 100 K

**Claim (verbatim).** "In the present case, using β = 2 [32] and TN = 100 K [31], the model provides a good fit to the experimental data in the temperature range close to 100 K." (Results, pp. 5–6; Fig. 2(d))

**Internal evidence.** At 100 K the data are about 0.81. The printed function 2T/T_N + (T/T_N)² equals 3.0 there. The power law M ∝ (1−T/T_N)² actually gives 1−m = 2T/T_N − (T/T_N)², which is 1.0 at 100 K, 0.75 at 50 K (data 0.62) and 0.44 at 25 K (data 0.23). The plotted green curve leaves the frame near 67 K and matches neither form with T_N = 100 K. The law is also undefined as a magnetization above T_N.

**Literature.** Neither [31] (preprint, no T_N) nor the abstract of [32] (annealing of Mn–Ir/Co–Fe, no β) supplies these values [C-016; C-011].

**Alternatives.** Not applicable: the statement is about agreement between a curve and points.

**Standard practice.** A fit is shown over its range with residuals and fitted parameters (P-6).

**Strongest reading.** The green curve rises steeply at low temperature, as the data do, but does not describe them near 100 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(d) and caption
- **Would settle it:** The fitted function, range, parameters and residuals.
- **Summary:** The plotted curve and both forms of the formula miss the data near 100 K.

### C-04: Interfacial AFM behaviour from Fig. 2(d)

**Claim (verbatim).** "The fit shown in Fig. 2(d) reveals antiferromagnetic interfacial behavior arising from the reorientation of the magnetic moments of Mn atoms at the IrMn₃/adjacent-material interface." (Results, p. 6)

**Internal evidence.** The caption defines 1−m = [M(10 K)−M(T)]/M(10 K) but not which M, at what field, or how any interfacial Mn part was separated from the 6 nm Py film. The points reach 0.87 by 390 K. SQUID sees the whole sample, so an 87 % loss cannot be the Py moment: single-crystal permalloy follows a T^3/2 law with C = 7.6×10⁻⁶, about 0.8 % loss at 100 K [C-014]. The fit used fails (C-03).

**Literature.** [C-014] is one of the paper's own references [36].

**Alternatives.** 1−m may be a normalized coercivity, remanence or another loop quantity; the paper does not say.

**Standard practice.** The measured quantity and its extraction are stated before a model is fitted (P-6).

**Strongest reading.** Some unnamed quantity falls quickly between 10 and 75 K and slowly above.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(d); C-014
- **Would settle it:** Define m(T) and how it was obtained; measure interfacial Mn directly.
- **Summary:** The plotted quantity is undefined, not element-specific, and the fit fails.

### C-05: Exponential stability and energy

**Check.** E/k_B = 28.7×10⁻⁷ / 1.38×10⁻¹⁶ = 2.1×10¹⁰ K, so exp(−E/k_BT) ≈ 0 for every T plotted. The blue curve (≈0.95 at 390 K) needs E/k_B ≈ 20 K, E ≈ 2.9×10⁻¹⁵ erg: the exponent and unit are wrong (erg, not erg/K). Even so it misses the data (0.43 against 0.23 at 25 K; 0.95 against 0.87 at 390 K). [33] is an elemental-metals neutron study [C-012] by its abstract.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(d), p. 6; C-012
- **Would settle it:** The fitted E with correct unit and uncertainty.
- **Summary:** The printed energy would make the exponential zero at all temperatures, unlike the plotted curve.

### C-06: Interfacial energy density

**Check.** 28.7×10⁻⁷ / 2.25×10⁻¹³ = 1.28×10⁷, not 1.27×10⁻². The quoted result follows only if E = 28.7×10⁻¹⁶ erg, and then its unit is erg/cm². An area of 2.25×10⁻¹³ cm² is a square 4.7 nm on a side; the paper does not say what it is, and no sample or device has this size in the text.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** State the area and how it was measured, and fix units.
- **Summary:** The printed inputs give 1.28e7, not 1.27e-2, and the area is unexplained.

### C-07: Exchange energy from the loop shift

**Check.** 776 × 6×10⁻⁷ cm × 62.6 Oe = 2.9×10⁻² erg/cm². This is the usual interfacial exchange energy J_K = M_S d H_EB. M_S is taken from [34], whose abstract does not show the value [C-013]; no uncertainty is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Summary:** The product of the stated inputs reproduces the value.

### C-08: Comparison with Ref. 35

**Check.** By its abstract, [35] (the same work as [20]) studies Rashba–Edelstein magnetoresistance in graphene and MoS2 on YIG [C-015], which gives no reason to expect an IrMn3/Py exchange energy. The full text was not reached.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-015
- **Would settle it:** Quote the value in [35] and the system it was measured on.
- **Summary:** The cited work was read only as an abstract about a different system.

### C-09: Modified Bloch fit

**Check.** 0.62 T^0.06 gives 0.80, 0.82 and 0.89 at 75, 100 and 390 K (data 0.78, 0.81, 0.87) but 0.78 at 50 K (data 0.62). The caption gives 100–390 K, the text 50–390 K; α has units K⁻ⁿ. An exponent of 0.06 has no Bloch-law meaning (spin waves give 3/2 [C-014]), so this is an empirical parametrization.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(d) and caption
- **Would settle it:** Fit parameters with uncertainties and residuals over one stated range.
- **Summary:** The curve follows the data from about 75 K, not from 50 K.

### C-10: Why the coupling grows at 100 K

**Check.** H_EB is about 9–10 Oe at 75–100 K, 14 Oe at 50 K, 29 Oe at 25 K and 62 Oe at 10 K. The three curves are parametrizations of 1−m (C-03 to C-05) and do not predict H_EB.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c)
- **Would settle it:** A model that predicts H_EB(T) from measured interface quantities.
- **Summary:** Curve parametrizations do not explain a mechanism, and the steep rise is below 50 K.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 3 Unsupported, 4 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
