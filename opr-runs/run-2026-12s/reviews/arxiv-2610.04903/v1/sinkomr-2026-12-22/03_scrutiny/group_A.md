# Scrutiny, group A: Sample, characterization and data reduction

### A-01: Crystal and orientation

**Check.** Fig. 1a shows sharp sixfold Laue spots and Fig. 1b only (00l) reflections matching the calculation. This supports a c-oriented face on a single crystal. It does not say how a and b were set on the instrument, or which detector axis is c (see Methods, Topic 1).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a,b
- **Summary:** Sharp Laue spots and (00l) reflections support a single crystal of known face orientation.

### A-02: TSR from magnetization

**Check.** Fig. 1c shows an abrupt step at the marked temperature. Riberolles et al. give TSR = 310 K [C-006]. Of the references attached, [1] as read in its preprint does not discuss the reorientation [C-007]; this affects the citation only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c; C-006
- **Summary:** The M(T) step sits at the marked 308 K, consistent with 310 K in neutron work.

### A-03: In-plane field scale

**Check.** Fig. 1d: at 290 K the jump is near 7 kOe; at 310 K saturation is near 1.5-2 kOe and at 350-380 K near 0.5-1 kOe. The demagnetizing geometry of the magnetometry sample is not given, which does not affect the comparison between temperatures.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d
- **Summary:** Fig. 1d shows saturation near 7 kOe at 290 K and below 2 kOe above TSR.

### A-04: How intensity was integrated

**Claim (verbatim).** "the integrated intensity I used in the main figures was obtained by summing the background-subtracted detector intensity over the corresponding two-dimensional region" (Sec. 2, p. 3)

**Internal evidence.** A sum over one ROI is linear, so with a reference pattern R the supplement must give I_SM(H) = I_main(H) - I_main(R), since the two differ only in what is subtracted (p. 14: ROI, normalization and mask unchanged). Read values (×10^3, ±0.2):

| Scan | H (Oe) | Expected from main figure | Plotted in supplement |
|---|---|---|---|
| 345 K, ref. 2000 Oe | 0 | 17.3 - 8.6 = 8.7 | 15.2 |
| 345 K, ref. 2000 Oe | 900 | 8.7 - 8.6 = 0.1 | 6.0 |
| 310 K, ref. 1600 Oe | 0 | 9.3 - 1.75 = 7.55 | 9.2 |
| 310 K, ref. 1600 Oe | 1200 | 2.3 - 1.75 = 0.55 | 1.6 |
| 400 K, ref. 2000 Oe | 0 | 15.0 - 16.4 = -1.4 | 4.2 |

The differences exceed the reading uncertainty many times over. The reviewer then converted the embedded map images to counts with their own colour bars, applied the Table S1 sectors, converted to detector pixels (assumed 2.38e-4 Å^-1) and averaged the two sectors. Keeping only positive pixels reproduces the plotted values of Figs. 2b, 3b, 4b, SM2b and SM3b to within about 8 %; a signed sum does not for the noise-dominated points. It does not reproduce the 400 K panels (Figs. 5b, SM4b) with the Table S1 sector, so there the linearity test alone applies.

| Data set | Plotted I (×10^3) | Positive pixels only | Signed sum |
|---|---|---|---|
| Fig. 2b, 310 / 430 K | 8.0 / 5.0 | 7.5 / 4.5 | 4.4 / -1.0 |
| Fig. 3b, 50 / 2000 Oe | 17.2 / 8.6 | 17.0 / 8.3 | 14.4 / 3.3 |
| Fig. SM2b, 0 / 900 Oe | 15.2 / 6.0 | 14.7 / 5.6 | 11.0 / -0.8 |

Positive-only weighting also reproduces the plotted d in Fig. 3c and SM2c to about 50 Å. A second implementation in Phase 7 agreed to within about 1×10^3. The absolute conversion carries the assumed pixel size; the ratios between the two summing rules do not.

**Alternatives.** A different normalization between main text and supplement would rescale all points by one factor; 9.2/7.55 and 6.0/0.1 are not one factor. A different ROI is excluded by p. 14. Colour quantisation cannot produce an offset of several thousand counts that appears only when negatives are dropped.

**Standard practice.** A signed sum fluctuates about zero where there is no signal (P-14). Dropping negatives adds a positive offset set by the noise.

**Strongest reading.** The values are sums over the ROI of the positive part of the background-subtracted counts. The order of the large trends survives; the offsets, ratios and d values do not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2; Figs. 3b, 4b, 5b, SM2b, SM3b, SM4a,b
- **Would settle it:** Release the reduction script, or replot I and d from signed sums with propagated errors.
- **Summary:** The plotted integrals are not signed sums: the supplement breaks linearity and the pixels reproduce them only with negative values dropped.

## Group A summary

- Verdicts: 3 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03, A-04
- Registry changes made in this phase: none
