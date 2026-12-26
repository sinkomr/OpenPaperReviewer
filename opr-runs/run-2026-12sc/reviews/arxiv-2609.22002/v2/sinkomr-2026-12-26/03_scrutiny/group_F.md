# Phase 3: Group F, Significance and cited statements

### F-01: Transduction-grade Q

**Claim (verbatim).** "We find that the intrinsic microwave quality factors of both crystals fall within the range required for high-efficiency microwave–optical quantum transduction [8]." (Discussion, p. 13; Abstract)

**Internal evidence.** Single-photon Q0: LiNbO3 1.11e5 (TM010), 4.7e4 (TE011); AlN 8.3e4, 7.0e4.

**Literature.** [C-001] is a simulation of a LiNbO3 whispering-gallery resonator in a niobium cavity. It takes tan δ = 1e-5 and estimates a microwave Q of 1.1e5, for which it predicts 50 % conversion efficiency. It sets no required range and does not treat AlN. The values here are tan δ = 2.0-2.3e-5 for LiNbO3; with that study's participation of 0.96 and its z-directed field (tan δ∥ = 2.0e-5) the estimate would be Q ≈ 5e4, about half the assumed value.

**Alternatives.** Geometry changes participation and can raise Q; not analysed here.

**Standard practice.** A stated efficiency calculation with the measured values (P-8).

**Strongest reading.** Q values of 0.5-1e5 at one photon, the same order as one design study's assumption for LiNbO3. 'Proving' (abstract) and 'both crystals' go beyond this.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; paper: Table 3
- **Would settle it:** The transduction efficiency computed with the measured tan δ in a stated geometry, for each material.
- **Summary:** The cited design study assumes LiNbO3 tan δ = 1e-5 and Q = 1.1e5; only one of the measured modes reaches that, and AlN is not covered.

### F-02: Lower than lithographic

**Check.** A thin-film LiNbO3 transducer reports intrinsic microwave Q of 9.7e3 on the die and 1.3e3 packaged [C-009], at higher temperature (2.6 K at die level). The bulk values here are 5-100 times higher. Low participation in lithographic devices can do better in other materials, so the claim is read for electro-optic devices.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-009
- **Summary:** Q near 1e5 is well above the 1e3-1e4 reported for a thin-film LiNbO3 transducer's microwave resonator.

### F-03: Prior piezo loss

**Check.** [C-007] finds an added loss channel from piezoelectric coupling; [C-008] lists electrode losses induced through the piezoelectric effect among its channels. [26] could not be opened [C-013].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-007; C-008
- **Summary:** Two of the three cited works, read here, report piezoelectric loss channels.

### F-04: Nb2O5 vacancies

**Check.** The abstract of [C-010] says oxygen vacancies in Nb2O5 drive TLS losses, from a correlation with cavity Q under baking.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-010
- **Summary:** The source attributes TLS loss to oxygen vacancies in niobium pentoxide.

### F-05: Prior report of power-dependent fit

**Check.** The open copy of [42] was refused by the network [C-014]. It is a broad review, so a reader should check that it reports this fit behaviour.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 8
- **Would settle it:** Read [42], or cite the primary report.
- **Summary:** The cited review could not be opened.

### F-06: Limiting channels clarified

**Claim (verbatim).** "these results clarify which dissipation channels limit macroscopic electro-optic crystals in the quantum regime" (Discussion, p. 14)

**Internal evidence.** Saturable TLS loss is 10-23 % of the single-photon loss (B-03). The rest is unassigned; location (E-01) and piezoelectric contribution (E-02) are open.

**Literature.** The group's earlier paper left the same disentangling open [C-002].

**Alternatives.** As in B-03 and E-02.

**Standard practice.** A loss budget with each channel bounded (P-8, P-14, P-16).

**Strongest reading.** The results show that a TLS channel exists and that most single-photon loss in these mounted crystals is of another, undetermined kind. That is useful design information.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Tables 1, 2
- **Would settle it:** A loss budget from the tests in E-01, E-02 and A-02.
- **Summary:** One channel (saturable TLS) is identified; the larger one is neither identified nor located.

## Group F summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
