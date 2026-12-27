# Group D: Plasmon intensity, line width and decay

### D-01: Peak excitation probability is always near 0.05 per angstrom

**Claim (verbatim).** "is always found close to k∥ = 0.05 Å−1 , irrespective of the quality of long-range order in the layers" (Sec. III C, p. 7, Fig. 5(a))

**Internal evidence.** Fig. 5(a): maxima near 0.047-0.057 A^-1 for five coverages and 0.031 A^-1 at 0.48 ML.

**Literature.** No outside source bears on it beyond the paper's own data.

**Alternatives.** No ordinary alternative changes the reading.

**Standard practice.** Nothing further needed for this claim.

**Strongest reading.** Near 0.05 A^-1 for all coverages except 0.48 ML.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(a), Sec. III C
- **Would settle it:** Restating the sentence with the exception.
- **Summary:** At 0.48 ML the maximum is at 0.031 per angstrom, as the text itself then says.

### D-02: At 0.48 ML the resonance shifts and narrows

**Claim (verbatim).** "the shift of kmax to its minimum value of k∥ = 0.031 Å−1 and the small width of the resonant peak when (332) facets are formed at θAu = 0.48 ML" (Sec. III C, p. 7, Fig. 5(a))

**Internal evidence.** Read from Fig. 5(a), full width at half height above baseline is about 0.03 A^-1 at 0.48 ML and about 0.02 A^-1 at 0.96 ML. No fitted gamma or xi values are given.

**Literature.** No outside source bears on it beyond the paper's own data.

**Alternatives.** Line width also reflects the fit's asymmetry parameter.

**Standard practice.** A table of fit parameters with uncertainties (P-4).

**Strongest reading.** The maximum moves to 0.031 A^-1 and the peak is narrower than at 0.32, 0.56 and 0.64 ML.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a)
- **Would settle it:** The fitted Eq. (1) parameters.
- **Summary:** The shift is clear; the 0.96 ML resonance is narrower than the 0.48 ML one.

### D-03: Line widths extrapolate to zero at zero energy for all coverages

**Claim (verbatim).** "the extrapolation to zero excitation energy is compatible within error bars with HWHM = 0 meV for all θAu" (Sec. III C, p. 7, Fig. 5(b), Fig. S3(b))

**Internal evidence.** Fig. 5(b) draws one line, called a guide to the eye, with intercept about 12 meV. Data start near 130 meV. No per-coverage fit, intercept uncertainty or instrumental deconvolution is given (energy resolution about 25 meV). Against momentum the intercepts are 50-85 meV (Fig. S3(a)), which is compatible with zero in energy only because energy is not linear in k.

**Literature.** No outside source bears on it beyond the paper's own data.

**Alternatives.** A finite intercept from instrument resolution or elastic-tail background subtraction.

**Standard practice.** Fitted intercepts with uncertainties (P-4).

**Strongest reading.** Below about 230 meV the data for several coverages follow a line passing near the origin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b), Fig. S3
- **Would settle it:** Per-coverage fits with intercept and uncertainty.
- **Summary:** One guide line with an intercept near 12 meV and no fit uncertainty; 0.40 and 0.96 ML have steeper data.

### D-04: Above 230 meV widths split into linear and sub-linear groups

**Claim (verbatim).** "the curves split with a continuation of the linear dependency for θAu = 0.32 ML (similarly for θAu = 0.40 and 0.96 ML, see Fig. S3)" (Sec. III C, p. 7, Fig. 5(b), Fig. S3(b))

**Internal evidence.** Fig. S3(b): at about 420-430 meV the 0.40 and 0.96 ML points are near 190-210 meV against about 163 meV for the 0.32 ML line.

**Literature.** No outside source bears on it beyond the paper's own data.

**Alternatives.** Disorder broadening at those coverages.

**Standard practice.** Fits with slopes.

**Strongest reading.** 0.32 ML stays linear; 0.56 and 0.64 ML bend below; 0.40 and 0.96 ML lie well above.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3(b)
- **Would settle it:** Fitted slopes per coverage.
- **Summary:** 0.40 and 0.96 ML rise much more steeply than the 0.32 ML line instead of continuing it.

### D-05: Electron-hole pair generation dominates plasmon decay

**Claim (verbatim).** "The dominant mechanism for plasmon decay is electron-hole pair generation, which is also sensitive to disorder." (Abstract)

**Internal evidence.** The argument is that HWHM goes to zero with energy. In Fig. 4(b) the plasmon at k below about 0.065 A^-1 and above about 0.115 A^-1 lies outside the hatched electron-hole continuum, where direct pair decay is not available, while widths stay at 60-150 meV with no visible change at these boundaries. No decay rate is computed.

**Literature.** The conclusions say only that the data are fully compatible with pair generation, which is weaker than the abstract.

**Alternatives.** Finite momentum acceptance of the spectrometer times the dispersion slope; inhomogeneous broadening from a distribution of terraces or wire lengths; phonon- or defect-assisted and interband decay. None is estimated; disorder-related widths would also scale with slope.

**Standard practice.** Deconvolution of instrumental and momentum-window broadening (P-16), and a calculated damping.

**Strongest reading.** The measured widths grow with loss energy in a way compatible with decay into electron-hole pairs.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b), Fig. 5(b)
- **Would settle it:** Instrument-deconvolved widths compared with a computed loss function including lifetime channels.
- **Summary:** The scaling is compatible with pair generation, but other broadening is not excluded and part of the data lies outside the continuum drawn.

### D-06: A single band crosses the Fermi level on Si(553)-Au

**Claim (verbatim).** "The situation is particularly simple here, since a single band crosses the Fermi level." (Sec. III C, p. 7)

**Internal evidence.** Used for a tentative explanation of the sub-linear widths.

**Literature.** Crain et al. 2003 report a quarter-filled band and a pair of bands on Si(553)-Au [C-007]. Lichtenstein et al. 2016 state two surface bands, S1 and S2, crossing the Fermi level and treat them as one effective band for the plasmon [C-004]. Ref. 23 was read as an abstract only [C-014].

**Alternatives.** A calculated (spin-polarized) model in Ref. 23 may leave one effective band; the sentence does not say this.

**Standard practice.** State the model the statement refers to.

**Strongest reading.** The plasmon can be described with one effective band.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007; C-004
- **Would settle it:** Naming the Ref. 23 band structure used and the other bands' role.
- **Summary:** Photoemission reports three metallic bands on Si(553)-Au; the group's own 2016 study uses two.

### D-07: Widths on (775) at 0.56 ML match Si(553) at 0.48 ML

**Claim (verbatim).** "the results for HWHM at 0.56 ML of Au on Si(775) and those at 0.48 ML for Si(553), which yield the same ordered Au structure, as demonstrated above, are almost identical" (Sec. III C, p. 7, Fig. 5(b))

**Internal evidence.** Fig. 5(b): at about 500 meV, 0.56 ML is near 120 meV and the Si(553) stars near 135-140 meV.

**Literature.** No outside source bears on it beyond the paper's own data.

**Alternatives.** Scatter within error bars at the highest energies.

**Standard practice.** A quantitative comparison.

**Strongest reading.** The two follow similar trends, with 0.56 ML somewhat narrower.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b)
- **Would settle it:** Fits of both sets with uncertainties.
- **Summary:** At 450-550 meV the 0.56 ML points lie about 10% below Si(553); 0.64 ML matches better.

## Group D summary

- Verdicts: 0 Supported, 5 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
