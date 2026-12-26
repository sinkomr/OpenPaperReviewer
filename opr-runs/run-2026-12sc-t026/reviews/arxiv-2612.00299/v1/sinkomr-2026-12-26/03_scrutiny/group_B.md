# Group B: Response maps and simulation

### B-01: summed amplitude independent of position

**Check.** Fig. 3 left is flat apart from the central bright spot, wirebonds, paper shadow and edges, all identified in the text. The radial profile of collection efficiency (Fig. 4 right) agrees.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The map is flat outside identified features.

### B-02: bright spot from chromatic aberration

**Claim (verbatim).** "suggesting a chromatic aberration in one of the optical components of the specific unit used in this measurement as the likely cause." (V, p.4)

**Internal evidence.** The text cites measurements at 365, 530 and 625 nm and with other MEMS units; none is shown. Sec. II lists 625 and 810 nm LEDs, and the paper never says which wavelength produced which data set.

**Alternatives.** A local detector response feature; rejected in the text on the strength of the unshown comparisons.

**Standard practice.** Show the wavelength series (P-4).

**Strongest reading.** Cannot be judged from what is shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: II, V, Fig. 3
- **Would settle it:** Maps at the three wavelengths, and a statement of the wavelength used for each data set.
- **Summary:** The supporting wavelength and cross-unit comparisons are not shown.

### B-03: quantitative agreement of energy partition

**Claim (verbatim).** "which shows good quantitative agreement for the signal energy partition as a function of radial distance from the detector center." (IV, p.4)

**Internal evidence.** Fig. 2 data and simulation follow each other closely. Two adjustments precede the comparison: the Al transmission probability is tuned separately at each bias (90, 50, 35%) and a constant vertical shift matches the mean of the data. At 100 V the data fall earlier than the simulation between about 2 and 4 mm; bands are spreads, not uncertainties on the mean.

**Alternatives.** Agreement of a monotonic curve with one tuned probability and one offset per bias constrains the shape weakly.

**Standard practice.** Report the offsets and a residual or goodness of fit (P-2).

**Strongest reading.** With one tuned absorption value and one offset per bias, the simulation reproduces the radial shape of the channel asymmetry.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: IV, Fig. 2 and caption
- **Would settle it:** Absorption fixed at one bias and used to predict the others, with offsets reported.
- **Summary:** Shape agreement holds only after per-bias tuning and an offset.

### B-04: agreement validates the transport model

**Claim (verbatim).** "The agreement between simulation and measurement confirms that simulation-based modeling tools can serve as a reliable guide for future detector design" (V, p.4-5)

**Internal evidence.** The parameter that sets the partition changes by a factor 2.6 with bias (B-03), so the model does not predict it across operating points. The paper's explanation (different phonon spectra, Fig. 13) is a hypothesis; App. B says energy-dependent interface transmission is not in the simulation. The same text reports that imperfect-mounting losses "do not fully reproduce" the timing gradient. In Fig. 15 the simulated delay map at 50 V shows a clear central structure and the measured 50 V map is noise-like, while at 0 V the reverse holds; the paper does not discuss this.

**Alternatives.** Any mechanism that redistributes phonons between channels could be absorbed into the tuned probability.

**Standard practice.** An out-of-sample prediction (P-7).

**Strongest reading.** The simulation is a useful qualitative aid once tuned to data at each bias.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: IV, V, App. B, Figs. 2, 15
- **Would settle it:** A blind prediction for a bias or geometry not used in tuning.
- **Summary:** A model retuned at each bias, with timing maps that do not match, has no demonstrated predictive power.

### B-05: gradient flips on rotation

**Check.** The rotated-run data are not shown; if the gradient flipped as stated, an optics origin would be disfavoured. A second run with its map would let the reader check.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: V, p.5
- **Would settle it:** The two maps side by side.
- **Summary:** The rotation control is asserted but not shown.

## Group B summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
