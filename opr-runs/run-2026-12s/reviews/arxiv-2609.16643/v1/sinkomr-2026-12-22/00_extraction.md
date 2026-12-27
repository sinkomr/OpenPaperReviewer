# Phase 0: Extraction

## 1. Bibliographic header

- Title: Accurate noise spectroscopy using quantum sensing ensembles
- Authors as printed: Dhilan T. Vallury, Nikolai Dontschuk, Alexander M. Jakob, Alexander J. Healey, David A. Simpson
- Venue: arXiv preprint, cond-mat.mes-hall; "8 pages main + 15 pages supplementary"
- Identifier: arXiv:2609.16643v1, submitted 15 Sep 2026. Publicly available.
- Landing page (https://arxiv.org/abs/2609.16643v1, fetched 2026-12-22): only v1 listed; no withdrawal, correction or other notice seen. No ancillary files listed.

## 2. Abstract (verbatim)

"Noise spectroscopy with quantum sensors is a powerful tool for characterising the properties of the sensor environment and detecting critical magnetic phenomena. While replacing single sensors with large ensembles promises substantial gains in measurement sensitivity and field of view, the output becomes difficult to interpret when there is a variable coupling to targets across the sensing ensemble. In this work we present an analysis procedure for accessing the true source noise spectrum using ensemble coherence from dynamical decoupling measurements. We show that sequence timing plays a dual role in ensemble noise spectroscopy, setting both the frequency selectivity and the weighted collection of signal across the ensemble, and demonstrate how incorporation of the coupling distribution allows accurate parameter extraction of the noise. We apply this procedure to a model system, shallow nitrogen-vacancy centres in diamond, and show that consistent information about the spectral character of MHz-range surface noise can be obtained from two sensing ensembles featuring distinct depth distributions. Our results pave the way for using large quantum sensor ensembles for quantitative, broadband noise spectroscopy, with straightforward extension to other solid-state and molecular sensing platforms."

The listing abstract is the same.

## 3. Figures, tables and equations

- Eq. 1 (p. 2): S(omega) = -(pi^2/4T) ln C(T). Eq. 2 (p. 2): Cbar(T) = integral of exp[-(4T/pi^2) S'(omega) D(d)] P(d) dd, D = d^-3, omega = pi/tau, T = N tau.
- Fig. 1 (p. 2): schematic of the ensemble, XY8-N sequence, single-sensor and ensemble inversion.
- Fig. 2 (p. 3): (a) coherence against depth, N = 16, 64, 256; (b) sub-sampling of P(d); (c) simulated Sbar for a delta and a rectangular distribution; (d) Sbar at omega = 4.0 MHz against width; (e) fitted exponent accuracy against width (1-15 nm) for noise 0, 1, 2 %; Nruns = 200. Read from Fig. 2e: uninformed median about 0.81 at width 7 nm; with 2 % noise the reconstruction median at widths 1-5 nm is about 0.8-0.9.
- Fig. 3 (p. 4): (a) two (P, S') pairs giving the same Sbar; (b) width accuracy against fit residual, coloured by "total accuracy" (exponent x amplitude), data with 0.1 % noise; (c) Gauss-cutoff, Gaussian and rectangle best fits; (d) cases above 98 % exponent accuracy, width accuracy 0.65-1.0.
- Fig. 4 (p. 4): Lorentzian truth; (c) distinction factor chi2(power law)/chi2(Lorentzian) against tau_corr, noise 0.2, 1, 2 %, truth and "close" distributions; (d) fit accuracy. Read from Fig. 4c at point B: about 150 (truth, 0.2 %), 7 (1 %), 2.5 (2 %); close guess about 2.6, 2.2, 1.6 (all +/- about 10 %).
- Fig. 5 (p. 5): experiment. (a) Fomblin oil on diamond; (b) 1H and 19F NV-NMR, dips at tau about 183.5 +/- 0.5 and 195 +/- 0.5 ns, N = 64, 128, 256; (c) fitted depth distributions, mean depths 5.09 nm (2 keV) and 10.6 nm (4 keV); (d) Sbar with power-law fits, N = 16, 32, 48, 64, 96, 128, x axis "omega [Hz]" from about 3.5e5 to 3e7; fitted curves roll off steeply above about 1e7; (e) fit residuals; (f) reconstructed S' at the mean depths, and 4 keV at the 2 keV mean depth.
- Fig. S1 (p. 11): coupling ambiguity; five rectangles (4-12 to 8-24 nm) fit equally; fitted amplitude changes by a factor 8 (S1e), amplitude accuracy colour scale 0.9-1.0 (S1b).
- Fig. S2 (p. 13): box plots of exponent accuracy, naive and reconstructed, noise 0, 1, 2 %.
- Fig. S3 (p. 14): residual against width, overlap and cut-off accuracy. Fig. S4 (p. 15): the same at noise 0, 0.1, 1, 2 %; at 2 % the lowest residuals belong to width accuracy 0.2-0.5. Fig. S5 (p. 16): three guess shapes. Figs. S6, S7 (pp. 17-18): distinction factor, Lorentzian accuracy.
- Fig. S8 (p. 19): NV-NMR fits and depth distributions. Fig. S9 (p. 21): XY8-16 to XY8-128 decays of the 4 keV ensemble; 13C dips at T about 11.7 us (N = 16), 23 us (N = 32), 47 us (N = 64), 94 us (N = 128); envelope parameters for N = 64: T2 = 35.1(51) us, A = 1.67(12), p = 0.57(4); panel (c) "First point normalisation".
- Fig. S10 (p. 22): power law, Lorentzian, double Lorentzian. chi2 (2 keV) 0.1901, 0.3555, 0.1879; (4 keV) 0.1518, 0.3718, 0.1186. S10c (d = 8 nm): power law, 4 keV above 2 keV by about 3 at 1e6 and about 2.2 at 1e7 (+/- 0.3).
- Fig. S11 (p. 23): d^-3 and d^-4 fits. chi2: d^-3 0.1901, 0.1518; d^-4 0.2087, 0.0926. Exponents d^-3: 0.54(2), 0.65(2); d^-4: 0.57(3), 0.76(2).
- Tables I-III (p. 17): sampled guess-distribution parameters.

## 4. Methods

- Sample (p. 6): one Element Six electronic-grade diamond; 100 um spots; 2 and 4 keV nitrogen implants at 1e12 cm^-2; 7 degree tilt; anneal in 5 % H2/N2; UV ozone.
- Samples named: abstract "two sensing ensembles featuring distinct depth distributions"; methods "a range of implant energies and a range of dosages"; results "2 and 4 keV nitrogen ion implantation"; conclusion "two shallow NV ensembles". Data are shown for the 2 and 4 keV spots; raw decay curves only for 4 keV.
- Setup (p. 7): widefield microscope, 532 nm, 250 mW, about 10 kW/cm^2, 50 x 50 um, sCMOS; bias field "approximately 70 mT"; final-pulse phase-cycled reference; 1 ns AWG.
- NV-NMR depth fit (pp. 19-20): Eqs. S22-S26; rho_H = 67 nm^-3, rho_F = 41 nm^-3; free Gauss-cutoff fit; 4 keV cut-off fixed from 2 keV fit; residual Cexp/Cguess.
- Decay processing (p. 21): composite of Lorentzians (13C) and stretched-exponential envelope; additive removal of 13C; division by the envelope "to ensure consistent first-point normalisation".
- Spectrum fit (pp. 12-13): Levenberg-Marquardt on time-domain residuals of Eq. 2.
- Not stated: fitted depth-distribution parameters and their uncertainties; fitted water-layer thickness; nuclear T2*; pi-pulse duration; whether the fitted model curves are normalised like the data; experimental readout-noise level; averaging; whether 2 keV data were processed as the 4 keV data; how 2 sigma bands were obtained; definition of the accuracy metrics for exponent and amplitude; number of spots or repeat measurements.

## 5. Supplementary material

Supplied in the same PDF (Sections I-III, Figs. S1-S11, Tables I-III). Nothing referred to is missing.

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims

1. Ensemble decay data can be turned into the true source spectrum when the coupling distribution is included (abstract; Sec. III). Tier 2.
2. Sequence timing sets both frequency selectivity and ensemble weighting (abstract; p. 2). Tier 1.
3. Ignoring the distribution gives significant errors (p. 2; Sec. III). Tier 2.
4. Including the distribution allows accurate parameter extraction (abstract). Tier 2.
5. Width known within 10 % gives accurate extraction with up to 2 % noise (Sec. III). Tier 2.
6. The two ensembles give consistent information on MHz-range surface noise (abstract; Sec. III). Tier 2.
7. A consistent power-law surface noise spectrum is identified (Sec. III). Tier 2.
8. The agreement of the extracted spectra shows the accuracy of the method (p. 6). Tier 2.
9. The method extends to other platforms (abstract; Sec. III). Tier 1.

## 8. Open questions

- Q-1 (p. 21): Are the fitted model curves normalised to the first point as the data are, and what does that normalisation do to Sbar?
- Q-2 (p. 5): Can Eq. 2 with a power law produce the steep high-frequency roll-off of the fitted curves?
- Q-3 (p. 6): Do the two ensembles agree in exponent and amplitude within their uncertainties?
- Q-4 (p. 23): How was d^-3 chosen over d^-4?
- Q-5 (p. 20): Does the NV-NMR fit (Eq. S26) include the depth-dependent background decoherence?
- Q-6 (p. 11): How is "amplitude accuracy" defined: on C or on 10^C?
- Q-7 (p. 15): What does the fit residual select at 2 % noise?
- Q-8 (p. 5): Is "omega [Hz]" angular or ordinary frequency, and is "1 to 10 MHz" right?
- Q-9 (p. 7): Is the field 70 mT, given the NMR dip positions and 13C dips?
- Q-10 (pp. 5-6): Main text cites "Fig. 4a, 4b, 4d, 4e, 4f" for panels of Fig. 5.
- Q-11 (p. 6): Can the Fig. 4c distinction factor be compared with the experimental residual ratio?
- Q-12: What uncertainty do the depth distributions add to the exponents and amplitudes?

No text addressed to a reviewer or an AI system was found.
