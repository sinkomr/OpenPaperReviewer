# Group F: Comparison with NdAlSi and mechanism

Passages re-read: Sec. I (p. 1–2), Sec. IV.B (p. 10–12), Sec. V, Table VI, Figs. 5–7. References read in full: [50] (C-001, arXiv:2508.10675), [20] (C-002, arXiv:2012.12970v1; published version abstract only), [15] (C-003, arXiv:2311.07256v1), [46] (C-004, arXiv:2504.12784v2). Recalculation: the reviewer diagonalised the C2v Hamiltonian with the Table VI NdAlSi parameters (05_methods.md).

### F-01: INS on NdAlSi determined all nine parameters

**Claim (verbatim).** "INS on polycrystalline NdAlSi [50] determined all nine, with substantial B22 and B42, showing that the m = ±2 operators are active." (Sec. IV.B, p. 10)

**Internal evidence.** Table VI lists the nine values from [50].

**Literature.** [50] fitted the nine parameters "combining the INS results ... and the magnetic specific heat data"; only "two distinct peaks are detected at 2.5 meV and 4.2 meV", and "the two excited levels at around 4.2 meV merge into a single peak and the intensity at 6.2 meV is indistinguishable" [C-001]. Nine parameters were thus fitted to two resolved INS peaks plus Cm (and single-crystal χ, Fig. 7 of [50]).

**Alternatives.** Other nine-parameter sets with smaller m = ±2 terms might fit the same limited data; [50] does not report uncertainties on them.

**Standard practice.** Uniqueness or uncertainty of a nine-parameter fit (P-42, P-44).

**Strongest reading.** [50] reports a nine-parameter C2v fit to INS, Cm and χ with sizeable m = ±2 terms; "determined" overstates how tightly the data constrain them.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** single-crystal INS of NdAlSi resolving all four excited doublets.

### F-02: NdAlSi ground state ≈ 76% |±9/2⟩

**Check.** [50] gives the NdAlSi parameters in meV; converted to K (× 11.605) they equal Table VI (e.g. B20 = −0.03909 meV = −0.454 K; B22 = 0.3631 K). [50] states the GS is "|±9/2⟩ (76.2%)" and gives the same wavefunction as the paper [C-001]. Diagonalising Table VI reproduces the GS (0.872|9/2⟩, 0.395|5/2⟩, …). The transcription is correct; its robustness is F-01.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-03: Perturbative coupling numbers

**Check.** Recomputed from Table VI: ⟨5/2|B22O22|9/2⟩ = 2.2 K, B42 term −15.2 K, B62 term −7.8 K (sum −20.9 K); unperturbed separation 46.6 K. For NdGaSi, ⟨−1/2|B44O44|7/2⟩ = 13.0 K and separation 78.3 K, ratio 0.17; the |±5/2⟩ gap is 20.3 K. All quoted numbers in the text and Fig. 6 agree.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-04: Mixing connectivity, not Blm size, is decisive

**Check.** Within the two parameter sets, the perturbative analysis (F-03) correctly shows that the NdGaSi ground state is pure because O44 connects |±7/2⟩ only to a distant state, while in NdAlSi the m = ±2 terms connect |±9/2⟩ to a nearby |±5/2⟩. This is a correct statement about the two models; whether the NdGaSi model is the right one is E-04.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-05: C2v mixing lets NdAlSi moments cant, accommodating INC order

**Claim (verbatim).** "In contrast, the presence of B22 and B42 in C2v symmetry introduces transverse mixing, allowing the moments to tilt or cant, which can accommodate the INC helical order observed in NdAlSi." (Sec. IV.B, p. 11)

**Internal evidence.** No calculation links the in-plane GS moment (0.22, 0.49 µB) to the observed order.

**Literature.** [20] (arXiv v1) reports that "Locally, the incommensurate spin structure of NdAlSi is also an Ising d-u-u structure, though with a ... long-wavelength amplitude modulation", that the Ising anisotropy was established from the Q dependence, and an in-plane moment of only 0.14(5) µB [C-002]. The published version's abstract describes a "chiral transverse component" promoted by DMI. [50] attributes the difference to DMI [C-001].

**Alternatives.** NdAlSi's modulated order is mainly a c-axis (Ising) amplitude modulation and commensurate d-u-u state, which needs no canting.

**Standard practice.** Compare the predicted in-plane moment with the measured transverse component.

**Strongest reading.** The mixed NdAlSi doublet permits a small transverse moment, consistent with the small transverse component reported; the INC order itself is predominantly Ising along c, so canting is not what accommodates it.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-002; C-001
- **Would settle it:** a model calculation (CEF + exchange) for NdAlSi showing whether the transverse mixing changes the selected wavevector.

### F-06: CEF purity makes canting and modulation costly, favouring uniform FM

**Claim (verbatim).** "Any moment component away from c must therefore be induced by mixing in excited doublets, ... and at low temperature the moment length along c is likewise fixed by the GS. Both canting and modulation thus cost CEF energy, for which the system prefers a uniform collinear FM state." (Sec. IV.B, p. 12)

**Internal evidence.** No energy calculation is given. Two problems: (1) a collinear k ≠ 0 Ising structure with full moment on every site (e.g. the up-down-down state of NdAlSi) involves neither canting nor change of moment length, so a rigid Ising doublet does not penalise it; which collinear arrangement wins is set by exchange. (2) The measured moment (3.03 µB) exceeds the GS moment (2.46 µB) by ≈ 20% (E-04), so the moment length is not "fixed by the GS" in the paper's own data.

**Literature.** [20] shows NdAlSi's low-temperature state is exactly such a collinear Ising d-u-u structure with constant moment size per site, and that the INC phase is an Ising amplitude modulation that "squares up" on cooling [C-002]. Frustrated Ising magnets are a standard setting for modulated phases.

**Alternatives.** Differences in exchange (J(q)) alone can select FM vs d-u-u for equally Ising moments (see F-09).

**Standard practice.** A CEF + exchange model (e.g. mean field or Monte Carlo with the fitted CEF) comparing energies of FM, d-u-u and modulated states (P-6, P-7).

**Strongest reading.** A pure Ising doublet suppresses canting and transverse (helical) components; it does not by itself disfavour collinear k ≠ 0 Ising structures.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-002; paper: Table II, Sec. IV.B p. 11
- **Would settle it:** a calculation with the fitted CEF and a frustrated exchange model showing that the pure doublet favours k = 0 where the mixed doublet favours k ≠ 0.

### F-07: DMI absent in centrosymmetric NdGaSi

**Check.** The uniform (polar) DMI of I41md is absent in the I41/amd average structure, as stated. "Dij = 0" for all bonds is stronger than symmetry gives: in a centrosymmetric crystal DMI vanishes only on bonds whose midpoint is an inversion centre, and the random Ga/Si occupation breaks inversion locally. The relevant narrow claim (no uniform DMI) holds.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.B p. 12
- **Would settle it:** a statement restricted to the uniform DMI, or a bond-by-bond symmetry analysis.

### F-08: DMI ≥ 10× smaller and irrelevant to the finite-q peak

**Claim (verbatim).** "first-principles calculations show that it is at least an order of magnitude smaller than the frustrated isotropic SX, and switching it off leaves the finite-q peak of J(q) essentially unchanged" (Sec. IV.B, p. 12)

**Literature.** [15] states that inclusion of DMI "is found to have a minimal effect owing to its weak magnitude ... it does not alter the position or the magnitude of the finite-q peak in J(q)" [C-003], supporting the second part. A statement that DMI is "at least an order of magnitude smaller" was not found in the arXiv version read (the published version was not opened).

**Strongest reading.** DMI is weak and does not change the finite-q peak (in the [15] calculation for SmAlSi); the factor of ten is not confirmed.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** the quantitative DMI/SX ratio from the published [15].

### F-09: GS purity selects k = 0 FM over INC FIM (headline)

**Claim (verbatim).** "We argue that this ground-state purity makes the ordered moment rigid against the modulation due to frustrated exchange, selecting a k = 0 ferromagnet in NdGaSi instead of the incommensurate ferrimagnet of NdAlSi." (Abstract; also Sec. IV.B p. 12 and Sec. V)

**Internal evidence.** The paper states: "Whether the exchange in NdGaSi retains the same finite-q tendency is not resolved by the present experiments" (p. 12). No exchange parameters for NdGaSi are measured or calculated, and no model compares states. The argument rests on F-06 (Unsupported) and on the GS purity (E-04, Contradicted by the measured moment).

**Literature.** (a) [15], cited by the paper, computed for a 50/50 Al/Si alloy that "J(q) ... supports ferromagnetic order prevailing in the alloy (∆E = −0.17 meV)" [C-003]: in that calculation disorder alone shifts the exchange toward FM, without single-ion anisotropy. (b) The authors' earlier paper [46] attributes the FM of NdGaSi to "a weaker 4f–4p hybridization" that "strongly promotes a long-range 4f–4f ... RKKY interaction" [C-004]. (c) [20] shows NdAlSi's own ground state is a collinear Ising d-u-u structure [C-002], which a rigid Ising doublet does not penalise.

**Alternatives.** Exchange differences from disorder (a), from Ga vs Al chemistry (b) or from lattice changes produce FM directly. None is ruled out; the paper acknowledges the exchange is unresolved.

**Standard practice.** For a tier-3 mechanism claim, measured or computed exchange for NdGaSi and a model showing the GS purity, not J(q), decides the order (P-6, P-7).

**Strongest reading.** NdGaSi is a k = 0 FM with a strongly Ising ground doublet, NdAlSi an INC FIM with a more mixed one. The causal link from GS purity to the selection of k = 0 is a hypothesis; the paper's own cited sources offer exchange-based explanations it does not exclude.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.B p. 12 ("not resolved by the present experiments"); C-003; C-004; C-002
- **Would settle it:** INS spin-wave measurements of NdGaSi exchange (or DFT J(q) for NdGaSi) combined with a CEF + exchange calculation of the ordered state.

### F-10: EXAFS identifies the structural origin (C2v)

**Check.** The C2v site symmetry of NdAlSi is a crystallographic fact from I41md [20], not something EXAFS identifies; EXAFS shows distinct Nd–Al and Nd–Si distances consistent with that structure (D-04), using paths generated from it. The narrower statement (EXAFS is consistent with the ordered C2v environment) holds.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.C (paths generated from the crystallographic structures [20, 46])
- **Would settle it:** a fit comparing ordered and disordered models for NdAlSi EXAFS.

### F-11: [15] shows CEF anisotropy decides FM (PrAlSi) vs helical (SmAlSi)

**Claim (verbatim).** "Bouaziz et al. showed that frustrated short-range SX via p–d hybridization, rather than RKKY, drives the helical order in NdAlSi and SmAlSi: competition between intra- and interlayer SX gives a finite-q instability, while the CEF anisotropy decides between collinear FM (PrAlSi) and helical order (SmAlSi) [15, 19, 31]." (Sec. I, p. 1)

**Literature.** [15] supports the SX origin [C-003]. For PrAlSi, however, it finds that J(q) "has the maximal value at q = (0, 0, 0) favoring a collinear order even without the inclusion of single-ion anisotropy" [C-003]; anisotropy is invoked for NdAlSi's low-temperature state, not to decide PrAlSi.

**Strongest reading.** [15] attributes the finite-q tendency to frustrated SX; in [15], PrAlSi's FM follows from exchange, not from CEF anisotropy.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** rewording to match [15].

## Group F summary

- Verdicts: 3 Supported, 6 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-09 (G-01)
- Registry changes made in this phase: none
