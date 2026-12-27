# Phase 3: Group C: Intra-unit-cell conductance maps and spectra

### C-01: Modulation: maxima near O sites, suppression near Cu sites

**Claim (verbatim).** "the zero-bias conductance exhibits a pronounced intra-unit-cell modulation, with enhanced intensity near the O sites and a substantially suppressed response near the Cu sites." (pp. 3-4, Fig. 2(a-c))

**Internal evidence.** Fig. 2(b) is a clear map with bright blobs on a square lattice of period a0 = 3.83 Å, at the positions labelled O in the overlay. Along path A (Fig. 2c) the O-site maxima are about 6.9, 7.9, 5.6 and 9.9 nS and the Cu-site values 1.9 to 2.6 nS (my reading of the plot): a contrast of about 3 to 4. Along path B the maxima fall on the O sites of the vertical bonds (about 4.3 to 6.4 nS). The window is about 1.4 nm square (scale bar 2 Å), roughly 3 to 4 cells. The setpoint is 30 mV/85 nA only; no second setpoint or tip.

**Literature.** The concurrent study [C-003] (supplement, Fig. S11) reports the same pattern on Bi2212: signal maximal above O sites between nearest-neighbour Cu atoms and nearly zero above diagonal lines. It was opened in full and is by a different group. [C-002] predicted it.

**Alternatives.** (i) Setpoint effect: with feedback closed at 30 mV the tip height follows the integrated density of states from 0 to 30 mV, which differs between Cu and O sites; g0 ∝ 1/R_N² in the paper's own model, so a height change of a few percent in R_N changes g0 by roughly twice that. The paper does not test another setpoint (P-27, P-51). The factor of 3 to 4 contrast needs an R_N variation of about 1.7 to 2 between sites if it were only a setpoint effect; the paper does not give the topographic corrugation at the setpoint, which would show how large the height variation is. (ii) Quasiparticle contribution varying with the LDOS: the calculation (Fig. 4a) puts the LDOS highest above Cu, which would raise, not lower, the Cu values. (iii) Tip asymmetry: not excluded; the difference between paths A and B (about 7.6 against 5.5 nS mean at O sites) suggests some anisotropy.

**Standard practice.** Maps at a second setpoint and a second tip, with a normalised quantity such as g0 divided by (1/R_N)² or g0 against the simultaneously recorded conductance at the setpoint (P-27, P-37, P-51). Not done.

**Strongest reading.** In a window of about three unit cells, at one setpoint and with one tip, g0 recurs with the period of the lattice, maximal at positions the overlay marks as O and minimal at those marked as Cu, with a contrast of about 3 to 4.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b,c)

### C-02: Observed over multiple unit cells, systematic

**Claim (verbatim).** "This spatial correspondence is observed over multiple unit cells, demonstrating a systematic dependence of the local zero-bias tunneling response on the atomic positions within the CuO2 lattice." (p. 4)

**Internal evidence.** The pattern is shown in one region of about 1.4 nm square (about 3 to 4 cells) on one crystal with one setup. Equivalent O sites in Fig. 2(c) give 5.6 to 9.9 nS (a factor of 1.8) and path B gives lower values (4.3 to 6.4 nS), where a tetragonal model gives equal values. 'Systematic' is not quantified by a Fourier transform, a correlation with the lattice or counting of sites.

**Literature.** [C-003] reports the same sub-unit-cell pattern from another group's setup, which supports reproducibility between laboratories, though through a single supplementary figure.

**Alternatives.** A tip-apex asymmetry or a chance alignment over a small window could give maxima near O sites on a few cells; a larger map would show it. The amplitude differences could come from tip shape.

**Standard practice.** A reproducibility statement normally rests on more cells, more tips or areas and a stated yield (P-37 to P-39). None is given.

**Strongest reading.** The modulation at the lattice period is seen in about three cells of one region, with substantial amplitude variation between equivalent sites.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c), Fig. 3(d,g)
- **Would settle it:** Larger-field maps (tens of cells) with a lattice-periodicity analysis, and repeat maps with a second tip and area.

### C-03: Much weaker response along the diagonals

**Claim (verbatim).** "In contrast to the pronounced modulation along the Cu–O bond directions, the corresponding conductance profiles in Fig. 2(d) exhibit a much weaker response, without the prominent maxima observed near the O sites along paths A and B." (p. 4, Fig. 2(d))

**Internal evidence.** Fig. 2(d): profiles C and D run between about 0.8 and 4.7 nS with irregular wiggles of about 1 nS and no clear periodicity; the diagonal mean is about 2.5 nS, close to the Cu-site level of A (about 2 nS). Lines C and D are drawn through Cu sites and plaquette centres; both start from the same region so they are not independent of A and B beyond being separate line cuts of the same map.

**Literature.** [C-003] reports the same near-vanishing along lines joining next-nearest-neighbour Cu sites; [C-002] predicts exact cancellation there.

**Alternatives.** A floor (see A-04) and noise of about ±1 nS limit how far 'vanishes' can be said. A tip with a lowered symmetry would also leave a finite value. The statement 'much weaker' does not claim zero.

**Standard practice.** Line profiles and map agree; a Fourier transform or symmetry-averaged map would be a stronger display (P-11).

**Strongest reading.** Along the diagonals the profile is flat to within about ±1 nS around 2.5 nS, without lattice-periodic maxima.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d)

### C-04: Finite diagonal conductance attributed to a quasiparticle background

**Claim (verbatim).** "The conductance along these diagonal directions remains finite, which may be attributed to a residual quasiparticle tunneling background." (p. 4)

**Internal evidence.** The finite value is shown (Fig. 2d). The attribution is not tested: the paper offers no spectrum on the diagonal showing the floor without a peak, no temperature dependence and no measurement with a normal or non-superconducting tip.

**Literature.** [C-003] makes the same attribution ('may originate from other tunneling processes, considering that there are residual single-particle states near the nodes') and shows a non-zero floor along the O-O line with the peak on top. Neither source tests it by a separate measurement.

**Alternatives.** (i) Residual Josephson signal from a tip that is not mirror-symmetric, which [C-002] notes would lift the cancellation. (ii) Noise. (iii) The quasiparticle floor proposed. The paper cannot tell (i) from (iii).

**Standard practice.** Separating a floor from a residual Josephson term needs the temperature or field dependence (P-6, P-50).

**Strongest reading.** g0 is finite on the diagonals at a level about equal to the Cu-site value; a quasiparticle floor is a plausible but untested explanation.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d)
- **Would settle it:** Temperature dependence at a diagonal position, or a spectrum showing no zero-bias peak there.

### C-05: Zero-bias peak at selected O sites, suppressed at Cu sites

**Claim (verbatim).** "a pronounced zero-bias conductance peak is observed at the selected O sites, whereas the corresponding feature is strongly suppressed at the Cu sites." (p. 4, Fig. 3(a,b))

**Internal evidence.** In Fig. 3(a) the zero-bias value at O-2 is about 1.9 (a.u.) against a floor of about 0.4 to 0.8 at ±0.3 mV, a clear peak. O-3 is about 1.4, O-1 about 1.0 and O-4 about 0.9 (my reading): small bumps. In Fig. 3(b) the four Cu spectra are flat near 0.4 to 0.8. The insets (±2 mV) show nothing at this scale. The sites are 'selected' and no rule for selection is given. The vertical unit is arbitrary here, while Fig. 2 is in nS (P-9).

**Literature.** No outside source needed.

**Alternatives.** Selection of the best O sites would exaggerate the contrast (P-7); the maps in Fig. 2 give the unselected contrast.

**Standard practice.** Show all sites in a map or state the selection rule, and give the spread (P-21, P-22).

**Strongest reading.** Spectra at O sites carry a zero-bias peak of varying size, clear at one site and small at the others; Cu-site spectra show none. The map in Fig. 2 supports the contrast at the unselected level.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a,b)
- **Would settle it:** Spectra averaged over all O and all Cu sites in the map, with the spread.

### C-06: Line scan along A: maxima coincide with O sites

**Check.** Fig. 3(d) shows maxima aligned with the O labels (about 10 nS at the top, 5 to 7 nS at the others, scale 2.5 to 10 nS) and minima at Cu. The scan is the same path A as Fig. 2(c), so it repeats the same measurement in a different display and counts as one result (P-19).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-07: Path B: reproducible across lattice periods

**Check.** Fig. 3(f,g) shows maxima at the four O labels with a peak size of about 6 to 8 nS, lower than path A and noisier. Path B is another line in the same map taken with the same tip, so this shows the modulation repeats across lattice periods inside one window but not across tips or areas. See C-02 for the broader point.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(g)
- **Would settle it:** Path B (4 O sites, weaker, noisier) repeats the contrast within the same window; this is repeatability inside one map, not independent reproduction.

### C-08: Assignment of Cu and O positions

**Claim (verbatim).** "The assigned Cu and O positions in the underlying CuO2 plane are superimposed on both images to establish the correspondence between the local tunneling response and the crystallographic lattice." (p. 3, Fig. 2(a,b))

**Internal evidence.** The topography shows the BiO surface; the CuO2 bilayer lies beneath (p. 2). The paper does not say which topographic feature is taken as which atom, or why the Cu sites sit where drawn (the O positions follow geometrically from the Cu lattice). Every site-resolved claim (C-01, C-05, C-06, D-07, E-01) depends on this. In Fig. 2(a) the Cu symbols sit on bright topographic maxima.

**Literature.** [C-003] (supplement) states that in the Bi2212 topography 'the visualized atoms are Bi, which reside right above the Cu atoms in the CuO2 plane underneath', which matches the overlay used here. That is outside support from an independent group, by one statement.

**Alternatives.** A shift of the overlay by half a lattice vector (maxima assigned to the plaquette centre or to O) would change the reading of the map; the d-wave prediction (Cu minimum, O maximum, diagonal zero) is a strong internal check on the assignment, but using the prediction to fix the registry makes it partly circular.

**Standard practice.** A careful STM paper states the registry rule and cites the structure (P-26, P-53). Not done.

**Strongest reading.** The overlay is consistent with the Bi-above-Cu registry reported in an independent study; the paper itself gives no registry rule.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a,b), p. 3; C-003
- **Would settle it:** State the rule used (topographic maxima taken as Bi sitting above Cu) with a structural reference, and show it on an image large enough to show the lattice orientation relative to the Bi-O rows.

## Group C summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-08
- Registry changes made in this phase: none
