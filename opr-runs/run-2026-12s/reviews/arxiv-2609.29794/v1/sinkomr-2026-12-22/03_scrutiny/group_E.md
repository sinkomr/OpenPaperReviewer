# Phase 3: Group E, Band-structure calculations

### E-01: SOC-gapped nodal loops

**Claim (verbatim).** "With SOC in 12d, these nodal loops are all gapped out, giving a continuous gap between the highest valence and lowest conduction band, but not a global band gap." (Sec. 4.2; Fig. 12)

**Internal evidence.** Fig. 12b,d show crossings without SOC and their gapping along the plotted path. Loop geometry and the minimum direct gap over the zone are not shown. The later remark that non-overlapping Fermi sheets confirm a continuous gap does not follow: Fermi-surface separation says nothing about direct gaps away from E_F. Structure relaxation is not stated.

**Literature.** None.

**Alternatives.** Accidental gapless points off the path.

**Standard practice.** P-17.

**Strongest reading.** SOC gaps the crossings on the plotted lines; a continuous gap is asserted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 12b,d
- **Would settle it:** Map of the minimum direct gap over the zone.
- **Summary:** Gaps are shown on high-symmetry lines only; the loops and a zone-wide gap are not displayed.

### E-02: Weak topological insulator

**Claim (verbatim).** "DFT calculations indicate the nonmagnetic band structure contains nodal loops that are gaped by spin-orbit coupling, supporting a weak topological insulator phase." (Sec. 5)

**Internal evidence.** Odd winding on both kz = 0 and kz = pi implies strong index 0 and weak index 1. I rely on the paper's description of Fig. 12c; the crossing count is hard to verify at the printed resolution. Parity eigenvalues, available for this centrosymmetric group, are not given.

**Literature.** None.

**Alternatives.** A gapless point would void the invariant.

**Standard practice.** P-17. The wording 'supporting' is measured.

**Strongest reading.** A calculated result for non-magnetic YAlGe at PBE level.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 12c,d; Sec. 4.2
- **Summary:** Odd Wilson-loop crossings on kz = 0 and 0.5 give weak indices if the gap is continuous.

### E-03: Other members similar

**Claim (verbatim).** "The non-magnetic band structures of other RAlGe series are similar." (Sec. 4.2)

**Internal evidence.** Only YAlGe is calculated or shown.

**Literature.** None.

**Alternatives.** 4f states and lattice contraction could shift bands.

**Standard practice.** P-17.

**Strongest reading.** Likely for Lu by isoelectronic analogy, but not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 4.2
- **Would settle it:** Show LuAlGe and one further compound.
- **Summary:** No other compound is shown.

### E-04: 354 T assignment

**Claim (verbatim).** "with the highest frequency agreeing reasonably well with the experimentally measured 354 T pocket" (Sec. 4.2)

**Internal evidence.** Predicted 30.8, 172.0, 393.1 T; one observed peak at 354 T. The 30.8 T orbit could be lost in the background subtraction and short field window; the absence of 172 T is not discussed. (393-354)/354 = 11 %.

**Literature.** None.

**Alternatives.** Fermi-level shift in DFT; angular misalignment.

**Standard practice.** P-5, P-7.

**Strongest reading.** One calculated orbit lies within about 10 % of the observed one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.2, Fig. 4c
- **Would settle it:** Angle dependence of the frequency against DFT, with an E_F shift.
- **Summary:** 393 T is 11 % above 354 T and the predicted 172 T orbit is not seen.

### E-05: 272 T assignment

**Claim (verbatim).** "it is possible this frequency corresponds to scattering between the two 229 T and 321 T calculated pockets" (Sec. 4.2)

**Internal evidence.** (229.0 + 321.1)/2 = 275 T. A breakdown orbit mixing halves of two concentric orbits can have the mean area, but it needs tunnelling between them and would normally come with the parent frequencies; neither parent peak appears.

**Literature.** None cited.

**Alternatives.** A single orbit whose DFT area is off by an E_F shift.

**Standard practice.** P-5.

**Strongest reading.** Hedged speculation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.2, Fig. 4d
- **Would settle it:** Angle and field dependence, or a calculated E_F shift that yields one 272 T orbit.
- **Summary:** The only support is that the mean of two calculated frequencies is near 272 T.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
