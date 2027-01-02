# Group B: Calculated electronic structure

### B-01: Al moment agrees with literature

**Check.** Umetsu et al. report 4.07 muB for L21 Co2MnAl at 4.2 K, as quoted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** Umetsu et al. report 4.07 muB for L21 Co2MnAl at 4.2 K, as quoted.

### B-02: Al DOS and polarization

**Check.** (1.56 - 0.51)/2.07 = 0.51 follows from the listed densities of states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 2
- **Summary:** (1.56 - 0.51)/2.07 = 0.51 follows from the listed densities of states.

### B-03: Co2MnSi half-metal with 0.6 eV gap

**Claim (verbatim).** "In the band structure of Co2MnSi, half-metallicity is formed with the full spin polarization and the half-metallic gap of about 0.6 eV." (Abstract)

**Internal evidence.** The minority-spin panel of Fig. 3 shows no band crossing E_F, with the valence maximum at Gamma just below zero and the conduction minimum near +0.4 to +0.5 eV (reading uncertainty about 0.1 eV). Table 2 prints 1.00 in the minority column, which is a typo (claim B-05); P = 1.00 and N total = 1.45 = N up imply zero.

**Literature.** Picozzi et al. find Si and Ge compounds half-metallic in GGA [C-011]; Jourdan et al. report 93% polarization in films [C-012].

**Alternatives.** GGA and neglect of correlations and disorder affect the gap size; the statement is about the band structure of the ideal L21 compound.

**Standard practice.** Functional, pseudopotentials, cutoffs and k-grid are stated (P-9).

**Strongest reading.** As written, for the ordered compound in PBE. It is not a measurement on the sample.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-011
- **Summary:** Fig. 3 shows a minority gap of about 0.6 eV around the Fermi level, consistent with published GGA work predicting half-metallic Co2MnSi.

### B-04: Half-metallicity lost in Al, Ge, Sn

**Claim (verbatim).** "In Co2MnZ (Z = Al, Ge, Sn), it is shifted from the Fermi energy by the hole pockets at point Г, preventing thereby the formation of the half-metallic state." (Abstract; Conclusions)

**Internal evidence.** In Figs. 2 and 7 the minority bands at Gamma cross E_F (Al by about 0.3 eV). In Fig. 6 (Ge) the Gamma maximum is only about 0.1 eV above E_F, and P = 92% corresponds to a minority DOS of about 0.06 st./eV/f.u. (back-calculated, since Table 2 misprints it). No sensitivity to lattice constant, k-grid or smearing is reported; the 8x8x8 grid is said to be sufficient without a test.

**Literature.** Picozzi et al., all-electron FLAPW, predict Ge-based Co2MnGe half-metallic and Co2MnSn nearly so [C-011] (abstract). Galanakis et al. find small but nonzero minority DOS for these compounds [C-010]. The result for Ge is therefore method-dependent.

**Alternatives.** Smearing or pseudopotential choice placing a band edge 0.1 eV differently would restore the gap for Ge.

**Standard practice.** Comparison with published calculations and a lattice-constant or functional test (P-9).

**Strongest reading.** In this calculation Al and Sn are not half-metals and Ge is marginally not one.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 6; C-011
- **Would settle it:** Recompute Co2MnGe with an all-electron code or PAW set and denser k-grid, and report the sensitivity of the Gamma band edge.
- **Summary:** Holds for the authors' PBE setup; for Ge it rests on a pocket barely above E_F, and another GGA study predicts half-metallic Co2MnGe.

### B-05: Table 2 minority-spin column

**Claim (verbatim).** "Co2MnSi 5.00 4.94 5 1.45 1.00 1.45 1.00" (Table 2)

**Internal evidence.** Row: up 1.45, down 1.00, total 1.45. Total equals up, so down is 0, and P = 1.00 was entered twice. Ge: total 1.47 - up 1.41 = 0.06, not 0.92. Sn: 1.78 - 1.49 = 0.29 (text: 0.29), not 0.67. Ga: 2.38 - 1.80 = 0.58 (text: 0.58), not 0.51.

**Literature.** None needed.

**Alternatives.** A transcription error; P values and totals are self-consistent.

**Standard practice.** Table values should reproduce the text (P-3).

**Strongest reading.** The up, total and P columns agree with the text; four entries of the down column are wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 2 and Sec. 3.2 text
- **Would settle it:** Corrected Table 2.
- **Summary:** The 'down' DOS repeats P for Si (should be 0) and Ge, prints 0.67 where the text gives 0.29 for Sn, and 0.51 where the text gives 0.58 for Ga.

### B-06: Ge polarization

**Check.** Follows from 1.41 up and 0.06 down (total 1.47) in this calculation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 2
- **Summary:** Follows from 1.41 up and 0.06 down (total 1.47) in this calculation.

### B-07: Sn polarization

**Check.** (1.49 - 0.29)/1.78 = 0.67 and Fig. 7 shows the Gamma pocket.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Summary:** (1.49 - 0.29)/1.78 = 0.67 and Fig. 7 shows the Gamma pocket.

### B-08: Ga not half-metallic

**Check.** Fig. 4 shows minority bands about 0.5 eV above E_F at Gamma in the ordered compound.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-010
- **Summary:** Fig. 4 shows minority bands about 0.5 eV above E_F at Gamma in the ordered compound.

### B-09: Shift of Weyl point from Al to Si

**Claim (verbatim).** "it can be seen that when the p-element is replaced, the Weyl point and the hole pockets are shifted by –0.5 eV from the Fermi energy down to the valence band." (Sec. 3.2, Co2MnSi)

**Internal evidence.** Comparing Figs. 2 and 3, the minority Gamma maximum moves from about +0.3 eV to about -0.2 eV, consistent with -0.5 eV. No Weyl node is marked, located in k-space or tested.

**Literature.** Kubler and Felser locate four Weyl points slightly above E_F in Co2MnAl [C-001].

**Alternatives.** Rigid-band filling shifts all bands; it does not by itself identify a node.

**Standard practice.** Nodes located with spin-orbit coupling and a chirality or Berry-flux test (P-10).

**Strongest reading.** Band features move down by about 0.5 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3
- **Would settle it:** Locate the nodes in both compounds and give their energies.
- **Summary:** The downward shift of the Gamma pocket is visible; no Weyl point is identified in either figure or calculation.

### B-10: Antisite moments

**Check.** A calculation result taken as reported; the cell construction (swap or substitution) and relaxation are not described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Sec. 3.2, Fig. 5
- **Summary:** A calculation result taken as reported; the cell construction (swap or substitution) and relaxation are not described.

## Group B summary

- Verdicts: 7 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-09, B-10
- Registry changes made in this phase: none
