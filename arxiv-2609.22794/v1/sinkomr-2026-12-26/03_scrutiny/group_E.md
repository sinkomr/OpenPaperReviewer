# Phase 3: Group E, Theory, mechanism and significance

### E-01: Beyond DFT, common to the family

**Claim (verbatim).** "indicating that the pressure-induced unconventional CDW beyond DFT calculations is a common feature for kagome metal AV3Sb5" (Abstract)

**Internal evidence.** Fig. 12 places the loss of the phonon instability near the observed Pc2 for K and Rb. The stated disagreement is that no incommensurate instability appears, and that amplitudes differ; both rest on the line-shape assignment (D-01 to D-03).

**Literature.** For CsV3Sb5 a change to a 3/8 order is seen by diffraction [C-006] and is at odds with harmonic DFT; that is prior work.

**Alternatives.** Short-range or disorder-broadened 2×2 order between Pc1 and Pc2 would not conflict with DFT in this way.

**Standard practice.** Supercell and settings are not given (P-11).

**Strongest reading.** K and Rb have a second regime that static harmonic DFT does not by itself describe or exclude; no narrower form of 'unconventional beyond DFT' is shown by the K and Rb data.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 12, Sec. II.D, Fig. 5
- **Would settle it:** Diffraction showing an incommensurate wave vector, with anharmonic phonon calculations that fail to give it.
- **Summary:** For K and Rb the only DFT conflict is the unestablished incommensurability.

### E-02: DFT critical pressure

**Claim (verbatim).** "As shown in Fig. 12, the critical pressure at which the imaginary frequency disappears aligns closely with the suppression of the CDW in (K,Rb)V3Sb5" (Sec. II.D)

**Assessment.** The instability disappears between 1.5 and 2 GPa for KV3Sb5 (observed 1.28) and between 3 and 3.5 GPa for RbV3Sb5 (2.86). Roughly aligned, offset by up to about 0.7 GPa.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 12
- **Would settle it:** Finer pressure steps and stated computational settings.
- **Summary:** Agreement is approximate on a coarse pressure grid.

### E-03: No incommensurate instability in DFT

**Claim (verbatim).** "the minimum of the imaginary phonon frequency remains fixed at the M and L points until the instability vanishes, failing to reproduce the experimental observations" (Sec. II.D)

**Assessment.** Fig. 12 shows minima at M and L. In a supercell (finite-displacement) calculation only wave vectors commensurate with the supercell are exact [C-013]; the rest are interpolated. The paper names PHONOPY but gives neither supercell nor method, so a shallow minimum near M could be missed. 'Experimental observations' of incommensurability is D-01. Strongest reading: the plotted harmonic dispersions have their minima at M and L.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 12, App. A.7; C-013
- **Would settle it:** State the supercell; check with linear response or a large supercell near M and L.
- **Summary:** The plots show minima at M and L, but the method's q resolution is not stated.

### E-04: Phonons insufficient

**Claim (verbatim).** "These discrepancies underscore that a pure EPC driven mechanism is insufficient to explain the pressure-induced incommensurate CDW" (Sec. II.D)

**Assessment.** The inference needs both an established incommensurate phase (D-02) and a calculation that captures electron-phonon physics. Static harmonic phonons omit anharmonicity, which the paper itself raises for CsV3Sb5 [64, 67], and finite-temperature effects. No calculation with correlations is shown. Strongest reading: the harmonic calculation does not produce incommensurate order.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-03, D-02
- **Basis:** paper: Sec. II.D
- **Would settle it:** Anharmonic and correlated calculations compared with a measured wave vector.
- **Summary:** Failure of static harmonic DFT does not show that electron correlations are needed.

### E-05: Weak-coupling deviation

**Claim (verbatim).** "detailed characteristics of the incommensurate phase, such as the varying relative amplitudes of CDW modulation across different wave vectors, deviate significantly from standard weak-coupling scenarios" (Sec. II.D)

**Assessment.** No calculation or reference gives the weak-coupling amplitudes, and D-03 shows the fitted ratios are not unique. Unequal amplitudes can also arise within Landau theory of coupled wave vectors.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: Sec. II.D
- **Would settle it:** A stated prediction and determined amplitudes.
- **Summary:** No weak-coupling prediction is given and the amplitudes are undetermined.

### E-06: Correlations cooperate with phonons

**Claim (verbatim).** "we propose that in (K,Rb)V3Sb5, non-local electronic correlations promoted by vHSs cooperate with the EPC to drive CDW evolution under pressure" (Sec. II.D)

**Assessment.** The support is an analogy to monolayer TiSe2 [C-011] and the arguments of E-04 and F-07. No measurement varies or isolates non-local correlation. It may be true.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-04
- **Basis:** paper: Secs. II.D, II.E
- **Would settle it:** A quantitative model with correlations that predicts a measurable difference.
- **Summary:** A proposal with no test that separates it from alternatives.

### E-07: DFT on the stripe phase

**Check.** Ref [24] (preprint) [C-005] says the modified phonon dispersion 'seems insufficient to account for a stripe-like CDW order'; diffraction work [C-006] also reports a contrast with ab initio expectations.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005, C-006
- **Summary:** The cited work says the phonon changes seem insufficient.

### E-08: Stripe period attributed to [24]

**Claim (verbatim).** "(identified as a stripe-like order with unidirectional 8/3 a0 modulation)" (Sec. II.A)

**Assessment.** The preprint of ref [24] [C-005] identifies 'a unidirectional 4a0 modulation'. The wave vector q = 3/8 is from the X-ray study [30] [C-006]. The published version of [24] was not opened; it could differ.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005
- **Would settle it:** Cite 8/3 a0 to the diffraction work.
- **Summary:** Ref [24] reports 4a0; 3/8 comes from diffraction [30].

### E-09: TiSe2 calculation

**Claim (verbatim).** "allowing for an accurate theoretical reproduction of the experimental phase diagram, including both commensurate and incommensurate regions" (Sec. II.D)

**Assessment.** Ref [100] [C-011] reproduces a temperature–charge phase diagram of single-layer TiSe2 with on-site Hubbard terms. The paper does not say that the tuning variable is doping, and uses it for a pressure-driven bulk system.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-011
- **Would settle it:** Say the diagram is versus doping in a monolayer.
- **Summary:** The cited phase diagram is temperature against doping, not pressure.

### E-10: Novel correlated state

**Claim (verbatim).** "our present findings underscore the pressure-induced unconventional CDW as a novel correlated quantum state in kagome metal AV3Sb5" (Abstract)

**Internal evidence.** 'Correlated' rests on E-04 and F-06; 'novel' on the incommensurate assignment (D-01).

**Alternatives.** Short-range or disorder-broadened order of the known 2×2 type.

**Strongest reading.** A second density-wave regime exists in K and Rb (C-08). That statement carries neither a correlated origin nor a new kind of state, so it is not a narrower form of this claim.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-04, F-06
- **Basis:** paper: Secs. II.D, II.E
- **Would settle it:** Scattering identification plus a measurement sensitive to correlation strength through Pc1.
- **Summary:** Neither the correlated origin nor a new order type is shown.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 5 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
