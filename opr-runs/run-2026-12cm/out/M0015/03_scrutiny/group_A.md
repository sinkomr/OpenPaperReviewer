# Phase 3: Group A, Sample and density calibration

### A-01: Growth method

**Check.** The cited preprint [C-002] reports flash annealing on 4° off-axis 4H-SiC giving rhombohedral multilayers. Supports the statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** The cited work reports this growth route.

### A-02: Thickness of the measured film

**Claim (verbatim).** "we track the electronic structure of 17-layer RG near the K point by ARPES during in situ potassium deposition." (Results, p. 2)

**Internal evidence.** No image, spectrum count or other measurement in this paper establishes 17 layers for the sample measured. The sample section cites [23] only.

**Literature.** [C-002] shows a 17-layer cross-section for a film annealed at 1200 °C and calls such values representative local thicknesses, with possible thickness variation and stacking inhomogeneity.

**Alternatives.** A He-lamp spot can average regions of different thickness or stacking; nothing here excludes it.

**Standard practice.** The probed region should be characterized (P-25).

**Strongest reading.** A thick rhombohedral film was measured. The calculations in Fig. S1 change little between N = 12 and 17, so the comparisons do not depend strongly on the exact number.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods, p. 7; C-002
- **Would settle it:** Thickness characterization (cross-section, k_z or quantum-well state counting) of the measured film.
- **Summary:** Thickness of this film over the ARPES spot is not shown.

### A-03: Density from Fermi wavevector

**Claim (verbatim).** "The experimental equivalent carrier density neq was estimated by matching the measured Fermi wavevector of the dominant surface-derived band to the self-consistent calculations and assigning the total transferred density next of the corresponding solution." (Methods, p. 7)

**Internal evidence.** The procedure is stated, but no k_F, uncertainty or formula is given. The plotted densities do not behave like n_next: the model points of Fig. 2d sit at k_F²/π, not at the densities they were computed at (C-02). The data appear to follow the same convention: outer crossings read from the curvature panels of Fig. 2b (at E_F - 0.02 eV, ± about 0.008 Å^-1) are 0.047, 0.086, 0.126, 0.139 and 0.17 Å^-1, giving k_F²/π = 0.7, 2.4, 5.1, 6.2 and 9.2 ×10^13 cm^-2 against labels 0.8, 2.1, 4.45, 6.0 and 8.1. The recomputed model has these labelled values of k_F²/π at n_next of about 1.7, 5.1, 6.8 and 9.2 for the last four.

**Literature.** None needed.

**Alternatives.** The readings carry Fermi-cutoff and curvature-processing uncertainty, and the convention is inferred by the review.

**Standard practice.** A Fermi-surface area or k_F with uncertainty is the normal calibration (P-26).

**Strongest reading.** k_F matching was used; the number plotted is a Fermi-surface density of the surface-derived band rather than n_next.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods, p. 7; Fig. 2b, 2d, Fig. S2
- **Would settle it:** A table of measured k_F, the formula for n_eq, the matched n_next and uncertainties for each panel.
- **Summary:** The plotted densities match k_F²/π rather than the transferred density described, and no k_F or uncertainty is given.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
