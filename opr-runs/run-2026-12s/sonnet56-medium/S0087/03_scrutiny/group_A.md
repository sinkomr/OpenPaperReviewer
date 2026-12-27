# Group A

### A-01: Crystal structure

**Check.** Powder XRD (S2a) and (111)-only single-crystal reflections (S2b) index to the known Pm-3m structure with a = 9.9093 Å.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard structure, shown by XRD.

### A-02: Composition and homogeneity

**Claim (verbatim).** "The results show a consistent doping level with EDX and homogeneous elemental distributions throughout the samples." (Results, p. 5)

**Internal evidence.** EDX maps (Fig. 1e) show uniform signals on a 20 µm scale. EPMA is said to agree, but no table of EDX or EPMA values, spread or number of crystals is given in text or supporting file.

**Literature.** None cited.

**Alternatives.** Micrometre-scale or dilute Fe-rich inclusions would not be visible in sparse Fe maps.

**Standard practice.** A per-sample table of x with uncertainty is normal (P-7, P-8).

**Strongest reading.** Fe is present and uniform at map resolution.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e
- **Would settle it:** A table of EPMA point analyses with spread for every x.
- **Summary:** Homogeneity shown qualitatively; agreement of doping levels only asserted.

### A-03: No impurity phases

**Claim (verbatim).** "These results indicate that the crystal structure of Rh17-xFexS15 is essentially retained upon Fe substitution, with no impurity phases formed." (Results, p. 5)

**Internal evidence.** Powder XRD of x = 0 and 0.67 shows no extra peaks (Fig. 1g); no Rietveld fit or detection limit.

**Literature.** A prior Fe-substitution study also found the parent structure retained but saw very small regions of a different phase by EPMA [C-002].

**Alternatives.** Ferromagnetic Fe-bearing phases far below the XRD limit (~1%) would explain the 300 K loops (D-09, D-10).

**Standard practice.** Magnetometry at the ppm level needs trace-sensitive checks (P-10).

**Strongest reading.** The majority phase keeps the Rh17S15 structure; no secondary phase above the XRD detection limit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1g; C-002
- **Would settle it:** Trace analysis (ICP-MS), SEM/EPMA search for inclusions, and magnetometry on several batches.
- **Summary:** XRD cannot exclude the trace phases that matter for the magnetic claims.

### A-04: Lattice expansion

**Claim (verbatim).** "The diffraction peaks of Rh17-xFexS15 (x = 0.67) are marginally shifted to lower angles compared with Rh17S15, indicating a slight increase in the lattice parameter upon Fe doping." (Results, p. 5)

**Internal evidence.** Fig. 1g shows stacked patterns at a 2θ range of 20–80°; no shift can be seen and no lattice parameter is quoted.

**Literature.** An earlier study reports an increased lattice constant for Fe-substituted material [C-002], so the statement is plausible.

**Alternatives.** Sample displacement in a Bragg–Brentano diffractometer shifts peaks.

**Standard practice.** Refined lattice parameters with uncertainty.

**Strongest reading.** None from the figures shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1g
- **Would settle it:** Rietveld lattice parameters for all x with an internal standard.
- **Summary:** The claimed shift is not shown or quantified.

### A-05: 24m weight in DOS

**Check.** Fig. 1c shows Rh 24m as the largest partial DOS near E_F; 24 of the 34 Rh per cell are on 24m, so a share above 60% is unsurprising. The exact number cannot be read from the plot.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with Fig. 1c and site multiplicity.

### A-06: Correlation from γ ratio

**Claim (verbatim).** "the experimental specific coefficient is 3 times larger than the calculated value, indicating strong electron correlations in this material." (Results, p. 3)

**Internal evidence.** 113/35.2 = 3.2, matching 'three times larger'. The calculated DOS does not include electron–phonon renormalisation.

**Literature.** Earlier work also finds γ several times the band value [C-001].

**Alternatives.** Electron–phonon coupling: with λ ≈ 0.57 (Fig. 2i) 35 becomes 55, leaving a factor near 2 for other effects.

**Standard practice.** Separate electron–phonon from electron–electron renormalisation.

**Strongest reading.** There is a moderate (about twofold) mass enhancement beyond band theory and phonons.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. 2i; C-001
- **Would settle it:** A Wilson ratio and a DMFT or phonon calculation.
- **Summary:** Enhancement is real but 'strong correlations' needs the phonon part removed.

### A-07: Strong Z2 indices (1;011)

**Claim (verbatim).** "Our calculations reveal that the system is in a strong topological phase characterized by Z2 indices (1; 011)" (Results, p. 4)

**Internal evidence.** No Wannier-charge-centre plots or parity data are shown.

**Literature.** The indices ν0;(ν1ν2ν3) are defined on the TRIM planes of the reciprocal lattice [C-008].

**Alternatives.** None needed: in space group Pm-3m the threefold axis along [111] permutes kx, ky and kz, so ν1 = ν2 = ν3. (0,1,1) violates this. The text's 'v1 = 0 for kx = π, v2 = v3 = 1' states the violation explicitly. A strong index also requires a continuous gap between the chosen bands over the TRIM planes, which the paper (a symmetry-enforced semimetal) does not show.

**Standard practice.** Show WCC evolution and state the band filling used (P-12).

**Strongest reading.** The band structure may have nontrivial topology, but these indices cannot be correct for a cubic crystal.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3–4, space group Pm-3m; C-008
- **Would settle it:** Recomputed WCCs on all six planes with the gap and filling stated.
- **Summary:** Cubic symmetry forbids unequal weak indices.

### A-08: Enforced semimetal

**Claim (verbatim).** "conclusively identifies Rh17S15 as an enforced semimetal wherein the Fermi-level band crossings are symmetry-protected" (Results, p. 4)

**Internal evidence.** No irreducible representations, compatibility relations or EBR table are given.

**Literature.** The cited database work [29] classifies materials this way; the entry for Rh17S15 was not opened.

**Alternatives.** An accidental or SOC-gapped crossing.

**Standard practice.** Irreps at the crossing points.

**Strongest reading.** Two bands cross E_F (Fig. 1b).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b
- **Would settle it:** The irrep table or database entry with filling.
- **Summary:** Supporting analysis is not shown.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
