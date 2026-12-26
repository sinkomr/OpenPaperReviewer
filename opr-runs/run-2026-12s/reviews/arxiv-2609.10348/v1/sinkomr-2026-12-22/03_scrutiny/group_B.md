# Group B: Non-oscillatory response

### B-01: Integrated signal shape

**Check.** Fig. 2(a) shows a negative spike at time zero (about −18 × 10^-5), then a positive signal (about 55 × 10^-5) within 0.3 ps, with oscillations. The initial spike may include cross-phase modulation (SM II).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Directly visible in Fig. 2(a).

### B-02: Wavelength offset from 800 nm

**Check.** The stated central wavelength is 825 nm (p. 3). 825 − 800 = 25 nm, or 1.550 − 1.503 = 47 meV, not 35 nm (65 meV). The qualitative point, strong wavelength dependence near 800 nm, is shown by Figs. 3 and S4(b) (P-6).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3 (825 nm), p. 4 (35 nm, 65 meV)
- **Would settle it:** The authors stating which centre wavelength the comparison uses.
- **Summary:** The stated difference does not follow from the stated wavelengths.

### B-07: Earlier 800 nm report

**Check.** Ref. 18 could not be opened (publisher and repository copies not reachable); only its record was confirmed [C-002]. Whether its 800 nm signal stays negative was not checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-002
- **Would settle it:** The reflectivity trace in ref. 18 and its fluence and temperature.
- **Summary:** The cited source was not accessible.

### B-03: Integrated lifetimes

**Check.** The fit follows the data (Fig. 2a) and the residual is oscillatory (Fig. 2b). Monney et al. [C-001], trARPES with 400 meV pumping at 30 K, report 320 fs and 7100 fs, the same order as 608 fs and 6.0 ps, which supports "qualitatively consistent". No fit uncertainties are quoted (P-2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The values fit the data and are of the same order as the cited ones.

### B-04: Sign reversal near 1.52 eV

**Check.** Figs. 3 and 4(a) show positive signal below and negative above about 1.51–1.52 eV. Fig. S4(c) repeats this with four other pulse spectra: the crossing agrees near 1.50–1.52 eV at 1 ps and 5 ps, though not at 250 fs (P-3). The data come from one crystal with no stated repeats (P-7).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Seen in the main data and reproduced with other pulse spectra at 1–5 ps.

### B-05: Common spectral shape

**Check.** Read from the vector paths of Fig. 4(a): A1 peaks at 1.457 eV, A0 near 1.45 eV, A2 at 1.42 eV; zero crossings are about 1.50 (A0), 1.51 (A1) and 1.52 eV (A2). The shapes are broadly alike, but A2 does not peak at about 1.45 eV and the three crossings differ. No A1 point is plotted at 1.507 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)
- **Would settle it:** Fitted zero crossings with uncertainties.
- **Summary:** Shapes are similar; peak and crossing energies differ by 0.01–0.04 eV.

### B-06: Lifetimes independent of wavelength

**Claim (verbatim).** "the extracted lifetimes were almost independent of the probe wavelength and were consistent with the lifetimes of the photoexcited carriers" (p. 5, Fig. 4(b,c))

**Internal evidence.** Read from the vector paths of Fig. 4(b): τ1 falls steadily from about 1.0 ps at 1.40 eV to 0.36 ps at 1.49 eV, then lies at 0.45–0.68 ps. That is a factor of 2.8, with a smooth trend much larger than the plotted error bars (stated as fit standard deviations). τ2 (Fig. 4c) ranges from 5.6 to 10.7 ps, mostly above the integrated 6.0 ps.

**Literature.** Monney et al. [C-001] give 320 fs and 7100 fs for a different observable and pump.

**Alternatives.** The trend could come from correlation between fit parameters near the zero crossing, from the oscillations inside the fit window starting at 350 fs, or from real spectral dependence. The paper tests none of these.

**Standard practice.** A global fit with shared lifetimes, or residuals against wavelength, would be expected (P-2, P-4).

**Strongest reading.** τ1 and τ2 stay sub-picosecond to picosecond and of order 10 ps across the window.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(b,c)
- **Would settle it:** A global fit with common τ1 and τ2 and its residuals.
- **Summary:** Figure 4(b) shows τ1 changing by a factor of 2.8 across the window.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-04, B-05
- Registry changes made in this phase: B-07 split from B-02
