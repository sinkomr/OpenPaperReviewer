# Group D: Experimental maps

Pixel values in this group come from digitising the embedded images of Figs. 7-9; the procedure and its reading uncertainty are in `00_extraction.md`, section 3.

### D-01: strong agreement with Rietveld

**Claim (verbatim).** "The network successfully reconstructs quantitative spatial phase maps in strong agreement with classical Rietveld refinement" (Abstract, p. 1; Secs. 3.2, 3.3)

**Internal evidence.** For every phase, the HQNN map is non-zero in exactly the pixels where the Rietveld map is non-zero. Digitised pixel by pixel outside the insets, there is no mismatch in 1,036 LSM, 6,603 YSZ, 6,111 NiO, 7,241 LCO, 8,351 graphite, 2,891 Al or 3,968 Cu pixels. The weight fractions come from a softmax (p. 3), which approaches zero without reaching it, and the scale factors from linear outputs. A very small value would still be drawn black, but the network errs by 6-10 wt% on synthetic data, so two independent analyses would disagree somewhere about where a phase is absent. The smallest HQNN value inside the LSM outline is also well above the drawing limit (4.7 wt%). So a step not described in the paper sets the zeros, and its pattern coincides with the Rietveld maps. In the battery this fixes the answer in 7,593 of 15,017 pixels (51%), where one phase remains and both maps read 100 wt%. In battery pixels with a mixture, R2 against Rietveld is 0.57 (LCO), 0.53 (graphite), 0.16 (Al) and 0.34 (Cu). For the SOFC it is 0.90 (LSM), 0.48 (YSZ) and 0.84 (NiO).

**Literature.** The released code has no step that writes these maps [C-001].

**Alternatives.** A threshold applied separately to each analysis would give similar outlines but not identical ones, and pixels just above the Rietveld cut would sometimes fall out of the HQNN map. None of about 36,000 phase pixels does. A shared mask taken from another source is possible; the paper describes only a sample mask.

**Standard practice.** Raw network output for all pixels, every mask stated, and a numerical score (P-9, P-10). The claim needs these. The reference has its own error: the battery fit has Rwp = 28.1% with one reflection each for Al and Cu (P-27).

**Strongest reading.** Given where each phase is, the network follows the main composition trends: LSM and NiO in the fuel cell, and LCO and Cu scale factors in the battery (r = 0.98 and 0.99). It has not been shown to locate phases by itself, and agreement for graphite, Al and the mixed battery pixels is moderate to poor.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7, p. 10; Fig. 8, p. 10; Fig. 9, p. 11; Eq. 2 and Sec. 2.1, pp. 3-5
- **Would settle it:** The unmasked HQNN output for every pixel in the sample, with R2 and RMSE per phase against Rietveld.
- **Summary:** Both sets of maps have identical zero pixels for every phase, which the network's output layers would not give by themselves; within them agreement ranges from good to poor.

### D-02: SOFC bulk errors

**Claim (verbatim).** "Across the vast majority of the bulk active ceramic matrix, relative errors remain minimal, typically below 5–10%" (Sec. 3.2, p. 9)

**Internal evidence.** In the bulk (deeper than 8 pixels, n = 3,844) the median relative error is 5.7% for YSZ and 4.3% for NiO, and 81% of YSZ pixels are below 10%. The wording holds.

**Literature.** None needed.

**Alternatives.** The bulk is nearly uniform, so a small relative error is a weak test. Rietveld gives YSZ 42.7 +/- 2.4 wt% (SD) there. A single constant equal to that mean would have a median error of about 2.8%, half that of the network, whose RMSE is 3.2 wt%, with an offset of +2.2 wt%.

**Standard practice.** A comparison with a constant would show what the number means; it is not needed for the claim as written.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7, p. 10
- **Summary:** Median bulk errors are 4-6%, as stated, though a constant value would do better in this uniform region.

### D-03: the three SOFC regions are resolved

**Claim (verbatim).** "The predicted weight fraction maps successfully resolved the distinct spatial domains of the various SOFC regions, clearly differentiating the NiO-YSZ anode support matrix, the dense YSZ electrolyte region, and the thin LSM-containing cathode layer." (Sec. 3.2, pp. 8-9)

**Internal evidence.** The anode support and the cathode layer are visible. The electrolyte is not clearly so. In the Rietveld YSZ map a brighter ring runs just inside the edge, and the inset shows it as an orange band. In the HQNN map that ring is almost gone. Averaged 2-3 pixels in from the edge, YSZ is 52.0 wt% in Rietveld against 42.7 in the bulk, a rise of 9.3; the HQNN gives 44.3 against 44.8, no rise. In LSM-free ring pixels (n = 390) the rise is 8.4 wt% in Rietveld and 3.1 in the HQNN.

**Literature.** The cell's source paper gives the electrolyte a thickness of about 5 um [C-008], a quarter of the 20 um pixel, so only a weak rise is expected and the reference shows one.

**Alternatives.** Shot noise and the 64-bin compression could both flatten a 9 wt% feature. Neither is tested.

**Standard practice.** A radial profile with uncertainties for both methods (P-18).

**Strongest reading.** The HQNN map separates the anode support from the cathode layer. It largely loses the electrolyte ring that Rietveld shows.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7, YSZ column and insets, p. 10
- **Would settle it:** Radial YSZ profiles from both methods before any masking.
- **Summary:** The YSZ-rich electrolyte ring in the Rietveld map is mostly missing from the HQNN map.

### D-04: the LSM cathode layer is captured

**Claim (verbatim).** "the fine, high-concentration LSM cathode layer deposited along the outer perimeter (highlighted by the enlarged circular insets) is clearly captured by the HQNN" (Sec. 3.2, p. 9)

**Internal evidence.** Within the layer the HQNN follows the LSM concentration around the ring: r = 0.95, R2 = 0.90, RMSE 6.9 wt% over 1,036 pixels, with a median relative error of 12%. That is real agreement. The outline of the layer is identical to the Rietveld one, so its position and thinness are not independent evidence (D-01).

**Literature.** None needed.

**Alternatives.** Any false LSM signal in the anode would not be visible, because those pixels are zero in both maps.

**Standard practice.** The unmasked LSM output (P-9).

**Strongest reading.** LSM content within the known cathode layer is recovered to about 7 wt%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7, LSM column, p. 10
- **Would settle it:** The LSM output of the network inside the anode support.
- **Summary:** LSM content within the layer is recovered well, but the layer outline is the same as in the Rietveld map.

### D-05: electrodes separated without overlap

**Claim (verbatim).** "showing distinct boundary isolation between the LCO-coated cathode layers and adjacent graphite anode sheets without spatial overlap" (Sec. 3.3, p. 9)

**Internal evidence.** LCO and graphite are both non-zero in 1,492 of the 15,017 readable pixels, about 10%, in the Rietveld and the HQNN maps alike. The share is the same, about 10%, in the small circle that the inset magnifies. So the layers do overlap at this pixel size, as expected at 20 um. Where they do not overlap, the boundary is the same in both maps to the pixel, for the reason given in D-01.

**Literature.** None needed.

**Alternatives.** Partial-volume averaging in boundary pixels explains the overlap and is not a fault of the network.

**Standard practice.** Boundary sharpness taken from unmasked output (P-9).

**Strongest reading.** In masked maps the two electrodes are distinct layers with mixed pixels between them. The separation is not evidence about the network.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8, LCO and graphite columns, p. 10
- **Would settle it:** The unmasked LCO and graphite outputs across one winding.
- **Summary:** Both maps show LCO and graphite together in about 10% of pixels, and the boundaries are not independent of Rietveld.

### D-06: battery active-phase errors

**Claim (verbatim).** "For the primary active phases (LCO and graphite), relative errors remain well below 5% across the bulk electrode layers." (Sec. 3.3, p. 9)

**Internal evidence.** The error is zero wherever a pixel holds one phase, because both maps read 100 wt% there. In pixels with two or more phases, which are 60% of the LCO pixels and 54% of the graphite pixels, the median relative error is 9% for LCO and 21% for graphite. Only 26% and 11% of these pixels are below 5%. Over all pixels, 45% of LCO and 49% of graphite exceed 5%.

**Literature.** None needed.

**Alternatives.** If "bulk electrode layers" means only one-phase pixels, the sentence is true but carries no information, since the value there does not depend on the network output.

**Standard practice.** Error statistics for pixels where the network has a choice.

**Strongest reading.** Errors are below 5% only where a single phase is left. Elsewhere they are typically 9% (LCO) and 21% (graphite).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8, bottom row, p. 10
- **Would settle it:** Error distributions split by the number of phases per pixel.
- **Summary:** Below 5% holds only in one-phase pixels fixed at 100 wt%; mixed pixels have median errors of 9% and 21%.

### D-07: battery scale-factor errors

**Claim (verbatim).** "exhibiting good agreement in the bulk active materials and slight edge deviations along the thin metallic current collector boundaries" (Sec. 3.3, p. 11)

**Internal evidence.** The Al error map is bright orange along most of the foil, not only at its edges. The median relative error is 67%, 65% of the Al pixels are off by more than half, and the mean scale factor is 0.30 in the HQNN map against 0.57 in Rietveld. Graphite in pixels shared with Cu has a median error of 51% (mean 0.32 against 0.55). In pure electrode pixels the HQNN is low by about 15% for both graphite and LCO. Only Cu, at 7%, fits the description.

**Literature.** None needed.

**Alternatives.** Al 111 falls at 4.14 degrees, one 0.046 degree bin from LCO 006 (4.10) and two from LCO 101 (4.03). After max-pooling to 64 bins these reflections share or adjoin bins, which could explain a poor Al result. Training balance is another candidate: the released configuration selects Al with probability 0.12 against 0.29 for each other phase [C-001], although p. 4 says the probabilities were the same. The failure on graphite and Al also appears in the synthetic test (C-02).

**Standard practice.** Bias and spread per phase.

**Strongest reading.** Cu scale factors agree well and LCO follows the pattern with a 15% deficit. Graphite is poor beside Cu, and Al is about half the reference.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 9, bottom row, p. 11; C-001
- **Would settle it:** Per-phase bias and RMSE, and a repeat with a finer window around 4.0-4.2 degrees.
- **Summary:** Al scale factors average about half the Rietveld values along the foil, and graphite beside Cu is off by about 50%.

### D-08: battery scale-factor maps

**Claim (verbatim).** "the normalised scale factor maps predicted by the HQNN closely track the spatial distributions obtained via Rietveld refinement" (Sec. 3.3, pp. 10-11)

**Internal evidence.** Correlations within the phase outlines are 0.98 (LCO), 0.99 (Cu), 0.81 (graphite) and 0.75 (Al); R2 is 0.80, 0.96, 0.23 and -2.6. The outlines are again identical (D-01).

**Literature.** None needed.

**Alternatives.** The pattern maximum is given to the scale-factor head (p. 3), and part of the LCO and Cu agreement may come from it, since those phases hold the strongest peaks. No test separates the two.

**Standard practice.** Scores per phase, and a run with the maximum alone (P-6).

**Strongest reading.** LCO and Cu distributions are tracked closely. Graphite and Al are not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 9, p. 11
- **Would settle it:** Scale factors predicted from the pattern maximum alone, compared with the full model.
- **Summary:** LCO and Cu are tracked closely (r at least 0.98), graphite and Al are not (R2 of 0.23 and -2.6).

## Group D summary

- Verdicts: 1 Supported, 5 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03
- Registry changes made in this phase: none
