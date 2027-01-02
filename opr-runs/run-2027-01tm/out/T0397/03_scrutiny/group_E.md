# Group E: DFT and electronic structure

### E-01: DFT finds no distorted minimum

**Check.** Table III and Fig. 22 show this. Scope: PBE, no spin-orbit coupling. Fig. 22a's axis reads eV per f.u. with values to 30, which must be meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table III, Fig. 22
- **Summary:** Reported consistently; scope is limited by the missing SOC.

### E-02: energy gain within DFT uncertainty

**Claim (verbatim).** "…indicating that the energy gain associated with the distortion is very small and within the uncertainty of the DFT calculations." (Sec. V A)

**Internal evidence.** The calculations show an energy cost for every distortion, not a gain: full relaxations return to the tetragonal phase, and Fig. 22a (axis read as meV) gives about 7 meV/f.u. for a 0.015 Å Bi dimerization, above the 4 meV scale the paper quotes. (The 29 meV/f.u. in Table III also includes differences in lattice parameters from the relaxed cell, so it is not the cost of the distortion alone.) No uncertainty of the DFT energies is estimated. Omitting SOC is not discussed.

**Literature.** Lee et al. found soft modes leading to a chain-type reconstruction of CaMnBi2 without SOC, removed with SOC [C-002], which differs from the no-SOC result here.

**Alternatives.** The distortion may be driven by effects outside this calculation (correlation, magnetoelastic, finite temperature) or the refined amplitudes may be inaccurate.

**Standard practice.** Include SOC, phonons at the ordering wave vector and a convergence estimate (P-16).

**Strongest reading.** The DFT does not find the observed distortion.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table III, Fig. 22; C-002
- **Would settle it:** DFT+SOC phonons at Z with a stated convergence error.
- **Summary:** DFT shows no gain; calling it hidden by uncertainty is not demonstrated.

### E-03: Z5− lower than Z5+ in DFT

**Check.** Table III: 29 vs 35 meV/f.u.; Fig. 22a shows Bi dimerization is softer than Mn. Both lie above the tetragonal minimum, so this does not show that either forms, and the paper says so in the same sentence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table III, Fig. 22a
- **Summary:** Reported values agree; weak discriminator.

### E-04: experimental dimerization ~10^-3 Å

**Claim (verbatim).** "…very small experimental dimerization amplitude (∼10−3 Å)." (Sec. V B; App. I)

**Internal evidence.** Table II (x = 0.2465) gives a Bi1 shift of 0.016 Å; Table III gives Bi-Bi bonds 3.154 and 3.184 Å, a 0.030 Å difference. The 'artificially increased' 0.015 Å is about the experimental size.

**Literature.** None.

**Alternatives.** A different definition of 'amplitude' is not stated.

**Standard practice.** Use one definition (P-10, P-11).

**Strongest reading.** The refined amplitude is about 0.02 Å.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Tables II, III
- **Would settle it:** State the definition and recompute the DOS comparison.
- **Summary:** The paper's tables give 0.016-0.030 Å.

### E-05: Peierls gap in band structure

**Claim (verbatim).** "These changes are consistent with the predicted opening of a Peierls gap [12, 13] along the dimerization direction (X point), while Dirac nodes are preserved along the perpendicular zigzag direction…" (Sec. V B, Fig. 11)

**Internal evidence.** Fig. 11a differs from 11b at X at 0.015 Å dimerization. SOC is omitted; the Dirac points are at about -0.3 eV (Sec. V B).

**Literature.** Lee et al. find SOC opens a gap of order 0.05 eV at the CaMnBi2 Dirac points, larger at X [C-002], larger than the 4 meV scale of T*.

**Alternatives.** SOC gapping would exist in the tetragonal phase and could mask a distortion-induced change.

**Standard practice.** Include SOC for Bi (P-16).

**Strongest reading.** Without SOC, a Bi zigzag of 0.015 Å changes the bands at X.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 11; C-002
- **Would settle it:** Repeat Fig. 11 with SOC.
- **Summary:** Holds only in a calculation without SOC.

### E-06: optical gapping reproduced by DFT

**Claim (verbatim).** "An electronic Peierls mechanism illustrated in Fig. 1(d),(e) is also consistent with the partial Fermi-surface gapping inferred from optical-reflectivity measurements [23, 47] and reproduced in our DFT calculations [Fig. 23]." (Sec. VI)

**Internal evidence.** Fig. 23b shows a modest DOS redistribution at an imposed amplitude; no optical conductivity or gap energy is computed.

**Literature.** Corasaniti et al. report partial gapping up to 0.2 eV [C-014].

**Alternatives.** Canting-induced reconstruction was proposed for the same optical data [C-005].

**Standard practice.** Compare computed optical response with data (P-8).

**Strongest reading.** DFT with an imposed distortion shows some loss of DOS near EF.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 23; C-014, C-005
- **Would settle it:** Computed optical conductivity with SOC.
- **Summary:** A DOS change is not a reproduction of the optical gapping.

### E-07: SCAN agrees

**Claim (verbatim).** "…Similar results obtained with SCAN functional." (Table III caption)

**Internal evidence.** No SCAN numbers are shown and App. I describes only PBE.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Give the numbers (P-2).

**Strongest reading.** Only PBE results can be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table III, App. I
- **Would settle it:** SCAN energies and settings.
- **Summary:** SCAN results are not shown.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
