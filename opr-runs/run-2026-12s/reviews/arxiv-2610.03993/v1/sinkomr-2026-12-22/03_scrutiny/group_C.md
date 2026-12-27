# Group C: Converters

### C-01: Ag conversion efficiency

**Claim (verbatim).** "At photon energies around 500 eV, the conversion efficiency can reach approximately 10%" (Sec. 3.2.2)

**Internal evidence.** No measurement of conversion efficiency is shown; Fig. 8 gives count rates only.

**Literature.** Higley et al. estimate "nearly 10%" for Au 4f or Ag 3d, computed for thick converters with near-normal geometry [C-003].

**Alternatives.** The number could be read as a property of this converter; nothing supports that reading.

**Standard practice.** Cite the calculation and say it is calculated. (P-3, P-15)

**Strongest reading.** A calculated upper-level figure of nearly 10 % exists for thick converters.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** A measured electrons-per-incident-photon value for the installed converters.
- **Summary:** The source of such a figure is a calculation for thick converters, not a measured value for this 20 nm film.

### C-02: Pt efficiency two orders lower

**Claim (verbatim).** "a substantially lower conversion efficiency, reported to be approximately two orders of magnitude below that of the core-level-based converters (Higley et al., 2022)" (Sec. 3.2.2)

**Internal evidence.** The paper's own Pt rate is about 40 times below Au (p.18; Fig. 8a,c: peaks ≈1.35 and ≈0.03 cts/s).

**Literature.** Higley et al.: Pt Fermi-level efficiency is "about three orders of magnitude less than that of the Ag 3 d or Au 4 f levels" for emission within 0.5 eV of E_F [C-003].

**Alternatives.** The measured ratio compares peak heights including a wider valence band, which may explain the difference from the calculation.

**Standard practice.** Quote the source correctly and state the integration window. (P-17)

**Strongest reading.** Pt conversion is much weaker than the core levels.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** Correct the quoted factor and define the window used for the measured ratio.
- **Summary:** The cited paper says about three orders of magnitude.

### C-03: Measured converter linewidths

**Check.** The Ag reference peak in Fig. 8(b) is consistent with 0.36 eV. sqrt(0.233² + 0.2² + 0.15²) = 0.34 eV, so the value is as expected. No uncertainty is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8(b)
- **Summary:** Consistent with Fig. 8 and with quadrature of the stated widths.

### C-04: Pt Fermi edge 100 meV wide

**Claim (verbatim).** "At room temperature, the measured Fermi edge width is approximately 100 meV, smaller than both the incident photon bandwidth and the time-of-flight analyzer contribution" (Sec. 5.1)

**Internal evidence.** p.16: bandwidth ≈200 meV, analyzer ≈150 meV. A reference edge measured with elastically scattered photons contains both, plus thermal width 3.53 k_BT = 91 meV at 300 K. Quadrature: sqrt(200² + 150² + 91²) = 266 meV. From the orange curve in Fig. 8(c) at 300 dpi the 10–90 % width is 0.28 ± 0.05 eV (about 0.26 eV Gaussian FWHM).

**Literature.** No source needed.

**Alternatives.** 100 meV might be the thermal width alone; the text says "measured" and compares it with the other contributions.

**Standard practice.** Fit the edge and quote the total width (P-3). (P-17, P-18)

**Strongest reading.** The thermal part is about 0.1 eV; the measured total is about 0.25–0.3 eV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8(c), p.16
- **Would settle it:** A Fermi-function fit to the Pt reference edge.
- **Summary:** Fig. 8(c) shows a 10–90 % width of about 0.28 eV, and a measured edge cannot be narrower than the resolution convolved into it.

### C-05: Pt count rate

**Check.** Peak ratios from Fig. 8 are about 45 (Au/Pt) and 30 (Ag/Pt), consistent with 'approximately 40' as an order-of-size statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Summary:** Peak rates 1.35, 0.9 and 0.03 cts/s give ratios of 45 and 30.

### C-06: Cooled Pt thermal width

**Check.** 3.53 × 8.617e-5 eV/K × 30 K = 9.1 meV. The paper states that other contributions add to this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 6
- **Summary:** 3.53 k_BT at 30 K is 9 meV; the paper states other terms will dominate.

### C-07: Ag is the best compromise

**Claim (verbatim).** "Among the converter materials investigated, Ag provides the most favorable compromise between conversion efficiency, spectral width, and reconstruction stability." (Sec. 6)

**Internal evidence.** Fig. 8: Au rate ≈1.35 cts/s with 0.45 eV width and 3.6 eV splitting; Ag ≈0.9 cts/s, 0.36 eV, 6 eV; Pt ≈0.03 cts/s. Shown.

**Literature.** Higley et al. also single out Ag 3d and a sharp Fermi edge as compelling cases [C-003].

**Alternatives.** A cooled Pt converter with long counting could change the ranking; the paper says so.

**Standard practice.** Compared under identical conditions (p.16), as needed. (P-13)

**Strongest reading.** As written, for the present conditions.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8
- **Summary:** Ag is narrower and better separated than Au at somewhat lower rate; Pt is far weaker.

## Group C summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
