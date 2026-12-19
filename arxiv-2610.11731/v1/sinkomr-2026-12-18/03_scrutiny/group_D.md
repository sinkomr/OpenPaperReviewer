# Group D: Interpretation of Tinf1 and Tinf2

### D-01: Tinf1 is thermally activated domain-wall depinning

**Claim (verbatim).** "Tinf1 is associated with thermally activated domain-wall depinning" (Abstract; Eqs. 1-2, p. 6)

**Internal evidence.** (i) Tinf1 falls strongly with field (Fig. 3); (ii) hysteresis widens and remanence rises below Tinf1 at ambient pressure (p. 4, Fig. 2a); (iii) MFC - MZFC grows below it (Fig. 4b, citing [49]); (iv) pressure lowers Tinf1 and Mr together (Figs. 4, 5, 7). These are consistent with a pinning-related feature. The thermally activated step rests on Eq. (1)-(2), Tinf1 = UB / [kB ln(tau_m / tau_0)], with tau_m and tau_0 given no values. Recomputed: for tau_m = 100 s and tau_0 = 1e-12 to 1e-9 s, ln(tau_m/tau_0) = 25 to 32 and UB = 0.35 to 0.44 eV at 160 K and 0.26 to 0.33 eV at 119 K, a 26% drop (assumed values, not from the paper). The test that a blocking picture requires, a shift of Tinf1 with the measurement time (sweep rate, settling time, frequency), is not made; the field dependence (Fig. 3) is a separate dependence.

**Literature.** [49] is cited for FC-ZFC irreversibility reflecting domain-wall pinning and spin freezing; its record matches (a study of site-disordered Ni75Al25, not read, so unverified in content). [39], cited as background for pinning, is a study of Fe3GeTe2 (C-004). The introduction itself lists the established alternative reading of such anomalies as spin reorientation tied to anisotropy changes (p. 1), and the authors' own earlier work reports a pressure-induced anisotropy rise (C-001). Blocking-temperature analysis of FC-ZFC data normally includes the measurement-time dependence (Bedanta and Kleemann, C-008, metadata only).

**Alternatives.** (a) A temperature dependence of the anisotropy or of the domain period that changes M(T) at low field; the quality factor Q = Ku / (μ0Ms²/2) is about 9 at 300 K (8.7 for density 7.4 g/cm3; 8.0 to 8.8 over the lattice values in B-02; Ku = 4.79e5 J/m3 and Ms = 40.1 emu/g from [48], C-003; a calculation with ± 20%), so the domain structure is strongly shape- and anisotropy-dependent and plausibly evolves with T and P. (b) Spin freezing or Fe-vacancy disorder (the crystals are Fe-poor, A-02). (c) Pressure-induced changes in anisotropy (not magnetic coupling) lowering pinning. (d) Athermal depinning: the paper itself relates Tinf1 to "coercivity" (p. 4), and if Tinf1 is the temperature at which the coercive field Hc(T), which rises on cooling (Fig. 2a), equals the measuring field, Tinf1 falls with field (162, 132, 109 K at 0.05, 0.10, 0.15 T, Fig. 3) with no thermal activation involved; the field dependence therefore does not test Eq. (2). (Phase 7 addition; a reading, not a calculation.) None is excluded by a measurement.

**Standard practice.** Sweep-rate dependence, field-cooling-field variation, domain imaging or magnetic relaxation measurements (P-23, P-7).

**Strongest reading.** Tinf1 marks a pinning-related change in the low-field magnetisation: it responds to field and pressure like the coercivity and remanence do. That the process is thermally activated with a barrier set by interlayer correlation is a proposal; no time-dependence test is shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4(b), 7; p. 6 Eqs. (1)-(2); C-001; C-003
- **Would settle it:** the sweep-rate or relaxation-time dependence of Tinf1 at fixed field, plus domain imaging above and below it.
- **Summary:** field and pressure dependences fit a pinning feature; "thermally activated" is untested (no time dependence).

### D-02: Interlayer coupling averages the pinning potentials

**Claim (verbatim).** "the layer-dependent random pinning potentials are effectively averaged over the correlated domain-wall structure, reducing the effective domain-wall blocking energy UB" (p. 6, Fig. 6)

**Internal evidence.** A schematic (Fig. 6) and prose. No calculation, simulation or measurement; the paper words it as "a possible microscopic explanation". It needs the sign of the effect: stronger interlayer correlation could as well raise the wall energy and the barrier for a wall that is coupled across many layers (pinning in any one layer then acts on the whole stack), a standard outcome of collective pinning, and the paper does not argue which dominates. It also requires that pressure change the interlayer coupling and little else, which E-01 questions.

**Strongest reading.** A hypothesis consistent with the decrease of Tinf1 and Mr; its sign and size are not derived.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. 6 (schematic only)
- **Would settle it:** a domain-wall pinning model or micromagnetic simulation with layer-dependent pinning and interlayer coupling, shown to produce the sign and size of the shift.
- **Summary:** a schematic explanation with no calculation; the paper itself calls it "possible".

### D-03: Tinf2 reflects the formation of interlayer ferromagnetic order

**Claim (verbatim).** "Tinf2 reflects the formation of interlayer ferromagnetic order" (Abstract; p. 8, 10; Sec. IV)

**Internal evidence.** Offered: Tinf2 appears only at low field and in bulk; it rises with field (7 K over 0.1 T, about 1.7 sigma for a reading error of ± 3 K on each point) and with pressure (+23 K, Fig. 5) while TC barely moves; the pressure response of MFC - MZFC is confined below it (Fig. 4b); the anomaly is absent in a 43-nm film (S2, not supplied, D-06); and DFT interlayer energy, divided by kB, agrees with it (Fig. 9a, see F-05). All of this is indirect. The observed quantity is a shallow minimum of dM/dT in an FC curve at 0.05 T; no probe of interlayer correlation (neutron scattering, muSR, specific heat, a scaling analysis of the susceptibility, domain imaging) is shown (P-10).

Two internal checks against the claim. (1) Energy scales: the paper's DFT gives ΔE = 19.6 meV per interface (227 K) against kB TC = 30.2 meV (350 K). A weak-coupling picture of a separate interlayer transition about 100 K below an intralayer one needs ΔE well below the intralayer scale; here the ratio is 0.65 per interface and cell, or 0.22 if ΔE is normalised per Fe atom (6.5 meV, F-05), so this comparison depends on the normalisation and is an indication, not a test. The criterion kB Tinf2 ~ ΔE compares the interlayer energy per unit cell to kB T; the energy cost of misaligning a correlated layer cluster scales with the cluster's area in cells (ξ² ΔE), and in a layer that is ferromagnetically ordered up to 350 K ξ is large, so interlayer correlation would be expected to set in close to TC. This is a calculation plus an argument, not a measurement (speculative in the sense that the intralayer correlation length is unmeasured). (2) The calculated ΔE rises about 2.7 times faster with pressure than Tinf2 does (F-05).

**Literature.** [30, 31] are cited for anomalies below TC in VI3; only their records were reached (C-005, C-006), and one of them is about a structural distortion. In [28] the TC of the layers reaches the bulk value by about 15 layers and the thickness dependence is described by a "universal scaling law of ultrathin magnetic films" (C-002), whereas Tinf2 is said to disappear at 43 nm (about 54 layers at 0.8 nm per layer); so thickness-dependence of TC and of Tinf2 do not scale together. In [43] the authors' own pressure work reports an anisotropy change; its text does not mention an inflection anomaly (its Fig. 5a, M(T) and dM/dT under pressure, was not viewed; C-001).

**Alternatives.** (a) A change of domain pattern (stripe or bubble period) with temperature; Q about 9 (D-01), so a thickness- and temperature-dependent domain period is expected and its pressure dependence follows from the anisotropy change reported in [43]. (b) A temperature at which the demagnetising and anisotropy energies cross over, in a regime where M(T) at 0.05 T is governed by wall mobility (B-02). (c) Fe-vacancy effects. (d) A coincidence: Tinf2 of about 250 K is near the monolayer TC of 240 K in [28] (speculation, untested). None is excluded by the data shown, and none of the listed alternatives predicts a distinct signature that the paper looked for.

**Standard practice.** A tier-3 claim (a new ordering temperature below TC) needs a second, independent probe and a test of alternatives (P-9, P-10, P-7); here one derivative feature in one measurement type is used (P-9).

**Strongest reading.** Tinf2 is a pressure- and field-sensitive feature of the low-field FC magnetisation: it rises 23 K between 0 and 1.13 GPa, rises slightly with field, and marks the temperature below which the pressure response of the FC-ZFC difference grows. The sign of the pressure shift is compatible with stronger interlayer coupling; that Tinf2 is the onset of interlayer ferromagnetic order is a hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3-5, p. 5, 8, 10; calculation of ΔE/kB TC; C-001; C-002
- **Would settle it:** an independent probe of interlayer correlation across Tinf2 (neutron or muSR, specific heat, domain imaging) and a sample-thickness series with M(T) measured in the same cell.
- **Summary:** Tinf2 is a pressure-sensitive low-field feature; its identification as an interlayer-order onset is not demonstrated.

### D-04: Contrast with TC supports the interlayer origin

**Claim (verbatim).** "The pronounced pressure dependence of Tinf2 compared with the weak pressure dependence of TC therefore further supports the interlayer origin of Tinf2" (p. 5)

**Check.** Fig. 5 shows the contrast (+9% against +1%). It excludes the simple reading that Tinf2 tracks TC. It does not discriminate interlayer coupling from anisotropy or domain-structure effects, which the authors' own earlier work shows to change under pressure (C-001).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; C-001
- **Summary:** Tinf2 does not track TC; this does not single out the interlayer exchange as the cause.

### D-05: Above Tinf2 the domain structure becomes two-dimensional

**Claim (verbatim).** "above Tinf2 , the magnetic domain structure is considered to become more two-dimensional in nature" (p. 6, Fig. 9b)

**Check.** No domain imaging, correlation-length or dimensionality measurement; Fig. 9(b) is a schematic. The statement is worded as "considered to"; it follows from D-03 and has no evidence of its own. The Fig. 9 caption says that above Tinf2 "only short-range intralayer magnetic correlations remain", while the paper assigns TC (350 K, above Tinf2) to intralayer ferromagnetic order (E-02); between about 250 and 350 K the layers should then be long-range ordered in-plane, and the two statements need reconciling (p. 10).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: p. 6, Fig. 9(a, b)
- **Would settle it:** the temperature dependence of the interlayer correlation length.
- **Summary:** a schematic picture with no data; it depends on D-03.

### D-06: Both anomalies vanish at 43 nm

**Claim (verbatim).** "which are clearly observed in the bulk crystals, disappear in the approximately 43-nm-thick samples" (p. 7)

**Check.** The evidence is in Sec. S2 of the supplementary information, which was not supplied (not on arXiv, not in the source files); the main text shows no film data. Whatever the data show, a 43-nm film (about 54 layers at 0.8 nm each, using [28]) differs from the bulk in demagnetising factor and domain structure as well as in layer number, and [28] reports TC unchanged above about 15 layers (C-002), so the loss of the features is not specific to interlayer coupling; the stated inference "further evidence" would be weak even if the observation holds. In the authors' earlier film work pressure raises the nucleation field, the opposite of the trend seen in bulk here (p. 7).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 7 (S2 not supplied)
- **Would settle it:** the S2 data: M(T) at 0.05 T for films of several thicknesses, with the same field direction and a stated protocol.
- **Summary:** the data are in supplementary Sec. S2, which was not supplied.

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03
- Registry changes made in this phase: none
