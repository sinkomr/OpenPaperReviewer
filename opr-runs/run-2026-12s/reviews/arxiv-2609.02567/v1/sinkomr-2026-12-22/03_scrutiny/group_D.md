# Phase 3: Group D: Edge-state spectroscopy and comparison

### D-01: Edge spectra peak

**Check.** The three traces peak at about 53, 60 and 57 pS at 1.42 V. The bulk trace peaks at 1.39 V, 30 mV away, at about 39 pS.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(d)
- **Summary:** All three traces peak at 1.42 V.

### D-02: Maps bright at edge

**Claim (verbatim).** "a dI/dV image taken at this voltage reveals bright spots localized on the first three rows of the edge" (p. 8, Fig. 3(b))

**Internal evidence.** A band about 2 nm wide of raised signal runs along the edge. The interior is patchy, with isolated spots nearly as bright and a dark region beside the edge.

**Alternatives.** Set-point effects of constant-current imaging can brighten edges [C-003]; this affects the meaning (D-04), not the observation.

**Standard practice.** Map at an off-peak bias for comparison.

**Strongest reading.** Raised dI/dV along the boundary at 1.42 V.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b)
- **Summary:** Fig. 3(b) shows a bright band along the boundary.

### D-03: Only near 1.42 V

**Claim (verbatim).** "They are observable only around V = 1.42 V, in agreement with the pronounced peaks of the dI/dV spectra at this voltage." (p. 8)

**Internal evidence.** The maps at other biases that the paper points to (Fig. S4, Movie S1) were not available. Digitised from Fig. 3(d) (about +/-1.5 pS): edge minus bulk at 1.31, 1.42 and 1.585 V is about -2, 16 and 13 pS (row 1), 19, 22 and 9 pS (row 2) and 6, 19 and 2 pS (row 3), so the absolute excess is largest near 1.42 V, though only marginally for row 1. The row-1/bulk ratio is higher at 1.585 V (1.6) than at 1.42 V (1.4). The paper also reports higher intensity near rows 2 and 3 around 1.20 V.

**Alternatives.** A broad edge enhancement from tip height, topography or a different barrier at the island rim.

**Standard practice.** Maps at several biases at equal set point, plus normalised spectra (P-14).

**Strongest reading.** Cannot be judged without the off-peak maps; the spectra are compatible with a maximum of the edge excess near 1.42 V.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8; Fig. 3(d)
- **Would settle it:** Fig. S4 and Movie S1, with maps at 1.1 to 1.6 V at a stated set point.
- **Summary:** Maps at other biases are only in the unavailable supplement; the main-text spectra neither show nor exclude specificity to 1.42 V.

### D-04: Direct evidence for edge states

**Claim (verbatim).** "Combined STM measurements and tight-binding calculations provide direct evidence for the existence of the edge states that correspond to those of graphene." (Abstract; p. 4; conclusion)

**Internal evidence.** Two observations support it: a bright boundary band at 1.42 V in both chiralities and edge spectra peaking at 1.42 V, where the model places ES5 between the bulk maxima. What limits a specific assignment: the bulk peak (1.39 V) is only 30 mV away and the edge feature is broader than 0.3 V against a calculated gap of 0.06 eV, so energy alone does not separate edge state from band; no set point is given; off-bias maps are only in the supplement (D-03). Recalculated outermost-column/bulk LDOS ratio at the 1.42 V equivalent is 1.9, 1.2 and 1.1 for Lorentzian half-widths 15, 40 and 75 meV (equal tunneling weights, all arms summed); measured row/bulk ratios are 1.4 to 1.6.

**Literature.** Constant-current dI/dV depends on the stabilisation condition in peak position, line shape and map patterns [C-003].

**Alternatives.** (i) Tip-height or set-point difference at the boundary: no stabilisation condition or normalisation given. (ii) Changed on-site energy or screening of under-coordinated edge molecules: not tested. (iii) Disorder: not quantified. (iv) Substrate states at the island rim: a bare-Pb reference exists for bulk only.

**Standard practice.** Several edges, off-peak maps, constant-height or normalised spectra, and an armchair or defect edge as control (P-5, P-9, P-14).

**Strongest reading.** The zigzag boundary of this lattice shows enhanced dI/dV around 1.42 V, consistent with the calculated ES5.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b-d), Fig. 4; C-003
- **Would settle it:** Normalised or constant-height spectroscopy along a line from bulk to edge, on several zigzag edges and one non-zigzag edge.
- **Summary:** Edge-localised signal consistent with ES5 is shown, but set-point and edge-potential explanations are not excluded in the main text.

### D-05: Assignment to ES5

**Claim (verbatim).** "The bright features along the zigzag edges in the dI/dV images (Figs. 3(b) and 3(c)) also correspond well to the spatial distribution of ES5 (Fig. 4(b), top panel)." (p. 10)

**Internal evidence.** Figs. 3(b) and 4(b) both show weight confined to the outermost molecules, and the three measurement rows of Fig. 3(a) all lie within that outermost column. No line profile or simulated map is compared, and the rows are not tied to lattice sites.

**Alternatives.** Any edge-confined enhancement would look equally similar at this resolution.

**Standard practice.** Simulated LDOS with broadening, compared site by site (P-15).

**Strongest reading.** Measured and calculated weight are similarly confined to the edge molecules.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(a,b), 4(b)
- **Would settle it:** A broadened LDOS(x) profile overlaid on the measured profile normal to the edge.
- **Summary:** Both are confined to the edge molecules; the agreement is visual only, with no broadened simulation or site-by-site comparison.

### D-06: Right-handed edge states

**Claim (verbatim).** "As expected from the symmetry, molecular lattices with right-handed chirality also exhibit edge states, as revealed in the dI/dV image in Fig. 3(c)." (p. 8)

**Internal evidence.** Fig. 3(c) shows brighter signal near the edge on a noisy background.

**Alternatives.** Same alternatives as D-04.

**Standard practice.** Spectra for this chirality.

**Strongest reading.** Raised dI/dV at 1.42 V near a right-handed edge.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c)
- **Would settle it:** Edge and bulk spectra on the right-handed domain.
- **Summary:** An edge enhancement is visible; no spectra show it is the same state.

### D-07: Disorder explains weakness

**Claim (verbatim).** "The weaker appearance of the edge states for this chirality can be attributed to larger spatial fluctuations in dI/dV signal caused by disorder." (p. 8)

**Internal evidence.** The map is noisier, but the source of the fluctuations is not identified.

**Alternatives.** Different tip condition, acquisition time or set point.

**Standard practice.** Quantify disorder or repeat with the same tip.

**Strongest reading.** The right-handed map has larger fluctuations.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c)
- **Would settle it:** Repeat maps with the same tip and noise estimate.
- **Summary:** No disorder measure is given.

### D-08: Wider-area confirmation

**Claim (verbatim).** "A line profile taken in the normal direction shows the dI/dV intensities at the edge region are significantly larger, on average, than those in the inner bulk area" (p. 8)

**Internal evidence.** Not shown in the main text.

**Alternatives.** Cannot assess.

**Standard practice.** Profile with scatter in the main text.

**Strongest reading.** Not assessable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8
- **Would settle it:** Fig. S3(c,d).
- **Summary:** The line profile is only in the supplement.

### D-09: Lower-bias edge states

**Claim (verbatim).** "They suggest the presence of edge states at these voltages, although not as conspicuous as those observed around V = 1.42 V." (p. 8)

**Internal evidence.** Shoulders at 1.05, 1.20 and 1.31 V appear in rows 2 and 3.

**Alternatives.** Bulk-derived bands, shifted edge-molecule levels.

**Standard practice.** Maps at these biases.

**Strongest reading.** Shoulders exist in rows 2 and 3.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(d)
- **Would settle it:** Fig. S4 and Movie S1.
- **Summary:** Maps are only in the supplement and the paper itself calls the assignment not straightforward.

### D-10: TB explains data

**Claim (verbatim).** "Our spectroscopic data can be largely explained by these theoretical predictions." (p. 9)

**Internal evidence.** Recalculated DOS maxima: upper -2.20, -2.14 eV; lower -2.66, -2.60 eV; flat -2.71, -2.52 eV. Placing ES5 (-2.17) at 1.42 V gives upper peaks at 1.39 and 1.45 V (measured 1.39, 1.48) and four lower features at 0.88 (flat), 0.93, 0.99 and 1.07 V (flat). The paper assigns the shoulders at 0.99 and 1.11 V to these four together (p. 10); each lies within 0.04 V of one of them, but the assignment is not unique and the midpoint of the measured pair (1.05 V) is about 0.08 V above that of the calculated set (0.97 V). The lower shoulders of rows 2 and 3 are left unassigned, as the paper says.

**Alternatives.** Bias-dependent transmission, substrate screening, or a different t0.

**Standard practice.** One stated shift and a table of predicted and measured energies with widths.

**Strongest reading.** Two manifolds of unoccupied features, the upper matching to 0.03 V and the lower to about 0.1 V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(d), 4(a)
- **Would settle it:** One stated shift and a table of predicted and measured energies with widths.
- **Summary:** The upper bands match; the lower assignment is loose and not unique, which the paper's own wording on p. 10 largely acknowledges.

### D-11: Flat bands observed

**Claim (verbatim).** "The spectroscopic signatures of the Dirac and flat bands are confirmed using STM and TB calculations." (p. 4; Fig. 3 caption)

**Internal evidence.** The paper states that only two of four lower-manifold peaks are visible and that 1.17 V 'may' be one of them. No feature is identified as a flat band, and there is no momentum or spatial signature.

**Alternatives.** Vibronic sidebands, inhomogeneous broadening, or edge-induced features.

**Standard practice.** Compact localized-state imaging or a resolved sharp peak.

**Strongest reading.** The spectra have two groups of features compatible with the two band manifolds of the model.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 10; Fig. 3(d)
- **Would settle it:** Lower-temperature spectra or flat-band LDOS maps matched to simulation.
- **Summary:** Two groups of peaks match the Dirac manifolds; no flat band is resolved.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: D-10
- Registry changes made in this phase: none
