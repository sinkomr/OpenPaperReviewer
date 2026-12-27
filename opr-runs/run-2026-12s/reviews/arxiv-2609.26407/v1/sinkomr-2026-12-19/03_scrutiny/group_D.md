# Group D: Alternative explanations

### D-01: magnon drag on α_xy reported in MnBi

**Check.** He et al. report a large magnon-induced transverse thermoelectric conductivity (about 44 A/Km at 80 K) in single-crystal MnBi [C-001]. The statement is correct. The data cover 80–300 K, far below the T_C of MnBi (about 630 K, as stated in the source).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Ref. 14 does report magnon-induced α_xy in MnBi.

### D-02: drag by magnons cannot explain results near T_C

**Claim (verbatim).** "the magnon-drag contribution was naturally limited to much lower T than TC because of the decrease of the magnon lifetime in the high T region. Thus, our results in the vicinity of TC cannot be explained by the drag effect by quasiparticles." (p. 5)

**Internal evidence.** Asserted, with no measurement. The paper presents no low-temperature S_xy for these samples and no analysis of S_xx or κ_xx for drag signatures. Extended Data Fig. 3c shows that κ_xx (a = 0) has a step of about 1 W/m/K at 470–480 K, i.e. at T_C, so heat-carrying excitations change at T_C; this is not discussed.

**Literature.** Ref. 14 covers 80–300 K and lists "paramagnon-drag" among the quasi-particle drags that can add to the Nernst effect [C-001]; it also states that the Mott relation breaks down when drag contributes [C-001]. Ref. 14 therefore does not test drag near T_C and names the paramagnon variant, which the paper does not discuss. Ref. 36 is cited for magnon drag in Mn–Cr–Sb thermopower and was not opened [C-007].

**Alternatives.** Paramagnon drag near T_C; phonon drag (ref. 33 is cited in the introduction only); heat-carrying spin fluctuations.

**Standard practice.** P-28: show that the temperature range of the cited drag effect excludes T_C by measurement.

**Strongest reading.** Magnon drag by long-lived magnons is expected to be weak near T_C; paramagnon or fluctuation drag is not excluded, and by the cited authors' own statement drag also breaks the Mott relation, which is the paper's observation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: p. 5 (assertion), Extended Data Fig. 3c; C-001
- **Would settle it:** S_xy(T) down to low temperature on the same samples and a test of whether drag signatures (peak in S_xx or κ_xx) track T_C across a = 0, 0.2, 0.4.
- **Summary:** Drag exclusion is asserted; the cited source covers 80–300 K and names paramagnon drag.

### D-03: absence of Seebeck-effect-based contributions

**Claim (verbatim).** "the SII term including Sxx in our ferromagnetic system decreases to zero exactly at TC, suggesting the absence of such Seebeck-effect-based contributions" (p. 6)

**Internal evidence.** S_II = ρ_AHE (S_xx/ρ_xx) is zero at T_C because the zero-field ρ_AHE used is zero there (Extended Data Fig. 4c), whatever S_xx does, so S_II vanishing carries no information about a spin-fluctuation anomaly in S_xx. An anomaly of S_xx would enter α_xy and S_I, not only S_II. Extended Data Fig. 3a shows that S_xx for a = 0 changes slope at about 480–500 K, not discussed. The statement that a spin-fluctuation effect "is expected to also influence the Nernst effect" cites ref. 32; the text of Pu et al. that I opened [C-002] does not discuss spin fluctuations.

**Strongest reading.** The S_II term is zero at T_C by construction.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: p. 6; Extended Data Figs. 3a, 4c; C-002
- **Would settle it:** a quantitative S_xx(T) analysis of the magnetic contribution near T_C and its propagation into α_xy.
- **Summary:** S_II vanishes at T_C because ρ_AHE does; this does not test a Seebeck-based fluctuation contribution.

### D-04: previous mechanisms cannot explain the anomaly

**Claim (verbatim).** "these mechanisms for SANE proposed in previous works cannot explain the anomaly of αxy due to the surviving Sxy and vanishing ρAHE observed in this work" (p. 6)

**Internal evidence.** The argument is that chiral-fluctuation and Berry-curvature mechanisms (refs. 9, 51, 52) also show an anomaly in ρ_AHE. No spin-texture probe (for example topological Hall, neutron scattering) and no band-structure calculation of these samples is given. The vanishing ρ_AHE is the zero-field extrapolation (C-02, C-04). Ref. 52 reports a pronounced Nernst signal near T_C in SrRuO3 films, rising up to T_C [C-004]; it says the signal rises "without any reversal of polarity unlike the AHE", and the paper's statement about what ref. 52 shows for ρ_AHE near T_C was not checked here.

**Alternatives.** Berry-curvature contributions with energy dependence not tracked by ρ_AHE; spin-texture fluctuations; field-induced M.

**Strongest reading.** The mechanisms listed are not demonstrated to operate here; none has been excluded by measurement either.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: p. 6 (argument only); C-004
- **Would settle it:** a topological-Hall or neutron measurement and an ab initio α_xy(M) for MnSb, compared with the data above T_C.
- **Summary:** The exclusion of other mechanisms is argued from the zero-field ρ_AHE, not tested.

## Group D summary

- Verdicts: 1 Supported, 0 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04
- Registry changes made in this phase: none
