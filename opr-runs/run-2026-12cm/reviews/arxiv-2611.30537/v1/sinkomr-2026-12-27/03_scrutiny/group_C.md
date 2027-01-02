# Phase 3: Group C, Pair-interaction and displacement model

### C-01: Signs fix the interaction quadrant

**Check.** Correlation signs need not equal interaction signs, so I tested it: with my own Monte Carlo of Eq. 1 at Li:Ti = 5:2 (12×12×12 cells), J pairs outside the quadrant that I tried ((0.25, 0.5), (0, 0.5), (-0.5, 0), (-0.25, -0.1)) did not give both a clearly positive first and negative second correlation. The converse does not hold: some pairs inside the quadrant give a positive second correlation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** An independent Monte Carlo test gives the two signs only in this quadrant.

### C-02: Neighbouring parameters fit equally

**Claim (verbatim).** "Several neighbouring parameter combinations around J1/T = –0.5 and J2/T = +0.5 reproduced the principal experimental features." (Results, p. 4; Supplementary Fig. 7)

**Internal evidence.** Supplementary Fig. 7 shows calculated occupation-only patterns over the grid, without experimental panels or displacements. The text says the comparison was qualitative and the values non-unique.

**Literature.** None needed.

**Alternatives.** Over the grid the second-to-first correlation ratio differs greatly (my runs, points with J1 < 0 and J2 > 0: +0.9 at (-1, 0.25) to -6.6 at (-0.25, 1)), so 'similar features' by eye covers quite different orders.

**Standard practice.** A goodness-of-fit over the grid, ideally on the integrated 3D-ΔPDF values (P-8, P-9).

**Strongest reading.** The chosen point is one plausible representative.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supplementary Fig. 7
- **Would settle it:** A residual map over J1, J2 against the experimental integrated values.
- **Summary:** No agreement measure is given and the accepted set is not listed.

### C-03: Minimal model reproduces the data

**Claim (verbatim).** "A minimal pair-interaction model incorporating these displacements reproduces the principal diffuse-scattering and 3D-ΔPDF features" (Abstract, p. 1; p. 6; Fig. 2)

**Internal evidence.** Fig. 2b-e reproduce the positions and signs of the main 3D-ΔPDF peaks and, broadly, the ring and star shapes. But the (100) feature, one of the two headline correlations, is visibly small in the model half. Averaging the Fig. 2b pixels in ±0.17-cell windows, (100)/(½½0) is about -1.1 in experiment and -0.4 in the model. My Monte Carlo at J = (-0.5, +0.5) gives Warren-Cowley correlations +0.10 and -0.055 (ratio -0.53). The paper shows no integrated model map for LTOF and no agreement measure.

**Literature.** None needed.

**Alternatives.** Punch residuals or dynamical scattering could inflate the experimental (100); the error bar from null vectors is large (B-05). Within the paper's own grid, (-0.5, 0.75) gives ratio -1.4 in my runs (0-TM 31.2%, still above random), so a closer match may exist without losing that result.

**Standard practice.** Refine J1, J2 (or α1, α2) against the integrated values and report residuals for the diffuse intensity (P-8, P-9).

**Strongest reading.** The model reproduces the signs of the correlations, the anion dipole and the general shapes, not the relative strength of the two cation correlations.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f; Fig. 2b-e
- **Would settle it:** Integrated 3D-ΔPDF of the model beside Fig. 1f, with numerical values, and a fit of J1, J2 to them.
- **Summary:** Signs and positions are reproduced, but the chosen parameters give a second-neighbour correlation about two to three times too weak relative to the first.

### C-04: Anion shift dominates the change

**Check.** Supplementary Fig. 8 (occupation only) shows spots where experiment has rings; the anion sweep in Supplementary Fig. 11 turns them into arcs, while the cation sweeps in 12 and 13 change less over the chosen range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The sweeps show the anion shift changes the patterns most.

### C-05: Anion shift of about 0.1 Å

**Claim (verbatim).** "displacement of around 0.1 Å reproduces many of the reciprocal-space experimental features" (Results, p. 6)

**Internal evidence.** Supplementary Fig. 11 steps 0 to 0.2 Å in 0.05 Å steps, with no experimental panel and no residual. Patterns at 0.10 and 0.15 Å are alike. The PDF peak shift of about 0.1 Å agrees in size.

**Literature.** None needed.

**Alternatives.** A different value with different J1, J2 might fit as well.

**Standard practice.** A residual against displacement (P-8).

**Strongest reading.** A shift of order 0.1 Å (roughly 0.05 to 0.15 Å by eye).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supplementary Fig. 11; Fig. 2b-e
- **Would settle it:** Least-squares refinement of the magnitude against the diffuse data or PDF.
- **Summary:** The magnitude is chosen by eye, with no uncertainty.

### C-06: Cation displacements accompany the anions

**Claim (verbatim).** "together with correlated anion displacements towards Ti and accompanying cation displacements." (Abstract, p. 1)

**Internal evidence.** The experimental negative core at (100) sits just beyond one cell with a weak positive lobe inside (Fig. 2b), which on an unlike-pair correlation indicates longer Li-Ti separations.

**Literature.** None needed.

**Alternatives.** Truncation ripples could produce weak side lobes; the outward shift of the core is less easily explained that way.

**Standard practice.** Magnitudes are not determined: the paper says the diffuse patterns are comparatively insensitive to them (P-8).

**Strongest reading.** That cation displacements accompany the anion shift; their sizes are model choices. The Ti-Ti part is judged in C-07.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f; Fig. 2b
- **Summary:** The (100) feature is shifted outward with a dipolar shape, as expected if unlike cations move apart.

### C-07: Ti-Ti first neighbours separate

**Claim (verbatim).** "Three displacement modes were introduced based on the positions and orientations of the experimental 3D-ΔPDF features: displacement along [100] of X towards neighbouring Ti, separation of first-neighbour Ti-Ti pairs" (Results, p. 6; Fig. 2a)

**Internal evidence.** The paper says (½½0) has comparatively little displacive character (B-08). Supplementary Fig. 13 sweeps 0.015 to 0.1 Å without experiment or a zero case; 0.015 to 0.035 Å look alike. The PDF peak near 3 Å mixes Ti-Ti, Ti-Li, Li-Li and O-O, and its residual stays about -0.2 Å⁻² (Fig. 2g).

**Literature.** None needed.

**Alternatives.** The same data may be fitted with no Ti-Ti shift.

**Standard practice.** Show the fit with and without this mode (P-8).

**Strongest reading.** The mode is compatible with the data but not shown to be needed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; Supplementary Fig. 13; Fig. 2g
- **Would settle it:** Diffuse and PDF residuals with the Ti-Ti displacement set to zero.
- **Summary:** No shown comparison distinguishes the 0.025 Å Ti-Ti mode from zero.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: split the cation-displacement statement into C-06 (abstract) and C-07 (Ti-Ti mode)
