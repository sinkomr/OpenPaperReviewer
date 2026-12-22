# Group B: Raman mode assignment and DFT

### B-01: Thirteen Raman peaks identified

**Claim (verbatim).** "Thirteen RS peaks are identified, including the low-frequency interlayer shear mode" (Abstract)

**Internal evidence.** Fig. 2 labels 13 features. SM, LA, TA+ZA, A1g, E2g2, E2g2+LA and 2E2g2 are clear; E1g, B2g2, A1g+ZA and A1g+LA show as weak bumps in some thinner flakes but not in the 9L trace, although Table II gives 9L energies for all. At the A1g+E2g2 label (551 cm-1) no distinct peak is visible in any trace (600 dpi). The line labelled E1g+LA is a real feature of the spectra but is mislabelled (B-02).

**Literature.** Zhao et al. report multiphonon bands in WSe2 under resonance [C-005]; Zhang et al. assign second-order modes in this alloy family by frequency [C-007].

**Alternatives.** Noise or background shape for the weakest labels.

**Standard practice.** Fitted position and width for every claimed peak, and a substrate or lamp check for narrow lines (P-4, P-6).

**Strongest reading.** About twelve Raman features are visible in at least some flakes, several only marginally.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-005
- **Would settle it:** Raw spectra with fitted positions and widths for each of the 13 features.
- **Summary:** No distinct peak shows at the A1g+E2g2 label, several others are marginal and absent from the 9L trace, and one sharp line is mislabelled.

### B-02: 317 cm-1 line is E1g+LA

**Claim (verbatim).** "additional multiphonon features are identified and assigned to E1g + LA (317 cm−1 )" (p. 4; Fig. 2)

**Internal evidence.** In Fig. 2 (600 dpi) the feature is a needle at one position in the 3L-9L traces, absent in 1L and 2L, growing with thickness. Its drawn half-maximum width, about 3 cm-1 including the line stroke, is an upper bound. LA and the combination bands are tens of cm-1 wide. A sum of E1g and a finite-wavevector LA phonon should not be far narrower than the LA band.

**Literature.** Zhao et al. (the paper's Ref. [21]) show a narrow peak near 308 cm-1 in multilayer WSe2, absent in the monolayer, of uncertain origin [C-005]. Zhang et al. report two-mode behaviour for the few-layer-only B2g mode of this alloy family [C-007]. No source for an E1g+LA line of this shape was found or is cited.

**Alternatives.** Most likely a WSe2-like multilayer mode (the counterpart of the 308 cm-1 peak), although it is missing in 2L, where WSe2 shows it; or a stray instrumental or ambient line. A substrate spectrum and polarisation dependence would tell them apart.

**Standard practice.** Substrate and lamp-off spectra, change of grating position or excitation line (P-4, P-12).

**Strongest reading.** There is a narrow multilayer line near 318 cm-1 whose origin is not established.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-005; C-007
- **Would settle it:** A bare-substrate spectrum, polarised spectra, and a comparison with WSe2 flakes on the same setup.
- **Summary:** The sharp multilayer line is far narrower than any E1g+LA band should be; a WSe2-like few-layer mode is a likelier label.

### B-03: DFT agrees within 9 cm-1

**Claim (verbatim).** "Overall, good agreement is obtained, with the largest deviation of 9 cm−1 for the E22g (Γ ) mode." (SI p. 14, Table II)

**Internal evidence.** Table II "ω_calc" values equal sums of experimental values: E1g+LA 315 = 170+145; A1g+LA 392 = 247+145; E2g+LA 439 = 294+145; A1g+E2g 541 = 247+294; 2E2g 588 = 2×294. Using the table's own DFT energies (E1g 172, A1g 247, E2g 285, LA 140): 312, 387, 425, 532, 570 cm-1 against measured 317, 400, 440, 551, 586, i.e. differences of −5, −13, −15, −19, −16 cm-1. Separately, row A1g+E2g prints 541 − 551 = −1 (it is −10) and 2E2g prints −2 for 588 − 586 = +2. So the printed energies themselves give 10 cm-1, above the stated 9.

**Literature.** Not needed.

**Alternatives.** The authors may have taken combination inputs at M or K from the dispersion; no such inputs are given, and the five exact matches to measured sums, including LA = 145 rather than the tabulated 140, are not explained that way.

**Standard practice.** Calculated column computed only from calculation, with the q-point of each partner stated (P-8).

**Strongest reading.** First-order Γ energies agree within 9 cm-1. Combination energies are consistent with sums of measured fundamentals, which is a self-consistency check, not a test against DFT.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI Table II
- **Would settle it:** Recompute the column from DFT phonons at stated q-points.
- **Summary:** Five "calculated" combination energies are sums of measured energies; with DFT inputs the misses reach 19 cm-1, and one table row is wrong.

### B-04: DFT enables first- and second-order assignment

**Claim (verbatim).** "The calculated phonon dispersion enables reliable assignment of both first- and second-order Raman features" (p. 2; Summary)

**Internal evidence.** First-order Γ modes: A1g 247/247, E1g 172/170, E2g2 285/294, B2g2 348/348 (calc/exp). Second-order: see B-03 and B-02; no q-point is chosen (p. 4 states M and K are not distinguished) and no calculated column independent of experiment is given for five of the combinations.

**Literature.** Zhang et al. assigned first-order modes of Mo1−xWxSe2 by polarised Raman and second-order ones by frequency [C-007]; that prior work, more than the DFT here, supports the second-order labels.

**Alternatives.** Other pairs of branches can give the same sums because M and K are not distinguished and the branches are dense.

**Standard practice.** Polarisation-resolved or excitation-dependent spectra, or a joint density-of-states analysis (P-7).

**Strongest reading.** DFT supports the first-order assignments; second-order labels are plausible frequency-matching suggestions.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI Table II; C-007
- **Would settle it:** DFT-only combination energies with q-points, plus polarisation dependence.
- **Summary:** First-order assignments are supported; second-order ones are not tested by the calculation as tabulated.

### B-05: First-order modes agree with DFT

**Check.** Differences are 2 and 9 cm-1 (3 %). The sentence lists the DFT values as "247, 172 and 285 cm−1 for the E1g, A1g, and E22g modes", swapping the E1g and A1g labels; Fig. 1d and Table II give E1g = 172, A1g = 247. The E2g2 band is broad and, in an alloy, may contain more than one component.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; paper: SI Table II
- **Summary:** 170/294 against 172/285 cm-1.

### B-06: 348 cm-1 is B2g2

**Check.** A weak peak near 348 cm-1 is visible in the 2L and 4L traces and absent in 1L, matching the DFT value. It is not discernible in the 9L trace, although Table II lists it as a 9L measurement. Zhang et al. report a B2g mode seen only in few layers, with two-mode behaviour [C-007, abstract].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-007
- **Summary:** A weak peak at the calculated energy, absent in 1L, as symmetry predicts.

### B-07: Alloy multilayers have D6 symmetry

**Claim (verbatim).** "The monolayer retains D3h symmetry, whereas multilayer structures are described by the D6 point group." (p. 2)

**Internal evidence.** The same page states pristine few-layer crystals have D3h (odd N) or D3d (even N). Random substitution can only remove symmetry operations, so the result must be a subgroup; D6 contains a C6 rotation that neither parent group has. Neither monolayer nor multilayer of a random alloy strictly keeps the parent group; at the averaged (virtual-crystal) level both do.

**Literature.** Group theory; no source needed.

**Alternatives.** A slip for D3d or D6h.

**Standard practice.** State the averaged-lattice approximation.

**Strongest reading.** Averaged over disorder the flakes have the D3h/D3d symmetry of the parents.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2
- **Would settle it:** Correct the sentence.
- **Summary:** D6 is not a subgroup of the D3h or D3d parent groups and finite 2H stacks have no six-fold operation.

### B-08: Ordered model captures the alloy spectrum

**Claim (verbatim).** "such calculations are computationally demanding and are not expected to qualitatively alter the main features of the phonon spectrum" (p. 3)

**Internal evidence.** One ordered cell; no comparison with a disordered supercell or virtual crystal. SI Fig. S0.3 is captioned Mo0.58W0.42Se2 although only Mo0.5W0.5Se2 is described as calculated.

**Literature.** Zhang et al. report two-mode behaviour for E2g1 and the second-order modes in Mo1−xWxSe2 [C-007], so MoSe2-like and WSe2-like components are expected.

**Alternatives.** Not applicable.

**Standard practice.** At least one disordered supercell, or a statement of the limit (P-5).

**Strongest reading.** The ordered cell gives approximate energies of the main branches.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007; paper: SI Fig. S0.3
- **Would settle it:** A special-quasirandom-structure phonon calculation.
- **Summary:** An ordered x = 0.5 cell is a reasonable guide to energies but cannot represent the two-mode behaviour reported for in-plane modes.

### B-09: Resonance activates finite-q phonons

**Check.** A 2.41 eV laser near the band-nesting excitons and alloy disorder both activate finite-momentum phonons; the broad LA and TA+ZA bands are as expected. The paper does not separate resonance from disorder activation, which the sentence does not require. Zhao et al. report resonance-enhanced multiphonon bands in WSe2 [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-005
- **Summary:** Standard double-resonance and disorder activation; consistent with the strong broad LA band.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
