# Group D: CaCuO2 benchmark

### D-01: PAX spectra reproduce grating RIXS

**Claim (verbatim).** "The measured spectra reproduce the principal features obtained with a conventional grating RIXS spectrometer" (Abstract)

**Internal evidence.** Fig. 8(a–c): red (convolved grating data) and blue (measured) agree in peak positions and shape for Au and Ag, and in the envelope for Pt. No deconvolution is involved. The scaling and background added to the red curves are not described.

**Literature.** Martinelli et al. is the reference spectrum, taken at 20 K with linear (π) polarization [C-001]; this work used room temperature and circular light; the paper discusses only the polarization difference.

**Alternatives.** Agreement produced by the broad kernel: the dd manifold and magnon shoulder still have to be at the right energies, which they are.

**Standard practice.** A stated normalization and residuals would be expected; optional for this claim. (P-6, P-10)

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8(a–c); C-001
- **Summary:** Grating data convolved with the measured converter response overlay the raw PAX spectra.

### D-02: Deconvolved peak energies

**Claim (verbatim).** "The reconstructed peak energies agree with the grating-RIXS data within the experimental resolution." (Sec. 5.1, Fig. 8(d))

**Internal evidence.** Fig. 8(d,e): dd peaks at about −1.7 and −2.7 eV coincide; the magnon is within about 0.1 eV of the grating peak, inside the stated ~0.22 eV resolution. The dd feature near −2 eV appears only as a shoulder.

**Literature.** [C-001].

**Alternatives.** Priors in the algorithm: two kernels give similar positions.

**Standard practice.** Uncertainties on peak positions would be expected (P-4). (P-4, P-11)

**Strongest reading.** As written for the peaks that are resolved.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(d,e)
- **Summary:** Main dd and magnon features sit within about 0.1 eV of the grating data.

### D-03: dd intensity deficit from polarization

**Claim (verbatim).** "we assume that the significantly lower intensity in the deconvolution of the second dd-excitation around -2 eV as compared to the grating RIXS spectrum is due to the intrinsically different response of the sample to the differently polarized excitation radiation" (Sec. 5.1)

**Internal evidence.** The two dd peaks are about 0.3 eV apart and the stated reconstruction resolution is about 0.22 eV. In Fig. 9(a), with better resolution, the −1.9 eV feature is largely recovered.

**Literature.** The reference used π polarization and 20 K [C-001].

**Alternatives.** Resolution merging, temperature (20 K against room temperature) and geometry: none excluded. The paper presents this as an assumption.

**Standard practice.** Convolve the grating data to the reconstructed resolution before comparing, or calculate the polarization dependence. (P-8)

**Strongest reading.** The intensities differ; the cause is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(a), Fig. 9(a)
- **Would settle it:** Compare with grating data broadened to the reconstruction's resolution.
- **Summary:** Limited resolution merging two peaks 0.3 eV apart explains it as well, and nothing separates the two.

### D-04: 220 meV effective resolution

**Claim (verbatim).** "The effective energy resolution of the reconstructed Au- and Ag-based spectra was estimated from Gaussian fits to the reconstructed elastic feature and is approximately 220 meV" (Sec. 5.1)

**Internal evidence.** No fit is plotted and no uncertainty given. The paper says it is an effective value whose uncertainty depends on stability, but shows no stability test.

**Literature.** Higley et al. assess PAX performance with simulated known spectra [C-003], which is the test missing here.

**Alternatives.** Algorithmic sharpening: not excluded.

**Standard practice.** Fits, a parameter scan and a known-input simulation (P-24). (P-3, P-11, P-24)

**Strongest reading.** The reconstructed elastic peak has about 220 meV width at the stated settings.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 5.1; C-003
- **Would settle it:** Deconvolve simulated spectra of known width at the same count level and settings.
- **Summary:** It is the width of a reconstructed peak; the fits and their stability are not shown.

### D-05: Resolution better than 120 meV

**Claim (verbatim).** "deconvolution yields an effective reconstructed energy resolution better than 120 meV under the present conditions" (Abstract)

**Internal evidence.** Fig. 9 is one Ag dataset (combined instrumental resolution ≃180 meV) deconvolved with 500 iterations, λ = 1e-2, 40 meV step; Fig. 8 used 1e5 iterations, λ = 1e-5, 50 meV and gave ≈220 meV. The elastic FWHM is 90 meV if a phonon Gaussian is placed ≈50 meV away and 120 meV without it (p.20); the paper calls the latter a poorer fit and quotes 'better than 120'. A 90 meV peak spans about two 40 meV steps. No parameter scan, uncertainty or elastic-reference deconvolution is shown.

**Literature.** Schunck et al. warn that "spectra after deconvolution can display unphysically sharp features" [C-002]. Higley et al. quantify performance with simulations of known input [C-003].

**Alternatives.** Sharpening by the iterative algorithm with a positivity constraint; choice of iterations and λ; an elastic line narrowed independently of the magnon: none excluded. In its favour, the magnon near 0.4 eV and elastic line are separated, matching the grating data.

**Standard practice.** A resolution claim needs a known-input or two-feature test and stability against settings (P-24, P-11). These are needed, not optional. (P-3, P-11, P-22, P-24)

**Defence.** The 220 meV of Fig. 8 comes from an earlier dataset with fewer counts and about 250 meV instrumental resolution (p.19-20), so the two widths do not by themselves show setting sensitivity. p.19 and Sec. 6 name deconvolution stability as a limit, but the abstract and Sec. 6 state "better than 120 meV" without testing it.

**Strongest reading.** Under one set of settings the reconstructed elastic peak has a fitted width of 90–120 meV, and features 0.4 eV apart are clearly separated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 9, Sec. 5.1; C-002; C-003
- **Would settle it:** Run the same pipeline on simulated and elastic-only data with matched counts, scanning iterations and λ, and report the recovered width and its spread.
- **Summary:** A fitted 90–120 meV width of one reconstructed peak at one parameter set is shown, not a demonstrated resolution.

### D-06: Elastic, magnetic and dd signals recovered

**Claim (verbatim).** "Deconvolution further recovers clear elastic, magnetic, and dd-excitation signals" (Sec. 6)

**Check.** Figs. 8(d,e) and 9(a) show elastic, magnetic and dd features at positions matching the grating data [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 8(d,e), 9(a); C-001
- **Summary:** All three appear in the reconstructions at the grating-data positions.

### D-11: Phonon and multimagnon recovered

**Claim (verbatim).** "as well as phonon and multimagnon contributions" (Sec. 6)

**Internal evidence.** Fig. 9(b): the phonon Gaussian overlaps the elastic Gaussian almost completely; the multimagnon is a broad component under the magnon tail. The points are a regularized reconstruction, so they are not independent. p.20 says the fit without a phonon is poorer, but that fit is not shown or quantified, and no comparison is given for the multimagnon.

**Literature.** Grating data show phonon and multimagnon intensity in CaCuO2 [C-001]; that they exist does not show they are recovered here.

**Alternatives.** Asymmetry from the converter line shape or kernel mismatch, the algorithm, or the damped-oscillator tail: none excluded.

**Standard practice.** Fit comparison with uncertainties and a check that the deconvolved elastic reference is symmetric. (P-8, P-11, P-21)

**Defence.** p.20 words both cautiously ("consistent with", "attributed to") and cites the poorer fit; Sec. 6 states recovery without that caution.

**Strongest reading.** Asymmetry and a tail compatible with phonon and multimagnon weight.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 9(b), p.20; C-001
- **Would settle it:** Deconvolve an elastic-only dataset identically; compare fits with and without each component using propagated errors.
- **Summary:** Both exist only as fit components under the tails of larger peaks, with no error bars and no shown alternative fit.

### D-07: Improvement over earlier PAX

**Claim (verbatim).** "This result represents a substantial improvement over the earlier PAX-RIXS implementation reported in Ref. (Schunck et al., 2024)." (Sec. 5.1)

**Internal evidence.** No earlier value is quoted or plotted.

**Literature.** Schunck et al. fit their Ag-converter deconvolution with a 130 meV FWHM elastic peak [C-002].

**Alternatives.** Differences of sample, settings and algorithm can account for 10–40 meV in such widths. Count rate, detection or spectrum quality might be better here, but the sentence is about the resolution result.

**Standard practice.** State the metric and both values. (P-25)

**Defence.** 90 meV against 130 meV, both from two-component fits, with 180 meV instrumental resolution here, may be a real gain, but samples and settings differ. The abstract and Sec. 6 make no claim of improvement over earlier PAX, so withdrawing or quantifying this sentence (p.20) leaves every conclusion standing.

**Strongest reading.** The present reconstructed width is similar to or modestly below the earlier one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** A like-for-like comparison: same metric, same algorithm, stated counts and acquisition time.
- **Summary:** The cited work reports a 130 meV deconvolved elastic width with an Ag converter, close to the 90–120 meV here.

### D-08: Elastic and magnetic separated

**Check.** Figs. 8(d,e) and 9(a) show separate peaks near 0 and 0.4 eV, matching the grating data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 8(e), 9(a)
- **Summary:** Two separate low-energy peaks appear in both datasets.

### D-09: Magnon dispersion observed

**Claim (verbatim).** "With increasing momentum transfer, the magnon shifts towards higher energy loss, revealing the expected hardening of the magnon excitations." (Sec. 5.1, Fig. 10)

**Internal evidence.** Fig. 10: offset raw spectra with peaks about 0.36 eV wide or wider; markers at ≈ −0.43, −0.37, −0.35 eV are called guides to the eye. No fit, position or uncertainty is given. Sloping backgrounds differ between traces. The claim also feeds the statement that the instrument can resolve momentum dependence.

**Literature.** Martinelli et al. Fig. 2: the magnon rises slowly towards (1/2,0), about 0.34 to 0.37 eV between H ≈ 0.39 and 0.45 (read from their figure, ±0.01 eV) [C-001]. So the expected change is about 0.03 eV.

**Alternatives.** Background slope, converter-position energy offsets, or noise moving a broad maximum: none excluded. An elastic-reference measurement in the same three regions would test offsets.

**Standard practice.** Fits with uncertainties and the same regions on an elastic scatterer (P-26, P-5). (P-21, P-23, P-26)

**Defence.** The caption (Fig. 10) calls the markers guides to the eye and Sec. 6 says better signal-to-noise should allow "more detailed measurements of excitation dispersions". Neither withdraws the statement in Sec. 5.1 that hardening is revealed, so it is not treated as a stated limitation.

**Strongest reading.** Three detector regions give spectra of the same shape; no dispersion is established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 10; C-001
- **Would settle it:** Fit peak positions with errors in each region, and repeat with an elastic scatterer to map position-dependent offsets.
- **Summary:** The marked shift of about 0.08 eV is by eye on broad raw peaks, and grating data imply only a few tens of meV over this range.

### D-10: Integration window on CaCuO2

**Claim (verbatim).** "to an integration interval of 0.42 < H < 0.49 r.l.u. and −0.1 < L < 0.1 r.l.u." (Sec. 5.1)

**Internal evidence.** Q_perp = k(sin θ_i + sin θ_out) with θ_i = 22.5°, 2θ = 146–166°: 0.46–0.57 Å⁻¹; with c ≈ 3.2 Å, L = 0.23–0.29. The interval probably refers to K.

**Literature.** Martinelli et al.: at 2θ = 149.5°, L runs from about 0.46 at (0,0) to 0.22 at (0.5,0) [C-001].

**Alternatives.** A typing slip (K for L).

**Standard practice.** Correct the label. (P-16, P-17)

**Strongest reading.** The H window stands.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.3, Sec. 5.1; C-001
- **Would settle it:** The authors' K and L windows.
- **Summary:** The stated geometry gives L of about 0.23–0.29, not −0.1 to 0.1.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-05
- Registry changes made in this phase: none
