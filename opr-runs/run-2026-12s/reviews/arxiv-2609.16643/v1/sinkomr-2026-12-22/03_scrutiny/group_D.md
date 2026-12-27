# Phase 3: Group D, Experiment: noise spectra

### D-01: Stated frequency range

**Check.** Fig. 5d spans omega from about 3.5e5 to 3e7 'Hz'. The text defines omega = pi/tau, so these are rad/s: f = omega/2pi is about 0.06 to 4 MHz (check: XY8-16 decays out to T = 150 us, Fig. S9a). Neither reading gives '1 to 10 MHz'. Figs. S9-S11 mix 'omega [Hz]' and 'Frequency [Hz]'; SI II F quotes 40-100 MHz for a simulated range on the same convention.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5d, p. 2 definition of omega, Fig. S9a
- **Would settle it:** Label axes in rad/s or divide by 2 pi, and correct the range.
- **Summary:** Plotted data extend well beyond 1-10 MHz, and the axis is angular frequency.

### D-02: First-point normalisation

**Claim (verbatim).** "The data is lastly divided by the envelope to ensure consistent first-point normalisation in the presence of experiment noise" (SI III B)

**Internal evidence.** Every curve starts at 1 (Fig. S9a, c), where decay is already large: the XY8-64 envelope has zero-time amplitude A = 1.67 and about 1.03 at the first point (T about 9.5 us), a coherence of 0.62. Referring to the first point removes 0.47 from -ln C, pi^2 x 0.47/(4T) = 6e4 Hz at T = 20 us. Eq. 2 with a power law cannot give the plotted roll-off: Sbar(omega) = S'(omega) g(TS'), with g decreasing in its argument, so d ln Sbar/d ln omega >= -alpha (about -0.5 to -0.65), whereas the fitted curves in Fig. S11a fall near -3 above 2e7. The reviewer's forward model (2 keV-like distribution, alpha = 0.54) has no steep fall without first-point normalisation and has one with it. So the fitted model curves evidently receive the same operation, though the paper does not say so (SI II A).

**Literature.** Not needed.

**Alternatives.** Finite pulse length or harmonics could distort short-tau points; neither is in the stated model.

**Standard practice.** State the model as fitted, or fit raw contrast with a free amplitude (P-6).

**Strongest reading.** The normalisation sets each data curve to 1 at its first point. Fit residuals are defined between input and model coherence at the same times (SI II A), and the fitted curves roll off like the data, so exponents and amplitudes need not be biased. The plotted Sbar is relative to the first point, not the Eq. 1 spectrum.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI III B, SI II A, Fig. S9, Fig. 5d, Fig. S11a, Eq. 2
- **Would settle it:** State the fitted model including normalisation; show a refit with a free amplitude per curve.
- **Summary:** Normalisation is consistent only if applied to the model too; it shapes the plotted Sbar roll-off, which the paper does not say.

### D-03: Curvature not a cut-off; power law fits

**Claim (verbatim).** "Despite pronounced curvature that may suggest a frequency cut-off when interpreting the spectrum directly, we find that the data for both ensembles is well fit by a power-law" (p. 5)

**Internal evidence.** Power-law chi2 is 0.190 and 0.152 against 0.356 and 0.372 for one Lorentzian (Fig. S10). The roll-off above about 1e7 is produced by first-point normalisation (D-02), not by the depth distribution. The claim is that a power law fits well, not that it is unique; model dependence is judged under D-06 and D-12. The 4 keV panel shows data below the fit at the low-frequency end of N = 128 and above it at middle frequencies for several N. No noise level or reduced chi2 is given, so 'well fit' has no scale.

**Literature.** Not needed.

**Alternatives.** A two-component spectrum fits at least as well (D-06).

**Standard practice.** Residual plots and a noise-referenced chi2 (P-10).

**Strongest reading.** Among the shapes tried, a power law or double Lorentzian describes the normalised data much better than a single Lorentzian.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d, e, Fig. S10, SI III B
- **Would settle it:** Residuals against measured noise, with and without the normalisation.
- **Summary:** A power law fits the normalised data better than one Lorentzian, but the steep roll-off is from normalisation and no noise-referenced goodness of fit is given.

### D-04: Lorentzian residual ratio

**Check.** 0.3555/0.1901 = 1.87 and 0.3718/0.1518 = 2.45, consistent with 'approximately a factor of two'.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S10
- **Summary:** Ratios follow from Fig. S10.

### D-05: Match with distinction factor

**Check.** Fig. 4c (cited as 4b) gives chi2(power law)/chi2(Lorentzian) for data whose truth is Lorentzian. The experiment gives chi2(Lorentzian)/chi2(power law) on data claimed to follow a power law: the reverse ratio under the reverse truth, with another distribution and band. The experimental noise level (about 2 %) is not measured or reported.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c, Fig. 5e
- **Would settle it:** A distinction-factor simulation with power-law truth, the fitted distributions, the measured band and measured noise.
- **Summary:** The simulated and experimental ratios are not the same test.

### D-06: Power law and double Lorentzian agree

**Claim (verbatim).** "the similar residual between the power-law and double-Lorentzian … is corroborated with a similarity between S′ spectra over the measurable range" (SI III C)

**Internal evidence.** Fig. S10c at d = 8 nm: the 4 keV double-Lorentzian spectrum is a plateau near 1e5 Hz around 1e7, where the 4 keV power law is near 3.5e4 Hz, about a factor of 3, outside the narrow power-law band. Its chi2 is 0.119 against 0.152 for the power law. For 2 keV the two agree much better within the band and the residuals are equal (0.188, 0.190).

The paper notes the 4 keV double-Lorentzian high-frequency cut-off (SI III C) but its conclusions do not carry the model dependence.

**Literature.** Single-NV work found a double Lorentzian [C-001].

**Alternatives.** The 4 keV double-Lorentzian 2-sigma band is very wide at high frequency, so the data do not constrain it there.

**Standard practice.** Show that conclusions are unchanged between acceptable models (P-7).

**Strongest reading.** The similarity holds for the 2 keV data; for 4 keV the spectral shape depends on the assumed model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S10a-c
- **Would settle it:** Model comparison with a penalty for parameters and uncertainties that include model choice.
- **Summary:** For the 4 keV data the two fitted source spectra differ by several times.

### D-07: Similar exponents

**Claim (verbatim).** "The fitted exponents, α2 = 0.54(2) and α4 = 0.65(2) for the 2 and 4 keV ensembles respectively, are similar, reflecting the detection of a common surface noise profile" (p. 6)

**Internal evidence.** 0.65 - 0.54 = 0.11; with the quoted 0.02 on each, 3.9 standard errors (the meaning of '(2)' is not stated). With d^-4 they are 0.57(3) and 0.76(2), 5.3 standard errors. The errors appear to be fit errors only: nothing from P(d), the fixed cut-off, the normalisation (D-02) or the depth law. At a common depth the amplitudes differ by about 2-3 times (Fig. S10c). Exponents near 0.5-0.8 alone do not establish one common source.

**Literature.** Surface noise on single NVs has been reported as two components with different depth laws [C-001], so ensembles at different depths need not give one exponent.

**Alternatives.** A different true spectrum (two components) sampled at different depths; a depth-independent bulk term; processing bias that differs between the two because their decay rates differ.

**Standard practice.** Uncertainties carried through from depth calibration and processing (P-2).

**Strongest reading.** Each ensemble, so processed, is described by a power law with exponent between about 0.5 and 0.8.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6, Fig. 5f, Fig. S11, SI III D
- **Would settle it:** A joint fit of both ensembles with one source spectrum, after correcting D-02 and C-02, with full uncertainties.
- **Summary:** Both fits are sublinear power laws, but the exponents differ by about four quoted standard errors and depend on the depth law.

### D-08: Consistent information from two ensembles

**Claim (verbatim).** "show that consistent information about the spectral character of MHz-range surface noise can be obtained from two sensing ensembles featuring distinct depth distributions" (abstract)

**Internal evidence.** The two ensembles both prefer a broadband spectrum over one Lorentzian and give exponents 0.54 and 0.65 with d^-3. They do not agree on amplitude at equal depth (about 3 times at 1e6 and 2.2 times at 1e7 'Hz', Fig. S10c), on exponent within errors (D-07), or on shape under the double-Lorentzian model (D-06). The band is about 0.06-4 MHz in ordinary frequency (D-01). Both spots are on one diamond, one each, with no repeat.

**Literature.** No independent literature value is compared quantitatively.

**Alternatives.** Errors in the depth distributions (amplitude scales as depth cubed, so a factor of 2.5 needs about a 36 % relative depth-scale error); bulk noise; processing.

**Standard practice.** A control showing the correction brings the ensembles into agreement: the paper shows no uncorrected fit of the experimental data for comparison (P-4).

**Strongest reading.** Both ensembles give a sublinear, broadband-like noise spectrum in the same range.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5f, Fig. S10c, Fig. S11
- **Would settle it:** Show the uncorrected and corrected fits side by side and a joint fit with a common source.
- **Summary:** Agreement is qualitative: both sublinear, not equal in exponent or amplitude.

### D-09: Bulk noise explanation

**Claim (verbatim).** "In this case the 4 keV fit implies more intense surface noise, with the difference possibly explained by a greater relative prevalence of bulk noise sources for the deeper implant" (p. 6)

**Internal evidence.** No fit includes a bulk term, although SI I D gives the model. The 2 keV ensemble sees any uniform bulk term too.

**Literature.** Not needed.

**Alternatives.** A bias in either depth distribution (amplitude scales as depth cubed; C-02); the depth law (D-12).

**Standard practice.** Fit with the bulk term, or measure a deep reference ensemble (P-4).

**Strongest reading.** The discrepancy is unexplained.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, SI I D, SI III C
- **Would settle it:** Fit a common depth-independent term to both datasets.
- **Summary:** Offered as a possibility and not tested.

### D-10: Agreement shows accuracy

**Claim (verbatim).** "The agreement between the extracted noise spectra showcases the accuracy of the noise spectrum deconvolution method when the underlying distribution of coupling strengths is well characterised" (p. 6)

**Internal evidence.** The dashed line in Fig. 5f is the 4 keV spectrum at the 2 keV depth and lies well above the 2 keV result, as the text itself says one paragraph earlier. Exponents differ (D-07). Agreement between two fits sharing processing and model would not on its own show accuracy. The paper's reply, an unmodelled bulk term (p. 6, SI III C), would leave the method untested rather than disproved.

**Literature.** Not needed.

**Alternatives.** Qualitative similarity can arise from shared processing.

**Standard practice.** Validation needs a known source or independent method (P-4).

**Strongest reading.** The exponents are roughly similar; the accuracy of the method is not tested by this experiment.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5f, Fig. S10c, Fig. S11b
- **Would settle it:** A measurement of an injected or independently known noise spectrum with both ensembles.
- **Summary:** The spectra differ by 2-3 times at equal depth, and no known source tests accuracy.

### D-11: Power law from distributed Lorentzians

**Claim (verbatim).** "The recovery of a power-law noise spectrum deviates from single NV results which resolve Lorentzian spectra [16], and likely reflects the lateral distribution of noise sources across the diamond surface" (p. 6)

**Internal evidence.** Asserted. The double Lorentzian fits the 2 keV data as well as a power law (Fig. S10a).

**Literature.** Romach et al. report double-Lorentzian spectra on single NVs [C-001]; Shehata et al. show that distributed switching times give 1/f-type noise in a charge-noise model [C-006].

**Alternatives.** Variation of correlation times across the surface; two components sampled at different depths; residual processing bias.

**Standard practice.** Single-NV spectra on this sample would test it.

**Strongest reading.** A power law is compatible with a distribution of Lorentzians.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-001, C-006
- **Would settle it:** Single-NV noise spectra on the same surface.
- **Summary:** A mechanism stated as likely with no test.

### D-12: Depth law d^-3 and its selection

**Claim (verbatim).** "We chose to present the d−3 scaling in the main text for consistency with the rest of the text and since the extracted power law exponents for the 2 and 4 keV data sets align more closely" (SI III D)

**Internal evidence.** Fig. S11: chi2 for d^-3 is 0.190 and 0.152; for d^-4, 0.209 and 0.093. The 4 keV data favour d^-4 by a factor of 1.6 in residual. The text says both fit well and that d^-3 is shown for consistency and because the exponents align more closely. Choosing the model by the agreement it gives removes that agreement's value as evidence. The SI calls d^-3 applicable to a semi-infinite volume, not a surface layer.

**Literature.** Myers et al. find a two-dimensional spin layer with rms field squared as d^-4 [C-002]; Romach et al. find the slow component's coupling strength near d^-1.75 and the fast one near d^-0.9 [C-001], so no single law need hold.

**Alternatives.** Surface roughness or adsorbates could soften d^-4, as the SI argues; not measured.

**Standard practice.** Fix the depth law from independent data, or carry it as an uncertainty (P-5, P-12).

**Strongest reading.** d^-3 is a working assumption; exponents and amplitudes depend on it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI III D, Fig. S11; C-002, C-001
- **Would settle it:** Fit the depth exponent jointly to both ensembles, or measure it with calibrated single NVs.
- **Summary:** Surface spin noise is expected near d^-4; d^-3 was retained partly because it makes the two ensembles agree better.

## Group D summary

- Verdicts: 1 Supported, 6 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03, D-07
- Registry changes made in this phase: none
