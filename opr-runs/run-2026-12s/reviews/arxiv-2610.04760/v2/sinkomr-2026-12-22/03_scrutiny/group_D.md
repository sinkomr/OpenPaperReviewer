# Phase 3: Group D, Buffer-layer simulation and comparison

### D-01: Quarter of carbon bonded

**Check.** The structural model reports about 26% sp3-like buffer carbon [C-007]; x-ray standing-wave work gives no more than 26% bonded [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-007; C-008
- **Summary:** Agrees with the cited model and with x-ray standing-wave limits.

### D-02: Site reduction

**Check.** Fig. S3 gives multiplicities 6, 3 and 1, with m = 1 for 'the site' on the threefold axis. With 70 sites and one such site, 6n6 + 3n3 = 337 has no integer solution. Two on-axis sites (44 general, 24 mirror, 2 axial) do give 338, so the count is consistent only if the caption's singular is wrong. The word 'inequivalent' for all 338 also conflicts with the symmetry used.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. S3 caption
- **Would settle it:** A table of the 70 sites with multiplicities.
- **Summary:** The stated multiplicities need two on-axis sites, not one.

### D-03: CNB channel decomposition

**Check.** Fig. 2f shows π* intensity almost entirely in qoop.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2f
- **Summary:** Shown directly in the simulated channels.

### D-04: Pre-σ* fingerprint in CNB

**Claim (verbatim).** "reveals a systematic enhancement of the spectral intensity of BL in the intermediate energy range of 288.5–293.5 eV" (Results, p. 7)

**Internal evidence.** Fig. 3b shows the simulated BL above the GL from about 290.5 to 294 eV. Near 288.5-290 eV the GL has its π* peak and its own satellite, and no systematic BL excess is visible.

**Literature.** No outside test.

**Alternatives.** The excess near 293 eV largely reflects the CNB σ* edge lying about 1 eV lower (Fig. 3b).

**Standard practice.** A difference of the two curves on one scale would settle the window.

**Strongest reading.** Calculated CNB intensity exceeds GL below the GL σ* onset.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,f; Fig. 3b
- **Would settle it:** A plotted BL-GL difference for simulation and experiment.
- **Summary:** The calculated excess is mainly above about 290.5 eV.

### D-05: CB spectrum as evidence of sp3

**Claim (verbatim).** "providing direct spectroscopic evidence for the conversion from sp2 to sp3 hybridization driven by covalent bond formation with the underlying Si atoms." (Results, p. 8)

**Internal evidence.** The CB spectrum with suppressed π* is calculated (Fig. 2g). The experiment averages all buffer carbon and cannot isolate CB sites. The CB bond angles (344° sum, Fig. 3c) lie between planar 360° and tetrahedral 328°.

**Literature.** C-Si bonding in the buffer is established [C-007] [C-009].

**Alternatives.** The measured π* loss could in part come from disorder, damage or signal mixing. The authors can reply that the sentence concerns the CB spectrum within a section on simulations, and the abstract assigns the sp3 mechanism to calculations.

**Standard practice.** Direct evidence would be a measured quantity that follows from CB alone.

**Strongest reading.** The model predicts π* suppression at bonded sites, and the measured weaker π* is consistent with that.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2g; Fig. 3b
- **Would settle it:** Comparison with a hydrogen-intercalated (decoupled) buffer layer measured the same way.
- **Summary:** A computed single-site spectrum is called direct spectroscopic evidence; a wording correction.

### D-06: Simulation reproduces BL

**Claim (verbatim).** "the simulated spectrum reproduces the experimental C K-edge, capturing both the pronounced suppression of the π∗ resonance and the redistribution of spectral weight into the σ∗ region relative to the GL reference." (Results, p. 8)

**Internal evidence.** Fig. 3a,b: the simulation has lower, broader π* and σ* for the BL and more intensity below σ*, as measured. The calculated π* BL/GL height ratio is about 0.5 against about 0.8 measured, which the paper acknowledges (Results, pp. 7, 9). The calculated σ* maximum moves down about 0.6 eV; the measured maxima are at 294.1 and 294.2 eV, but the GL maximum is the excitonic spike that the calculation does not include, so this is not a clear disagreement.

**Literature.** No outside test.

**Alternatives.** A disordered sp2 layer or a mix of graphene and SiC signals could also broaden π* and add pre-σ* intensity; neither is calculated (P-8, P-21).

**Standard practice.** No metric, overlay or alternative model is given.

**Strongest reading.** The model reproduces the direction of the BL-GL changes, with the π* loss overestimated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b; Results, pp. 7, 9
- **Would settle it:** Overlay with residuals, against alternative models.
- **Summary:** Trends match qualitatively; the π* loss is overestimated, as the paper acknowledges.

### D-07: Simulated π*-σ* separation

**Check.** Read from Fig. 3b, the calculated separation falls from about 6.5 to 5.9 eV (±0.2). This is a statement about the simulation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** The calculated curves show the shift.

### D-08: Cause of the reduction

**Claim (verbatim).** "we attribute this reduction to the corrugation of the BL and to the coexistence of CNB and CB sites" (Results, p. 8-9)

**Internal evidence.** The CB and CNB maxima differ by under 1 eV (Fig. 3b), but CB is the higher-energy one, which by itself would not lower the summed maximum relative to GL. No flat-buffer or strain control isolates corrugation.

**Literature.** Not tested.

**Alternatives.** Bond-length changes (CNB bonds to CB are 1.49 Å) would also lower σ* energies.

**Standard practice.** A computational control changing one factor at a time.

**Strongest reading.** The shift comes from the structural model as a whole; CNB sites carry it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Results, p. 8-9; Fig. 3b
- **Would settle it:** Spectra for a flattened buffer with the same bonding.
- **Summary:** No calculation isolates corrugation.

### D-09: Shoulder as combined effect

**Claim (verbatim).** "The shoulder thus reflects the combined effect of these three contributions." (Results, p. 11)

**Internal evidence.** The three named causes are px/py splitting, the CB-CNB offset and a reduced π*-σ* separation from disorder. No decomposition of the shoulder is shown. The measured σ* maximum does not move (Fig. 3a), but the GL maximum is an excitonic spike outside the calculation, so the third cause can be neither confirmed nor excluded from the plotted data.

**Literature.** No outside test.

**Alternatives.** SiC carbon signal in the BL window, C-Si derived pz states (the paper's own Fig. S11b) or damage can give the same shoulder.

**Standard practice.** Each contribution should be computed by switching it off (P-22).

**Strongest reading.** The model as a whole puts extra intensity at the shoulder energies; the paper says no single cause explains it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; Fig. 3a,b,e
- **Would settle it:** Model decomposition of the 291-293 eV intensity, and a test of SiC mixing with reference spectra.
- **Summary:** The three contributions are not separated.

### D-10: Agreement supports 25% bonded

**Claim (verbatim).** "The overall agreement with experiment is consistent with approximately 25% of the carbon atoms in the BL being covalently bonded to the Si-terminated SiC substrate" (Results, p. 9)

**Internal evidence.** The 25:75 weighting comes from the structural model and is applied to the sum (Fig. 3 caption). No other ratio, fit or residual is shown (P-20). The text calls the DFT ratio independent, but the simulated spectra are computed from that same structure.

**Literature.** The ratio itself is well supported outside this work [C-007] [C-008].

**Alternatives.** Other ratios, or disordered sp2 carbon, may fit equally well.

**Standard practice.** Showing sensitivity to the ratio.

**Strongest reading.** The data are not inconsistent with 25% bonding; the paper's wording is 'consistent with', and no constraint on the ratio is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Results, p. 8; SI Methods
- **Would settle it:** Fit of the CB fraction with uncertainty, including 0 and 50%.
- **Summary:** The ratio is an input and was not varied; consistency does not constrain it.

### D-11: Ratio quantitatively established

**Claim (verbatim).** "Having quantitatively established the sp2 /sp3 site distribution within the BL" (Results, p. 9)

**Internal evidence.** Nothing in this paper measures or fits the distribution; it is taken from the structural model (ref. 40).

**Literature.** The model value agrees with x-ray standing-wave limits [C-008] and reports [C-007].

**Alternatives.** Not applicable.

**Standard practice.** A quantitative determination needs a fitted value and uncertainty.

**Strongest reading.** The distribution is known from the model and independent structural work; it was not established by the present comparison.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Results, p. 8-9; SI Methods; C-007; C-008
- **Would settle it:** Fitted CB fraction with uncertainty.
- **Summary:** The distribution comes from the model and prior work, not from this comparison.

### D-12: Conclusion: decomposition reproduces changes

**Claim (verbatim).** "the weakening of the π∗ resonance and redistribution of spectral weight into the σ∗ region quantitatively reproduced by a 25% bonded and 75% non-bonded C site decomposition" (Conclusion)

**Internal evidence.** The π* suppression is overestimated (about 0.5 against 0.8 in BL/GL height), no ratio scan and no agreement metric are given (see D-06).

**Literature.** No outside test.

**Alternatives.** Other models were not tried.

**Standard practice.** 'Quantitatively' needs residuals and sensitivity.

**Strongest reading.** A 25:75 weighted model shows the same direction of change as the data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b
- **Would settle it:** Residuals against ratio and against alternative models.
- **Summary:** Reproduced qualitatively, not quantitatively.

### D-13: Sources of discrepancy

**Check.** No calculation without or with another core-hole treatment, and no channeling estimate, is shown. The text elsewhere gives site disorder as the reason for the overestimated π* loss. Settling it: repeat with alternative core-hole treatments and a channeling estimate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Results, p. 9
- **Would settle it:** Core-hole and channeling variations.
- **Summary:** Neither effect is tested.

### D-14: Angular weighting argument

**Check.** For dσ/dΩ ∝ 1/(θ² + θE²) the signal within θ is proportional to ln(1 + θ²/θE²). With β = 66 mrad and θE = 2.55 mrad, the fraction within θE is ln 2 / ln(1 + 25.9²) = 0.11, and half the signal lies outside about 5θE (13 mrad). The estimate |q| ≈ 0.46 Å⁻¹ built on it is therefore low. The stated simulations are dipole-only and the weights come from Eqs. 2-7, which integrate over β, so the spectra are probably little affected. Settling it: integrate q over the aperture.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Methods
- **Would settle it:** Aperture-integrated mean q.
- **Summary:** A Lorentzian integrates logarithmically; most signal lies well beyond θE.

## Group D summary

- Verdicts: 3 Supported, 7 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
