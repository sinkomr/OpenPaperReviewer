# Group E: Electronic structure calculations

### E-01: Ambient-phase gap

**Check.** Fig. 4a: valence edge near -0.25 eV, conduction edge near +0.31 eV at U*. The functional is not stated; ref. 51's abstract was read and does not state the point.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Summary:** Matches the plotted bands.

### E-02: Gap at 7 GPa

**Check.** Figure S12 not supplied. If correct, P-3m1 keeps a gap near 0.5 eV at 7 GPa, so the resistivity collapse needs the new phase.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8
- **Would settle it:** Figure S12.
- **Summary:** Only in Figure S12.

### E-03: C2/m-I gap

**Check.** Fig. 4a shows band edges about 0.04-0.05 eV apart; Fig. 5a, b show a minimal DOS at the Fermi level.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; Fig. 5a
- **Summary:** Consistent with Figs. 4a and 5a.

### E-04: Calculated metal

**Claim (verbatim).** "indicating a semiconductor-to-metal transition" (p. 8 (of the 0.04 eV gap); Abstract calls C2/m-I metallic)

**Internal evidence.** Not marked headline: the abstract's metallization rests on transport (A-02) and its word metallic is judged with D-15. The sentence draws a metal from a calculated gap of 0.04 eV. Figs. 4a, 5a, b show a gapped band structure. The main text does not name the functional. A semilocal functional would tend to underestimate the gap (judgement), which would not turn this result into a metal.

**Literature.** Ding et al. [C-003] report metallic Cm and C2/m phases in their calculations; those need not be the structure used here.

**Reply considered.** A 0.04 eV gap is comparable to kT at 300 K, and Fig. 5a, b put E_F at the conduction-band edge. Either allows conduction at room temperature; neither makes the calculated phase a metal.

**Alternatives.** A small gap with thermally excited or doped carriers can give low resistivity; that would be a doped semiconductor, matching the measured d rho/dT < 0 (A-02).

**Standard practice.** Compute the density of states at E_F; state the functional.

**Strongest reading.** The calculated gap falls from about 0.56 eV to about 0.04 eV; a band overlap, and so a metal, is not shown by the calculation.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a; p. 8
- **Would settle it:** A band calculation with stated functional showing states at E_F for the measured C2/m cell.
- **Summary:** The paper's calculation gives a gap, not a metal.

### E-05: Lowered conduction edge

**Check.** Fig. 4a: conduction edge about +0.31 to -0.27 eV. Alignment to Mg 1s levels across two structures is the paper's stated choice.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Summary:** Matches the aligned plot.

### E-06: Defect origin of n-type

**Claim (verbatim).** "So a low CBM energy (i.e., a low Fermi level) leads to a small donor formation energy, favoring n‑type conduction 52,53. This aligns with the carrier-type inversion" (p. 8)

**Internal evidence.** No defect formation energies are computed for either phase. The data are taken at 300 K on compression.

**Literature.** Ref. 52 (abstract) relates vacancy formation energy to band-edge position in tellurides [C-010]; it concerns equilibrium defects in other compounds. Ref. 53 was not opened.

**Severity.** The Abstract and Conclusions state the carrier-type crossover without any mechanism, and it rests on Figs. 2b and 6b, so it survives without this explanation: Minor.

**Alternatives.** Two-carrier compensation with electron mobility exceeding hole mobility as the gap closes; this needs no new defects. Sign change begins at 6.7 GPa, below the reported structural transition [C-001].

**Standard practice.** Show defect energies and a path for equilibration.

**Strongest reading.** The conduction-band edge of C2/m-I is lower, which could favour electrons.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8; C-010
- **Would settle it:** Two-band Hall analysis, and defect calculations for both phases.
- **Summary:** No defect calculation, and defect equilibration at room temperature under load is not addressed.

### E-07: Mg1-Sb bonding change

**Check.** Fig. 4b: the lowest conduction state (M/L*) is antibonding; Fig. 4c: the lowest state is bonding. The two panels use different color scales.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, c
- **Summary:** The color coding shows the change at the conduction edge.

### E-08: Other bonding changes

**Check.** Half of the evidence (Mg2-Sb and Mg1-Mg2 pCOHP) is in Figure S13.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9
- **Would settle it:** Figure S13.
- **Summary:** The Mg2-Sb part is only in Figure S13.

### E-09: Little change 10-15 GPa

**Check.** Fig. 5a and b differ only slightly.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a, b
- **Summary:** The panels are very similar.

### E-10: C2/m-II semimetal

**Check.** Fig. 5c, d show several bands crossing E_F with finite DOS.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5c, d
- **Summary:** Bands cross the Fermi level.

### E-11: Explaining Tc near 15 GPa

**Check.** Fig. 5 shows C2/m-I gapped and C2/m-II semimetallic, which the preceding sentences present as a difference. No electron-phonon calculation is given, and the experimental assignment puts C2/m-II only above about 20 GPa.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5; p. 10
- **Would settle it:** Electron-phonon calculations for both phases.
- **Summary:** No Tc or coupling is calculated, and C2/m-II is not assigned at 15 GPa.

### E-12: Tc decrease from hardening

**Claim (verbatim).** "the decrease in Tc value above 20 GPa may be attributed to phonon hardening induced by high pressure. 54" (p. 10-11)

**Internal evidence.** Fig. 6a shows Tc falling from about 15 GPa, not only above 20. Fig. 3a shows new, lower-frequency modes appearing at 19.8 GPa; the modes then stiffen up to 34.3 GPa.

**Literature.** Ref. 54 [C-007] computes lineshape effects on Tc in solid hydrogen at several hundred GPa; it reports that anharmonic softening raises and line broadening lowers Tc.

**Alternatives.** Changes of density of states, structure, or sample fraction.

**Standard practice.** Electron-phonon calculation.

**Strongest reading.** Phonon hardening is one possible contribution.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-007; paper: Fig. 3a; Fig. 6a
- **Would settle it:** Calculated lambda and logarithmic phonon average against pressure.
- **Summary:** No calculation or measurement ties Tc to hardening; ref 54 concerns solid hydrogen.

## Group E summary

- Verdicts: 6 Supported, 0 Partially Supported, 3 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
