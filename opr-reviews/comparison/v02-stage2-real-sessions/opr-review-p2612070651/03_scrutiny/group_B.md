# Group B: Lattice response (acoustic strain wave)

### B-01: Lattice peak shift develops over ~15 ps

**Claim (verbatim).** "The (0 0 9) fundamental reflection exhibits no resolvable peak-position shift within the first few picoseconds after photoexcitation. A clear shift develops only on the extended, tens-of-picosecond timescale, reaching its maximum displacement at approximately 15 ps before partially recovering" (p. 12)

**Internal evidence.** Fig. 2a (XFEL, 3.7 mJ cm-2): Δq ≈ 0 for t < 3 ps (≈ -0.15e-3 ± 0.05e-3 Å-1 at 3 ps against a 1σ band of ±0.2-0.3e-3), a minimum of ≈ -1.1e-3 ± 0.1e-3 Å-1 at ≈ 16 ps (SI p. 9 gives "~16 ps"), and ≈ -0.72e-3 at 45-50 ps. SI Fig. 4 shows that the peak height and width do not change within ≈ ±2.5% per point, so the shift is rigid. SI Fig. 6a shows the amplitude at +15 ps is linear in fluence with intercept consistent with zero. The shift was measured by Gaussian fits of a coupled θ-2θ scan at each delay. Consistent between abstract, text and SI.

**Literature.** Surface absorption of a light pulse launches a stress pulse of coherent longitudinal phonons (Thomsen et al. 1986, abstract only [C-043]); that the film-averaged peak shift then develops over the sound-transit time of the film follows from this picture but was not checked in the source.

**Alternatives.** Thermal expansion launched by the same absorbed energy produces the same strain signal. It is not distinct from "acoustic strain wave": both are the lattice response. The Gaussian centroid of a film-averaged peak understates a strain that is confined to the top tens of nm early on; SI Fig. 4a notes an asymmetric tail that the Gaussian does not reproduce, so the film-averaged centroid is insensitive to early, depth-localised strain. The claim is about the peak-position shift, as written.

**Standard practice.** Position, intensity and width channels are all shown (P-9), uncertainties are shown as bands (P-3, P-22), and the fluence dependence is given at the extremum (P-24). Not shown: pump penetration depth and absorbed fluence (P-23), which control the rise time.

**Strongest reading.** The film-averaged c-axis lattice constant does not change measurably in the first ≈ 3 ps, expands by ≈ 0.05% with a maximum at ≈ 15-16 ps, and relaxes partially afterwards. This is the claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a; SI Fig. 4
- **Summary:** The film-averaged c-axis peak shift is zero within noise for ~3 ps, peaks near 15-16 ps and then relaxes.

### B-02: Strain velocity agrees with the bulk sound velocity

**Claim (verbatim).** "The resulting transit-time estimate of the strain velocity, Vs ≈ 100 nm/15 ps ≈ 6.7 nm ps−1, agrees well with the c-axis sound velocity of Vs = 5.88 nm ps−1, independently measured via coherent acoustic-phonon oscillations in bulk LuFe2O4" (p. 14)

**Internal evidence.** 100 nm / 15 ps = 6.67 nm ps-1 ✓. The difference from 5.88 is +13%. Reading uncertainty of the maximum time from Fig. 2a / SI Fig. 4c: ≈ ±2 ps (digitised minimum at ≈ 16 ps; the paper's 15 ps), which gives 5.6-7.1 nm ps-1 around 16 ps and 5.9-7.7 nm ps-1 around 15 ps for a 100-nm film (100 nm / 18, 14, 17, 13 ps); both intervals contain or touch 5.88. The thickness is "~100 nm" with no stated method or uncertainty (A-03), and no uncertainty is given for either velocity. The comparison uses a surface-launched pulse crossing a film whose strain is probed as a film average; a pump penetration depth comparable to the film thickness (not given) would change the time at which the average peaks.

**Literature.** The 5.88 nm ps-1 value is attributed to ref. 42 (Lee et al., on bulk LuFe2O4). I could not open that source beyond its Crossref abstract [C-020]; the value, its uncertainty and its geometry are unverified. It is for LuFe2O4, not YbFe2O4.

**Alternatives.** Any film-averaged expansion whose time scale is set by a sound velocity of order 5-7 km/s through 100 nm would give the same number; the agreement discriminates little between a strain-wave transit and other 10-20 ps processes (e.g. heat spread over the film).

**Standard practice.** A quantitative comparison carries uncertainties (P-3, P-4): not given.

**Strongest reading.** The ≈15-16 ps maximum is consistent, within the unstated uncertainties of the film thickness and the timing, with a c-axis sound transit across a ~100-nm film at a velocity of a few km/s, similar to the cited bulk value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 14; Fig. 2a; Methods p. 24
- **Would settle it:** The film thickness with an uncertainty (X-ray reflectivity or Laue fringes) and the source's value and uncertainty for the sound velocity.
- **Summary:** The 13% agreement is real but carries no stated uncertainty, the thickness is unsourced and the reference value was not verified.

### B-03: The delayed rise is a strain wave

**Check.** The interpretation is the standard one for a delayed film-averaged Bragg-peak shift after surface absorption and is consistent with B-02 within the uncertainties. Thermal expansion of the heated film is the same physical response (see E-02), so "strain wave" and "heating" are not alternatives for this claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A delayed film-averaged c-axis expansion on the sound-transit timescale is the standard signature of a strain pulse.

### B-04: Δc/c ≈ +0.05%

**Check.** Recomputed: Δq = -1.1e-3 Å-1 at q(009) = 2π × 9/25.11 = 2.252 Å-1 gives Δc/c = 1.1e-3/2.252 = 4.9e-4 = 0.049%; Δc = 25.11 × 4.9e-4 = 0.0123 Å. Both agree with the paper (+0.05%, +0.012 Å). The SR value (Δq ≈ -1.3e-3) would give 0.058%, which is within the same order and does not contradict it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The quoted strain follows from the plotted Δq and the stated c-axis.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01 (C-03, E-07, F-02), B-02 and A-03 (thickness)
- Registry changes made in this phase: none
