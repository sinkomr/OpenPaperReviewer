# Group E: scrutiny

### E-01: a-Si resistance explains only ~23.7 %

**Claim (verbatim).** "Even if recrystallization eliminates the entire thermal resistance from a-Si, it would explain only ~23.7% of the measured reduction." (p. 10)

**Internal evidence.** 1/69.9 = 14.3 and 1/200.7 = 4.98 m2 K GW−1, difference 9.3. t/κ = 3.8/1.7 = 2.2, which is 24 % (arithmetic correct). The share is 2.2/9.3 only for those inputs: with κ = 1 it is 41 %; with κ = 2 it is 20 %; with κ = 1 and ΔR one sigma low (6.7 from ±2.3 and ±1.3) it is 57 %. The removable thickness is about 3.8–3.9 nm, since about 1 nm of the 4.88 nm remains.

**Literature.** The paper itself quotes κ = 1–2 W m−1 K−1 (p. 4). The source of 1.7 was read only as an abstract, without the value [C-003].

**Alternatives.** The mixing zone and the two boundaries of the a-Si layer also change.

**Standard practice.** Propagate uncertainty and input range (P-3).

**Strongest reading.** Bulk-like a-Si resistance explains roughly 20–40 % of the drop at central values (up to about 60 % one sigma low), so under half for most inputs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4, p. 10; C-003
- **Would settle it:** Measure G for several a-Si thicknesses at fixed chemistry.
- **Summary:** The share is under half at central values, but the quoted figure needs its input range.

### E-02: Vibrational bridging must also contribute

**Claim (verbatim).** "the measured ITR reduction cannot be attributed solely to the recrystallization of the low-thermal-conductivity amorphous region; vibrational bridging must also contribute." (p. 10)

**Internal evidence.** The estimate (E-01) leaves a remainder, but the remainder is not assigned by it.

**Literature.** Interface conductance also depends on bond strength and boundary structure; simulations show a-Si layers change TBC with thickness [C-011].

**Alternatives.** Removal of one amorphous/crystalline boundary, better bonding at the diamond face (Si–C covalent bonds), lower disorder, and TDTR input error all reduce R without any particular vibrational mode.

**Standard practice.** An experiment or calculation that varies modes separately (P-6).

**Strongest reading.** Something beyond a simple t/κ term probably changes; its identity is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 10
- **Would settle it:** Series separating thickness from bonding (partial anneals, double-sided activation), or atomistic transport on both structures.
- **Summary:** A remainder does not identify vibrational bridging.

### E-03: Two main contributions to the increase

**Claim (verbatim).** "the thermal and spectral measurements support two main contributions to the increase in ITC" (p. 11)

**Internal evidence.** Thinning of the amorphous layer is observed (A-04) and lowers a series resistance on standard grounds. The second contribution rests on D-06 to D-08 and on Fig. S4.

**Literature.** Interlayer modes that bridge Si and diamond raise TBC in simulations [C-012].

**Alternatives.** Improved covalent bonding and boundary order explain the remainder equally well.

**Standard practice.** Independent variation of the two factors (P-6, P-9).

**Strongest reading.** Annealing raises ITC and removes most of the amorphous Si; that SiC-like modes are a main cause is a hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 3, 4; C-012
- **Would settle it:** As for E-02.
- **Summary:** Thinning is established; the mode contribution is not.

### E-04: Vibrational and bonding contributions likely dominant

**Claim (verbatim).** "the contributions of interfacial vibrational modes and bonding cannot be neglected and are likely to be dominant." (p. 12)

**Internal evidence.** Rests on E-01. With t = 3.8 nm and the paper’s κ = 1–2, 59–80 % of the central drop is not bulk a-Si resistance, and in the series decomposition on p. 12 it belongs to the boundaries. Which boundary property changes is not measured, and TDTR input error is not excluded.

**Literature.** None.

**Alternatives.** See E-02; with κ = 1 and ΔR one sigma low the a-Si term is 57 %.

**Standard practice.** P-6.

**Strongest reading.** The larger part of the drop probably arises at the boundaries rather than in bulk a-Si; how much is due to vibrational modes, bonding or boundary structure is not determined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 12
- **Would settle it:** As for E-02.
- **Summary:** A large boundary share is likely; its assignment to modes and bonding is not shown.

### E-05: New modes set the upper bound

**Claim (verbatim).** "the emergence of new interfacial vibrational modes helping to enhance phonon transmission sets the upper bound" (p. 13)

**Internal evidence.** No bound is derived or measured.

**Literature.** Simulated TBC with 1-nm SiNx or amorphous-carbon interlayers is 275–350 MW m−2 K−1 [C-012], above 200, so 200 is not a demonstrated limit.

**Alternatives.** Any of the series resistances could set the limit.

**Standard practice.** A model of the bound (P-10).

**Strongest reading.** No bound is established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 13; C-012
- **Would settle it:** A transport calculation or a series reaching saturation.
- **Summary:** Asserted without evidence.

### E-06: Quasi-ballistic below the decay length

**Claim (verbatim).** "Once its thickness falls below the decay length of the relevant vibrational modes, phonons cross the layer quasi-ballistically, so the diffusive estimate t/κ no longer applies" (p. 13)

**Internal evidence.** No decay length is given or measured.

**Literature.** Ref. 57, a review, was checked as a record only [C-025].

**Alternatives.** Not tested here.

**Standard practice.** P-10.

**Strongest reading.** A general expectation that t/κ fails for nanometre layers; not tested in this work.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: p. 13
- **Summary:** Standard expectation, offered as background to the discussion.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see Depends on lines in the registry
- Registry changes made in this phase: none
