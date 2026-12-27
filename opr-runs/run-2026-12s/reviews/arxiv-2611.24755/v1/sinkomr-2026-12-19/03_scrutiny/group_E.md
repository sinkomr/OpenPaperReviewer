# Group E: Experimental design guidance

### E-01: RMSE falls monotonically with detector distance

**Check.** Fig. 6e-h print 0.0859, 0.0474, 0.0303, 0.0178 for 139.0, 447.4, 755.8 and 1372.6 mm: strictly decreasing across four points (the ratio of the first to last is 4.8). One simulated pattern per distance; the statement is conditioned on the stated fixed-pixel-width assumption (caption and text). The numbers of recovered spots are not given for this figure. With four points and no replicates, "monotonically" holds as an observation but says nothing on how steep or saturating the trend is.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The four printed RMSE values decrease; single realizations under a stated assumption.

### E-02: Larger distance reduces crowding because a spot subtends a fixed solid angle

**Claim (verbatim).** "To a reasonable approximation, a given diffraction spot subtends a fixed solid angle on the detector. Thus, spot crowding can be reduced by increasing the distance between sample and detector" (p. 5)

**Internal evidence.** If a spot subtended a fixed solid angle, its width in pixels and the spacing between spot centres would both grow in proportion to the distance, and the ratio of spacing to width (the measure of crowding) would not change. The reduction in Fig. 6 comes from a different assumption stated in the caption: the pixel width of the spots is held constant while the centre separation grows. That is what one expects when spot width is set by effects that are fixed in length on the detector (detector response, beam size and sample thickness projected on the detector), and not by an intrinsic angular width. The paper does not say which dominates in its instrument. [23] reports that increasing the detector distance improves the instrument's angular resolution at the cost of Q range (C-001), which supports the conclusion; it builds the resolution from beam divergence, thickness, beam size and pixel contributions, not from a fixed solid angle. The premise as written and the assumption actually used in the simulation differ.

**Strongest reading.** Crowding falls with detector distance when the spot width on the detector is dominated by fixed-length contributions, as simulated in Fig. 6 and consistent with [23]; the stated "fixed solid angle" premise would not produce it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3 p. 5, Fig. 6 caption; C-001
- **Would settle it:** measured spot widths in pixels at two detector distances on the instrument.
- **Summary:** The conclusion holds under the Fig. 6 assumption and agrees with [23]; the stated premise is the opposite assumption.

### E-03: More scans are more efficient than EBSD

**Check.** Asserted. No EBSD acquisition time, area or number of grains is given, no XRD count time is given for the experimental patterns (150 s is simulated; [23] gives 1-100 s and 30 s for its Cu-Ti study, about 33 s per point including overheads, C-001), and no analysis time per pattern is given (the RJMCMC fit is "demanding", Sec. 4.2, and [18] reports about 8 hours for a 12,000-frame data set, C-004). The absence of surface preparation is documented by the paper's own EBSD preparation procedure. Efficiency in grain count per unit time is not compared.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Sec. 4.2 p. 7; C-001, C-004
- **Would settle it:** the measured wall-clock time (acquisition and analysis) per 1000 recovered grains for XRD and for EBSD on the same material.
- **Summary:** Asserted; no timings for either method, and the analysis time is not reported.

### E-04: Smaller gauge volumes or a lower-multiplicity ring would recover smaller grains

**Check.** Plausible in principle (fewer spots per ring with a smaller volume or a lower multiplicity); not tested. All simulations of small grains use the {1 1 1} ring and the 250 µm spot, the instrument's smallest.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3 (no figure)
- **Would settle it:** the 4 µm and 3 µm cases simulated for the {2 0 0} ring or for a smaller spot.
- **Summary:** Plausible, untested.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
