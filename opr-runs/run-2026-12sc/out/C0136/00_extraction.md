# Phase 0: Extraction

## 1. Bibliographic header

- Title: Optical Calibration of a Frequency-Domain-Multiplexed X-Ray TES Microcalorimeter Array via Photon-Number-Resolved Statistics
- Authors (as printed): Giacomo Gorla, Bernard Sohl, Emanuele Taralli, Martin de Wit, Luciano Gottardi, Kevin Ravensberg, Kenichiro Nagayoshi, Davide Vaccaro, Hugo van Bohemen, Mio Poortvliet, Wolfgang Löffler
- Venue: Sensors 2026, 26, 6788 (published 27 October 2026), https://doi.org/10.3390/s26216788
- Identifier: arXiv:2610.40194, version v1 reviewed (the v1 file is the journal's typeset layout, 14 pages). Public: yes.
- Notices: the arXiv abstract page (https://arxiv.org/abs/2610.40194v1) shows a journal reference and no withdrawal or comment. The Crossref record for the DOI lists no update or relation. The publisher's page could not be opened (network policy refused the host).

## 2. Abstract (verbatim, from the PDF)

"Transition-edge sensor (TES) microcalorimeters for future X-ray space observatories require accurate low-energy calibration, a regime where conventional X-ray sources are limited by intrinsic linewidth, count rate, or experimental complexity. In this work, we investigate fiber-coupled optical photons as a compact calibration tool for an Athena-like TES array. Optical pulses at 405 nm were generated with an acousto-optic modulator and delivered through an optical fiber onto a selected TES pixel inside a dilution refrigerator, via a dedicated cryogenic alignment interface. Externally triggered pulses were processed with an optimal-filter pipeline, including baseline subtraction, drift correction, and multi-Gaussian reconstruction of the pulse-height spectrum. The reconstructed spectra show resolved photon-number peaks consistent with the Poissonian statistics expected from an attenuated coherent source, reaching equivalent energies above 400 eV with a mean photon number exceeding 100 per pulse. The detector response was further tested for linearity by comparing the measured photon-number distributions against those predicted from the independently calibrated number of photons sent to the detector and a single, globally estimated detection efficiency, confirming Poissonian, linear behaviour across nearly two orders of magnitude in photon number. These results demonstrate that fiber-delivered optical photons can probe the few-eV to sub-keV response of Athena-like TES microcalorimeters, offering a practical and extensible framework for future low-energy calibration studies."

## 3. Figures, tables and equations

- Fig. 1, p. 3: chip photo, 8 × 9 array schematic, pixel geometry 105 × 15 µm.
- Fig. 2, p. 4: fiber alignment bracket and three-part Al shield.
- Fig. 3, p. 4: optical bench; AOM, iris, element labelled "405 nm notch filter", fiber, connectors, power meter drawn on a dashed branch at the cryostat feedthrough.
- Eq. (1), p. 5: optimal-filter amplitude.
- Fig. 4, p. 6: normalised template (negative pulse; onset ≈ 6.7 ms, recovery over a few ms).
- Fig. 5, p. 7: six spectra of the aligned pixel with multi-Gaussian fits and Poisson comparisons. Panel labels: (µ, ΔE_FWHM, χ²/ν) = (1.06, 2.14 ± 0.01 eV, 1.69), (4.91, 2.56 ± 0.01, 1.26), (11.55, 2.29 ± 0.01, 0.74), (40.11, 2.35 ± 0.04, 0.89), (96.21, 2.54 ± 0.01, 1.05), (101.80, 2.44 ± 0.03, 1.16). Residual axes span ±0.002. Last panel's spectrum axis ends near 403 eV; residual points run to n ≈ 131.
- Fig. 6, p. 9: (a) measured, self-Poisson and linear-model distributions; (b) |p_meas − q| and |p_meas − l|: tallest linear-model bars ≈ 0.0065 ± 0.0005 (first dataset, n = 0, and datasets near µ_sent 4-5 × 10⁶), read from the 3-D bar plot; (c) fidelity for nine datasets at µ_sent ≈ 5×10⁴ to 5×10⁶: ≈ 99.99, 99.99, 99.99, 99.98, 99.98, 99.86, 99.52, 99.91, 99.81 % (± 0.01 %); (d) "theoretical" N·E_γ against "measured centroid energies", log-log, E_th = 1.0025 E_meas − 0.0439, R² = 0.99999, RMSE = 0.322 eV.
- Fig. 7, p. 10: stacked histogram of nine settings, µ = 1.06, 4.91, 11.55, 19.72, 40.11, 58.91, 86.27, 96.21, 101.96; data end near 392 ± 3 eV at the 10-count floor.
- Fig. 8, p. 11: (a) Px36, Px44, Px35: µ = 2.26, 0.42, 7.07; ΔE = 2.220, 2.183, 2.517 eV, printed without uncertainties; (b) combined histogram 0-30 eV, centroids and widths free, ΔE_FWHM = 2.61 ± 0.27 eV, χ²/ν = 1.12.
- Text values: η̂ = Σµ_meas/Σµ_sent = 2.02 × 10⁻⁵ (p. 8); background upper limit ≲ 5 × 10⁻⁷ counts s⁻¹ over 0-400 eV (p. 8); first-neighbour crosstalk < 10⁻⁴ at 6 keV (p. 8).

## 4. Methods

- Sample: one SRON Ti/Au TES array, 317 µm pitch, Au 1.0 µm / Bi 5.5 µm absorbers, TES 105 × 15 µm, expected ΔE 1.6-2.1 eV at 6 keV (p. 2-3). Bath ≈ 58 mK (p. 3).
- Pixel lists: "six pixels of the array were biased and read out simultaneously", "Pixel 36 was aligned with the optical fiber and was the intended illumination target" (p. 3); "Two additional TES pixels detected optical photons" (p. 10; Px36, Px44, Px35); "three simultaneously read-out pixels" (pp. 2, 12). Abstract: "a selected TES pixel". Figs. 5-7 do not name their pixel; Fig. 8 shows three.
- Source: 405 nm laser diode, 3.06 eV; AOM gate 200 ns to ≈ 5 µs, every 20 ms; for the highest µ the AOM was bypassed and the diode current modulated directly, with its fiber connected straight to the cryostat feedthrough (p. 5). Splices 200 µm → 5 µm → 3 µm core inside the cryostat (p. 9).
- Analysis: baseline subtraction with outlier rejection, optimal filter with a common median template, linear baseline-drift correction, multi-Gaussian fit with common peak spacing (zero-photon component separate), spacing sets the energy scale (pp. 5-6).
- µ_sent from power-meter readings "at pulse widths and diode currents matching each acquisition", meter immediately before the fiber entered the cryostat (p. 8).
- Unstated: number of events per dataset; which datasets bypassed the AOM; fiber-to-chip height and alignment accuracy; power-meter model, averaging and uncertainty; uncertainty on µ_sent, µ_meas and η per dataset; measured laser wavelength and width; fitted peak spacing in pulse-height units per dataset and per pixel; zero-photon peak width; histogram bin widths; which pixel(s) the other three biased channels were and what they recorded; whether Fig. 8 is one of the nine settings.

## 5. Supplementary material

None referred to; none supplied; none listed on arXiv.

## 6. Data and code availability

"Data are available from the corresponding author upon reasonable request." No code statement.

## 7. Headline claims

| # | Claim (short) | Location | Tier |
|---|---|---|---|
| H1 | Fiber-delivered optical photons probe the few-eV to sub-keV response | Abstract, p. 1 | 2 |
| H2 | Resolved peaks consistent with Poisson statistics, to > 400 eV and µ > 100 | Abstract | 2 |
| H3 | One global efficiency confirms Poissonian, linear behaviour over nearly two decades | Abstract, pp. 8-12 | 2 |
| H4 | Fiber pulses delivered onto a selected pixel; method extends to multiplexed array operation | Abstract, p. 12 | 2 |
| H5 | Energy resolution in the few-eV range / ≈ 2.1-2.5 eV | p. 8, p. 12 | 2 |
| H6 | Method extends to multiplexed pixels without measurable cross-pixel calibration bias | p. 11 | 2 |
| H7 | Full-energy-scale Poissonian linearity up to ≈ 400 eV for large-absorber Athena-like pixels | p. 2 | 2 |

## 8. Open questions

- Q-1: Is the linearity in Fig. 6d independent of the fit, given a common-spacing constraint and an energy axis set by each dataset's own spacing? (pp. 6, 10)
- Q-2: What is the uncertainty of µ_sent, and is the spread of µ_meas/µ_sent compatible with it? (p. 8)
- Q-3: Does a fidelity of 99.5-99.99 % discriminate a nonlinearity of a few per cent? (p. 9)
- Q-4: Which datasets used direct diode modulation and a different fiber path? (p. 5)
- Q-5: Why does Px35 (µ = 7.07) receive about three times the photons of the targeted Px36 (µ = 2.26)? (pp. 3, 11)
- Q-6: Fig. 8 caption says the ΔE values include 1σ uncertainties; none are printed. (p. 11)
- Q-7: Fig. 5 ΔE values 2.56 and 2.54 eV fall outside the stated "2.1 to 2.5 eV"; does resolution really degrade with µ? (p. 8)
- Q-8: Is χ²/ν = 1.69 compatible with Poisson counting errors? (p. 8)
- Q-9: How was power measured at pulse energies of order 10⁻¹⁴ J? (p. 8)
- Q-10: Fig. 3 labels a "405 nm notch filter" in the path of the 405 nm beam. (p. 4)
- Q-11: Highest µ is 101.80 in Fig. 5 and 101.96 in Fig. 7. (pp. 7, 10)
- Q-12: Was the laser wavelength measured? (p. 4)
- Q-13: How sensitive is the combined-histogram test to a relative gain error between pixels? (p. 11)
- Q-14: Do the cited works say what they are cited for (refs 10, 11, 15-17, 20-23)?

No text addressed to a reviewer or an AI system was found.
