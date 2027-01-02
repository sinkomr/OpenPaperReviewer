# Phase 3: Group E, Interpretation and mechanism

### E-01: Upward shift of band B

**Claim (verbatim).** "In PtTe2, band B is shifted upward relative to bands C and D, and its maximum at Γ lies about 0.7 eV higher than in PtSe2." (Sec. IV, p.4; Abstract)

**Internal evidence.** Band B maximum about 0.33 eV (PtSe2) and 1.0 eV (PtTe2): 0.7 eV.

**Literature.** An early calculation gives the same semimetal-to-metal trend [C-010]; [3] could not be read.

**Alternatives.** Functional error affects both compounds.

**Standard practice.** Internal coordinate not stated (P-18). (P-18)

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b,e; C-010
- **Summary:** The calculated bands show the shift, consistent with the known trend.

### E-02: Overlap and Drude weight

**Claim (verbatim).** "this shift increases the semimetallic overlap between the maximum of band B at Γ and the minimum of band C at K from 0.46 eV in PtSe2 to 1.26 eV in PtTe2. This is qualitatively consistent with the larger Drude spectral weight" (Sec. IV, p.4)

**Internal evidence.** Fig. 3 gives 0.33-(-0.13) = 0.46 eV and about 1.03-(-0.27) = 1.3 eV.

**Literature.** For PtSe2 an upshift of 0.18 eV of the conduction bands was needed to match quantum oscillations [C-001]; that would reduce the overlap to about 0.28 eV. The paper mentions the shift but does not say it is applied; the plotted bands indicate it is not.

**Alternatives.** Band velocities and other pockets also set the Drude weight.

**Standard practice.** Calculated plasma frequency would test it (P-16). (P-16, P-17)

**Strongest reading.** The PBE overlap is much larger in PtTe2, qualitatively consistent with its Drude weight. The absolute overlaps are functional-dependent; the ordering is not changed by the 0.18 eV shift.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b,e, 3; C-001
- **Summary:** Fig. 3 gives the quoted overlaps; the hedged consistency with a larger Drude weight holds.

### E-03: Lower onset produces the continuum

**Claim (verbatim).** "The same shift brings the occupied states of band B closer in energy to the unoccupied states of band C, which lowers the onset of transitions between them and produces the continuum." (Sec. IV, p.4; Abstract)

**Internal evidence.** B→C begins near 976 cm^-1 in PtTe2 and 2125 cm^-1 (scaled) in PtSe2, and its bulk moves to much lower energy.

**Literature.** None needed.

**Alternatives.** Changes of band C and matrix elements also contribute; the onset alone does not set the strength (D-06).

**Standard practice.** Calculation only; quantitative match is limited (D-02). (P-10)

**Strongest reading.** As written, with "produces" meaning the whole downward shift of the B→C weight.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c,e,f
- **Summary:** The calculated B→C weight moves from around 12000 to around 5000 cm^-1 as B rises.

### E-04: Main cause of the differences

**Claim (verbatim).** "The differences between the two compounds are mainly due to a band of predominantly chalcogen-p character, which lies higher in energy in PtTe2." (Conclusions, p.5)

**Internal evidence.** Interband: the B→C decomposition supports it. Free carriers: bands C and D also move (C lower by about 0.1 eV, D crosses EF), several pockets contribute, and no intraband quantity is calculated.

**Literature.** None needed.

**Alternatives.** Larger Fermi velocities or the larger electron pockets could carry much of the tenfold difference.

**Standard practice.** Band-resolved intraband plasma frequencies (P-16). (P-10, P-16)

**Strongest reading.** Band B supplies about 0.7 of the 0.8 eV increase in overlap (p.4). The difference in interband absorption is due mainly to the position of band B. That the same band dominates the Drude difference is suggested, not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3; p.4
- **Would settle it:** Calculated band-resolved Drude plasma frequencies for both compounds.
- **Summary:** Shown for the interband spectrum; for the Drude weight no calculated plasma frequency or band-resolved free-carrier contribution is given.

### E-05: Plasmon damping

**Check.** See the estimate under B-09.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1e, 4
- **Summary:** Interband conductivity is about ten times the Drude term at the PtTe2 plasma frequency.

### E-06: Agreement with EELS plasmon

**Check.** 0.514 eV against "∼0.5 eV" in the abstract of [29] [C-003] and in [30] [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003; C-004
- **Summary:** EELS reports about 0.5 eV; the optical value is 0.51 eV.

### E-07: Plasmon without a Dirac model

**Claim (verbatim).** "It is thus accounted for by the Drude spectral weight of all bands crossing EF, screened and damped by interband transitions, without requiring an effective Dirac-cone model." (Sec. IV, p.4)

**Internal evidence.** ε∞ was defined as (ωp/ωscr)^2, so ωp/sqrt(ε∞) returns the measured plasma edge identically. The paper computes no intraband weight.

**Literature.** EELS work interpreted the mode as a 3D Dirac plasmon [C-003].

**Alternatives.** Dirac-like bands crossing EF could contribute to the measured Drude weight; the fit cannot separate them.

**Standard practice.** Calculated ωp compared with 27632 cm^-1 (P-16). (P-10, P-16)

**Strongest reading.** The measured PtTe2 plasmon is an ordinary screened, interband-damped free-carrier plasma edge. That its weight comes from all bands, and that Dirac bands play no special role, is not demonstrated. The authors can reply that a Drude weight by definition comes from all bands crossing EF, and that the Dirac points lie 0.8 eV below EF (Sec. IV, p.4; E-08), so that no Dirac-cone model is needed to state the plasmon energy from the measured weight. The conclusions use only the damping of the plasmon (E-05), so the gap calls for a caveat.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.3-4
- **Would settle it:** DFT intraband plasma frequency, band resolved, with and without the states near the Dirac cone.
- **Summary:** The energy follows from the definition of ε∞, and no calculated Drude weight shows which bands supply it.

### E-08: Dirac point energies

**Check.** ARPES gives -1.48 and -0.86 eV [C-002]; quantum-oscillation work places the PtSe2 node far below EF [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b,e; C-002; C-001
- **Summary:** Crossings appear at these energies; photoemission (preprint) puts them similarly deep.

### E-09: Dirac-band transitions

**Claim (verbatim).** "The type-II Dirac points lie far below the Fermi level, so that transitions between the bands forming the Dirac cones do not contribute appreciably to the interband conductivity." (Abstract)

**Internal evidence.** A→B share of calculated interband weight (100-18000 cm^-1): 15% (PtSe2), 7% (PtTe2). Locally: up to 28% at a sharp maximum near 10300 cm^-1 (about 20-25% from 9000 to 11000) in PtTe2, and 32% at 18000 cm^-1 in PtSe2. Below about 7000 cm^-1 it is negligible. The text (p.5) says A→B contributes near 1 and 1.4 eV but stays below B→C.

**Literature.** EELS excitations at 1 and 1.4 eV were assigned to transitions between the Dirac bands [C-003].

**Alternatives.** If "Dirac cones" means only states near the Dirac points, Pauli blocking holds; bands A and B are nevertheless the ones the paper names.

**Standard practice.** Conclusion should carry the energy range (P-11). (P-8, P-11)

**Strongest reading.** Transitions at the Dirac points are blocked, and A→B is negligible below about 0.9 eV and never the largest term. It is not negligible across the measured range.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c,f; Sec. IV, p.5
- **Would settle it:** Quoting the A→B share with its energy range; a k-resolved A→B spectrum restricted to the cone region.
- **Summary:** The paper's own A→B curves reach about a quarter to a third of the calculated total within the measured range.

### E-10: No infrared signature

**Claim (verbatim).** "The type-II Dirac points lie far below the Fermi level, where both bands forming the Dirac cones are occupied, so that they leave no signature in the infrared response." (Conclusions, p.5)

**Internal evidence.** Same data as E-09.

**Literature.** As E-09.

**Alternatives.** A→B weight from tilted-cone states away from the node, where the upper branch is empty, is possible and not separated.

**Standard practice.** k-resolved decomposition (P-10). (P-8)

**Strongest reading.** No low-energy infrared feature arises at the Dirac nodes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,f
- **Would settle it:** k-resolved A→B spectrum.
- **Summary:** True for the Dirac points themselves below roughly 0.9 eV; the same band pair does absorb at higher infrared energies.

### E-11: A→B near 1 and 1.4 eV

**Check.** About 1.4e3 at 10500 cm^-1 (1.3 eV) against 3.3e3 for B→C; consistent with [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f; C-003
- **Summary:** Fig. 2f shows A→B in this range, below B→C.

### E-12: Novelty

**Check.** Web searches found only film and flake studies besides this work; a search cannot prove absence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.1
- **Summary:** Two searches found no earlier bulk comparison.

## Group E summary

- Verdicts: 8 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
