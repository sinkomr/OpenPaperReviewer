# Phase 3: Group A, Samples, inputs and extraction framework

### A-01: Crystal quality

**Check.** The statement points to the SI, which is not on arXiv. No mosaicity, lattice parameters or residual resistivity ratio is given in the main text. Defect density matters here because 17 K linewidths are read as intrinsic.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II
- **Would settle it:** The SI, with refinement results, mosaic width and a resistivity ratio of the measured crystal.
- **Summary:** The diffraction results are in supplementary material that was not supplied.

### A-02: Linewidth fits and error bars

**Claim (verbatim).** "Error bars represent one standard deviation (1σ) of the fitted parameters obtained from the covariance matrix of the fits (SI); only data points with reliable fits are shown." (Fig. 2 caption, p. 5)

**Internal evidence.** The main text names a damped harmonic oscillator fit but never states the instrument resolution or says that it was convolved with the model. One spectrum is shown (Fig. 1b). What makes a fit 'reliable' is not defined, and no count of rejected points is given.

**Literature.** The APS 30-ID spectrometer is reported to have 1.3-1.7 meV resolution [C-002]. The paper does not name its beamline, so applying this figure is an assumption; it is the scale of the Fig. 1b peak width (about 2 meV).

**Alternatives.** A fit covariance matrix gives statistical error for a fixed model. It omits uncertainty in the resolution function, background and elastic line.

**Standard practice.** State the resolution function, show representative fits with it, and give the rejection rule (P-5, P-17, P-18). All are needed.

**Strongest reading.** DHO fits were made and statistical errors plotted.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-002
- **Would settle it:** Publish the resolution function, all spectra with convolved fits, and the rule for dropping points.
- **Summary:** Resolution treatment, spectra and rejection rule are not supplied.

### A-03: Band structure agreement

**Claim (verbatim).** "Our calculated electronic band structure demonstrates excellent agreement with the literature calculation and high-resolution ARPES measurements for occupied bands [19]." (Sec. II, p. 4)

**Internal evidence.** Fig. 1b shows the calculated bands along Gamma-X without any reference data.

**Literature.** Ref. [19] reports two electron pockets and two pairs of hole pockets [C-001], which is qualitatively like Fig. 1b.

**Alternatives.** Qualitative likeness can coexist with offsets of tens of meV, the scale that matters here.

**Standard practice.** An overlay with the data (P-20).

**Strongest reading.** The calculation has the expected pocket types along Gamma-X.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; C-001
- **Would settle it:** An overlay of the calculated bands on the ARPES dispersion.
- **Summary:** No overlay with the ARPES or literature bands is shown.

### A-04: Extraction relation

**Claim (verbatim).** "Im[χ(q, ωq )] is the imaginary part of the Lindhard response function" (Eqs. (3)-(4), pp. 3-4)

**Internal evidence.** Eq. (3) reads Gamma = -2|g|^2 Im chi. Eq. (4) uses the measure dk/2pi over a two-dimensional zone (dimensionally d2k/(2pi)^2 is needed for an inverse area) and omits the factor of pi that accompanies the delta function. Fig. 5 is labelled -Im chi at omega -> 0+ (and omega = 0 in panels a, b) in A^-2 eV^-1. In Eq. (4) the Fermi-factor difference vanishes as omega -> 0, so Im chi(q, 0) = 0; at small omega it is proportional to omega. The plotted non-zero quantity must therefore be a different object (for example a Fermi-surface nesting function, or a ratio to omega), whose units would differ from those shown. The units do close with Fig. 3 if the plotted number is used directly: |g|^2 [10^3 meV^2 A^2] x Im chi [A^-2 eV^-1] = meV. The paper does not say which frequency entered Eq. (3).

**Literature.** Qin et al. connect the linewidth to |g|^2 Im chi(q, Omega_q) evaluated at the phonon frequency [C-006].

**Alternatives.** The equations may be typographical shorthand and the code correct; nothing in the paper lets a reader tell.

**Standard practice.** State the normalization, frequency, k mesh and smearing (P-10, P-15). Needed, because |g|^2 scales inversely with all of them.

**Strongest reading.** |g|^2 was obtained by dividing a linewidth by a calculated electronic response; its absolute normalization is unverified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (4), Fig. 5; C-006
- **Would settle it:** The numerical definition of the plotted chi, with frequency and prefactors, and the code.
- **Summary:** The linewidth relation is standard; the susceptibility as written and as plotted does not define what was used.

### A-05: Chemical potential input

**Claim (verbatim).** "According to Ref. [19], we set µ(297K) = 45meV and µ(17K) ∼= 0meV." (Sec. II, p. 4)

**Internal evidence.** The value drives the whole temperature dependence of chi. No variation of mu is shown.

**Literature.** In ref. [19] the 45 meV appears in a calculated thermopower curve with a chemical potential scaled to 45 meV at 300 K [C-001]. The authors of ref. [19] obtain only a 14 meV change between 0 and 300 K from electron-number conservation, and scale it up 'to account for possible renormalization effects'. The ARPES shift reported there for the top of the hole band is from 18 meV at 120 K to -7 meV at 280 K, about 25 meV over that range.

**Alternatives.** A smaller shift (14 meV as computed in ref. [19], or about 25 meV as the ARPES band motion suggests) is also possible; the ARPES data do not fix it over 17-297 K.

**Standard practice.** Vary mu within its uncertainty and show |g|^2 (P-10).

**Strongest reading.** 45 meV is a literature-motivated model value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; paper: Fig. 1b
- **Would settle it:** Recompute chi and |g|^2 for mu(297 K) from 14 to 45 meV.
- **Summary:** The 45 meV is a computed 14 meV shift scaled up for a thermopower model in the cited work, applied without sensitivity test.

### A-06: Hole pockets buried

**Claim (verbatim).** "two of the four hole pockets (in the full Brillouin zone, Fig. 1(b)) present at the Fermi surface at 17 K are completely buried below the shifted chemical potential at 297 K" (Sec. III, p. 4)

**Internal evidence.** In Fig. 1b the dashed line at 45 meV still crosses the upper hole bands while the lower pair lies below it, as the sentence says of the calculation.

**Literature.** Ref. [19] reports a Lifshitz transition near 160 K 'above which both pairs of the hole pockets vanish' [C-001]: all four, not two.

**Alternatives.** The authors may reply that the count describes their rigid-shift DFT (Fig. 1b), where one pair does survive. But the sentence, and Sec. II, give it as what happens across the measured transition. If it describes the DFT only, the model's 297 K Fermi surface keeps hole pockets that the cited measurement says are gone, so chi(297 K) does not represent the transition invoked to explain it.

**Standard practice.** Compare the model Fermi surface with ARPES at each temperature (P-20).

**Strongest reading.** In this rigid-band calculation at +45 meV, one pair of hole pockets is removed.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; paper: Fig. 1b
- **Would settle it:** A shift or band renormalization that reproduces the measured 297 K Fermi surface, and chi recomputed with it.
- **Summary:** The cited experiment reports that both pairs of hole pockets vanish.

### A-07: Interband terms

**Claim (verbatim).** "including interband transitions in the Lindhard function calculations is crucial for accurately determining the EPC matrix elements" (Sec. II, p. 4)

**Internal evidence.** No figure or number compares intraband-only and full calculations. It is physically expected for a multiband semimetal.

**Literature.** No reference is given.

**Alternatives.** The interband weight could be small at meV energies where bands do not nearly touch.

**Standard practice.** Show both (P-10); optional for the headline.

**Strongest reading.** Interband terms were included.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II
- **Would settle it:** A panel of chi with and without interband terms.
- **Summary:** No comparison with and without interband terms is shown.

## Group A summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: A-02, A-04, A-05, A-06
- Registry changes made in this phase: none
