# Phase 0: Extraction

## 1. Bibliographic header
- **Title:** Spectroscopic signatures of mode-selective electron-phonon coupling in transient reflectivity change on charge-density-wave TiSe2
- **Authors (as printed):** Yu Mizukoshi, Muneaki Hase
- **Venue:** arXiv preprint, cond-mat.mtrl-sci
- **Identifier:** arXiv:2609.10348v1, 9 Sep 2026 (title page dated 10 September 2026)
- **Publicly available:** yes
- **Notices:** none found on the arXiv abstract page for v1 (no withdrawal, correction or ancillary files).

## 2. Abstract (from the paper)
"We report on time- and spectrally resolved pump–probe spectroscopy measurement on the charge-density wave (CDW) state of TiSe2 at helium temperatures. The non-oscillatory component of the spectrally resolved signals exhibit a sign reversal near 1.5 eV, which was interpreted as a redshift of the optical transition energy originated from the interband transition between the Se p-based valence band to the Ti d-derived conduction band. Furthermore, the oscillatory components exhibit distinct spectral dependences between the optical phonons and the CDW-derived modes, suggesting the mode-selective coupling."

The arXiv listing abstract is the same text.

## 3. Figures, tables, equations
Page numbers are PDF pages. Values marked "vector" were read from the vector paths of the figures (`pdftocairo -svg`); the reading uncertainty is then that of the plotted marker, about 0.5% of the axis range.

- **Eq. (inline), p. 4:** f(t) = A0 + Σ(i=1,2) Ai exp(−t/τi), fitted for t > 350 fs.
- **Fig. 1, p. 13:** (a) setup; (b) reflectance: ellipsometry (297 K) and Drude–Lorentz from literature at 300 K and 10 K. Vector: 10 K maximum at 1.575 eV (R = 0.562); 300 K maximum near 1.66 eV; ellipsometry plateau with maximum near 1.5 eV (R ≈ 0.54). 10 K curve rises across 1.40–1.575 eV (R = 0.5555 at 1.40, 0.5586 at 1.45, 0.5611 at 1.50, 0.5622 at 1.55).
- **Fig. 2, p. 14:** spectrally integrated ΔR/R, fit, residual, FFT power. τ1 = 608 fs, τ2 = 6.0 ps (p. 4). Modes 3.4, 3.5, 5.2, 6.2 THz. Oscillation amplitude about 1.6 × 10^-4 at 0.3 ps (±0.2 × 10^-4).
- **Fig. 3, p. 15:** colour map and traces at 889, 856, 834, 806, 783 nm (1.40–1.58 eV). Sign change "approximately 1.52 eV" (p. 4). Scan shown to 15 ps.
- **Fig. 4, p. 16:** (a) A0 (plotted ×2), A1, A2 against probe energy; (b) τ1; (c) τ2; (d) schematic "Equilibrium" and "With pump" reflectance. Vector: A1 (10^-4) 3.9 at 1.40, maximum 6.75 near 1.457, 5.7 at 1.477, 4.7 at 1.486, 2.3 at 1.497, −1.1 at 1.518; no A1 point at 1.507. A2 maximum 3.65 near 1.42. A0×2 changes sign near 1.50. τ1 ranges 0.36–1.02 ps (falls from about 1.0 ps at 1.40 eV to 0.36 ps at 1.49 eV). τ2 ranges 5.6–10.7 ps. In (d) the two curves cross at 1.63 eV.
- **Fig. 5, p. 17:** (a) FFT power map; (b) AM "3.4 THz"; (c) ZFP1 3.4 THz after 10 ps; (d) ZFP2 5.2 THz; (e) A1g 6.2 THz; grey = background. Vector: the 20 points of (b) and of (c) agree to within 0.006 of the peak value at every energy; (b) shows no background; (c) background 0.40 at the peak. (d) peak 0.99 on a background of 0.72 at 1.477 eV; point lies below background at 1.40 eV. (e) 0.99 at 1.40, 0.19–0.23 from 1.45 to 1.50 with background 0.19–0.28, 0.53 at 1.57.
- **Fig. S1, p. 21:** oscillatory ΔR/R, 4.8–140 K, pump fluence 5 µJ/cm2; amplitude at 4.8 K about 6 × 10^-5.
- **Fig. S2, p. 21:** FFT spectra, all time and after 10 ps.
- **Fig. S3, p. 22:** (a) amplitudes: 3.46 THz 6.9 (4.8 K), 6.2 (100 K), 5.6 (120 K), 3.5 (140 K) × 10^-5; 3.40 THz (×20) 4.4 → 0.47; (b) damping 3.46 THz 0.57 → 3.8 ps^-1; (c) frequencies 3.46 → 2.95 THz, 3.40 → 3.36 THz, 6.13 → 6.07 THz; (d) Raman values of Sugai et al., about 3.60 THz (AM, 10 K), 3.47 THz (ZFP), 6.24 THz.
- **Fig. S4, p. 23:** (a) main pulse spectrum (about 780–880 nm) and four tuned spectra centred near 800, 818, 835, 852 nm; (b) traces at 800, 811, 823, 834, 845 nm probe for each pulse; (c) ΔR/R spectra at 0, 250, 500 fs, 1 ps, 5 ps.

## 4. Methods (pp. 3–5)
- **Sample:** one bulk TiSe2 single crystal from HQ Graphene, freshly cleaved. Named once; no other samples are mentioned in the abstract, results or conclusion. All ultrafast figures are for this material; the number of cleaves or spots is not stated.
- **Source:** Ti:sapphire oscillator, 825 nm, 80 MHz, 35 fs, 50 nm FWHM.
- **Detection:** fast scan, pump modulated at 19.5 Hz; home-built monochromator (slits 500 µm, resolution < 7 nm FWHM); Si-PIN balanced detection.
- **Pump:** absorbed fluence 3.45 µJ/cm2; spot ~60 µm (pump), ~30 µm (probe).
- **Temperature:** 4.8 K (text; Fig. 2 caption says 4.7 K), closed-cycle cryostat.
- **Reflectance:** ellipsometry at ambient; Drude–Lorentz parameters from refs 26, 27.
- **Analysis:** biexponential plus offset fit; FFT of residual; FFT intensity integrated over each mode, background from surrounding frequencies; damped-oscillator fits (SM).
- **Not stated:** pump and probe polarization; probe fluence; how absorbed fluence was computed; steady-state laser heating; integration windows and background windows for Fig. 5; FFT time window, padding and apodization; number of scans and repeats; uncertainties for Fig. 5; whether ΔR/R was divided by the spectrally selected R at each wavelength; chirp of the probe; fit function for SM Fig. S3.

## 5. Supplementary material
Supplied in the same PDF (SM sections I and II, Figs. S1–S4, pp. 18–24). Nothing referred to in the main text is missing.

## 6. Data and code availability
"The data that supports the findings of this study are available from the corresponding author upon a reasonable request." No code statement.

## 7. Headline claims
| # | Claim | Where | Tier |
|---|---|---|---|
| H1 | Non-oscillatory component changes sign near 1.5 eV | abstract, p. 4, conclusion | 1 |
| H2 | The sign change is a redshift of the M-point (Se p → Ti d) transition | abstract, p. 5, conclusion | 2 |
| H3 | Oscillatory components have different spectral dependences for the A1g phonon and the CDW-derived modes | abstract, p. 6, conclusion | 2 |
| H4 | This suggests mode-selective electron–phonon coupling | title, abstract, conclusion | 2 |
| H5 | Four modes are identified (ZFP1, AM, ZFP2, A1g) | p. 4 | 2 |

## 8. Open questions
- Q-1 (p. 17): Why are Fig. 5(b) and 5(c), stated to come from different time windows, the same to within 0.6% of the peak?
- Q-2 (p. 23): How much of the probe-energy dependence in Fig. 5 is set by the probe pulse spectrum, given that SM Fig. S4(b) shows traces at one probe wavelength changing with the pulse?
- Q-3 (pp. 13, 15): 1.40–1.41 eV (886–889 nm) lies at or beyond the edge of the main pulse spectrum in Fig. S4(a). What signal level and noise do those points have?
- Q-4 (p. 6, p. 16): A1 is at 85% of its maximum at 1.477 eV; in what sense is the carrier response reduced "around 1.48 eV"?
- Q-5 (p. 16): The schematic in Fig. 4(d) crosses at 1.63 eV; does the model give the observed negative ΔR/R at 1.55 eV?
- Q-6 (p. 5): τ1 varies by a factor of 2.8; is it "almost independent" of probe wavelength?
- Q-7 (pp. 3–4): 825 − 800 nm is 25 nm, not the stated 35 nm (65 meV); which centre wavelength is meant?
- Q-8 (p. 17): The Fig. 5 caption says "ZFP1 in (d)"; (d) is ZFP2.
- Q-9 (p. 14, p. 21): Why is the oscillation amplitude in Fig. S1 (5 µJ/cm2) about a third of that in Fig. 2 (3.45 µJ/cm2)?
- Q-10 (SM I): Is the 3.46 THz mode "barely observable at 140 K" when Fig. S3(a) gives it half its low-temperature amplitude?
- Q-11 (p. 3): What is the sample temperature under 80 MHz illumination?
- Q-12: No text addressed to a reviewer or AI system was found.
