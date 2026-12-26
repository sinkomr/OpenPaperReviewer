# Group B: Fe3O4 diffraction and density

### B-01: Two sample lines

**Check.** Figs. 4a and 5a show the two lines. The ideal d(211)/d(310) is sqrt(10/6) = 1.291; the plotted positions give 1.280, 1.294, 1.271, 1.282 and 1.311 at 248, 343, 350, 410 and 477 GPa (reading uncertainty about 0.006 in the ratio). The 370 GPa shot shows one line.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 3.1
- **Summary:** Line positions and their ratio fit a cubic cell.

### B-02: Th3P4-type Fe3O4

**Claim (verbatim).** "For Fe3O4, we observe diffraction consistent with the crystalline Th3P4-type (I4̅3d) at 248 – 477 GPa." (Abstract)

**Internal evidence.** Fig. 5a: both lines follow the d-spacing curves extrapolated from the static equation of state across five shots, and the two-line ratio fits a cubic cell (B-01). Densities from each line, recomputed with Z = 4, are 9.5–11.7 g/cm3 and lie near the static curve (Fig. 5b). Fig. 4a shows the measured (211) line much weaker than in the ideal pattern.

**Literature.** The same structure is reported in Fe3O4 at 60–115 GPa above 2000 K [C-007], so the measurement extends it in pressure, under a different loading path.

**Alternatives.** Another post-spinel phase or a decomposition product with lines at the same two d-spacings. The text says these were compared and rejected (Fig. S10, not supplied).

**Standard practice.** Two reflections cannot determine a structure; the wording 'consistent with' matches that (P-14).

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4a, 5a, 5b; C-007
- **Summary:** Two lines follow the extrapolated static phase with a consistent cubic cell.

### B-03: Stability of the eight-fold phase

**Claim (verbatim).** "Quasi-isentropically compressed Fe3O4 adopts the Th3P4-type structure, a dense eight-fold coordinated phase stable to at least 477 GPa" (Key Points)

**Internal evidence.** The data are two lines per shot (B-01, B-02). Eight-fold coordination is a property of the assigned structure and is not measured. A nanosecond experiment shows that the diffraction is present at 477 GPa; it does not show thermodynamic stability.

**Literature.** No outside source is needed to judge this claim.

**Alternatives.** A kinetically trapped or transient phase.

**Standard practice.** 'Observed to' rather than 'stable to', with the identification stated as consistent with (P-9).

**Strongest reading.** Diffraction consistent with the Th3P4 type persists to 477 GPa under ramp loading.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4a, 5a
- **Would settle it:** Free-energy calculations over 250–480 GPa including the competing phases.
- **Summary:** Observed on a nanosecond timescale and consistent with the structure; stability is not tested.

### B-04: Alternatives excluded

**Claim (verbatim).** "However, these were not consistent with the data (Fig. S10)." (Sec. 3.1; "these" are the candidate post-spinel structures and breakdown products named in the sentence before)

**Internal evidence.** The sentence points to Fig. S10, which was not supplied. The main text gives no d-spacing comparison for any alternative.

**Literature.** No outside source is needed to judge this claim.

**Alternatives.** A candidate could match two lines within their widths.

**Standard practice.** A table of predicted and observed d-spacings per candidate (P-14).

**Strongest reading.** None beyond B-02.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.1
- **Would settle it:** Fig. S10 and Table S2.
- **Summary:** The comparison is only in the missing supplement.

### B-05: Fe3O4 densities

**Claim (verbatim).** "Densities (weighted by uncertainty in the sample peak position) assuming the Th3P4 structure, are reported in Table 1" (Sec. 3.1; Table 1)

**Internal evidence.** Recomputed with rho = 4 M / (N_A a^3), M = 231.53 g/mol: at 248 GPa, d(211) = 2.205 Å gives 9.76 and d(310) = 1.722 Å gives 9.52 g/cm3 (table 9.58); other shots agree similarly. The table footnote calls the errors one standard deviation, while the Fig. 5 caption says they reflect the extent of anisotropic lattice strain. For two-line shots the two can be the same quantity: the table errors (0.25–0.49 at 248, 350, 410 and 477 GPa; 0.04 at 343 GPa) grow with the disagreement between the two lines. The one-line shot at 370 GPa cannot show a line-to-line strain spread, yet carries 0.09, smaller than four of the five two-line shots.

**Literature.** No outside source is needed to judge this claim.

**Alternatives.** Deviatoric strain shifting (211) and (310) differently.

**Standard practice.** One stated way of computing the uncertainty, with a floor for single-line determinations (P-12).

**Strongest reading.** The central densities are correct for the assumed structure.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1, Fig. 5 caption
- **Would settle it:** The per-line d-spacings and uncertainties of Table S2 and the weighting formula.
- **Summary:** Values reproduce; the uncertainty of the one-line shot cannot reflect the strain spread the figure describes.

### B-06: Index of the 370 GPa line

**Claim (verbatim).** "In experiment s106952 (370 GPa), we observe only one sample diffraction line (002 reflection)" (Sec. 3.1)

**Internal evidence.** In I-43d (body-centred, with d-glides) a reflection (00l) requires l = 4n, so (002) is absent. Fig. 5a places the 370 GPa point, near 2.145 Å, on the (211) curve. The next phrase, a Ta (002) pinhole line, may be the source of the slip.

**Literature.** No outside source is needed to judge this claim.

**Alternatives.** None for a line of this structure.

**Standard practice.** Correct the index to (211).

**Strongest reading.** One sample line, at the (211) position, was seen.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. 3.1, Fig. 5a
- **Would settle it:** Correction of the index.
- **Summary:** (002) is systematically absent in I-43d; the plotted line is (211).

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-02, B-05
- Registry changes made in this phase: none
