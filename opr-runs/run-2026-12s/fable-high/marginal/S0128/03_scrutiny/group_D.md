# Group D: Exclusion of conventional mechanisms

Passages re-read for this group: p. 2; pp. 5–6; Fig. 4; Extended Data Figs. 2–4.

### D-01: Conventional ANE is expected to vanish at T_C

**Claim (verbatim).** "Taking all the principles into account, SANE in typical ferromagnets emerges only when the magnetic moments are ordered and hence is expected to disappear at the Curie temperature TC." (p. 2)

**Internal evidence.** This is the premise against which the result is called anomalous. Eq. (1) writes the anomalous term as S_ANE (m_z × ∇T) with m_z a unit vector, which has no place for a magnetization induced by the field. The paper's own magnetometry shows that the premise does not describe its measurement conditions: at T_C and 0.33 T the a = 0 sample carries μ0M ≈ 0.12 T (Extended Data Fig. 2a), and the Hall isotherms above T_C are not zero at high field (about 0.5×10⁻⁸ Ω m at 3 T and 500 K, Extended Data Fig. 4a).

**Literature.** The premise is right for the spontaneous, zero-field effect: in ref. 32, "Syx is zero above Tc, consistent with the fact that ANE is proportional to the spontaneous magnetization" [C-001], from zero-field loops. Ref. 31 describes α_xy as rising "just below TC, being almost proportional to M" [C-010]. In an applied field the anomalous response follows the magnetization that the field induces, which is largest near T_C; ref. 52 reports a "pronounced Nernst signal near Tc" measured in 2 kOe [C-005]. None of the cited works says that an in-field anomalous signal must be zero at T_C.

**Alternatives.** Not applicable.

**Standard practice.** State the expectation for the conditions of the measurement (P-23, P-24).

**Strongest reading.** The zero-field, spontaneous anomalous Nernst effect of a ferromagnet vanishes at T_C with M_s. In a field of 0.33 T an anomalous signal proportional to the induced magnetization is expected at and above T_C.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (1); Methods p. 8; Extended Data Figs. 2a, 4a; C-001; C-005; C-010
- **Would settle it:** The expectation restated for a finite field, with S_xy compared against M(0.33 T, T).
- **Summary:** True for the spontaneous effect at zero field; the measurement was made in 0.33 T, where the induced magnetization, and with it a conventional anomalous signal, is finite at T_C.

### D-02: Breakdown of the Mott relation

**Claim (verbatim).** "This contradiction between Sxy and ρAHE suggests the breakdown of the Mott relation31,32 in the vicinity of TC." (p. 5)

**Internal evidence.** The only evidence is that S_xy is finite where ρ_AHE is zero (C-01, C-02). No energy derivative of σ_xy, no scaling analysis and no calculation of the Mott value are given.

**Literature.** In both cited works the Mott relation ties α_xy to the energy derivative of σ_xy, not to its size: ref. 32 writes α_yx = (π²k_B²T/3e)(∂σ_yx/∂E) at the Fermi energy [C-001], and ref. 31 says "αxy just below TC is subject to the factor (dσxy/dε)" [C-010]. A finite α_xy where σ_xy is zero does not by itself violate that relation, although σ_xy vanishing at all energies would take its derivative with it. Proportionality between S_yx and ρ_xy appears in ref. 32 only after an added assumption, the power law ρ_xy = λ M ρ_xx^n, and for one and the same magnetization: "the exactly same magnetization from the identical part … of the sample contributes to both AHE and ANE" [C-001]. Here the two quantities are taken at different fields, in different geometries, on different bars.

**Alternatives.** The in-field versus zero-field comparison (C-01, C-02) produces the same "contradiction" with the Mott relation intact.

**Standard practice.** A test of the Mott relation compares α_xy with a derivative of σ_xy, or with the scaling form, for one magnetization state (P-24, P-25).

**Strongest reading.** S_xy measured in field and the zero-field Hall intercept have different temperature dependences near T_C. That is not a test of the Mott relation. The claim is treated as not headline (see the registry): it is a hedged remark, and neither the title nor the main conclusion depends on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-01, C-02
- **Basis:** paper: p. 5; Fig. 4a,b; C-001; C-010
- **Would settle it:** σ_xy and α_xy at one field on one sample through T_C, compared with the Mott expression or its scaling form.
- **Summary:** The Mott relation links α_xy to the energy derivative of σ_xy; a finite in-field S_xy beside a vanishing zero-field Hall intercept does not test it.

### D-03: Magnon and other drag effects excluded

**Claim (verbatim).** "However, the magnon-drag contribution was naturally limited to much lower T than TC because of the decrease of the magnon lifetime in the high T region. Thus, our results in the vicinity of TC cannot be explained by the drag effect by quasiparticles." (p. 5)

**Internal evidence.** No measurement in the paper bears on drag. The exclusion is an argument from the temperature range of earlier observations. The abstract also lists phonon drag among the things not needed; the body never discusses it.

**Literature.** Ref. 14 reports a magnon contribution to α_xy in MnBi at 80 K [C-013], which agrees with "low temperature" for that material. Ref. 36 concerns magnon-drag thermopower in ferromagnets and antiferromagnets; it could be read only as a short summary that names no material [C-011], so whether it confines drag to T much below T_C in MnSb could not be checked. The paper's own S_xx for a = 0 and 0.2 rises steeply up to T_C and changes slope there (Extended Data Fig. 3a), which shows a magnetic contribution to the thermopower that persists up to T_C, whatever its mechanism.

**Alternatives.** A drag or other magnetic-scattering contribution that persists to T_C is not ruled out by anything shown.

**Standard practice.** An alternative is excluded by a measurement whose outcome differs between it and the proposed mechanism (P-7), for example the field dependence of the signal, since magnons are suppressed by field differently from critical longitudinal fluctuations.

**Strongest reading.** Drag effects reported elsewhere occur well below T_C; that they are absent here is argued, not shown. The severity is Minor because this is one step of the exclusion argument; the conclusion drawn from all the steps is judged in D-06.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; Extended Data Fig. 3a; C-013; C-011
- **Would settle it:** The field dependence of S_xy and S_xx through T_C, compared with what each mechanism predicts.
- **Summary:** The exclusion is an argument from where drag was seen in other materials; no measurement here tests it, and the thermopower shows a magnetic contribution up to T_C.

### D-04: No Seebeck-based spin-fluctuation contribution

**Claim (verbatim).** "However, the SII term including Sxx in our ferromagnetic system decreases to zero exactly at TC, suggesting the absence of such Seebeck-effect-based contributions." (pp. 5–6)

**Internal evidence.** S_II = −ρ_AHE S_xx/ρ_xx. It goes to zero at T_C because ρ_AHE, defined as the zero-field intercept, does (C-02). S_xx itself is −12.9×10⁻⁶ V K⁻¹ at 480 K (Extended Data Fig. 3a), not zero. The vanishing of the product therefore carries no information about spin-fluctuation contributions to S_xx: it would vanish in the same way whether or not they were present. Extended Data Fig. 3a in fact shows a change of slope of S_xx at T_C for a = 0 and 0.2.

**Literature.** Ref. 50 reports a thermopower enhancement around T_C that a magnetic field suppresses [C-014]; the test used there, a field dependence, is not made here.

**Alternatives.** Not applicable.

**Standard practice.** Test the alternative with a measurement that can respond to it (P-7).

**Strongest reading.** S_II, as defined, is zero above T_C. Nothing follows about spin-fluctuation effects in S_xx.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-02
- **Basis:** paper: Eq. (2); Fig. 4a,b; Extended Data Fig. 3a; C-014
- **Would settle it:** S_xx against field through T_C, as in ref. 50.
- **Summary:** S_II vanishes because its Hall factor is defined to vanish; the Seebeck factor is finite at T_C, so the inference about Seebeck-based contributions does not follow.

### D-05: Earlier anomalies come with a finite ρ_AHE anomaly

**Claim (verbatim).** "the physical origins are the fluctuation of chiral spin texture or the anomaly of the Berry curvature9,51,52, which also exhibit an anomaly in ρAHE with the finite values" (p. 6)

**Internal evidence.** By citation only.

**Literature.** Ref. 51: thermally induced spin chirality gives "a gigantic geometrical Hall conductivity" and "a strong response in the Nernst effect" [C-008]; this matches the description (abstract level; a correction notice exists on the record and was not read). Ref. 52: a pronounced Nernst signal near T_c in SrRuO3 films, discussed through magnetic anisotropy and Berry curvature, with an anomalous Hall effect that changes sign [C-005]; this matches in part, and its Nernst data were taken in a field of 2 kOe. Ref. 9 was not opened in this run; its record matches.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Two of the three cited works, as far as read, report Nernst anomalies accompanied by a finite Hall response and attribute them to chirality or Berry curvature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-008; C-005
- **Would settle it:** Reading ref. 9 in full for its Hall behaviour in the temperature range concerned.
- **Summary:** Refs. 51 and 52 fit the description at the level read; ref. 9 was not opened, so the statement is confirmed for two of its three sources.

### D-06: Previous mechanisms cannot explain the result

**Claim (verbatim).** "Thus, these mechanisms for SANE proposed in previous works cannot explain the anomaly of αxy due to the surviving Sxy and vanishing ρAHE observed in this work." (p. 6)

**Internal evidence.** The sentence sums up D-03, D-04 and D-05 and uses "vanishing ρAHE" as the discriminator. That discriminator is the zero-field intercept (C-02); the mechanisms being excluded were all observed in applied fields, where the present Hall response is not reported at the relevant field. The simplest conventional mechanism, the anomalous response to field-induced magnetization (D-01), is not among those considered.

**Literature.** Ref. 35 reports that Cr substitution in MnSb produces "a canted spin structure" and that MnSb shows "a change in the spin direction" with temperature [C-006]. The abstract gives neither the compositions nor the temperatures at which the canting occurs, so whether it applies to a = 0.2 near 450 K was not established; the paper does not discuss it when setting aside spin-texture mechanisms.

**Alternatives.** Field-induced magnetization; a distribution of T_C; magnetic contributions to scattering that persist to T_C (D-03); possible canting-related contributions in a = 0.2. None is tested by a measurement (P-7, P-11).

**Standard practice.** Each alternative excluded by a measurement whose outcome differs (P-7).

**Strongest reading.** The paper gives reasons to think the listed mechanisms unlikely. It does not exclude them, and it omits the most ordinary one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02, D-03, D-04
- **Basis:** paper: pp. 5–6; Methods p. 9; Extended Data Fig. 2a; C-006
- **Would settle it:** Field-dependent S_xy and ρ_xy on the same bar through T_C, which separates induced-magnetization, drag and fluctuation contributions.
- **Summary:** The exclusions are arguments, they rest on a zero-field Hall intercept, and the ordinary response to field-induced magnetization is not considered at all.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01 (the premise of C-01); D-06 (E-04)
- Registry changes made in this phase: none
