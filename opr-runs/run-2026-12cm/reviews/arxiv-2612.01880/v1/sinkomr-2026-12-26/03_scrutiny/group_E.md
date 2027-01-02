# Group E: Mechanism and significance

### E-01: theory predicts polarizability enhances Rashba

**Claim (verbatim).** "first-principles calculations predict that increased material polarizability enhances Rashba SOC [10]" (p. 1)

**Internal evidence.** None beyond the citation.

**Literature.** Khalsa et al. [C-002] is a tight-binding theory informed by ab initio calculations on a model HfO2 plane. It applies an electric field and, separately, a metal-oxygen displacement, and states that it "suggests that Rashba interactions will tend to be stronger in materials which are more easily polarized". It does not calculate any change of polarizability. In it the lattice-displacement contribution is about thirty times the orbital-polarization one in its fitted tR (0.045 against 0.0014 eV, Table I).

**Alternatives.** Not applicable. Varignon's first-principles study of strained SrTiO3 [C-008] finds that αR need not grow with polar distortion.

**Standard practice.** Cite the result with its scope (P-10).

**Strongest reading.** A tight-binding theory suggests, qualitatively, that more polarizable materials tend to have stronger Rashba coupling, mainly through polar displacements. The paper itself names both channels, displacements first (p. 1), and allows low-temperature displacements (p. 4), so what is needed is a wording correction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** A calculation of αR with the susceptibility varied at fixed density.
- **Summary:** The source gives a qualitative suggestion, acting mainly through displacements.

### E-02: host properties little explored

**Check.** A hedged novelty statement. Host and ferroelectric effects have been discussed [C-003], [C-008]; a short search in this run found no published measurement of αR against host susceptibility.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** Hedged and not contradicted by what was found.

### E-03: not explicable by static structure alone

**Claim (verbatim).** "These observations indicate that the enhancement of Rashba SOC cannot be explained solely by static structural signatures" (p. 4)

**Internal evidence.** RT maps (D-04) against 5 K transport. The paper states that low-temperature structure may differ and that distinguishing the scenarios needs further work (p. 4), yet the conclusion goes on to name the dielectric response.

**Literature.** Below the Curie temperature Ca-doped SrTiO3 develops static polarization [C-001], [C-003], which the RT data cannot see.

**Alternatives.** Static polar displacements that appear on cooling; gate-history remanence; density, disorder and preparation differences (C-06).

**Standard practice.** Structure measured in the state whose property is being explained (P-7).

**Strongest reading.** Room-temperature static displacements of x = 0.01 and 0.03 do not grow with x. Nothing follows about static structure at 5 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 3–5; C-001
- **Would settle it:** Cryogenic 4D-STEM or diffraction below Tc.
- **Summary:** Only room-temperature structure is excluded; the paper says so, but its dielectric conclusion does not carry that limit.

### E-04: structural null supports the dielectric role

**Claim (verbatim).** "Four-dimensional scanning transmission electron microscopy reveals only minor changes …, supporting the central role of the host dielectric response." (abstract)

**Internal evidence.** A null result on one candidate cause, at another temperature, on two compositions. It does not measure the dielectric response.

**Literature.** See E-01: in the cited theory polarizability acts mainly through the displacements.

**Alternatives.** Low-temperature ferroelectric displacements, remanent polarization, density and field, disorder, preparation, fit artefacts. None is removed by the STEM.

**Standard practice.** Positive evidence for the favoured cause (P-7, P-10).

**Strongest reading.** RT interfacial structure gives no sign of a structural cause in x = 0.01 versus 0.03.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** A-01, D-04
- **Basis:** paper: Fig. 4, pp. 3–4; C-002
- **Would settle it:** Correlate 5 K ε and 5 K structure with αR.
- **Summary:** Eliminating RT structure does not show the dielectric response is the cause.

### E-05: susceptibility is a route to control Rashba SOC

**Claim (verbatim).** "we demonstrate that the dielectric susceptibility of the host material offers a powerful route to control Rashba spin-orbit coupling." (abstract)

**Internal evidence.** The susceptibility is never measured, so no relation between it and αR is shown. The variable changed is Ca content, which also changes ferroelectric order, carrier density and mobility. The gate response (Fig. 1d) gives no monotonic permittivity trend (A-01).

**Literature.** Bulk data [C-001] are mixed at the measurement temperature: small-signal ε' of x = 0.009 is slightly below SrTiO3 near 7 K, but P(E) loops at 5 K show a larger large-field polarization for x = 0.0022–0.009, the strongest reply open to the authors. It is hysteretic, bulk, and absent for x = 0.02 and 0.03, and nothing relates it to αR.

**Alternatives.** Switchable polarization in Ca-SrTiO3 gases [C-003]; density and confinement; disorder; preparation.

**Standard practice.** Measure the claimed control variable (P-10, P-22).

**Strongest reading.** Ca substitution changes the fitted αR (C-06). That susceptibility is responsible is a hypothesis; it would be falsified if ε at 5 K and the interface field did not rise with x.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** A-01, C-06
- **Basis:** paper: Fig. 1d, Fig. 3; C-001
- **Would settle it:** ε(T, E) on the same substrates and αR against ε at matched density, for example using temperature or field to vary ε at fixed x.
- **Summary:** The proposed control variable is not measured and the available data do not show it rising.

### E-06: dielectric response is the dominant parameter

**Claim (verbatim).** "these results identify the dielectric response of the host crystal as the dominant materials parameter governing Rashba SOC" (p. 1)

**Internal evidence.** No parameters are ranked; only x is varied. The conclusion (p. 5) says only "a key materials parameter", which also rests on E-05.

**Literature.** Interface engineering changes αR strongly [C-007].

**Alternatives.** As E-05.

**Standard practice.** Vary candidate parameters independently (P-7).

**Strongest reading.** None for dominance.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-05
- **Basis:** paper: pp. 1, 5
- **Would settle it:** A comparison of effect sizes with each parameter varied alone.
- **Summary:** Dominance is asserted without ranking any parameters.

### E-07: general strategy for oxide quantum materials

**Claim (verbatim).** "Our results establish dielectric engineering of the host material as a general strategy for tailoring spin-orbit interactions in oxide quantum materials." (abstract)

**Internal evidence.** One host family, four devices.

**Literature.** No other host is examined or cited as showing it.

**Alternatives.** As E-05.

**Standard practice.** Generality needs more than one host (P-10).

**Strongest reading.** A proposal motivated by one Ca-doping series.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-05
- **Basis:** paper: abstract, p. 5
- **Would settle it:** The same relation in a second host with independently varied ε.
- **Summary:** Neither the mechanism nor its generality is shown.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05
- Registry changes made in this phase: none
