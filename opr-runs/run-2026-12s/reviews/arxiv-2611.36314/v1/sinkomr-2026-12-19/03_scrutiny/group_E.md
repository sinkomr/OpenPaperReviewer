# Phase 3: Group E, Interpretation and mechanism

### E-01: Freundlich description of the sublinear behaviour

**Claim (verbatim).** "A simple Freundlich-type adsorption description provides a physical basis for considering the observed sublinear behaviour without equating the response exponent directly with an adsorption-isotherm parameter." (Introduction, p. 1-2; Sec. III.A, Eq. 4)

**Internal evidence.** The only support is that a heterogeneous surface can give 0 < n < 1 (Sec. III.A, Eq. 4) and that ZIF-8 has several adsorption sites [10]. No adsorption isotherm of any of the coatings is measured, and the paper states that beta need not equal n. The paper also says a Henry-law regime "may also be relevant" at these low concentrations. A calculation supports that second remark more than the first: 20 ppm at 101.3 kPa is 2.0 Pa, and with room-temperature saturation pressures of about 17 kPa for methanol and 31 kPa for acetone (recalled values, not looked up in this run, uncertain by a few per cent) the relative pressures are about 1e-4 (methanol) and 7e-5 (acetone) at 20 ppm, and 1.6e-6 to 3e-6 at 0.5 ppm. Equilibrium uptake at such relative pressures is usually expected to be close to linear unless very strong sites dominate, so exponents of 0.06 to 0.26 are not what a Henry-regime isotherm gives (my expectation from general adsorption behaviour; I opened no isotherm data for these systems, so this is a hypothesis).

**Literature.** [C-001] (full text) emphasises that ZIF-8 sorption kinetics differ widely between molecules, so the response at a fixed exposure time need not be an equilibrium one; [C-010] (full text) reports six adsorption sites in ZIF-8 for small gases at GPa pressure, which is not evidence on VOC isotherms.

**Alternatives.** Transduction nonlinearity or saturation; fixed-time (kinetic) uptake; an additive offset (B-03 table); sticky-surface losses at low concentration. The paper's data cannot separate them.

**Strongest reading.** The sublinear shape is compatible with a Freundlich-like heterogeneous uptake. No measurement in the paper tests that.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.A, Eq. 4, no isotherm; C-001; C-010
- **Would settle it:** equilibrium uptake of each film at the same pressures (QCM or gravimetric) and response against exposure time at each concentration.
- **Summary:** a hedged analogy; no isotherm is measured, and at relative pressures near 1e-4 or lower strong curvature is not what equilibrium theory suggests.

### E-02: The proposed physical interpretation

**Claim (verbatim).** "Heterogeneous adsorption and altered electrical loading, potentially involving dielectric polarization and interfacial charge redistribution, offer a physical interpretation without directly establishing net molecular charge transfer experimentally." (Abstract)

**Internal evidence.** The measured quantities are the amplitude (Fig. 3, Table II) and, at one frequency and one concentration, the phase of S21. The readout is the series transmission of a single two-terminal IDT between 50 ohm ports (Sec. II.C), so |S21| depends on the electrical impedance of the IDT. As an order-of-magnitude check (calculation; assumes a series-capacitor model and ignores the motional branch, which is what produces the dip): for a series capacitor between two 50 ohm ports, |S21| = 1/sqrt(1 + (X/100)^2) with X = 1/(2 pi f C). The off-dip level of the coated trace, -2.0 dB (|S21| = 0.79), gives X about 76 ohm, i.e. C about 6.9 pF at 301 MHz, and d ln|S21|/d ln C = 0.37, so a 0.1% change in |S21| needs about a 0.27% change in effective capacitance (about 19 fF). At the readout point itself, where the coated device reads about -3.1 dB, the same formula gives X about 102 ohm, C about 5.2 pF, d ln|S21|/d ln C = 0.51, and a 0.1% change in |S21| needs about 0.2% (about 10 fF). Such a change is plausible for a MOF film whose permittivity changes with adsorbed polar molecules. So an electrical (capacitive) origin is plausible. The paper itself says the single-frequency data "do not uniquely separate static capacitance from motional contributions". No equivalent-circuit fit, no frequency shift of the dip under exposure, no bare-device control and no frequency-resolved spectrum under exposure is shown, so mass or viscoelastic loading of the acoustic branch is not excluded. The claim is hedged ("potentially", "without directly establishing").

**Literature.** [C-009] (abstract) supports that surface conductivity changes SAW velocity; [C-006] (abstract) that ZIF-8 films give a capacitive response to acetone; [C-008] (abstract) could not be tied to the statement it is cited for; [C-007] (abstract) concerns photoexcited carriers.

**Alternatives.** Acoustic mass or viscoelastic loading shifting the dip; film conductivity; offset and drift; kinetic effects.

**Standard practice.** Frequency-resolved impedance or S-parameters under exposure with an equivalent-circuit fit; a bare-device control (P-6, P-8, P-24).

**Strongest reading.** The S21 amplitude change is consistent with a change in the electrical loading of the IDT of a plausible size; the paper offers this as an interpretation and says it is not established. That is what the claim says, and it stands as a hedged proposal; the paper's later wording (E-03) goes further.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B, Table II, Sec. II.C; C-009; C-006
- **Would settle it:** S-parameter spectra under exposure fitted with an equivalent circuit (capacitance, conductance, motional branch), plus a bare-device exposure.
- **Summary:** electrical loading is plausible by an order-of-magnitude check, and the paper hedges; polarization, charge redistribution and mass loading are not separated.

### E-03: "Demonstrate that changing the MOF architecture reshapes the electrical signatures"

**Claim (verbatim).** "Together, the reversal in concentration-response scaling and the enhanced acetone transmission demonstrate that changing the MOF architecture reshapes the electrical signatures of molecular adsorption" (Sec. III.B, p. 4)

**Internal evidence.** This sentence uses "demonstrate" in the paragraph that has just hedged ("do not uniquely separate static capacitance from motional contributions"; "may contribute"). Read plainly, "electrical signatures" are the S21 amplitude and scaling that the paper measures, and those do differ between the two devices (C-03, B-03). What "demonstrate" adds beyond that is (1) that the architecture is the cause (C-03: no replicates, no matched loading, shell not shown) and (2) that the difference is an electrical-loading effect of adsorption rather than an acoustic one or an offset (E-02: single frequency, no frequency shift, no bare device; B-03 table). Point (1) is the finding already made under C-03 and is not counted twice. Point (2) is a limitation the paper states itself, in the sentence before this one, in the abstract ("without directly establishing net molecular charge transfer experimentally") and in the Conclusion ("These findings are consistent with architecture-dependent adsorption and electrical loading"), which is the correctly worded form. The data that exist are the amplitude and exponents of two devices (Fig. 3, Tables I and II) and the phase at one concentration (Table II).

**Literature.** As for E-02. [C-004] shows that SAW responses of ZIF-8 films are interpreted in terms of mass loading and depend on film thickness.

**Alternatives.** Coating mass or batch differences; acoustic loading; offsets; the shell not being a shell (A-01).

**Standard practice.** Replicates, controls and a measurement that separates the two readout channels (P-6, P-8, P-13, P-24). None is shown.

**Strongest reading.** The S21 response curves of the two coated devices differ in magnitude and exponent in a way that is consistent with, but does not demonstrate, an architecture-dependent electrical response.

**Phase 7 re-rating.** Judged first as a headline claim at Major. On the rubric's tests alone, the part of the overstatement that is the paper's own stated limitation (mechanism) is a caveat already in the abstract and conclusion, and the remainder duplicates C-03. After "demonstrate" becomes "are consistent with", every conclusion stands as the abstract and conclusion already word it, so the finding is Minor and the claim is not headline.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B p. 4 (the limitation sentence), Abstract, Conclusion p. 4, Fig. 3, Tables I and II
- **Would settle it:** equivalent-circuit analysis of spectra under exposure and the replicate/control set listed under B-03.
- **Summary:** "demonstrate" outruns single-frequency, one-device-per-coating data that the paper's own text says cannot separate capacitive from motional contributions; the abstract and conclusion already hedge.

### E-04: The exponent as a "fundamental characteristic"

**Claim (verbatim).** "The power-law exponent therefore captures a fundamental characteristic of the MOF–SAW sensing interface: how molecular concentration is translated into an electrical response through the combined influence of adsorption and transduction." (Sec. III.A, p. 4)

**Check.** As a definition, beta does describe the concentration-to-response mapping of a given device in a given window. "Fundamental characteristic" asserts more: that it is a property of the interface. The B-03 table shows that beta depends on a concentration-independent offset (ZIF-8 acetone moves from 0.058 to 0.151 with 0.04%), and the fit window and device operating point are also not varied. The paper's own preceding paragraph says beta need not equal the isotherm exponent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I, Sec. III.A
- **Would settle it:** exponents from replicate devices, with offset-free fits and a second concentration window.
- **Summary:** beta describes each device's empirical mapping; its status as an interface property is not shown and depends on offsets.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03 (F-01)
- Registry changes made in this phase: none
