# Group D: per-claim scrutiny

### D-01: Raman disorder ranking

**Claim (verbatim).** "Raman analysis showed that CDs-AA had the lowest structural disorder (AD/AG = 1.29), whereas CDs-CA exhibited the highest ratio (AD/AG = 1.52)." (Abstract; Sec. 3.2; Table 1; Conclusion)

**Internal evidence.** Table 1 gives AD/AG = 1.34 (CDs), 1.29 (AA), 1.52 (CA). Fig. 6 is vector art, so the D (blue) and G (red) curves were read from the PDF paths and fitted with pseudo-Voigt lines (largest deviation under 1 % of peak height). Line areas give D/G = 1.49 (CDs), 1.84 (AA), 1.52 (CA); over the plotted window only, 1.57, 1.95, 1.60. CDs-CA matches Table 1; CDs differs somewhat; CDs-AA differs greatly and is the highest, not the lowest. Adding D′ (the component near 1620 cm-1) to G gives 1.31, 1.71, 1.46, with CDs-AA still highest. Height ratios (1.16, 1.15, 0.98) do not give the table either. The AD and AG columns, rounded to one figure, cannot test the ratios. (The legend of Fig. 6c exchanges the D* and D′ colours.)

**Literature.** [C-010] uses an intensity ratio, not an area ratio.

**Alternatives.** The table could come from a different fit or spectrum than the one plotted. The CDs-AA data are noticeably noisier than the other two. Nothing in the paper says which fit the table reports.

**Standard practice.** Fit parameters with uncertainties, and several spots per sample (P-10).

**Strongest reading.** All three show broad D and G bands typical of disordered carbon; the plotted fits do not show CDs-AA to be the least disordered.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 6; Table 1; figures/fig6_raman.png
- **Would settle it:** The fit output (positions, widths, areas) behind Table 1, and repeat spectra.
- **Summary:** Areas of the plotted D and G curves put CDs-AA highest, not lowest.

### D-02: CDs-AA band positions in Table 1

**Check.** Read from Fig. 6b, D* is near 1178 cm-1, D″ near 1544 cm-1 and D near 1358 cm-1; Table 1 gives 1299.5, 1517.6 and 1376.8. The CDs and CDs-CA rows agree with their panels to a few cm-1. The D* gap of about 120 cm-1 is far beyond reading uncertainty (±10).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6b; Table 1
- **Would settle it:** The fit parameters for CDs-AA.
- **Summary:** The CDs-AA row does not match the CDs-AA fit plotted.

### D-03: Ratios typical in the literature

**Check.** Of the four sources, [1] reports no Raman data in the text read [C-001]; [5] reports intensity (not area) ratios for glucose dots [C-007]; [2] and [4] were read as abstracts, which give no D/G values [C-009, C-008]. Ratios of order 1 are common for carbon dots, but this citation set is not shown to establish it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-007
- **Would settle it:** Cite studies reporting area ratios at 532 nm.
- **Summary:** At least one cited source has no Raman data and another reports a different ratio.

### D-04: Extra defect bands

**Check.** Components labelled D*, D′ and D″ are used to fit broad overlapping bands; the labels follow the cited usage [C-011]. A five-line fit is not unique, so the components indicate a broad defect-rich spectrum more than separately established environments.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; C-011
- **Would settle it:** Multi-wavelength Raman and fit-stability tests.
- **Summary:** Broad spectra show disorder; separate environments rest on a non-unique fit.

### D-05: Ascorbic acid limits defect formation

**Check.** The premise, that CDs-AA has the lowest AD/AG, is contradicted by the plotted fits (D-01).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Fig. 6
- **Would settle it:** Re-fit with uncertainties on replicate spectra.
- **Summary:** Rests on a ranking the plotted data do not give.

## Group D summary

- Verdicts: 0 Supported, 1 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: splits or merges, or none: none
