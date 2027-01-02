# Phase 3: group E, Topology and surface states

### E-01: Z2 = (1;000) from Wannier charge centres

**Claim (verbatim).** "from our calculations we found ν(ki = 0) = 1, and ν(ki = π) = 0, which correspond to ν0 = 1 and Z = (1; 000)." (Sec. V; Fig. 8)

**Internal evidence.** Fig. 8a, c, e show winding absent in b, d, f, consistent with the stated parities, although the flow near zero momentum is steep and barely resolved. The model used is not stated. Fig. 8b shows more than 20 separate tracks, more than the 26-band f-in-core model can give with 12 occupied states, so it appears to be the model with magnetic moments.

**Literature.** An antiferromagnet breaks time reversal; the combination with a half translation gives a Z2 index defined on the kz = 0 plane only, not a set of strong and weak indices from six planes [C-008]. Ref. 17 reports the invariant on kz = 0 only [C-005].

**Alternatives.** If Fig. 8 is instead a nonmagnetic calculation, it describes the paramagnetic phase, not the antiferromagnet of the title.

**Standard practice.** State the structure, magnetic state and symmetry the invariant relies on (P-17).

**Strongest reading.** The kz = 0 winding (Fig. 8e) is the index that stays defined for the antiferromagnet [C-008], so a non-trivial index survives within PBE+U. The strong and weak labels and the other five planes do not carry over, and the model should be named.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; paper: Sec. II B; C-008
- **Would settle it:** Name the model and moments used, and give the S-symmetry Z2 for the antiferromagnet or the parity-based Z4.
- **Summary:** Fig. 8 appears to use the magnetic model, where strong and weak indices are not defined; the kz = 0 index still is.

### E-02: EuMg2Bi2 is a strong topological insulator

**Claim (verbatim).** "Theoretical analyses of the electronic band structure indicates that EuMg2 Bi2 is a strong topological insulator" (Abstract; title; Sec. V; Sec. VI)

**Internal evidence.** The evidence is one PBE+U calculation. The measurements cannot reach the gap, as the paper says. The sentence is hedged with 'indicates', but Sec. V concludes 'should be classified as a strong topological insulator' and the paper says it aims to resolve the puzzle.

**Literature.** GGA-level work agrees (Ref. 17 [C-005]). HSE06+U gives a 0.5 eV semiconductor, with no invariant reported [C-001], and a later preprint finds the compound trivial with HSE [C-007]. An ARPES study reporting gapless Dirac states [C-006] and one reporting surface-like bands [C-005] do not settle the bulk invariant.

**Alternatives.** A trivial narrow-gap semiconductor, hole doped, gives the same ARPES: hole bands at Γ. Nothing measured here separates the two.

**Standard practice.** A functional and U dependence of the invariant (P-18), and a measurement sensitive to the inversion.

**Strongest reading.** PBE+U calculations give a non-trivial index. The classification of the material is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V; C-001; C-007; C-005
- **Would settle it:** Electron-doped or pump-probe ARPES showing whether a surface state crosses the gap, with hybrid-functional calculations.
- **Summary:** Only a PBE+U prediction with a 13 meV gap; the paper's own Ref. 23 found a 0.5 eV semiconductor with a hybrid functional, and ARPES cannot test it.

### E-03: Agreement with the initial study

**Check.** Ref. 17 reports Z2 = 1 on the kz = 0 plane from GGA+U with U = 6 eV [C-005]. It uses the same class of functional, so it is not an independent test of D-06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-005
- **Summary:** Ref. 17 reports a Z2 invariant of 1 from GGA+U.

### E-04: Similar prediction for SmMg2Bi2

**Check.** Ref. 55 reports Wilson-loop results with a non-trivial index for SmMg2Bi2 [C-013]. SmMg2Bi2 is a different, non-magnetically ordered compound.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-013
- **Summary:** The cited study reports non-trivial Z2 numbers for SmMg2Bi2.

### E-05: Metallic surface states on any surface

**Claim (verbatim).** "metallic surface states should emerge independently of the realized surface" (Sec. VI; Abstract; Sec. V)

**Internal evidence.** The statement is deduced from the classification and illustrated with one surface calculation (Fig. 9) whose magnetic state and termination are not given.

**Literature.** In antiferromagnetic topological insulators, surfaces that break the combined time-reversal and half-translation symmetry are generically gapped [C-008]. In an A-type stack the (001) cleavage surface is such a surface; in-plane moments may keep some mirror protection, which the paper does not analyse.

**Alternatives.** Above TN the time-reversal argument applies, provided the bulk is inverted (E-02).

**Standard practice.** State which surfaces keep the protecting symmetry (P-17).

**Strongest reading.** If the paramagnetic bulk is a strong topological insulator, every surface has gapless states above TN. This is conditional on E-02 and says nothing general for the ordered phase.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. VI; C-008
- **Would settle it:** Surface calculations for the stated magnetic state on (001) and a side face, with gap values.
- **Summary:** True for a time-reversal-invariant strong topological insulator; in an antiferromagnetic one some surfaces are gapped.

### E-06: Calculated surface states

**Check.** Fig. 9 shows two sharp branches meeting near -12 meV. The model, magnetic state and termination are not stated, which limits reuse.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 9
- **Summary:** Fig. 9 shows Dirac-like surface branches in the calculated spectral function.

### E-07: ARPES cannot test the prediction

**Check.** The surface crossing in Fig. 9 lies near -12 meV relative to the calculated E_F, about 0.1 eV above the measured one, so equilibrium ARPES cannot see it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 9; paper: Sec. IV B
- **Summary:** With E_F about 0.1 eV below the predicted crossing, the relevant states are unoccupied.

### E-08: Potassium dosing used for EuCd2As2

**Check.** The cited study's preprint reports ARPES on potassium-dosed samples that shows EuCd2As2 to be a semiconductor, without Weyl points [C-012].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-012
- **Summary:** The cited study used potassium-dosed ARPES to show a semiconducting gap.

## Group E summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
