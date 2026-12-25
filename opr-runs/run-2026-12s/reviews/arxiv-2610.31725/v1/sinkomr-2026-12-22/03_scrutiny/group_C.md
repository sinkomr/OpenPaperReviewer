# Phase 3: Group C, Raman data and statistical analysis

### C-01: Nonresonant, bulk probe

**Check.** 830 nm is 1.49 eV, below the stated gap, so penetration comparable to or above the grain size is expected for x = 0. For the Ni-substituted sample the gap is not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** Plausible from photon energy and gap

### C-02: Mode selection

**Check.** The counts check out (12 Class A covering 14 modes; 6 Class B; Weber et al. list 19 observed LaFeO3 modes [C-002]). The order in which choice and analysis were done cannot be checked from the paper. Several Class-A components (p16–p18) sit in a strongly overlapped band.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** Show PC1 with all 25 components included.
- **Summary:** Order of selection is not verifiable

### C-03: Second-order assignments

**Check.** Recomputed: 2×185.3 = 371 vs 390; 185.3+329.4 = 515 vs 533; 259.0+295.3 = 554 vs 578. Each is off by about 19–23 cm−1. The paper calls the attribution tentative.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 2
- **Would settle it:** Polarized or wavelength-dependent Raman.
- **Summary:** Sums miss by about 20 cm-1

### C-04: Baseline independent of the anomaly

**Claim (verbatim).** "These windows were fixed from χ(T ) alone, so the Raman anomaly does not influence its own baseline" (Appendix A.1, p. 11; §3.4, p. 6)

**Internal evidence.** The baseline is fitted to T < 250 K and > 310 or 315 K (x = 0) and T < 275 K and > 340 K (x = 0.1). The paper's own fitted reorientation windows are 214–350 K and 242–339 K (Tables 3, 4). So points inside the claimed anomaly (214–250 and 310 or 315–350 K for x = 0; 242–275 K for x = 0.1) define the baseline. This is not only the faint edge: the paper's own Gaussians (Table 3) are still at about 40–85 % of peak at the innermost baseline temperatures. These points definealso the noise σi and the PC1 uncertainty, which are rms values "outside the window". The x = 0 upper edge is given as 315 K in §3.4 and 310 K in the appendix.

**Literature.** No outside source applies.

**Alternatives.** Not applicable.

**Standard practice.** The baseline should exclude the whole fitted window, or be fitted jointly with the model (P-6).

**Strongest reading.** The window was chosen without looking at Raman data, but it is narrower than the anomaly later fitted.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §3.4, App. A.1, Tables 3 and 4
- **Would settle it:** Refit baseline and response jointly in one global fit, and report the change in T0, Δ and residuals.
- **Summary:** The fitted anomaly windows include points used to fit the baseline

### C-05: Return to baseline on both sides

**Check.** The return is largely imposed: a two-parameter baseline per mode is fitted to data on both sides (see E-02). Fig. 7d also shows excursions outside the window as large as many inside it (B1g(5) about +10 cm−1 at 230 K; B3g about ±4 cm−1 above 370 K). No per-point uncertainties are shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7a,d; App. A.1
- **Would settle it:** Data over a much wider range (80–600 K) with a baseline fitted only far from the window.
- **Summary:** Return to baseline follows partly from the fitting, and scatter outside is large

### C-06: Correlated deviations of 12 modes

**Claim (verbatim).** "accompanied by correlated deviations of 12 Raman modes from their conventional anharmonic behavior" (Abstract; §3.4; Fig. 7)

**Internal evidence.** PC1 carries much more variance (λ1 = 15.5 and 7.1) than unit white noise gives (my simulation with 27 temperatures: 95th percentile 2.97, matching the paper's 3.0). So some modes co-vary. But not all 12 deviate visibly; loadings of several are near zero. For x = 0.1, 11 of 12 loadings are positive, so most modes move together, mainly B1g(4), Ag(6), Ag(7) and B2g(5). No peak-fit uncertainties, constraints, calibration reference or repeat are given. The fitted bands near 430–470 cm−1 overlap strongly (Fig. 6d).

**Literature.** Weber et al. give 80 K positions [C-002]; several 200 K values here (p17, p18, p22) lie 4–6 cm−1 above them although phonons usually soften on warming, which suggests limited absolute accuracy.

**Alternatives.** Peak-decomposition instability in the overlapped bands (B1g(4) moving 14 cm−1), spectrometer drift over a long warming run, and laser-heating changes would each give correlated shifts. None is tested.

**Standard practice.** Fit uncertainties, a calibration line at each temperature, a cooling run (P-1, P-2, P-7). These are needed because the shifts of most modes are a few cm−1.

**Strongest reading.** The fitted positions of several modes, chiefly in the overlapped 430–470 cm−1 region for x = 0.1, depart together from the interpolated baseline near room temperature.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 6, 7
- **Would settle it:** Repeat the series with a reference line recorded at each temperature, on warming and cooling, and publish spectra and fit uncertainties.
- **Summary:** Some modes co-vary; instrumental and fitting causes are untested

### C-07: PC1 significance

**Check.** I reproduced the threshold for independent unit-variance noise with 27 temperatures (2.97). The null does not include shared systematics or heavier scatter inside the window, so it shows co-variation, not its cause.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Threshold reproduces under the stated null

### C-08: PC1 shape for doped sample

**Check.** Fig. 7e shows a single broad extremum (a minimum as plotted) near 285–295 K. The axis is labelled cm−1 although PC1 of noise-scaled shifts is dimensionless.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figure shows the stated shape

### C-09: Largest shift and volume argument

**Check.** Fig. 7d shows B1g(4) reaching about −14 cm−1 (3.1 % of 450 cm−1), larger than Ag(6) at about −10.5 cm−1 (2.3 %). The argument against a uniform volume change is not weakened, but the stated maximum is wrong. For x = 0.1 the large shifts are all of one sign.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7d, Table 2
- **Would settle it:** Correct the value; report shifts with uncertainties.
- **Summary:** B1g(4) shows the largest shift, about 3 %

### C-10: Gaussian analysis agreement

**Check.** Table 3: 290.4(5.7) vs 292.8(4.2), 31.7(6.0) vs 33.1(5.1); 290.0(1.6) vs 290.1(1.2); 262.4(1.3) vs 262.2(7.9). All agree. The two methods use the same shifts, so this is not independent evidence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Table values agree

### C-11: Common temperature-dependent response

**Claim (verbatim).** "Principal component analysis and a global fitting approach reveal a common temperature-dependent phonon response, with mode-dependent amplitudes and signs" (Abstract; §3.4; App. A.3)

**Internal evidence.** PC1 carries 62 % (x = 0.1) and 44 % (x = 0) of the variance, so a large part is not common. The global fit assumes one profile; it does not test that there is one. PC2 and fit residuals per mode are not shown. For x = 0 the profile needs two Gaussians of opposite sign. PC1 is dominated by different modes in the two samples.

**Literature.** No outside source applies.

**Alternatives.** A common instrumental or fitting term would also appear as PC1.

**Standard practice.** Scree plot, PC2, per-mode residuals and goodness of fit (P-7, P-8).

**Strongest reading.** A leading component with structure near room temperature exists in both data sets and accounts for part of the variance.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §3.4, App. A.1
- **Would settle it:** Show the full eigenvalue spectrum, PC2 and reduced χ² of the global fit.
- **Summary:** A leading component exists but explains only 44-62 %

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-04, C-06
- Registry changes made in this phase: none
