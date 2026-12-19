# Phase 3: Group A: Film growth, structure and doping state

### A-01: c-axis epitaxial texture from XRD

**Check.** Fig. 1e shows a sequence of (00l) YBCO peaks up to (008) with intensities near 10^5 counts, the MgO (002) peak, weak (100)/(200) a-axis peaks (asterisks) and a weak Y2O3 feature. A theta-2theta scan establishes c-axis texture. In-plane epitaxy is not tested (no phi scan or rocking curve), but Fig. 1d shows an atomic-resolution lattice image and MgO/YBCO growth of this kind is standard.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-02: 99.95 percent c-axis fraction

**Check.** The calculation is in Supplementary Note 1, which was not supplied. The main text gives no formula or uncertainty. Fig. 1e shows a-axis peaks that are visibly present, so the fraction depends on how intensities were converted to volume.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, Supplementary Note 1 not supplied
- **Would settle it:** Supplementary Note 1 with the intensity-to-volume conversion and an uncertainty.

### A-03: c-axis lattice parameters

**Check.** The scans are in Fig. S4, not supplied. Four significant figures are quoted with no uncertainty, no instrument alignment or sample-height correction, and no statement of which reflections were used. The difference between the two films is 0.017 A (0.15 percent).

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. S4 not supplied
- **Would settle it:** Fig. S4 with peak positions, the reflections used, and an uncertainty (for example from a Nelson-Riley or multi-reflection fit).

### A-04: strain interpretation of the c-axis difference

**Claim (verbatim).** "The slightly smaller c-axis length of the 15 nm film, compared with the 300 nm film, indicates a stronger in-plane tensile strain in the thinner film." (p. 3)

**Internal evidence.** A c-axis difference of 0.017 A is given without uncertainty. No in-plane lattice parameter, reciprocal space map or Poisson-ratio calculation is shown, so the strain is inferred from one lattice parameter.

**Literature.** No source is cited for the strain statement.

**Alternatives.** The c-axis length of YBCO also depends on oxygen content (more oxygen, shorter c). A smaller c in the thin film could therefore reflect oxygen content, not only strain. Nothing in the paper separates the two, and the paper's own later argument rests on oxygen content controlling Tc.

**Standard practice.** Strain is normally derived from both in-plane and out-of-plane lattice parameters (reciprocal space maps). Not required for the paper's headline, which does not use the strain. (Checklist items: P-3, P-8.)

**Strongest reading.** The 15 nm film has a slightly shorter c-axis than the 300 nm film, compatible with greater tensile strain, and also with a different oxygen content.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Would settle it:** An in-plane lattice measurement (reciprocal space map) on both films.

### A-05: films are optimally doped

**Claim (verbatim).** "The YBCO films are optimally doped, as evidenced by the linear temperature dependence of resistance in the range of 130−300 K." (p. 4; Fig. 1f)

**Internal evidence.** Fig. 1f shows R(T) linear from about 130 K to 300 K for both films, a standard marker of near-optimal doping. The paper's own introduction states that optimal doping gives a maximum Tc of 92 K. The reported values are Tc-onset 86.57 K and Tc-zero 81.34 K (300 nm), and Tc-onset 82.10 K and Tc-zero 67.75 K (15 nm, transition width about 14 K in Fig. 1g).

**Literature.** Refs 15 and 16 are cited only for the T* construction (record matches; background). No source is given for linear R(T) as the optimal-doping criterion. A-05 is judged without literature beyond the paper's own 92 K statement.

**Alternatives.** Thin PLD films on MgO commonly have Tc below the bulk 92 K because of strain, a-axis grains, Y2O3 inclusions and disorder, even when the oxygen content is near optimal, so the lower Tc does not by itself show underdoping. Equally, linear R(T) above 130 K does not fix the doping to the optimal value. Nothing in the paper separates these.

**Standard practice.** Doping state is usually assigned from Tc, the c-axis length or Hall data against a calibration. Here only linearity of R(T) is offered. The claim matters because Dome I is later ascribed to oxygen optimization, which cannot raise Tc of a film already at the maximum. (Checklist items: P-28, P-15, P-16.)

**Strongest reading.** The 300 nm film is plausibly near optimal doping on the linearity criterion; the 15 nm film, with Tc-zero of 67.75 K and a broad transition, is not shown to be optimally doped, and the claim for both films is not established by one criterion.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 1f, 1g; p. 2 (92 K optimum)
- **Would settle it:** Tc and c-axis against an oxygen-content calibration for these films, or Hall-coefficient data, plus a statement of the Tc spread across nominally identical films.

### A-06: pseudogap temperature T*

**Check.** Fig. 1f marks T* near 130 K by a red arrow where the data leave the dotted linear fit for both films. The standard construction is as described. The same 130 K also serves as the lower bound of the 'linear range', so the two statements are not independent, and no uncertainty is given. T* does not enter any later claim.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-07: baseline Tc values

**Claim (verbatim).** "the superconducting transition temperatures are extracted as Tconset=86.57 K, Tczero=81.34 K for the 300 nm YBCO/MgO film and Tconset=82.10 K, Tczero=67.75 K for the 15 nm YBCO/MgO film." (p. 4; Fig. 1g)

**Internal evidence.** Reading Fig. 1g agrees with the quoted values (300 nm onset near 86.5 K and zero near 81.3 K; 15 nm onset near 82 K, zero near 68 K). No uncertainty is given. The same films' dark values elsewhere differ: for the 300 nm film, Tc-onset is 86.1 K (text, Fig. 2g), about 87.1 K (Fig. 2d, 'dark'), versus 86.57 K here, and Tc-zero is about 84.5 K (Fig. 2g) and 85.3 K (Fig. 2d) versus 81.34 K here; for the 15 nm film, Tc-zero is about 72.7 K in Fig. 3c versus 67.75 K here, and Tc-onset is 81.7 K (text) versus 82.10 K. Rn also differs between figures (Methods topic 4).

**Literature.** No literature involved.

**Alternatives.** The Fig. 1 curves may be from a separate cooldown or contact configuration, and the paper does not say.

**Standard practice.** Dark baselines that differ by up to about 4 K (Tc-zero) and 1 K (Tc-onset) between figures for the same film set the reproducibility floor against which the Dome I amplitude (0.4-1 K) and the wavelength effect (0.3 K) must be judged; the paper states neither. (Checklist items: P-3, P-16, P-26.)

**Strongest reading.** Fig. 1g supports the quoted values as one measurement of each film. The quantity is not reproduced between figures.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1g

### A-08: high-quality films

**Claim (verbatim).** "we fabricated high-quality YBCO thin films via pulsed laser deposition" (Abstract; p. 3)

**Internal evidence.** Supporting evidence: TEM cross-sections with sharp interfaces (Fig. 1b, c), an atomic-resolution image (Fig. 1d), strong (00l) XRD peaks, Tc-onset 86.57 K (300 nm). Against: Tc-zero of 67.75 K and a transition about 14 K wide in the 15 nm film; a-axis grains and Y2O3 in the 300 nm film (Fig. 1e); Tc below the 92 K the paper cites as optimal; no rocking-curve widths or critical-current data.

**Literature.** No source cited.

**Alternatives.** 'High-quality' is relative; no benchmark (transition width, Jc, rocking curve) is given.

**Standard practice.** Quality is normally shown with rocking-curve widths, transition width and critical current density. Not required for the headline, which concerns relative changes under light. (Checklist items: P-9, P-15.)

**Strongest reading.** The 300 nm film is of good crystalline quality by the evidence shown; the 15 nm film is less clearly so, and 'high-quality' has no benchmark.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e, 1g
- **Would settle it:** Rocking-curve FWHM and transition width for both films.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-05, A-07
- Registry changes made in this phase: none
