# Extraction

## 1. Bibliographic header

- **Title:** Development of a Cryogenic Anti-Coincidence System Based on Scintillating Crystals Read Out with Kinetic Inductance Detectors for BULLKID-DM
- **Authors (as printed):** T. Lari, G. Spina, A. Acevedo-Rentería, L. E. Ardila-Perez, L. Bandiera, C. Bonomo, M. Calvo, M. Cappelli, R. Caravita, F. Carillo, F. Cescato, U. Chowdhury, D. A. Crovo, A. Cruciani, A. D'Addabbo, M. del Gallo Roccagiovine, M. De Lucia, G. Del Castello, D. Delicato, F. Ferraro, M. Folcarelli, S. Fu, R. Gartmann, M. Grassi, V. Guidi, D. L. Helis, L. Malagutti, A. Mazzolari, A. Monfardini, T. Muscheid, D. Nicolò, F. Paolucci, D. Pasciuto, L. Pesce, C. Puglia, D. Quaranta, C. M. A. Roda, S. Roddaro, M. Romagnoni, G. Signorelli, F. Simon, A. Tartari, E. Vázquez-Jáuregui, K. Zhao, M. Vignati
- **Venue:** arXiv preprint (physics.ins-det); "submitted to the IEEE for possible publication".
- **Identifier:** arXiv:2611.17089, version v2 (9 Dec 2026), 6 pages. Publicly available.
- **Notices:** none seen on https://arxiv.org/abs/2611.17089v2 (no comments field, withdrawal or correction).

## 2. Abstract (verbatim)

"The BULLKID-DM experiment has been proposed to search for WIMP-like dark matter particles with a mass of 1 GeV or lower and with a WIMP-nucleon interaction cross section down to 10−43 cm2. To achieve this goal, the experiment utilizes a detector consisting of a stack of 16 silicon wafers instrumented with phonon-mediated superconducting Kinetic Inductance Detectors (KIDs), to be operated at the underground facility of the Laboratori Nazionali del Gran Sasso (LNGS), Italy. To reduce the residual background arising from γ-rays, neutrons, and muons, a cryogenic active anti-coincidence system (veto) operating at mK temperatures, surrounding the main detector, is under development. The veto detector consists of segmented scintillating crystals read out by phonon-mediated KID light detectors. Current status and future developments of the veto system are presented. In particular, we focus on cryogenic tests of both bismuth germanate (BGO) and gadolinium aluminum gallium garnet (GAGG) crystals, which had been previously chosen as veto candidate crystals according to our preliminary studies on the dependence of their optical properties (i.e., light yield and scintillation decay time) on temperature. We finally present the operation and preliminary tests of a two-module veto prototype with multiplexed readout."

The arXiv listing abstract is the same in content.

## 3. Figures, tables and equations (no numbered equations)

- **Fig. 1** (p. 2): preliminary veto layout; ~30–60 light detectors of 2×2 cm²; 36 cm across.
- **Fig. 2** (p. 3): holder with light detector; GAGG crystal; LED fibre.
- **Fig. 3** (p. 3): background-subtracted 137Cs spectra, 10 h source and 10 h background each.
  - BGO inset: threshold 17.00 mrad, χ²/ndf 19.2/15, μ = 124.980 ± 0.116 mrad, σ = 6.863 ± 0.122 mrad, FWHM/μ 12.93 %; label E_th = 90 keV. Fit curve drawn ≈ 119–137 mrad.
  - GAGG inset: threshold 12.00 mrad, χ²/ndf 14.5/12, μ = 61.280 ± 0.866 mrad, σ = 12.880 ± 1.226 mrad, FWHM/μ 49.50 %; label E_th = 124.9 keV. Fit curve drawn ≈ 58–73 mrad.
  - Caption: "Thresholds correspond to 5σ for BGO and 4σ for GAGG".
- **Fig. 4** (p. 4): prototype: two BGO bars, four light detectors, five resonators.
- **Fig. 5** (p. 4): |S21| 840–957 MHz, five dips; inset f0/Q: 871/155k, 881/33k, 898/94k, 909/182k, 928/65k. Nominal chain gain −20 dB.
- **Fig. 6** (p. 5): prototype spectra, channel "Res#2" (narrow feedline), 1 h with and 1 h without source; inset: threshold 122 keV, Cs mean 81.195 ± 0.151 mrad, σ 8.324 ± 0.196 mrad, FWHM/μ 24.14 %; 40K and 208Tl marked. The black fit curve runs along the source-run histogram.
- **Table I** (p. 2): s = N_passive/N_veto at 50 keV and relative values at 100, 200 keV. γ: BGO 10.07 (88, 66), GAGG 4.14 (85, 61); n: BGO 1.91 (89, 82), GAGG 12.41 (84, 70); μ: BGO 29.05 (91, 81), GAGG 131.23 (81, 67). No uncertainties.
- **Table II** (p. 4): τ1, τ2 [ms], α: GAGG 0.0109 ± 0.0010, 2.807 ± 0.060, 0.7262 ± 0.0055; BGO 0.1979 ± 0.0006, 1.2558 ± 0.0055, 0.7167 ± 0.0005. Statistical only. No pulse figure.
- **Table III** (p. 5): Cs peak, FWHM/μ, threshold: BGO 124.98±0.12, 12.93±0.23, 90; GAGG 61.28±0.86, 49.5±4.7, 162; Prototype 81.19±0.15, 24.14±0.55, 122.

## 4. Methods

- **Samples, by section.** Abstract: BGO and GAGG crystals; two-module prototype. Sec. IV (p. 3): "(2×2×1) cm3 BGO and GAGG crystals"; light detector 20×20×0.5 mm³ Si with one Al KID. Sec. V (p. 4): "two (10×2.5×2) cm3 BGO crystals read out by four light detectors" (two narrow-feedline, one standard, one double-KID; five resonators). Conclusion: BGO and GAGG small crystals; two-module BGO prototype. One sample of each crystal type shows data.
- **Cryogenics and readout** (p. 3): Oxford Proteox, mixing chamber ≈10 mK; CRS (RFSoC) readout; matched filter; thresholds "set at five times the standard deviation of the filtered noise traces".
- **Calibration** (p. 3): LED pulses through fibre (method of [14]); 662 keV 137Cs source outside cryostat.
- **Simulation** (p. 2): Geant4; reference passive shield Cu 6 cm sides/bottom, 12 cm top; part replaced by crystals; main-detector region 0.2–10 keV; veto threshold 50 keV.
- **Statistics** (p. 5): source and background histograms normalised to live time, subtracted bin by bin, Poisson errors, Gaussian fits.
- **Left unstated:** whether BGO and GAGG used the same light detector and cooldown; LED calibration result (eV per rad, responsivity); KID Q and f0 of the small-crystal device; fit ranges and any continuum term; matched-filter template; impulse response used for Table II and pulse-fit quality; coincidence window; simulated crystal thickness, source terms, statistics; which crystal each prototype channel views; performance of the other prototype channels.

## 5. Supplementary material

None supplied or referred to. No arXiv ancillary files.

## 6. Data and code availability

Not stated.

## 7. Headline claims

1. Both scintillators were tested with KID light detectors at ≈10 mK (abstract; Sec. VI). Tier 1.
2. BGO showed a higher detected light yield than GAGG (Sec. VI). Tier 2.
3. BGO showed better energy resolution than GAGG (Sec. VI). Tier 2.
4. A two-module BGO prototype with multiplexed readout was operated; all five resonances are seen (abstract; Secs. V, VI). Tier 2.
5. The prototype reconstructs the 137Cs photopeak with an estimated threshold of 122 keV (Sec. VI). Tier 2.
6. The results support the feasibility of a cryogenic scintillating veto with multiple KID light detectors (Sec. VI). Tier 2.

## 8. Open questions

- Q-1: Does the projection in [7] reach 10⁻⁴³ cm² at 1 GeV or below? (p. 1)
- Q-2: Is the Fig. 3 GAGG label 124.9 keV consistent with a 12 mrad threshold? (p. 3)
- Q-3: How much do the Gaussian widths depend on fit range and on the continuum, above all for GAGG? (pp. 3, 5)
- Q-4: Can the amplitude ratio in radians be read as a light-yield ratio? (p. 3)
- Q-5: What impulse response, and what fit quality, stand behind a 10.9 µs component? (p. 4)
- Q-6: Table I has no uncertainties and the simulation is not described: what are they? (p. 2)
- Q-7: The conclusion gives the prototype threshold without "best-performing channel": how do the other channels perform? (p. 5)
- Q-8: "Index Terms" holds the IEEEtran template text. (p. 1)
- Q-9: Is the black curve in Fig. 6 a fit to the subtracted spectrum, as the text describes? (p. 5)
- Q-10: Where are the mixed-configuration results mentioned in Sec. III? (p. 2)
- Q-11: Does the 750–950 MHz bandwidth match the readout reference? (p. 4)
