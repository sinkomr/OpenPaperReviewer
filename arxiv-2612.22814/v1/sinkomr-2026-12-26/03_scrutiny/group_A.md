# Group A: Array and phase readout

### A-01: multiplexed BEC interferometry demonstrated

**Claim (verbatim).** "Here we demonstrate spatially multiplexed atom interferometry with rubidium-87 Bose–Einstein condensates interrogated by common light pulses." (Abstract)

**Internal evidence.** Figs. 2a, 4a, 5a show arrays of three and five condensates, split and recombined; Figs. 2b, 4b, 5b show simultaneous fringes at all sites.

**Literature.** Multi-condensate interferometer arrays with shared Bragg beams exist (3 × 3 BEC array [C-002]; parallel trapped double-well interferometers [C-003]), both cited by the paper. The claim states a demonstration, not priority.

**Alternatives.** Structured fringes could come from fitting a free phase per shot. The guided record, the weakest, passes a shot-shuffling null test made for this review (see E-01).

**Standard practice.** Fringes from all sites are shown (P-7).

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 4, 5
- **Summary:** Arrays of three and five condensates give simultaneous fringes under shared pulses.

### A-02: common-phase cancellation

**Claim (verbatim).** "Because the sites are read out simultaneously, their phase differences cancel fluctuations shared by all sites on a given shot." (p. 5)

**Internal evidence.** Fig. 2b: 1838 shots span the whole common-phase circle while the three fringes keep fixed offsets. The midpoint jackknife error of 3.17 mrad is far below the common-phase excursion of order 2π. Adjacent-block deviations fall with block length (Fig. 2d).

**Literature.** Established gradiometry practice; joint three-cloud fitting is shown by Rosi et al. [C-001].

**Alternatives.** Noise that is not common (detection, site-dependent optical phase) is not cancelled; the claim does not say it is.

**Standard practice.** Meets P-10 for the long record.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b, 2d; C-001
- **Summary:** Shared phase sweeps the full circle while site offsets stay fixed.

### A-03: three-site outputs resolved

**Check.** Fig. 2a shows three distinct clouds per site after recombination, well inside the 1 mm site spacing. This is what the claim needs for the three-site array.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The three momentum outputs of each of three sites are separate in Fig. 2a.

### A-04: independent five-site populations

**Claim (verbatim).** "We determine the populations in the three output classes independently for every BEC using site-specific regions of interest." (p. 10; judged for the five-site array)

**Internal evidence.** Five sites with three classes each give 15 outputs. The recombined image of Fig. 4a, taken from the PDF's embedded 232 × 150 pixel raster, shows about 11 peaks above 8 % of the largest along the cloud line, at pixel x = 33, 55, 72, 94, 111, 132, 149, 171, 187, 199 (weak) and 209, with site spacing near 38 pixels. In the split image the arms of neighbouring sites sit about 5 pixels apart, about one cloud width (3 to 4 pixels). Both suggest that the +2ħk cloud of one site and the −2ħk cloud of the next fall nearly on top of each other. Geometry allows it: with 0.5 mm spacing, outputs of neighbours coincide when each has moved 0.25 mm, which at 2ħk/m = 11.8 mm/s takes about 21 ms of flight. The time of flight is not stated.

**Literature.** Not applicable.

**Alternatives.** Some classes are nearly empty on a given shot, which would also lower the number of visible clouds; the image is one shot, heavily downsampled. The two effects cannot be separated from what is shown. The fits in Fig. 4b have small residuals (refit: 0.02 to 0.047 per site), which argues against gross mixing but not against partial cross-talk between neighbours, whose phases differ by about 1.25 rad.

**Standard practice.** An ROI overlay on an averaged image, or the flight time with a cross-talk estimate (P-6, P-13).

**Strongest reading.** Site-specific regions were used; whether they separate neighbouring outputs cannot be told.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: Fig. 4a; Methods p. 10
- **Would settle it:** Averaged five-site output image with the regions of interest drawn, the time of flight, and the estimated neighbour cross-talk.
- **Summary:** The five-site output image appears to show fewer clouds than the 15 expected; regions of interest and cross-talk are not described.

### A-05: one phase per site

**Check.** In Eq. (1) each site has one phase, so pairwise differences close identically. This guarantees consistency of the reported differences; it is not an independent test of the model, and the paper's withheld-population check is not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Closure follows from the parameterisation.

### A-06: extension to array readout

**Claim (verbatim).** "This extends differential phase estimation to the array readout." (p. 4)

**Internal evidence.** The likelihood (p. 10) marginalises a uniform common phase over all sites.

**Literature.** Stockton et al. give Bayesian differential-phase estimation for two interferometers [C-006, abstract]. Rosi et al. already fit three simultaneous interferometers jointly (an ellipse in three dimensions) and note that it generalises to N [C-001]; the paper cites Rosi for curvature but not for the joint fit.

**Alternatives.** Not applicable.

**Standard practice.** A precedent should be named where the method is introduced (P-11).

**Strongest reading.** The likelihood estimator is applied to the array; joint array fitting as such has precedent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-006; paper: p. 4
- **Would settle it:** A sentence relating the estimator to the three-cloud fit of Rosi et al.
- **Summary:** A joint three-interferometer fit already exists (Rosi 2015); the likelihood version is the narrower extension.

### A-07: quadratic Zeeman coefficient

**Check.** Recomputed from Breit–Rabi: α = −(gJ − gI)² μB² / (4 h · ΔE_hfs) with gJ = 2.00233, gI = −0.000995, μB/h = 1.39962 MHz/G and ΔE_hfs/h = 6834.68 MHz gives −287.57 Hz/G². The cited data sheet [C-008] could not be opened in this run; the constants are recalled standard values.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The value follows from the Breit–Rabi formula.

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-03, A-04
- Registry changes made in this phase: three-site and five-site detection split into A-03 and A-04
