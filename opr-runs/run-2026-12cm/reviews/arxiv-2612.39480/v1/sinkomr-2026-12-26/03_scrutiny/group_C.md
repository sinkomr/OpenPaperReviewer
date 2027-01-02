# Group C: Raman and ODMR

### C-01: 1332 cm-1 ratio falls

**Claim (verbatim).** "The area-normalized intensity of the characteristic 1332 cm−1 Raman feature decreased systematically with increasing neutron fluence." (§3.3, p.12; Abstract)

**Internal evidence.** Fig. 9c falls from about 3.5e-3 to 0.5e-3 across the four AIF fluences. Fig. 9a shows that the broad background grows while the peak height stays similar, and the text says so.

**Literature.** None needed.

**Alternatives.** The fall is mostly the growing background in the denominator, as the paper states.

**Standard practice.** Integration limits and replicate spectra are not given (P-8).

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 9
- **Summary:** Trend is visible and its interpretation is correctly limited by the paper.

### C-02: No Raman shift or broadening

**Check.** Fig. 9a spans 200–3500 cm-1, too wide to judge shifts of a few cm-1; no widths, positions or resolution are given.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 9a
- **Would settle it:** A table of peak position and width per sample with the instrument resolution.
- **Summary:** No data are shown at a resolution that could test it.

### C-03: H2 contribution possible

**Check.** 2600 cm-1 from 785 nm is 1e7/(12739 − 2600) = 986 nm, matching the H2 line quoted from Wang et al. (abstract) [C-014]. The band is far broader than a second-order phonon feature and unresolved, as the text says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A hedged statement consistent with the wavelength arithmetic.

### C-04: 1800 cm-1 band

**Check.** Khomich et al. report a line near 1800 cm-1 appearing on annealing neutron-irradiated diamond from 450 °C [C-013].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited work reports this band.

### C-05: ODMR contrast decrease

**Claim (verbatim).** "ODMR contrast decreased approximately linearly from 4.62% to 3.45% across the AIF fluence range" (Abstract; §3.4, p.13)

**Internal evidence.** A linear fit to 4.62, 4.45, 4.04, 3.45 at 0.1, 1, 5, 10 ×1e16 gives R² = 0.996. The 1e15 trace is much noisier than the others (noise of a few tenths of a percent against a 0.17-point first step), and taking minima of a noisy trace biases contrast upward. No uncertainties are given.

**Literature.** Contrast and linewidth depend on optical and microwave power [C-011].

**Alternatives.** NV0 or other background light lowers contrast; the paper names this.

**Standard practice.** Line-shape fits with errors, not minima (P-25).

**Strongest reading.** Contrast falls by about one point from the lowest to the highest AIF fluence, roughly linearly.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 10
- **Summary:** The fall of about one point is visible; its exact form has no error bars.

### C-06: Splitting from residual field

**Check.** The dips in Fig. 10a are separated by roughly 8 MHz, which would need a field component of about 0.15 mT, several times Earth's field. Mittiga et al. show that local electric fields from charges produce zero-field splitting in NV ensembles in nitrogen-containing diamond [C-009]. The paper does not test either.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 10a; C-009
- **Would settle it:** Null the field with coils and see whether the splitting remains.
- **Summary:** No field measurement; local charges are the established usual cause.

### C-07: Why contrast falls

**Check.** A larger number of emitters does not by itself change contrast. NV- at or below a few ppm is small against up to 200 ppm P1, so NV–NV dipolar effects are a weak candidate; Jensen et al. discuss NV–P1 interaction [C-011]. Charge-state change (NV0 fraction, acceptor defects) and optical pumping under absorption are untested alternatives.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.4; Table 2
- **Would settle it:** NV0/NV- ratio from the spectra and contrast versus laser power per sample.
- **Summary:** The offered mechanism is untested and population size alone does not lower contrast.

### C-08: 13C side features

**Check.** Simanovskaia et al. assign side resonances separated by about 130 MHz to nearest-neighbour 13C [C-010]; features of that spacing appear in Fig. 10a.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the established 13C hyperfine feature.

## Group C summary

- Verdicts: 5 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
