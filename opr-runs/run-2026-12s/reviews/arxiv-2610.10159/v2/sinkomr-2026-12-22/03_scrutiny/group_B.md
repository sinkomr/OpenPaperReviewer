# Group B: Gate response of the Raman bands

### B-01: Electrolyte gating: anti-Stokes falls, Stokes flat

**Claim (verbatim).** "the Stokes intensity remains approximately constant across the gating range, whereas the anti-Stokes intensity reaches a maximum near the Dirac point and decreases as EF is shifted away from it." (Results, p. 7; Fig. 2b)

**Internal evidence.** Fig. 2b: anti-Stokes area falls from about 0.155 to 0.045-0.07 at both ends; Stokes area stays 3.4-4.1. Fig. S7 shows the ratio falling in four datasets with two electrolytes. Anti-Stokes error bars (about +/-0.035) are large beside the point-to-point scatter, which suggests they are conservative.

**Literature.** No outside source needed.

**Alternatives.** Electrolyte absorption or an optical-path change would also affect the Stokes and Si signals (C-03). Chemistry at the electrode is made unlikely by the return to the neutral-point values (B-02).

**Standard practice.** Device count per dataset is not stated (P-20); this does not change the trend seen four times.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in Fig. 2b and repeated in four electrolyte datasets.

### B-02: Reversibility

**Check.** The inset protocol interleaves neutral-point spectra, and the +/-1 standard deviation bands for position and area are narrow compared with the gate-induced changes. The individual returns are not plotted, so drift in time cannot be inspected. Reversibility is shown for electrolyte gating only.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Repeated returns to the neutral point give narrow bands; the number of returns is not stated.

### B-03: Same effect with back gate and chemical doping

**Claim (verbatim).** "Using a spatially localized microdroplet spectroelectrochemical platform, dielectric back-gates, and chemical doping, we observe a strong and reversible suppression of the G-mode anti-Stokes intensity as the Fermi level is tuned away from the Dirac point" (Abstract)

**Internal evidence.** Electrolyte: established (B-01, B-02). Back gate: one spectrum pair (Fig. S4: anti-Stokes lower at -40 V than at 20 V) and scattered ratios in Fig. S6, most between 110 and 200 meV with values 0.55-1.2, one at 233 meV near 1.0 and one at 277 meV near 0.34. No back-gate cycling is shown. Chemical: one pristine and one AuCl3 spectrum (Fig. S5); the doped anti-Stokes trace is noise, so only an upper limit follows, and no ratio is given. Chemical doping is not reversed. The laser power (0.5 mW) and objective differ from the gating runs.

**Literature.** No outside source needed.

**Alternatives.** For AuCl3, added disorder, Au particles or a changed optical environment could lower the signal; nothing tests this.

**Standard practice.** Cross-platform claims normally show the same quantity with uncertainties for each platform (P-13).

**Strongest reading.** Reversible suppression under electrolyte gating; a clear suppression in one back-gate spectrum pair (Fig. S4) and one AuCl3 pair (Fig. S5), without demonstrated reversibility or a ratio for chemical doping.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs S4, S5, S6
- **Would settle it:** Ratios with uncertainties against E_F for the back gate (through neutrality) and for several AuCl3 doping levels.
- **Summary:** Strong, reversible suppression is shown with electrolyte gating; back gating is thinner and more scattered, and chemical doping is one irreversible pair with an unresolved peak.

### B-04: All platforms collapse on one trend

**Claim (verbatim).** "the data from all gating approaches collapse onto a common |EF |-dependent trend" (Results, p. 8; Fig. S6)

**Internal evidence.** The text (p. 8) names back gating and chemical doping and says data from all approaches collapse. Fig. S6 plots LiCl, LiClO4 and back gate only; there is no chemical-doping point. The back-gate points start near 110 meV although Fig. S4 calls 20 V close to the Dirac point, and the caption says each dataset is normalized to its Dirac-point value, which no plotted back-gate point represents. At 115-120 meV they span about 0.87-1.19, and one at 233 meV sits at 1.0 where electrolyte points are about 0.65.

**Literature.** No outside source needed.

**Alternatives.** Residual doping or strain may set a floor of 110 meV in the back-gated device; the paper does not say.

**Standard practice.** A collapse claim normally includes all datasets and a measure of scatter about a common curve.

**Strongest reading.** The two electrolytes follow a common normalized trend; the back-gate points overlap them in places (about 135-200 and 277 meV) and are broadly compatible with a decrease, but do not establish a collapse. The data are not inconsistent with one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S6 and p. 8
- **Would settle it:** A replot with the chemical data, the back-gate reference stated, and residuals by platform.
- **Summary:** Fig. S6 omits chemical doping, and its back-gate points do not reach neutrality and scatter widely.

### B-05: Frequency and width of both branches

**Claim (verbatim).** "By contrast, the G-mode frequency and linewidth of both the Stokes and anti-Stokes branches evolve with doping as expected from the established Kohn-anomaly picture." (Abstract)

**Internal evidence.** Fig. S3c,h,i show the expected V-shaped positions and the Stokes width falling from 7.7 to about 3.7 cm^-1. Fig. S3d: anti-Stokes width 4.3-6.9 cm^-1 with errors of about +/-2 to +/-4.5, compatible with a constant.

**Literature.** The Stokes behaviour matches the Kohn anomaly described in [C-002].

**Alternatives.** The anti-Stokes width could follow the Stokes width; the data cannot tell.

**Standard practice.** Uncertainties are shown (P-3).

**Strongest reading.** As written for both positions and the Stokes width. Marked not headline: the title and main conclusions do not depend on the anti-Stokes width.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3d
- **Would settle it:** Longer anti-Stokes integration to resolve the width.
- **Summary:** Stokes position and width and anti-Stokes position follow the expectation; the anti-Stokes width is unresolved.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
