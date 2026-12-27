# Group D: Battery maps

### D-01: Jelly roll reconstructed

**Check.** Fig. 8 HQNN maps show the alternating LCO and graphite windings as the Rietveld maps do.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8
- **Summary:** The winding geometry is reproduced.

### D-02: LCO and graphite errors well below 5 %

**Claim (verbatim).** "For the primary active phases (LCO and graphite), relative errors remain well below 5% across the bulk electrode layers." (Sec. 3.3)

**Internal evidence.** Inverting the colour scale of the error panels: medians are 0.04 (LCO) and 0.04-0.06 (graphite), but 44-45 % of interior pixels exceed 0.05, and 23 % (LCO) and 37 % (graphite) exceed 0.10. A Phase 7 recomputation with its own selection gave 41 % above 0.05 in eroded interiors, 18 % (LCO) and 33 % (graphite) above 0.10, and interior medians of 0.03 and 0.01.

**Literature.** No outside source needed.

**Alternatives.** 'Bulk' may mean away from edges, or the sentence may mean the typical (median) error, which is below 5 %. Pixels eroded from the layer edges still have about 40 % above 0.05.

**Standard practice.** Quoted error statistics with their pixel selection.

**Strongest reading.** Typical (median) relative error for LCO and graphite is about 2-6 %, with a large tail above 10 %.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Would settle it:** Histogram of relative errors inside a stated bulk mask.
- **Summary:** Nearly half of interior pixels exceed 5 %, many exceed 10 %.

### D-03: Errors minor and restricted to foils and interfaces

**Claim (verbatim).** "Minor, localized error increases are restricted to the narrow metallic current collector foils and layer interfaces" (Sec. 3.3)

**Internal evidence.** Al: median relative error 0.18-0.36 depending on pixel selection (0.28 over all phase pixels, 61 % above 0.2); Cu: median 0.10-0.20. These are not minor. Graphite and LCO pixels above 10 % also occur inside the layers.

**Literature.** No outside source needed.

**Alternatives.** Foil pixels are thin and suffer partial volume, which explains difficulty but not the word minor.

**Standard practice.** Error statistics by region.

**Strongest reading.** Errors are largest on the Al and Cu foils.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Would settle it:** Per-phase, per-region error statistics.
- **Summary:** Foil errors are large and interior electrode errors are also common.

### D-04: Scale-factor maps track Rietveld

**Claim (verbatim).** "the normalised scale factor maps predicted by the HQNN closely track the spatial distributions obtained via Rietveld refinement" (Sec. 3.3)

**Internal evidence.** Geometry is reproduced. Magnitudes are not for all phases: median Al value 0.18 against 0.57 (Rietveld), graphite 0.37-0.46 against 0.56-0.61, LCO about 0.07 low, Cu close.

**Literature.** Classical regression has reported close scale-factor maps on XRD-CT data [C-005].

**Alternatives.** Some offset may come from how experimental intensities and Rietveld values are normalised, which is not described.

**Standard practice.** A stated normalisation and error statistics (P-7).

**Strongest reading.** Where each phase is, and Cu and roughly LCO magnitudes, follow Rietveld; Al and graphite are strongly underestimated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 9
- **Would settle it:** Parity plots of HQNN against Rietveld scale factors per phase, with the normalisation given.
- **Summary:** Spatial pattern follows, but Al and graphite magnitudes are far too low.

### D-05: Scale-factor errors mirror weight-fraction trends

**Claim (verbatim).** "The relative error distributions for the scale factors (Figure 9, bottom row) mirror the weight fraction trends, exhibiting good agreement in the bulk active materials and slight edge deviations along the thin metallic current collector boundaries." (Sec. 3.3)

**Internal evidence.** Median relative error: Al 0.67 (65 % of pixels above 0.5), graphite 0.19, LCO 0.15, Cu 0.07. In Fig. 8 LCO and graphite were 0.03-0.04 and Cu 0.16. Cu, a metal collector, is now the best phase. Al errors are larger towards edges (median 0.68 over all phase pixels, 0.35 in eroded interiors) but are large in the interior too.

**Literature.** No outside source needed.

**Alternatives.** A global scale offset would explain part of it; the paper reports none.

**Standard practice.** Error statistics.

**Strongest reading.** Cu scale factors agree well; LCO and graphite to 15-20 %; Al does not agree.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 9, Fig. 8
- **Would settle it:** Per-phase error statistics and a check of the intensity normalisation.
- **Summary:** Al errors are large, interiors included (overall median 67 %), and trends differ from the weight-fraction maps.

## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-05
- Registry changes made in this phase: none
