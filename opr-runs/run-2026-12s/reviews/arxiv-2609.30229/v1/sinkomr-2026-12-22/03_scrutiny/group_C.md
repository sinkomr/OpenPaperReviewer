# Group C: X-ray diffraction

### C-01: Lattice mismatch

**Check.** (3.9051 - 3.9258)/3.9258 = -0.53%; (5.5226 - 5.5281)/5.5281 = -0.10%. Both recompute. The symbol apc is wrong for 5.5281 Å, which is the hexagonal a (about sqrt2 times a pseudocubic constant); this is a labelling slip.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III, p. 5; C-001
- **Summary:** Both mismatch values recompute from the constants.

### C-02: Fringes and interface abruptness

**Claim (verbatim).** "Symmetric Laue fringes indicate a well-defined film thickness, indicative of an abrupt interface between film and substrate" (Fig. 2a caption)

**Internal evidence.** Fig. 2a shows fringes on both sides. A fringe spacing of 0.35 ± 0.02 deg gives t = 1.5406 / (0.0061 rad x cos 11.3 deg) = 26 ± 2 nm, consistent with 28 nm.

**Literature.** Ref 35 is the 1913 discovery of X-ray diffraction and is not a source for thickness fringes (title only).

**Alternatives.** Fringes need a coherent crystalline slab with two reasonably flat boundaries; a chemically intermixed layer of one or two cells at the substrate would not remove them. The paper's own EDX reports intermixing.

**Standard practice.** Thickness from fringes is standard; chemical abruptness needs a composition-sensitive probe (P-5).

**Strongest reading.** The (001) film has a uniform, well-defined thickness of about 26-28 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a; Summary, p. 7
- **Would settle it:** A quantified EDX or EELS profile across the interface.
- **Summary:** Fringes show uniform thickness, not chemical abruptness.

### C-03: (001) film coherently strained

**Claim (verbatim).** "The RSM results confirm that the film is fully strained to the substrate." (Fig. 2b caption (001); Sec. III; Abstract)

**Internal evidence.** In Fig. 2b the film rod sits at the substrate Qx. Read from the colour-mapped pixels, film and substrate Qx differ by at most 0.0001 1/A; full relaxation would move the film by 0.252 x 0.0053 = 0.0013 1/A. Film Qz = 0.761 against 0.7683 for the substrate gives c = 3.94 Å, matching the text. The plotted Qx (0.252 1/A) is about 1.5% below 1/aSTO = 0.256 1/A, perhaps an uncorrected tilt offset; it moves both peaks together.

**Literature.** Coherent growth at 0.5% mismatch and 28 nm is unremarkable.

**Alternatives.** Partial relaxation above about a tenth of the mismatch would be visible; nothing else explains the alignment.

**Standard practice.** An asymmetric RSM is the standard test (P-13).

**Strongest reading.** Coherent to within about 0.05% in plane.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** Film and substrate share Qx within a small fraction of the mismatch.

### C-04: (111) film coherently strained

**Claim (verbatim).** "An RSM around the 201 substrate peak confirms that the film is coherently strained to the substrate." (Sec. III, p. 6; Fig. 2e (111))

**Internal evidence.** Fig. 2e has no sharp film spot, but intensity along the rod has a broad maximum near Qz = 0.584 1/A, at the substrate Qx within about 0.00003 1/A. Full relaxation would shift it by 0.209 x 0.0010 = 0.0002 1/A, about 1.5 times the rod width (about 0.00013 1/A).

**Literature.** Expected at 0.1% mismatch and about 10 nm of ordered film.

**Alternatives.** A relaxed component would appear as a slightly offset shoulder; none is seen. The margin is much smaller than for (001).

**Standard practice.** RSM resolution should be compared with the mismatch being tested (P-13).

**Strongest reading.** The ordered part of the (111) film is coherent to within the map's resolution.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e
- **Summary:** Film intensity lies on the substrate rod; the discriminating margin is modest.

### C-05: (001) rocking-curve widths

**Claim (verbatim).** "The full width at half maximum (FWHM) for both the film (about 20 arcsec) and substrate (about 18 arcsec)" (Sec. III, p. 6; Fig. 2c)

**Internal evidence.** Fig. 2c prints 0.0055 deg (20 arcsec, film) and 0.0050 deg (18 arcsec, substrate), matching the text. The plotted curves do not have these widths. At half maximum, after removing the drawn line width, they measure about 0.013 deg (film) and 0.014 deg (substrate), ±0.004 deg, about 2.5 times the labels. Axis scale was checked: 002 peaks sit where Cu K-alpha1 predicts (23.24 deg substrate, 23.00 deg film). Both curves are split at the top.

**Literature.** Not applicable.

**Alternatives.** The labels may be widths of one lobe from a multi-peak fit; the paper does not say how FWHM was obtained.

**Standard practice.** State the FWHM definition and fit (P-2, P-9).

**Strongest reading.** Film and substrate rocking curves are similar in width, roughly 40-70 arcsec as plotted.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Would settle it:** The raw rocking curves and the fitting procedure.
- **Summary:** Plotted curves are about 2.5 times wider than the printed FWHM.

### C-06: (111) rocking-curve widths

**Claim (verbatim).** "The FWHM for both the film (about 64 arcsec) and substrate (about 76 arcsec) are comparable." (Sec. III, p. 6; Fig. 2f (quantity part))

**Internal evidence.** Fig. 2f prints 0.0178 deg (64 arcsec) and 0.0210 deg (76 arcsec). The plotted double-topped curves measure about 0.040-0.048 deg (film) and 0.047-0.055 deg (substrate) at half maximum, about 2.2-2.5 times the labels, i.e. roughly 160 and 180 arcsec.

**Literature.** Not applicable.

**Alternatives.** As for C-05, the labels may describe one lobe of each split peak (lobes are about 0.01-0.02 deg wide).

**Standard practice.** State the FWHM definition (P-2, P-9).

**Strongest reading.** Film and substrate widths are similar (ratio about 0.9), near 160-180 arcsec.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f
- **Would settle it:** The raw rocking curves and the fitting procedure.
- **Summary:** Plotted curves are much wider than the printed FWHM.

### C-07: Rocking curves comparable to substrate

**Claim (verbatim).** "X-ray diffraction and reciprocal space mapping demonstrate that the films are coherently strained to the SrTiO3 substrates with sharp rocking curves comparable to the substrates" (Abstract (rocking-curve part); Sec. III)

**Internal evidence.** Measured on the plotted curves, film/substrate width ratios are about 0.9 for both orientations, as for the printed labels (1.1 and 0.85). The comparison holds whichever definition is used.

**Literature.** Not needed: internal comparison.

**Alternatives.** Different optics between film and substrate scans would bias the comparison; nothing suggests this.

**Standard practice.** Substrate as internal reference is good practice (P-4).

**Strongest reading.** The film peaks have about the same rocking width as the substrate peaks.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c,f
- **Summary:** Film and substrate widths are similar in both plots.

### C-08: Rocking width as evidence of high structural perfection

**Claim (verbatim).** "sharp rocking curves comparable to the substrates, indicating high structural perfection" (Abstract (inference part); Sec. III.; Summary)

**Internal evidence.** The rocking curve measures the spread of lattice-plane tilts of the diffracting part of a film. A coherent film copies the substrate's mosaic, so equal widths follow from C-03 and C-04. For (111), STEM shows a disordered, Ta-rich upper part (Fig. 3c); it does not diffract into the film peak, so the width says nothing about it. The broad (111) 222 peak (about 0.8 deg in 2theta, Scherrer size about 13 nm) agrees with an ordered thickness below 17 nm.

**Literature.** The paper cites no work for this inference.

**Alternatives.** Point defects, cation off-stoichiometry, antiphase boundaries and rhombohedral twins can coexist with a narrow rocking curve; no composition measurement excludes them in the main text.

**Standard practice.** Quality claims normally add a stoichiometry measurement (P-10).

**Strongest reading.** The crystalline part of each film has low out-of-plane mosaicity, inherited from the substrate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,f; Fig. 3c
- **Would settle it:** Quantitative Ag:Ta composition (RBS, ICP or calibrated EDX) and defect imaging over several regions.
- **Summary:** Narrow rocking curves show low mosaic tilt of the ordered part, not overall perfection.

### C-09: (001) out-of-plane constant

**Check.** Consistent with the RSM (c = 3.943 Å) and the 001 peak at 22.50 ± 0.05 deg (c = 3.95 ± 0.01 Å). The full scan used for Nelson-Riley (Fig. S4) was not available and no uncertainty is given (P-3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b
- **Summary:** Agrees with two independent readings of the figures; no uncertainty quoted.

### C-10: Comparison with the PLD film

**Check.** Ref 26 reports AgTaO3 films on SrTiO3 and calls them high quality, but the abstract gives no lattice constant, thickness or method detail [C-008]; the full text was not reached. A 0.008 Å difference is also meaningless without uncertainties on both values.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-008
- **Would settle it:** The value and uncertainty in ref 26.
- **Summary:** The 3.935 Å value could not be checked.

### C-11: Analogy with KTaO3 expansion

**Claim (verbatim).** "A comparable discrepancy has recently been reported between the measured and expected lattice parameters for KTaO3 films grown on SrTiO3, where lattice expansion was attributed to the emergence of a ferroelectric state." (Sec. III, p. 6)

**Internal evidence.** The paper gives no expected out-of-plane constant for a coherently strained AgTaO3 film. Estimate with c = a0 (1 + r x 0.0053), where r = 2c12/c11 = -2 s12/(s11+s12): r = 0.27-0.48 (KTaO3 compliances tabulated in ref 29's supplement) gives 3.931-3.936 Å; r = 0.86 (Poisson ratio 0.3) gives 3.944 Å. So the excess over elastic expectation is between zero and about 0.012 Å (0.3%).

**Literature.** Ref 29 reports 4.063 ± 0.005 Å measured against 4.028 Å calculated for KTaO3, an excess of 0.035 Å (0.9%), attributed to ferroelectricity [C-009]. KTaO3 is under -2.1% strain, AgTaO3 under -0.5%.

**Alternatives.** Ordinary elasticity, Ag or oxygen off-stoichiometry, or an error of a few thousandths of an ångström would each explain the AgTaO3 value; none is excluded.

**Standard practice.** Compare with an elastically strained expectation before invoking new physics (P-12).

**Strongest reading.** The AgTaO3 value may be slightly larger than simple strain predicts; the size of any excess depends on unmeasured elastic constants.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 6; C-009
- **Would settle it:** A computed or measured Poisson ratio for AgTaO3 plus composition of the film.
- **Summary:** No expected value is given, and any excess is at most a third of the KTaO3 one.

### C-12: (111) spacing

**Check.** The 222 peak at 2theta = 84.73 deg gives d222 = 1.143 Å, so d111 = 2.286 Å; c/6 = 13.7159/6 = 2.286 Å [C-001]. A pseudocubic cube of 3.926 Å would give 2.267 Å, so the measurement favours the polar (elongated) axis along the growth direction for the diffracting variant.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d; C-001
- **Summary:** Recomputed spacing matches bulk c/6.

### C-13: Why they agree

**Check.** A 0.1% in-plane strain changes the out-of-plane spacing by about 0.1% or less (about 0.002 Å), so a near-bulk value is expected.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 7
- **Summary:** Elementary elasticity.

### C-14: Index of the (111) RSM reflection

**Claim (verbatim).** "(b) RSM around the 201 substrate reflection." (Fig. 2 caption (panel e); Fig. 2e label)

**Internal evidence.** In Fig. 2e the substrate peak is at Qx = 0.209, Qz = 0.592 1/A, so |Q| = 0.627 1/A = sqrt(6)/a with a = 3.905 Å. That is a {211} reflection (Qz = 4/(sqrt3 a) = 0.591, Qx = sqrt(2/3)/a = 0.209). A cubic 201 would have |Q| = sqrt5/a = 0.573 with Qz = 0.444.

**Literature.** Not applicable.

**Alternatives.** A non-standard indexing convention could be meant; none is stated.

**Standard practice.** Index reflections in a stated cell (P-9).

**Strongest reading.** The map is of a {211}-type asymmetric reflection.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 2e
- **Would settle it:** State the cell used, or relabel as 211.
- **Summary:** Plotted coordinates correspond to 211, not 201.

## Group C summary

- Verdicts: 7 Supported, 2 Partially Supported, 1 Unsupported, 3 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-07, C-09
- Registry changes made in this phase: none
