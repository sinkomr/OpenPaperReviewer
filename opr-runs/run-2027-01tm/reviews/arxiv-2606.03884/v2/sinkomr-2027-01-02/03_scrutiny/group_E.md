# Group E: Comparison, mechanism and significance

### E-01: Gap principle validated

**Claim (verbatim).** "A central promise of topological quantum computing is that increasing the excitation gap improves device performance significantly. Here, we experimentally validate this principle in an InAs–Pb tetron device via interferometric single-shot parity measurements." (Abstract)

**Assessment (evidence, literature, alternatives, standard practice).** One Pb-based tetron wire is compared with earlier Al-based devices [C-001] [C-003]. Between them the superconductor, substrate, quantum well and device layout all changed, and the measurement conditions of the new run are not stated. No gap was varied with the rest held fixed, and the parity lifetime is set by quasiparticle poisoning, which depends on the parent gap and environment more than on ∆T (the paper itself says Sb and GaSb have a subleading effect). Established: the new platform shows both a larger transport gap (test wire) and a much longer parity lifetime (tetron). That is consistent with the principle, not a controlled validation of it. Checklist: P-3, P-6, P-7.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 4, p. 8; C-001; C-003
- **Would settle it:** Al and Pb devices of the same layout measured in the same cryostat and shielding, or lifetime against a tuned gap.
- **Summary:** A larger gap and longer lifetime are seen relative to earlier devices; no experiment isolates the gap as cause.

### E-02: Robustness from Pb

**Claim (verbatim).** "By replacing aluminum with the higher-gap superconductor lead in our superconductor-semiconductor hybrid devices, we have improved the robustness of our topological phase." (Abstract)

**Assessment (evidence, literature, alternatives, standard practice).** B-05 supports a larger gap and region than typical Al devices [C-002]. Attribution to Pb alone is not separated from the GaSb substrate and the added InAsSb layer, which the paper says were designed to increase the topological gap. Sec. 5 (p. 9) credits 'material and design improvements' jointly, but the abstract credits the replacement of Al by Pb. Narrower statement: the new Pb/InAs/InAsSb/GaSb stack gave a larger TGP gap and region in a test wire. Checklist: P-4, P-6.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2; C-002
- **Would settle it:** TGP statistics on several Pb wires, and a comparison changing only the superconductor.
- **Summary:** The test wire does better than earlier Al wires, but several things changed at once and the evidence is one wire.

### E-03: Pb islands 2e

**Check.** The cited work reports Pb island devices with Cooper-pair charging that changes with field.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005
- **Summary:** The cited work reports Pb island devices with Cooper-pair charging that changes with field.

### E-04: Al gap baseline

**Check.** Ref. [60] reports 17–61 µeV, mostly near 20–30 µeV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** Ref. [60] reports 17–61 µeV, mostly near 20–30 µeV.

### E-05: Al lifetime baseline

**Check.** Refs. report 12.4 ms and 2.0 ms (over 1 ms).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001; C-003
- **Summary:** Refs. report 12.4 ms and 2.0 ms (over 1 ms).

### E-06: Three orders of magnitude

**Claim (verbatim).** "we observe Majorana parity lifetimes exceeding 20 s, over three orders of magnitude longer than those in comparable Al-based tetrons (Refs. 59 and 61)." (Sec. 5, p. 8)

**Assessment (evidence, literature, alternatives, standard practice).** This entry judges the ratio only; the word Majorana is judged in D-05. 20 s / 12.4 ms = 1.6 × 10^3 and 27 s / 12.4 ms = 2.2 × 10^3, both over three orders of magnitude against the longest Al value [C-001]. It compares one Pb wire with earlier devices measured separately. Checklist: P-8, P-9.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(e); C-001
- **Summary:** 20 s over 12.4 ms is a factor of 1600; the Majorana label is judged under D-05.

### E-07: Against operation time

**Claim (verbatim).** "Such extremely long parity lifetimes are orders of magnitude longer than typical qubit operation times, which are on the order of µs." (Abstract)

**Assessment (evidence, literature, alternatives, standard practice).** 20 s / 1 µs = 2 × 10^7. The µs operation time is an assumption of the architecture; the readout traces here use 10 µs and 200 ms integration. Checklist: P-9.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6(e)
- **Summary:** 20 s against 1 µs is about seven orders of magnitude.

### E-08: Attribution to Pb

**Claim (verbatim).** "We attribute the more than 3 orders of magnitude enhancement in parity lifetime, relative to Refs. 59 and 61, to the difference between Pb and Al." (Sec. 4, p. 8)

**Assessment (evidence, literature, alternatives, standard practice).** The argument is a mechanism sketch: a larger parent gap and stronger electron-phonon coupling. No quasiparticle density, generation rate or temperature dependence is measured, and no Al device is measured under the same conditions (P-3). Shielding, filtering, cryostat, field and island layout can change poisoning rates by large factors [C-007]. Pb is a plausible main cause; it has not been shown to be. Checklist: P-3, P-4, P-6.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 4, p. 8; C-001
- **Would settle it:** Same layout and setup with Al and with Pb; lifetime against temperature and against deliberate radiation or injector dose.
- **Summary:** No control separates Pb from substrate, well, layout, shielding or operating conditions.

### E-09: Substrate effect

**Claim (verbatim).** "The change to GaSb substrate and introduction of Sb in the quantum well were both designed to increase the topological gap, but they have subleading effect on the non-equilibrium quasiparticle density." (Sec. 4, p. 8)

**Assessment (evidence, literature, alternatives, standard practice).** No comparison with and without these changes is shown, and quasiparticle density is not measured. Checklist: P-3.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8
- **Would settle it:** Quasiparticle-rate measurements on stacks with and without these changes.
- **Summary:** No measurement or model of quasiparticle density is given.

### E-10: Gap suppresses generation

**Claim (verbatim).** "It is more difficult to break Cooper pairs since our epitaxial Pb films have higher gap ≈ 1300 µeV than Al ≈ 300 µeV, thereby suppressing quasiparticle generation [62, 68, 89]." (Sec. 4, p. 8)

**Assessment (evidence, literature, alternatives, standard practice).** That pair breaking needs at least 2∆ is textbook. Refs. [62] [C-006] (gap engineering in Al transistors), [68] [C-007] (stray infrared light on Al circuits) and [89] [C-008] (fluctuation theory) concern quasiparticles but none measures Pb. The ordinary sources (infrared, cosmic rays, radioactivity) have energies far above 2∆ of either metal, so the threshold alone does not set the generation rate. Checklist: P-4.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; C-007; C-008
- **Would settle it:** A measured quasiparticle rate in Pb and Al devices in the same shielding.
- **Summary:** A higher gap raises the pair-breaking threshold; the cited works do not show suppressed generation in Pb devices.

### E-11: No longer QP limited

**Claim (verbatim).** "Qubit operations are no longer limited by non-equilibrium quasiparticles on experimental timescales." (Sec. 5, p. 8)

**Assessment (evidence, literature, alternatives, standard practice).** The data are Z-parity traces, read continuously, at one operating point of one wire. The margin over µs operation times is about seven orders, which is the authors' best support. No X or two-qubit measurement, error rate or second wire is reported, yet the sentence speaks of qubit operations in general. Established: on this wire, under Z readout, parity flips are rare compared with µs timescales. Checklist: P-6, P-7, P-11.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Would settle it:** Assignment and error rates from repeated measurements, including X-loop, on several devices.
- **Summary:** Z parity of one wire is long-lived under readout; other operations, loops and wires were not tested.

### E-12: Smaller E_M than Al

**Claim (verbatim).** "Our parity-switching spectroscopy confirms that EM is below our ∼ 1 µeV resolution across extended parameter regimes, in line with design simulations and smaller than typical values in earlier Al-based devices." (Sec. 5, p. 9)

**Assessment (evidence, literature, alternatives, standard practice).** Ref. [59] [C-001] reports E_M ∼ 0.1–0.3 µeV for the Al tetron, inferred from X-loop switching times with a model. The present values are 1–2 µeV at a floor of about 1 µeV. A method floored at 1 µeV cannot show that E_M is smaller than 0.1–0.3 µeV, though it does not show that it is larger. [61] [C-003] discusses fits with E_M near 0 and 3 µeV for particular transitions, which does not establish a larger typical value either. No design simulation of E_M is shown. The comparison may be true but is not shown. It is one clause of the outlook in Sec. 5 (p. 9); the resolution statement (C-04) and the lifetime results do not depend on it, and the τ_X forecast that follows is hedged. Checklist: P-8, P-9.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: Fig. 5(d)
- **Would settle it:** State which Al values are meant, or measure τ_X on the Pb device.
- **Summary:** A 1 µeV floor cannot show E_M below the 0.1–0.3 µeV estimated for the cited Al tetron.

### E-13: τ_X scaling

**Claim (verbatim).** "whose characteristic switching time τX scales as EM2 [59]." (Sec. 5, p. 9)

**Assessment (evidence, literature, alternatives, standard practice).** The page renders 'τX scales as E_M^2'. Ref. [59] [C-001] Appendix A gives transition rates 1/τ_X proportional to E_M^2. The same paragraph of the paper says suppressing E_M extends τ_X, which agrees with the inverse square. A sign of exponent error. Checklist: P-9.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: p. 9
- **Would settle it:** Write τ_X ∝ E_M^-2.
- **Summary:** The cited work has the rate 1/τX proportional to E_M^2, so τ_X scales as E_M^-2.

### E-14: τ_X forecast

**Claim (verbatim).** "which suggests that τX could be more than an order of magnitude longer than in previous devices." (Sec. 5, p. 9)

**Assessment (evidence, literature, alternatives, standard practice).** The statement is hedged. It rests on E_M being smaller than in Al devices (E-12) and on longer wires. No τ_X is measured. The abstract's 'implications for the fidelity of Pauli measurements' gets no number. Checklist: P-6, P-7.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9; C-001
- **Would settle it:** Measure τ_X on the Pb device.
- **Summary:** No X-loop data or E_M reduction relative to Al is shown.

### E-15: Tileable array

**Claim (verbatim).** "The multi-tetron array presented here functions as a modular “unit cell” for a larger architecture; it can be tiled into much larger qubit arrays (e.g., a 12-qubit array) without altering the underlying control or readout approach." (Sec. 5, p. 9)

**Assessment (evidence, literature, alternatives, standard practice).** Fig. 1 shows the layout and an SEM image. No measurement on a second qubit, a shared dot or crosstalk is reported. Checklist: P-7, P-11.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1; one wire measured
- **Would settle it:** Operation of two neighbouring tetrons including the shared dots.
- **Summary:** A design statement; only one wire of the unit cell was operated.

## Group E summary

- Verdicts: 5 Supported, 4 Partially Supported, 5 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
