# Phase 3: Group B, Temperature dependence and lattice-instability inference

### B-01: No new peaks or soft modes

**Claim (verbatim).** "no additional peaks, no soft modes, and no signatures of zone folding are observed" (Abstract; p. 3, Fig. 3)

**Internal evidence.** Fig. 3(a) shows four temperatures and Fig. 3(b) the RR map; the three A1g peaks persist and no fourth appears. Fig. 4(a–f): five modes harden; 17-Eg changes by about 0.3 cm-1 with a downward drift on cooling from 300 K that the fit (γ = -0.09) follows.

**Literature.** Consistent with the reported absence of imaginary phonons in DFT [C-002].

**Alternatives.** Weak folded modes below the noise; the map has a saturating colour scale (0.5–1.6) that hides weak features. Both limit the sensitivity, not the observation.

**Standard practice.** P-27: no detection limit is given. RL data are only in Fig. S5.

**Strongest reading.** Within the noise of the spectra shown, no new RR peak and no softening from 300 to 4 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3(a,b), 4(a–f)
- **Summary:** Spectra and map show no new feature and no mode softens on cooling.

### B-02: Only expected anharmonic hardening

**Claim (verbatim).** "The spectra exhibit only the expected anharmonic hardening down to 4 K" (Abstract; conclusion)

**Internal evidence.** Fig. 4(d): 12-A1g reaches 133.8 cm-1 at 4 K against 129.1 cm-1 for the fitted curve (read ±0.3), and the departure is visible from about 100 K. Its FWHM falls from about 5.5 to 2.6 cm-1 between 100 and 10 K (Fig. 4j). 16-A1g departs by about 0.5 cm-1. The text (p. 4) calls these systematic deviations and attributes them to spin-phonon coupling. The abstract and conclusion say only the expected anharmonic hardening occurs.

**Literature.** No outside source needed.

**Alternatives.** A different anharmonic model might absorb part of the shift; the paper's own analysis reads it as extra renormalization, and it does not present such a model.

**Reply considered.** Eq. (3) (p. 4) defines Δω_anh to include interaction-driven terms such as spin-phonon coupling, so the authors could say the abstract's wording covers them. A reader would take "only the expected" to exclude the departures the text itself calls systematic; the narrower statement (no softening, no new mode) is what stands.

**Standard practice.** P-28: the baseline is Eq. (4) with a free effective γ, which the paper says can absorb intrinsic anharmonicity over 100–300 K; it is not an explicit phonon–phonon law.

**Strongest reading.** No mode softens and no new peak appears; at least 12-A1g shows extra hardening and narrowing at low temperature.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d), 4(e), 4(j); p. 4 text on deviations
- **Would settle it:** An anharmonic (phonon–phonon) fit to each mode with residuals and their onset temperatures.
- **Summary:** Hardening and no softening hold; the paper's own Fig. 4 and text report departures beyond the expected trend.

### B-03: Line shapes unchanged

**Claim (verbatim).** "the line shapes of the three RR-active modes remain essentially unchanged down to 4 K" (p. 3)

**Internal evidence.** FWHM read from Fig. 4: 16-A1g 3.9 to 1.3 cm-1, 12-A1g about 5.5 to 2.6 cm-1, 6-A1g 0.87 to 0.69 cm-1.

**Literature.** None needed.

**Alternatives.** Thermal narrowing accounts for much of it; it is still a change of width.

**Standard practice.** P-5.

**Strongest reading.** No splitting, asymmetry or new component; widths narrow on cooling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(h), 4(j), 4(k)
- **Would settle it:** Overlay of normalized, peak-centred spectra at 300, 100 and 4 K.
- **Summary:** Peaks stay single Lorentzians, but two widths fall by a factor of two to three.

### B-04: Folded M modes should be visible

**Claim (verbatim).** "Once folded, these modes would become Raman active and should be observable within the spectral window of our experiment." (p. 3)

**Internal evidence.** The M-point mode count is consistent with nine even branches of 18 (six Ag, three Bg); the list is in the missing Fig. S4. No intensity estimate is given.

**Literature.** No source cited.

**Alternatives.** Folded-mode intensity scales with the square of the distortion amplitude, so a small distortion gives peaks under the noise. Several M frequencies also lie close to the Γ peaks (Fig. 2a).

**Standard practice.** P-27.

**Strongest reading.** Zone folding would make these modes symmetry-allowed in the stated frequency window.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3, Figs. 2(a), 3
- **Would settle it:** Estimate of folded-mode intensity against distortion amplitude, compared with the measured noise floor.
- **Summary:** Folding makes the modes allowed; it does not make them intense enough to see.

### B-05: Distortion below sensitivity

**Claim (verbatim).** "These observations indicate that lattice distortion is negligible within our experimental sensitivity." (Conclusion; abstract)

**Internal evidence.** No folded or soft mode is seen (B-01). Nowhere does the text convert this into a bound on atomic displacement or on electron-phonon coupling.

**Literature.** [C-002] finds no imaginary phonon in non-magnetic DFT, which is compatible but is a calculation.

**Alternatives.** A small or short-range distortion; folded peaks hidden under Γ peaks; flakes behaving differently from the bulk crystals used for ARPES.

**Standard practice.** P-27, P-17: the number of flakes is not stated.

**Strongest reading.** No zone-folding or soft-mode signature is detected at the noise level of these spectra.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4; conclusion
- **Would settle it:** A limit on the distortion (for example in pm) from simulated folded-mode intensity, or diffraction on the same material across 200 K.
- **Summary:** The null result is real, but no sensitivity is quantified, so negligible has no number.

### B-06: Electronic origin of reconstruction

**Claim (verbatim).** "The band folding and gap opening reported by ARPES are therefore attributed to electron–electron interactions rather than to a charge–density–wave mechanism driven by electron–phonon coupling." (Conclusion; abstract; p. 4)

**Internal evidence.** The argument is an absence of soft and folded modes. Against it, the Ga-dominated 12-A1g mode hardens by about 10 % from 300 to 4 K, about 5 cm-1 beyond the fit, and narrows by half (Fig. 4d, j); a change of electron-phonon coupling as a gap opens could produce both.

**Literature.** [C-001] reports ARPES gap evolution below about 200 K and replica bands; [C-002] finds no phonon instability in DFT and supports the weaker statement.

**Alternatives.** Weak distortion with sizeable coupling; magnetic (Hund) mechanisms, which are neither a CDW nor a pure electron-electron effect; 12-A1g anomaly from electronic screening changes. None is excluded by a measurement.

**Standard practice.** P-9, P-11: one null technique.

**Strongest reading.** The data are consistent with, and give no evidence against, an electronically driven reconstruction; they disfavour a strong soft-mode CDW.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d), 4(j); conclusion; C-001
- **Would settle it:** Quantified folded-mode limit plus a structural probe across 200 K, and an explanation of the 12-A1g anomaly.
- **Summary:** The null favours no strong lattice instability; it does not by itself assign the mechanism.

### B-07: Volume fit above 100 K

**Check.** Curves and points agree above 100 K; a few points (6-A1g at 200–240 K, 17-Eg at 240 K) sit outside their 1σ bars. With γ as a free parameter per mode the fit is descriptive; the lattice data are in the missing Fig. S6.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a–f)
- **Summary:** Fit curves follow the points above 100 K to about their scatter.

### B-08: Deviations are spin-phonon coupling

**Claim (verbatim).** "we attribute these deviations to additional renormalizations beyond volume contraction, most plausibly magnetoelastic (spin–phonon) coupling" (p. 4)

**Internal evidence.** Deviations are plain for 12-A1g and 16-A1g and start near 100 K; [C-001] puts long-range order at about 28 K and band changes from about 200 K.

**Literature.** Spin-phonon coupling is common in vdW magnets; that is not evidence for it here.

**Alternatives.** Electronic renormalization as the gap grows (the reconstruction is gradual between 200 and 40 K in [C-001], so its 200 K onset does not exclude it). Intrinsic anharmonicity is a weaker alternative: the paper says its effective γ can include it (p. 4), and an ordinary phonon–phonon term levels off on cooling.

**Standard practice.** P-28.

**Reply considered.** The attribution is hedged ("most plausibly", p. 4), the departures are well outside the error bars (Fig. 4(d,e)), and short-range correlations can act above the ordering temperature. The first part of the claim therefore holds; the assignment to spin-phonon coupling is not tested.

**Strongest reading.** Some modes, 12-A1g above all, renormalize at low temperature beyond the fitted thermal trend; a spin-phonon origin is possible but not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d); C-001
- **Would settle it:** Anharmonic baseline fit, and comparison of the residual with the measured magnetic susceptibility or a non-magnetic analogue (Y or La).
- **Summary:** Departures from the fitted trend are real; their assignment to spin-phonon coupling is not tested against magnetization or electronic changes.

### B-09: Magnetic transition at 40 K

**Claim (verbatim).** "a triple-q non-collinear antiferromagnetic order sets around 40 K" (p. 3; also pp. 4, 5)

**Internal evidence.** The same 40 K is used on pp. 4 and 5 as the bulk magnetic transition.

**Literature.** [C-001] v1, Fig. 4b and 4d: net moment appears below about 28 K; about 40 K is quoted for the ARPES camelback band. [C-002] says near 30 K.

**Alternatives.** A newer unpublished version of [55] could differ.

**Standard practice.** P-3.

**Strongest reading.** The material orders magnetically below about 30 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** A susceptibility curve on the measured material, or a later version of [55] giving 40 K.
- **Summary:** The cited preprint gives TN of about 28 K; 40 K is its ARPES temperature scale.

### B-10: ARPES gap onset at 200 K

**Check.** [C-001] reports this, and also an 80 meV gap already present at 300 K; excitonic is that work's interpretation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** The cited preprint reports a gradual gap increase below about 200 K.

## Group B summary

- Verdicts: 3 Supported, 6 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-06, B-08, B-09
- Registry changes made in this phase: none
