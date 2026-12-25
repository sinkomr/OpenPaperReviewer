# Group C: Crossover and tunneling regime

### C-01: Keldysh parameter below one

**Claim (verbatim).** "However, the estimated Keldysh parameter satisfies γK < 1 throughout this range, suggesting that photocarrier generation is dominated by tunneling." (p. 4, Fig. 3a; SI Sec. 9)

**Check.** The plotted gamma_K uses hbar omega/(e E_int xi) with xi = 1.96a from a 1D Hubbard formula, U/tau about 7.3 (SI p. 29). The same section also gives gamma_K = omega sqrt(m Delta)/(eE) (Eq. 23), and the paper uses m* = 0.45 me and Delta = 1.8 eV for E_p. Calculation with E_int = E/2: hbar/sqrt(m* Delta) = 3.06 angstrom, against an effective xi of 9.6-11.4 angstrom implied by the plotted axes. gamma_K(Eq. 23) = 2.6-2.9 at 0.56-0.62 eV and 14 MV/cm, 1.5 at 0.42 eV and 17.8, 1.3 at 0.38 eV and 19. The SI calls the model dependence a slight shift; it is a factor of about 3.7. The authors' own theory paper takes xi about a at U/tau about 10 [C-003], while the SI uses 1.96a. The top axes also do not correspond to one constant xi: gamma_K/(hbar omega) read from Figs. 2e and 3a implies 9.6 and 11.4 angstrom (at 7.5 and 14 MV/cm). Strongest reading: the MIR and 0.56 eV data are near the crossover, gamma_K of order 1 (0.3-3 depending on the model).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI Sec. 9, Fig. 3; C-003; C-006
- **Would settle it:** An independently measured or computed xi for NiPS3, or a DC-field tunneling threshold.
- **Summary:** gamma_K < 1 holds only for one choice of length scale; with the paper's own m* and gap it is about 1.2-2.9.

### C-02: 0.56 eV tunneling form

**Claim (verbatim).** "The field dependence of n at ℏω = 0.56 eV, which lies in the range ∆/4 < ℏω < ∆/3, deviates from the power-law scaling expected for four-photon absorption and is instead quantitatively captured by the tunneling form" (p. 4, Fig. 3c)

**Check.** The plotted solid curve in Fig. 3c (vector path) is E^2 exp(-E_th/E) with E_th = 45.7 MV/cm. On 12 points digitized from a 600 dpi crop, rms residual 0.18 for that form (best E_th about 45.6), 0.70 for E^8: the data deviate from four-photon scaling and are captured by the tunneling form, as claimed. A free power law E^5.7 fits equally well (rms 0.16), so the fit does not by itself select tunneling; that inference is judged under C-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** Field dependence over a wider range, with free-exponent and mixed-channel fits.
- **Summary:** Fixed E^8 is excluded and the tunneling form fits; a free power law also fits, which bears on C-04.

### C-03: MIR data follow tunneling form

**Claim (verbatim).** "In these regimes, the measured field dependence of n quantitatively follows the tunneling form, again confirming its non-perturbative origin (Fig. 3f,i)." (p. 4, Fig. 3f,i)

**Check.** The plotted solid curves (vector paths) are E^2 exp(-E_th/E) with E_th about 4.6 (0.42 eV) and 9.3 MV/cm (0.38 eV), and they follow the points; fixed E^10 and E^12 laws fail badly. On digitized points a free power law fits about as well: E^1.75 at 0.42 eV and E^2.2 at 0.38 eV (E^2.5 with relative weighting). At 0.42 eV the free-fit E_th is compatible with zero; at 0.38 eV that depends on the weighting (-0.1 to 6.1 uniform, 4.5 to 8.8 relative). Exponents near 2 are also what one-photon absorption gives (the paper's own calibration, Fig. 1c). Impulsive Raman drive (SI Sec. 3D dismisses it using NIR scaling only), heating or saturation are not excluded; the steps in photon energy argue against a purely featureless background. What holds: the data can be described by the tunneling form and are far from fifth- and sixth-order scaling. 'Confirming its non-perturbative origin' goes further than that.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f,i; SI Sec. 3D, Sec. 5
- **Would settle it:** MIR field scans over a decade in E with low-field points; a below-step control photon energy with its field dependence.
- **Summary:** The tunneling form describes the MIR data and N-photon laws fail, but power laws near E^2 fit about as well, so non-perturbative origin is not confirmed.

### C-04: Tunneling-dominated mechanism

**Claim (verbatim).** "we observe pronounced resonant features at frequencies near integer fractions of the bandgap that resemble multiphoton absorption, while their field dependence reveals a tunnelingdominated excitation mechanism." (p. 2; abstract)

**Check.** This rests on Fig. 3c,f,i (C-02, C-03). Scale check (calculation): a many-body Landau-Dykhne threshold pi Delta/(2 e xi) with xi = 11.4 angstrom is about 25 MV/cm internal, 50 MV/cm vacuum [C-006]; the Kane two-band value with m* = 0.45 me is pi sqrt(m*) Delta^1.5/(2 e hbar) = 92 internal, 185 vacuum [C-001]. The plotted 0.56 eV curve (45.7) is close to the first; the MIR curves (4.6, 9.3) are far below both, and Gaussian averaging (SI Sec. 9) raises rather than lowers a fitted threshold. The authors' best reply is that fifth- and sixth-order laws are excluded (Fig. 3f,i), the 0.56 eV fit has the expected scale and steps sit at Delta/N. That supports a narrower statement: the field dependence is not that of lowest-order multiphoton absorption and is consistent with tunneling, quantitatively plausible at 0.56 eV. It does not reveal tunneling as the dominant mechanism, least of all at 0.38 and 0.42 eV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c,f,i; C-001; C-006
- **Would settle it:** A field scan showing a measured exponential (curvature on a ln(n/E^2) versus 1/E plot) with a threshold consistent with an independent estimate.
- **Summary:** Field dependences rule out lowest-order multiphoton laws and are consistent with tunneling, but do not single it out, especially in the MIR.

### C-05: Quoted threshold fields

**Claim (verbatim).** "The resulting effective field scales are Eth,eff = 6.57, 7.53, and 9.02 MV/cm, respectively." (SI Sec. 5, p. 21)

**Check.** The solid lines in Fig. 3 are vector paths in the PDF and can be fitted directly. Fig. 3c is E^2 exp(-E_th/E) with E_th = 45.7 MV/cm (rms 0.002 a.u.); 6.57 gives rms 1.35. Between 9.03 and 14.47 MV/cm the line rises 17-fold, whereas 6.57 gives 3.4-fold. Fig. 3f gives 4.6 MV/cm against the quoted 7.53. Fig. 3i gives 9.3, close to the quoted 9.02. So the first two quoted numbers are not those of the plotted fits. The main text rests on the fitted curves, not on the numbers, so correcting them leaves the main conclusions in place; the SI's comparison with perovskite field scales and its frequency trend (C-06) would change.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c,f,i; SI Eq. 15
- **Would settle it:** Fit parameters with uncertainties and the fitted data as a table.
- **Summary:** The plotted curves correspond to about 45.7, 4.6 and 9.3 MV/cm, not the quoted 6.57, 7.53 and 9.02.

### C-06: Frequency-dependent threshold

**Claim (verbatim).** "we note that such a frequency-dependent effective tunneling threshold aligns well with our theory (Secs. 10 and 11) and existing experimental literature." (SI Sec. 5, p. 22)

**Check.** No theoretical E_th versus frequency is plotted against the data. The values of the plotted fits (45.7, 4.6, 9.3 MV/cm at 0.56, 0.42, 0.38 eV; C-05) are not monotonic in frequency. For the quoted values, the leading nonadiabatic correction at gamma_K about 0.4 and 0.34 differs by about 1% (1 - gamma^2/8, standard atomic form, recalled and not checked), against a 20% step from 7.53 to 9.02. Zhang et al. report a frequency-dependent threshold in CsPbBr3 [C-001], a different material.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Sec. 5; C-001
- **Would settle it:** Overlay the model E_th(omega) on fitted values with uncertainties.
- **Summary:** No quantitative comparison is made, and the plotted fits do not show the quoted frequency trend.

### C-07: Anisotropy suppressed at 0.56 eV

**Claim (verbatim).** "this anisotropy is markedly suppressed at ℏω = 0.56 eV (Fig. 3b): the carrier response becomes comparable along the a and b axes" (p. 4, Fig. 3b; SI Table I)

**Check.** Fig. 3b: the radius at b is about 0.73 of a, against about 0.55 at 0.97 eV (Fig. 2e inset), so a and b are closer. SI Table I gives S2/S0 = 17.0 +- 1.4% and S4/S0 = 16.1 +- 1.4% at 0.56 eV, and SI Sec. 5 itself calls this clearly resolved anisotropy. The main text says comparable along a and b, not isotropic. What is established: reduced a/b anisotropy with a large remaining angular modulation; 'markedly suppressed' needs that qualification.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Table I, Fig. 3b
- **Would settle it:** The same harmonic analysis for the 0.97 and 0.71 eV data, at matched signal to noise.
- **Summary:** a and b are closer than at 0.97 eV, but harmonics of 17% and 16% remain, as the SI itself states.

### C-08: MIR isotropy

**Claim (verbatim).** "Concurrently, n becomes increasingly insensitive to the pump polarization (Fig. 3e,h), providing further evidence for the dominance of tunneling-driven excitation." (p. 4, Fig. 3e,h)

**Check.** Table I: no harmonic exceeds 2 sigma at 0.42 or 0.38 eV, with sensitivity limits 11.2% and 14.5% of the mean, comparable to the 16-17% seen at 0.56 eV. The SI states this limit; the main text uses the result as evidence anyway. An isotropic background (Raman, heating, defects) would give the same. Band tunneling with anisotropic masses is expected to stay anisotropic (SI Eq. 17).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI Table I
- **Would settle it:** Polarization scans with about 3% noise.
- **Summary:** Isotropy is only within a noise floor of 11-15%, and isotropy does not identify tunneling.

### C-09: Avalanche is minor

**Claim (verbatim).** "quantitative estimates of carrier energy, threshold field, and pulse intensity indicate that they make at most a minor contribution under our driving conditions" (p. 4; SI Sec. 12)

**Check.** Table II quiver energies reproduce (for example 0.468 eV for holes at 9.5 MV/cm), below 2.0 eV. The multi-cycle bound compares with an intensity threshold for a different insulator [C-007], of which only the abstract was read, and it does not contain that number. The SI states no rate data exist for NiPS3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Sec. 12
- **Would settle it:** Pulse-duration dependence at fixed peak field.
- **Summary:** Ballistic estimate is sound; the multi-cycle bound is borrowed from another material.

## Group C summary

- Verdicts: 1 Supported, 6 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-04
- Registry changes made in this phase: none
