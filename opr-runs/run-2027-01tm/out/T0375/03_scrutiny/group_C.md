# Group C: Spin mixing conductance and Au interlayer

### C-01: Damping is enhanced

**Check.** Linewidth slopes are three to six times larger with MoTe2 than on the references (Figs. 2B, 3B), well outside the fit errors. The references are on "Si" while the films are on SiO2(50 nm)/Si after a CVD run, so how much of the change is chemical and how much morphological is open (C-02), but the sentence as written holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2B, Fig. 3B
- **Summary:** Stacks containing MoTe2 are clearly more damped than the Si references.

### C-02: Spin-mixing conductance

**Claim (verbatim).** "reveal spin mixing conductance value up to ~ 1.6 ∙ 1020" (Abstract, p. 1)

**Internal evidence.** Eq. 3 with Ms = Meff reproduces 1.01 and 1.55·10²⁰ m⁻² from Table 1, so the arithmetic is right. It assumes that all of Δα = α − α_ref is spin pumping. For the Au-spacer stack Δα = 0.082. The spin current must cross Au, and both stacks carry the same Au cap.

**Literature.** First-principles work finds Re G↑↓ at normal-metal interfaces close to the Sharvin conductance of the metal [C-001, C-002]; for Au/Fe, G = 0.466·10¹⁵ Ω⁻¹m⁻² against a Au Sharvin value of 0.46·10¹⁵ [C-001]. Dividing by e²/h = 3.87·10⁻⁵ Ω⁻¹ gives about 1.2·10¹⁹ m⁻². For a diffusive stack the same work removes the Sharvin resistance, 1/g̃ = 1/g − 1/(2g_Sh) with an ideal sink, which raises the Au figure to about 2.4·10¹⁹ [C-001]. The claimed 1.55·10²⁰ is 13 times the bare and about 6 times the corrected value, so interface pumping could give at most Δα ≈ 0.013 of the 0.082. The calculation is for Fe, not Co; for Co/Cu the same work finds G close to the Cu Sharvin value, so the order of magnitude does not depend on the ferromagnet. Ref. 6 found 2.1·10¹⁹ for an Au-spacer stack, after finding that two-magnon scattering dominated without the spacer [C-003].

**Alternatives.** Two-magnon scattering and inhomogeneity from Co grown on a rough, granular film; Co morphology unlike that on Si; intermixing through a non-uniform 5 nm Au layer; spin memory loss. None is excluded; ΔH0 staying below 150–200 Oe (p. 5) does not exclude two-magnon scattering, which in Ref. 6 raised α extracted from linear linewidth fits [C-003]. A larger Ms (1400 in place of 626 emu/cc) would raise g, so the choice of Ms does not rescue it.

**Standard practice.** Vary the Co thickness, measure out-of-plane FMR, and use a reference on the same SiO2 surface (P-5, P-13, P-14). These are needed, not optional, because the value exceeds the interface limit.

**Strongest reading.** MoTe2-containing stacks have extra damping which, if all of it were ascribed to spin pumping, would correspond to an apparent 1.0–1.6·10²⁰ m⁻². That is not a measurement of the mixing conductance.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Eq. 3, Table 1; C-001; C-002; C-003
- **Would settle it:** Co-thickness series with and without MoTe2 on identical substrates, in-plane and out-of-plane FMR, and cross-section microscopy of the metal stack.
- **Summary:** The value is about 6 to 13 times the calculated limit for a Au interface, and extrinsic damping is not separated.

### C-03: Au spacer and spin transparency

**Claim (verbatim).** "This analysis shows that the introduction of a 5 nm thick Au interlayer at the 1T’-MoTe2(10)/Co(5) interface favors the overall spin transparency of the system" (Sec. 2, p. 5)

**Internal evidence.** Δα is 0.042 without and 0.082 with the spacer. Table 1 shows that the spacer also changes the reference Meff strongly (958 against 543, or the reverse, see B-02), so Co grows differently with Au beneath it.

**Literature.** Au spacers have been reported to raise conversion signals in topological-insulator stacks [C-003, C-018]. Those are different interfaces, and in Ref. 6 the spacer acted by removing two-magnon scattering [C-003].

**Alternatives.** Different Co morphology or two-magnon strength on Au/MoTe2 than on MoTe2; the spacer sample is also the scattered one (B-05). Nothing separates these from higher transparency.

**Standard practice.** Co-thickness dependence and structural data of both interfaces (P-6, P-13).

**Strongest reading.** The Au-spacer stack is more damped than the stack without it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Table 1, Fig. 2B; C-003
- **Would settle it:** The same Co-thickness series as for C-02, for both stacks.
- **Summary:** Larger damping is observed; that it reflects higher spin transparency is not shown.

### C-04: 66% and 50% enhancement

**Check.** From Table 1, α goes from 57.5 to 99.8 (+74%), Δα over the respective references from 41.7 to 82.1 (+97%) and g from 1.01 to 1.55 (+53%). The 50% is a fair rounding; 66% matches none of these.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Table 1
- **Would settle it:** A statement of the two numbers whose ratio is 66%.
- **Summary:** The 66% figure does not follow from Table 1.

### C-05: Mo–Au thermochemistry

**Check.** The sources are thermochemical data compilations that were not opened [C-020]. Bulk equilibrium data would in any case not describe an e-beam-grown interface on a telluride.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 6
- **Would settle it:** The relevant data quoted with page numbers.
- **Summary:** The cited compilations were not accessible.

### C-06: Reactive Co/MoTe2 interface

**Claim (verbatim).** "where Co-Te alloys could easily be formed as due to the considerably negative Gibbs free energy" (Sec. 2, p. 6)

**Internal evidence.** No interfacial measurement is shown and no Gibbs energy value is quoted.

**Literature.** The abstract of Ref. 28 is a density-functional study of transition-metal dopants in monolayer MoTe2; it mentions dopant formation energies, not a Gibbs energy of Co–Te alloy formation [C-017]. Refs. 27 and 29 could not be read [C-021, C-022].

**Alternatives.** The interface may or may not react; the paper does not decide.

**Standard practice.** Photoemission or TEM of the buried interface (P-6).

**Strongest reading.** Co–Te reaction is a plausible hypothesis, which the sentence already words as a suspicion.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 6; C-017
- **Would settle it:** XPS of thin Co on MoTe2, or tabulated formation free energies for Co tellurides.
- **Summary:** No value or measurement is given, and the accessible source abstract does not report one.

### C-07: Au stack "safely" better

**Claim (verbatim).** "heterostructure is characterized by stronger chemical stability and superior spin current generation efficiency" (Sec. 2, p. 6)

**Internal evidence.** Neither stack was examined chemically or structurally after metal deposition. "Superior spin current generation" rests on C-02 and C-03.

**Literature.** The Co diffusion-barrier study cited concerns Cr/Cu/Co/Au films and supports only that Co limits Cu–Au interdiffusion up to 400 °C [C-016]. The other thermodynamic sources give no interface measurement [C-017].

**Alternatives.** As for C-03.

**Standard practice.** Direct interface characterization (P-6).

**Strongest reading.** The Au-spacer stack shows larger damping; it was a reasonable choice for the voltage measurement.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: p. 6; C-016
- **Would settle it:** Depth-resolved chemical analysis of both stacks and a corrected damping analysis.
- **Summary:** Chemical stability was not measured and the efficiency comparison rests on an unestablished g.

## Group C summary

- Verdicts: 1 Supported, 0 Partially Supported, 4 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03
- Registry changes made in this phase: none
