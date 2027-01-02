# Phase 3: Group B: Band-structure calculations

### B-01: AFMa ground state from energies

**Check.** The easy a-axis is consistent with Fig. 1c, but the energies are only in Table S3. Published calculations find spin-direction energy differences below 1 meV [C-004], so the computed ordering is delicate.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Would settle it:** Table S3 with U and k-mesh convergence.
- **Summary:** The energies were not supplied.

### B-02: AFM topological insulator ground state

**Claim (verbatim).** "Eu3In2As4 hosts an antiferromagnetic (AFM) topological insulator ground state below the Néel temperature (TN = 4.5 K)" (Introduction, p. 3; Abstract)

**Internal evidence.** DFT+U (U = 7 eV, PBE) bands in Fig. 1h with a gap of order 10 meV. No measurement probes the topology, and the measured crystals are metallic with about 2e19 cm^-3 electrons.

**Literature.** Zhao et al. [C-002] and Song et al. [C-003], two studies with shared authors, calculate an axion insulator. Yao et al. [C-004] find Z4 = 0 (trivial) for the spin directions they report and an axion insulator only under about 1 % tensile strain; their assumed AFM arrangement differs from Fig. 1b, and they call the ground state uncertain.

**Alternatives.** A trivial narrow-gap antiferromagnet: PBE tends to overestimate band inversion in narrow-gap systems, and the paper shows no U or hybrid-functional test.

**Standard practice.** P-13: U and functional dependence, and parity indices, are not shown in the main text.

**Strongest reading.** A DFT+U calculation, agreeing with two earlier ones, predicts a topologically non-trivial AFMa state. The ground state being one is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1h, p. 5; C-002; C-003; C-004
- **Would settle it:** Hybrid-functional and U sweep of the parity index; ARPES on the AFM state.
- **Summary:** A prediction, sensitive to computational choices, stated as fact.

### B-03: Minimal Weyl and nodal-ring predictions

**Claim (verbatim).** "further into fully polarized ferromagnetic states predicted to host either Weyl or nodal-ring semimetals. Notably, the Weyl phase corresponds to a minimal model hosting a single pair of Weyl nodes." (Abstract; Sec. 2.1; Fig. 1h)

**Internal evidence.** Fig. 1h (FMa) shows the crossing on Gamma-X about 10 meV above E_F. Fig. 4e, f show one pair.

**Literature.** The same result was obtained by Jia et al. [C-001], Zhao et al. [C-002], Song et al. [C-003] and Yao et al. [C-004].

**Alternatives.** A correlated or semiconducting ground state would remove the crossing, as happened for EuCd2As2, found to be a 0.77 eV-gap semiconductor [C-008]. Here the crystals are metallic, which does not decide it.

**Standard practice.** P-13: U dependence not shown.

**Strongest reading.** As worded, a prediction within DFT+U, reproduced by independent groups.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-002; C-004
- **Summary:** Independent calculations agree; it is stated as a prediction.

### B-04: Rotation tunes the Weyl nodes (calculation)

**Check.** Fig. 4f shows nodes moving from (+-0.018, 0) to (0, +-0.025) 1/Å as M rotates from a to b. Yao et al. give (+-0.013, 0) and (0, +-0.026) [C-004] and state that a single pair exists for any direction off c. Zhao et al. give a 0.074 1/Å separation along a, about twice Fig. 4f [C-002], so positions are model-dependent. The word 'theoretically' sets the scope.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f; C-004
- **Summary:** Calculated trend, labelled theoretical, agrees qualitatively with independent work.

### B-05: Altermagnetism

**Check.** The figure showing the spin splitting was not supplied. Yao et al. independently find a small altermagnetic splitting for their AFM arrangement [C-004], which differs from Fig. 1b, so it does not settle this one.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** Fig. S29 and the magnetic space group.
- **Summary:** Evidence is in missing supplementary material.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03, B-04
- Registry changes made in this phase: none
