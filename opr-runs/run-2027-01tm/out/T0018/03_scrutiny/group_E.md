# Phase 3: Group E, Floquet theory and topology

### E-01: High-frequency gap formula

**Claim (verbatim).** "where mF = β 2 ℏω and β = evF A0 /(ℏω) = evF E0 /(ℏω 2 ). The Dirac gap is ∆0 = 2|mF |." (Methods, p. 18)

**Internal evidence.** At E0 = 1.0e8 V/m, beta = 0.685 and 2 beta^2 hbar omega = 0.291 eV, whereas the exact result at K is sqrt(0.31^2 + 4 x 0.212^2) - 0.31 = 0.216 eV. The text does say the expansion is to lowest order in 1/omega.

**Literature.** Ref. 20 gives the same gap, 2 v^2 A^2/Omega, for off-resonant light [C-002].

**Alternatives.** Not applicable.

**Standard practice.** State the range of validity (P-13).

**Strongest reading.** Valid for beta much less than 1; the simulations do not rely on it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 18; C-002
- **Would settle it:** Quote the exact K-point expression or state that Eq. (2) is not quantitative at beta of 0.7.
- **Summary:** The lowest-order formula overestimates the gap by about 35% at the experimental drive.

### E-02: Berry curvature sign in the two valleys

**Check.** Follows from Eq. (2): mass and chirality both change sign between valleys, as in the Haldane model [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 18; C-002
- **Summary:** Standard result.

### E-03: Chern plateau at the experimental field

**Claim (verbatim).** "The corresponding partial Chern number CΛ develops a plateau approaching +1 (−1) for RCP (LCP) for a substantial range of Λ" (Methods, p. 19)

**Internal evidence.** Extended Data Fig. 1 states a weak pump field; the sentence on p. 19 does not. Recomputed with a continuum Dirac Floquet model (harmonics -12..12, lower band of the first quasienergy zone, both valleys): at 1e7 V/m |C_Lambda| is about 0.96-1.05 up to 0.02 1/A then about 3, as in the paper. At 1.0e8 V/m |C_Lambda| is 0.03, 0.17, 0.68, 1.66, 2.15, 2.44 and 2.34 at Lambda = 0.005, 0.01, 0.015, 0.02, 0.0235, 0.028 and 0.035 1/A: no plateau at 1. Checked with a Wilson loop (modulo 2) and with a tight-binding implementation of Eq. (1) (same values). The mass scale (0.016 1/A from the exact K gap, 0.022 from Eq. (2)) is comparable to the one-photon resonance momentum 0.024 1/A, so the low-energy region is not separated from it.

**Literature.** Not needed.

**Alternatives.** The authors argue that low-energy topology is clear despite higher-order resonances (p. 19); at this drive the first resonance already overlaps the mass region.

**Standard practice.** Compute at experimental parameters (P-14).

**Strongest reading.** A plateau at +/-1 exists for drives much weaker than the experiment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 19; paper: p. 29
- **Would settle it:** Publish C_Lambda and the Berry curvature at E0 = 1.0e8 V/m.
- **Summary:** The plateau holds for a weak drive and disappears at the field of the experiment.

### E-04: Identification with the Haldane mass

**Claim (verbatim).** "Together with Floquet theory, we identify the gap with a light-induced Haldane mass" (Abstract)

**Internal evidence.** Gap size and polarization dependence agree with the Floquet model.

**Literature.** Ref. 20 [C-002].

**Alternatives.** None that switches with polarization was identified.

**Standard practice.** Measuring the mass sign per valley would test it directly (optional).

**Strongest reading.** As written: an identification using theory.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-002
- **Summary:** The circular-only gap at K is the expected Haldane-type mass; the assignment rests on theory.

### E-05: Berry curvature and Chern topology

**Claim (verbatim).** "reveal the associated nontrivial Floquet Berry curvature and Chern topology" (Abstract)

**Internal evidence.** Fig. 5b marks a gap of about 0.09 eV, which in the exact K-point formula corresponds to about 0.6e8 V/m, not the 1.0e8 V/m of the experiment. Extended Data Fig. 1 uses a weak field. At the experimental field the partial Chern number has no plateau (E-03).

**Literature.** Floquet theory predicts the topology in the off-resonant, weak-drive description [C-002].

**Alternatives.** At stronger drive the resonances change the momentum-integrated curvature.

**Standard practice.** Calculation at experimental parameters and a measurement sensitive to wavefunction geometry (P-14, P-5).

**Strongest reading.** Floquet theory assigns a nontrivial Berry curvature to the light-induced mass near K in the weak-drive limit.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5b; paper: p. 29
- **Would settle it:** Band-resolved Berry curvature and C_Lambda at the experimental field, and circular-dichroism TrARPES.
- **Summary:** Topology is calculated, not measured, and the calculations shown are not at the experimental drive.

### E-06: Haldane mass and low-energy topology

**Claim (verbatim).** "Our measurements and calculations therefore establish a light-induced Haldane mass near the Dirac points and the associated low-energy Floquet Chern topology." (p. 14)

**Internal evidence.** See E-04 and E-03. The paper notes that an integer Chern number need not give quantized response (p. 19), but not that the plateau was computed far from the experimental field in this sentence.

**Literature.** Concurrent work probes the pseudospin directly [C-004].

**Alternatives.** As E-03.

**Standard practice.** As E-05.

**Strongest reading.** A light-induced Haldane-type mass near K; its topology is a theoretical expectation established for weak drive.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 14; paper: p. 29
- **Would settle it:** As E-05.
- **Summary:** The mass is supported at the measured valley; the low-energy Chern topology is not shown at the experimental drive.

## Group E summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05
- Registry changes made in this phase: none
