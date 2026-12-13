# Group E: Context, interpretation and significance

Passages re-read: Abstract; pp. 4-6; pp. 16-17. References [25]-[33] (abstracts) and uncited works Gül et al. 2017 and Fan et al. 2015 (full texts) consulted. Gazibegovic et al. 2017 was first used for E-01 and then dropped because it has been retracted (see 07_verification.md).

### E-01: MOCVD wires and "unavoidable" interface disorder

**Claim (verbatim).** "MOCVD equipment does not permit the in situ low-temperature epitaxy of superconductors. Consequently, the unavoidable disorder at the semiconductorsuperconductor interface—which gives rise to soft superconducting gaps and trivial Andreev bound states—has long plagued transport measurements in such hybrid systems." (p. 5)

**Internal evidence.** Background; no citation in this passage and no data in the paper (this paper deposits no superconductor).

**Literature.** That an MOVPE reactor does not itself deposit metals in situ is uncontested. But disorder is not unavoidable for MOVPE wires: with Au-catalysed MOVPE InSb wires and superconductors deposited ex situ after surface cleaning, a hard induced gap was obtained ([C-018], full text: "Step by step, we improve the homogeneity of the interface while ensuring a barrier-free electrical contact to the superconductor, and obtain a hard gap in the InSb nanowire.").

**Alternatives.** Not applicable.

**Strongest reading.** MOCVD tools cannot deposit superconductors in situ, and interface disorder has been a recurring problem in hybrid devices; that the disorder is unavoidable for MOCVD-grown wires is not so, since ex situ deposition after careful surface cleaning has given hard induced gaps.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-018
- **Would settle it:** Rewording to "makes clean interfaces harder", with citations to both in situ and ex situ results.

### E-02: Sb as a surfactant suppressing axial growth

**Claim (verbatim).** "The MBE approach is, however, extremely challenging due to the fact that Sb acts as a surfactant; under ultra-high vacuum conditions, Sb strongly suppresses axial growth." (p. 5)

**Internal evidence.** Asserted with no citation and no data. Notably, the paper's own results show substantial axial InSb growth under MBE (B-02), so the statement describes a difficulty, not a barrier.

**Literature.** No source was opened for it in this run.

**Strongest reading.** A plausible statement of a known difficulty, offered without a source.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 5 (no citation)
- **Would settle it:** A citation to measurements of Sb surfactant effects on axial nanowire growth.

### E-03: Foreign catalysts introduce impurities and degrade transport

**Check.** [25] reports Au atoms in GaAs nanowires at "10(17-18) cm(3)" and that catalyst incorporation "reduces the electron mean free path and degrades their electronic properties" ([C-010], abstract); [26] finds a much lower internal quantum efficiency in Au-assisted than in Au-free GaAs nanowires ([C-011], abstract). Together they support the impurity and transport-degradation parts; "deep-level" and "incompatible with CMOS" are standard statements not specifically checked in these abstracts.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-04: Self-catalyzed growth avoids deep-level impurities

**Check.** Self-catalyzed growth removes the foreign-catalyst source of impurities by construction; [28] argues for "lower defects, dislocations, and stacking faults" in self-catalyzed wires ([C-013], abstract) and [27] reports high-quality self-catalyzed GaAsP on Si ([C-014], abstract). The claim is about foreign-catalyst impurities, which these support. (In this paper the scheme introduces As and probably Ga into the InSb; these are isovalent and not deep levels, but see C-06.)

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-05: Prior self-catalyzed InSb has defects or a narrow window

**Claim (verbatim).** "In particular, reported self-catalyzed InSb nanowires either exhibit crystalline defects or suffer from an extremely narrow growth window." (p. 5)

**Internal evidence.** Characterisation of [30]-[32] without detail.

**Literature.** [31] reports InSb on InAs stems by MBE with "a pure ZB crystal structure free of stacking faults" and shapes that change as "the Sb/In BEP ratio varies from 10 to 20" ([C-006], abstract); so it is not a defective case, and whether its window is "extremely narrow" is not settled by the abstract. [30] studies axial versus radial growth "as a function of the In and Sb line pressures and growth time" ([C-007], abstract), not described there as a narrow window. [32] could be checked only as a record ([C-016]). Full texts could not be opened (publisher pages blocked or not reachable).

**Strongest reading.** At least one cited prior work ([31]) reports defect-free zinc-blende self-assisted InSb; whether the cited works have narrow windows could not be judged.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-006; C-007; C-016
- **Would settle it:** The growth windows reported in [30]-[32], compared with the window of the present method (which the paper does not map either).

### E-06: MBE InSb studies limited by narrow window and reproducibility

**Claim (verbatim).** "So far, studies on MBE-grown InSb remain limited due to an extremely narrow parameter window for the growth and reproducibility." (Abstract)

**Internal evidence.** No citation in the abstract or introduction for this cause, and the paper does not itself map a parameter window or test reproducibility (one growth per condition, P-60).

**Literature.** MBE-grown InSb nanowires with quantum dots were reported in 2015 (Au-seeded, gas-source MBE, [C-004]), uncited here; [31] (self-assisted MBE) is cited. That studies are fewer than for MOVPE is plausible; the stated cause is not supported by a source.

**Strongest reading.** MBE InSb nanowire work is less extensive than MOVPE work; the stated reason is asserted.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Abstract, pp. 4-5; C-004
- **Would settle it:** Citations documenting the narrow window, and a growth map for the present method showing a wider window.

### E-07: Coherent quantum transport capability demonstrated

**Claim (verbatim).** "Moreover, the observation of quasi-ballistic transport, quantum dots, and Kondo correlations demonstrates the coherent quantum transport capability of the MBE-grown InSb nanowires." (Abstract)

**Internal evidence.** Of the three observations, only quasi-ballistic transport at high field is in the main text (D-06, Partially Supported). Field-induced conductance plateaus show few-mode transport with suppressed backscattering; they are not by themselves a test of phase coherence. The quantum-dot and Kondo evidence, which would bear on coherence, is in Fig. S5 (D-08), not supplied.

**Literature.** Quantum dots in MBE InSb wires were reported before ([C-004]), so the claim is plausible.

**Alternatives.** Not assessable without S5.

**Strongest reading.** Quasi-ballistic transport at high field in one device; coherence is asserted on evidence that was not available.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: Fig. 5f; Fig. S5 not supplied
- **Would settle it:** Fig. S5, with Coulomb diamonds and Kondo zero-bias peaks (temperature and field dependence).

### E-08: Substrate-independent route for arbitrary substrates

**Claim (verbatim).** "Our work provides a general strategy for in situ replacement of group-III catalyst elements at the nanowire tip, which is substrateindependent and can be extended to the self-catalyzed, controllable growth of highquality III-V semiconductor nanowires on arbitrary substrates." (p. 6)

**Internal evidence.** All growth is on Si(111) with a specific oxide treatment (p. 7). No other substrate and no other III-V pair is shown. The scheme also depends on first growing vertical self-catalyzed GaAs stems, which itself is substrate-dependent; the argument that the InSb step is decoupled from the substrate is reasonable for the InSb step only.

**Literature.** In-seeded InSb growth on several III-V substrates was shown before by MOVPE ([C-012], abstract: "Epitaxial InSb wires are grown by a self-seeded particle assisted growth technique on several different III-V substrates").

**Strongest reading.** A self-catalyzed route to InSb on GaAs stems on Si(111); it may extend to other substrates on which GaAs stems grow, but this is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 7 (Si(111) only); Figs. 1-3
- **Would settle it:** The same InSb growth on at least one other substrate (for example GaAs(111)B or a different Si treatment).

### E-09: Robust platform for high-performance devices

**Claim (verbatim).** "...high-quality InSb nanowires, establishing a robust material platform for high-performance InSb-based electronic and quantum devices." (Abstract)

**Internal evidence.** "Robust" implies reproducibility: one growth per condition (Fig. 2), one wire per TEM result (Fig. 3, Fig. 4), one device per transport result (Fig. 5), and no yield are reported (P-59, P-60). The quality evidence is partial (C-01, D-01, D-06), and no superconductor or high-performance device is made. The material does give a field-effect mobility within a factor ~2 of MOVPE InSb wires (D-03) and conductance plateaus at high field.

**Strongest reading.** A promising MBE route that yields InSb wires with zinc-blende structure in the regions imaged and a mobility of ~1.9×10⁴ cm²/Vs in one device; robustness and device performance are not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2-5
- **Would settle it:** Statistics over several growth runs (yield, defect density, mobility distribution across devices).

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
