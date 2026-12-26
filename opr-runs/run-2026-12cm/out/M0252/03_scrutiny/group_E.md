# Scrutiny, group E: Berry phase and Dirac dispersion

### E-01: beta' of SVS has non-trivial Berry phase

**Claim (verbatim).** "The resulting phase is consistent with a nontrivial Berry phase for the β′ band." (p.14; Fig. 6(a,b))

**Internal evidence.** Intercept 0.43 with delta = -1/8 gives Phi_B/2pi = 0.555. Index N is given to f_TDO minima; since p.28 ties f_TDO to skin depth, f minima are resistivity maxima, which is the sigma_xx minima convention only if rho_xx >> rho_xy. The paper does not state this; the opposite assignment shifts the phase by pi. Zheng et al. report rho_xx/rho_xy of about 30 for ScV6Sn6 [C-004], which supports the assignment used. The fan uses the maximum near 87-91 T although p.28 says the upturn above 80 T induces spurious amplitudes for the 89 T oscillation. No uncertainty; Zeeman and orbital terms are acknowledged.

**Literature.** The delta rule matches Li et al. [C-006]. Zheng et al. found intercept 0.43 (1.11 pi) for this pocket [C-004].

**Alternatives.** Spin-splitting or orbital-moment phases could mimic pi; acknowledged in the text.

**Standard practice.** A fan phase normally carries an uncertainty (P-2, P-10). (P-2, P-4, P-10)

**Strongest reading.** The data are consistent with a phase near pi, under the stated convention assumptions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a,b), p.28; C-006; C-004
- **Would settle it:** Give the intercept uncertainty, state the TDO sign convention, and repeat the fan using only data below 80 T.
- **Summary:** Consistent with earlier work, but but no uncertainty, and the fan uses data above 80 T.

### E-02: beta of YVS has non-trivial Berry phase

**Claim (verbatim).** "The intercept of the linear fit yields the non-trivial Berry phase as (ΦB /2π) = 0.52 for δ = -1/8." (p.15; Fig. 6(c,d); Table I)

**Internal evidence.** Table I lists YVS beta as a hole (h) belly orbit; p.6 says that for a 3D hole band the sign of delta is opposite. With delta = +1/8, Phi_B/2pi = 0.39 - 0.125 = 0.27, Phi_B about 0.53 pi, neither 0 nor pi. The result stays near 0.5 pi (mod 2 pi, either sign) if, as Li et al. also state, hole carriers reverse the sign of the whole phase, or if the minima and maxima indexing is swapped. A hole minimum would give delta = -1/8, but the table says belly (maximum).

**Literature.** Li et al.: maximum cross-section, delta = -1/8 for electrons and +1/8 for holes [C-006].

**Alternatives.** If the DFT assignment were wrong (electron pocket) the stated result would hold; the paper offers no other assignment.

**Standard practice.** Correction sign must follow the stated orbit type (P-10). (P-6, P-10)

**Strongest reading.** The YVS beta phase is not established as trivial or non-trivial.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I (beta is h); p.6 (sign of delta opposite for holes); C-006
- **Would settle it:** Use delta appropriate to the carrier type and extremum, or show that the beta orbit is electron-like.
- **Summary:** Table I calls beta a hole orbit, so delta = +1/8 and the phase is about 0.5 pi.

### E-03: Low-frequency orbits are topologically non-trivial

**Claim (verbatim).** "Landau-level fan-diagram analysis performed near the quantum limit yields non-trivial Berry phases for the low-frequency orbits, providing evidence for topologically non-trivial electronic states." (Conclusion p.18; also p.3)

**Internal evidence.** Only two of the four low-frequency orbits are analysed; one (E-02) fails by the paper's own rules. Also YVS beta data reach only Landau index about 2.5, not the first level.

**Literature.** See E-01, E-02.

**Alternatives.** See E-01.

**Standard practice.** A plural conclusion needs each orbit. (P-10)

**Strongest reading.** The SVS beta' orbit shows a phase consistent with pi.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I, p.6, Fig. 6; C-006
- **Would settle it:** As for E-02.
- **Summary:** Holds at most for SVS beta'; YVS beta fails; alpha orbits not analysed.

### E-04: Dirac energies 82 and 99 meV

**Claim (verbatim).** "Our estimates place the Dirac point at approximately 82 meV in SVS and 99 meV in YVS below the Fermi level" (Introduction p.3; p.15)

**Internal evidence.** The arithmetic is right (2 hbar F/m* = 82 mV for 89 T, 0.25 m0; 99 mV for 166 T, 0.39 m0) but is only a restatement of F and m* under an assumed ideal cone. For YVS, the beta orbit is a hole pocket at (1/2,0,0.27) (Table I), not an electron pocket at K, and a hole cone would put E_D above E_F. The paper's own rigid shift puts the SVS Fermi level about 71 meV above the YVS one (Fig. 4a), so one node should lie about 70 meV deeper in SVS; the estimates give 17 meV less. This comparison is indicative only, since it is for the hexagonal cell and SVS is measured in the CDW phase. Zheng et al. calculate a Dirac node 57 meV below E_F in CDW-phase ScV6Sn6 [C-004], so the SVS value is of a plausible order.

**Literature.** See E-05.

**Alternatives.** A massive parabolic band gives the same F and m* without any node.

**Standard practice.** A node energy needs a test of linear dispersion (P-5). (P-2, P-5)

**Strongest reading.** For SVS beta', a cone-model estimate of about 80 meV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I; Fig. 4(a); p.15; C-004
- **Would settle it:** Calculate the Dirac node energies in both compounds and identify which pocket each estimate refers to.
- **Summary:** Assumes a linear cone without testing it, and the YVS orbit used is a hole pocket away from K.

### E-05: Estimates agree with ARPES

**Claim (verbatim).** "These estimates are in good agreement with the band structure calculations above and [22, 53], as well as ARPES measurements [37]." (p.15; also p.3)

**Internal evidence.** No ARPES energy is quoted.

**Literature.** Ref [22] (preprint) calculates a Dirac node 57 meV below E_F near K1 in CDW-phase ScV6Sn6 [C-004], the same order as 82 meV. Yang et al. (arXiv:2402.03765, preprint of ref [37]) put "the Dirac point located at -0.21 eV at K" and in Fig. 2(k) mark it about 69 meV deeper in ScV6Sn6 (about -0.29 eV) than in YV6Sn6 (-0.22 eV, read from the figure) [C-003]. That ordering is opposite to 82 and 99 meV. The same curves have a peak near -0.1 eV, which is not identified as a Dirac point. The published version was not opened.

**Alternatives.** The unlabelled ARPES feature or an upper crossing may be meant; the paper does not say.

**Standard practice.** An agreement claim needs the compared number. (P-6)

**Strongest reading.** For SVS only, the estimate is of the same order as a calculated node in ref [22]. Agreement with ARPES [37] is not shown for either compound.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-003; C-004
- **Would settle it:** Quote the ARPES feature and energy meant, with its compound.
- **Summary:** A ref [22] calculation is consistent for SVS, but ref [37] labels its Dirac points about 0.22-0.29 eV deep.

### E-06: beta' consistent with Dirac crossing near K

**Claim (verbatim).** "the non-trivial Berry phase and small effective mass are consistent with a Dirac crossing near the K-point in the hexagonal BZ" (p.15)

**Internal evidence.** Applies to SVS beta', whose DFT pocket is at K; the sentence follows two Berry-phase results but does not fit YVS beta (LM line, hole).

**Literature.** Zheng et al. assign a non-trivial pocket at K [C-004].

**Alternatives.** Light mass alone does not imply a Dirac band.

**Standard practice.** Phase uncertainty as in E-01. (P-3)

**Strongest reading.** Consistent for SVS beta'.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Table I; C-004; C-003
- **Would settle it:** Show the DFT dispersion of the beta' pocket around K with node energies.
- **Summary:** Reasonable for SVS beta' only.

## Group E summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
