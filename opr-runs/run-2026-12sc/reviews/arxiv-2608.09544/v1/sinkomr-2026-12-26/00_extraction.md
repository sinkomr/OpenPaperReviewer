# Phase 0: Extraction

## 1. Bibliographic header
- Title: Optimization studies of silicon remoTES cryogenic calorimeters
- Authors as printed: G. Angloher, M.R. Bharadwaj, A. Böhmer, S. Braun, M.R. Cababie, I. Colantoni, I. Dafinei, N. Di Marco, C. Dittmar, F. Ferella, F. Ferroni, S. Fichtinger, A. Filipponi, M. Friedl, D. Fuchs, L. Gai, M. Gapp, M. Heikinheimo, K. Heim, K. Huitu, M. Kellermann, R. Maji, M. Mancuso, L. Pagnanini, F. Petricca, S. Pirro, F. Pröbst, G. Profeta, A. Puiu, F. Reindl, K. Schäffner, J. Schieck, P. Schreiner, C. Schwertner, P. Settembri, K. Shera, M. Stahlberg, A. Stendahl, M. Stukel, C. Tresca, S. Yue, V. Zema, Y. Zhu, L. Ziegele, N. Zimmermann
- Preprint: arXiv:2608.09544v1 [physics.ins-det], 10 August 2026; 14 pages. Publicly available.
- Notices: none on the arXiv abstract page (https://arxiv.org/abs/2608.09544v1). No ancillary files.
- A journal version exists: J. Low Temp. Phys., doi:10.1007/s10909-026-03485-6, published 4 December 2026 (Crossref record; no update or correction listed). This review is of arXiv v1, as requested.

## 2. Abstract (verbatim)
"The remoTES design, developed within the COSINUS experiment, enables a broader range of materials to be operated as cryogenic calorimeters read out with Transition Edge Sensors (TESs). In this configuration, the TES is fabricated onto a separate chip and thermally coupled to the absorber via a gold (Au) link. The remoTES concept has been successfully tested on various target materials. To further enhance detector performance and to fully exploit the advantages of the remote coupling design a series of optimization studies has been conducted using silicon (Si) absorbers as benchmark. This work presents an evaluation of several measurements aimed at reducing the thermal boundary resistance and enhancing signal transmission across Si remoTES interfaces, specifically from the absorber to the phonon collector and from the phonon collector to the TES. By testing a new Au link design and three distinct phonon collector configurations, Au, copper, and aluminum (Al)/Au, we achieved a baseline resolution of (21.5±0.3) eV using the Al/Au phonon collector."

The arXiv listing abstract is the same text.

## 3. Figures and tables
- Fig. 1 (p. 4): schematic of the remoTES design and photograph.
- Fig. 2 (p. 5-6): Au bridge and Au island TES designs.
- Fig. 3 (p. 7): standard events (SEVs), Au bridge vs Au island, absorber hits (left) and collector hits (right). Island decays faster. The island absorber-hit trace reads the same as the Au pc trace of Fig. 5 (about 0.40 at 100 ms, 0.14 at 150 ms, 0.07 at 200 ms).
- Fig. 4 (p. 8): collector layouts. Au, Cu: D ≈ 2 mm, 3 mm², 200 and 250 nm. Al/Au: two Al pads 1 µm, 1 mm² each; Au 0.6 µm, "0.13 mm²", drawn as 300×300 µm plus two 500×80 µm strips (0.17 mm² total).
- Table 1 (p. 9): absorber 20×10×5 mm³; 25 µm Au wire, ball bonded; Au island TES. Heat capacity, printed in µJ/K: Au 7.7e-7, Cu 1.5e-6, Al/Au 1.3e-7 (Au part). Baseline resolution: 267.2±2.1, 94.6±0.5, 21.5±0.3 eV.
- Fig. 5 (p. 10): left, SEVs (peaks at about 83, 91 and 90 ms; record about 328 ms). Right, noise power spectra; y axis "Power (V²/Hz)", caption "eV² Hz⁻¹". Read from the 600 dpi panel (about ±30 %): at 10 Hz Au 1.1e8, Cu 1.5e8, Al/Au 1.2e5; at 1 kHz Au 1e6, Cu 4.5e7, Al/Au 3.4e4; at 10 kHz Au 1.1e5, Cu 2.7e7, Al/Au 1.4e4.
- Fig. 6 (p. 10): calibrated spectra. Full width at half maximum read from pixel columns of the 600 dpi render (about ±0.07 keV): Au 1.94 keV, Cu 1.31 keV, Al/Au main peak 0.33 keV. Text (p. 9): 1370.7±37.1, 1282.3±19.6, 109.0±27.0 eV.
- No numbered equations.

## 4. Methods
- Detectors: three Si remoTES, one per collector (p. 8, Table 1). Separate measurement in §4.1 with a sputtered Au collector (0.2 µm, 3 mm²) and Au island TES, with ball bond on the absorber and wedge bond on the TES side (p. 6).
- Sources: 55Fe below the absorber; in §4.1 a second collimated 55Fe source on the collector (p. 6). §4.2: "55Fe calibration sources" held identical (p. 8).
- Analysis: SEVs; optimal filtering [36] for spectra; calibration on Mn Kα 5.89 keV; baseline resolution "following the procedure described in [9]" (p. 9).
- Sample lists: abstract, "three distinct phonon collector configurations, Au, copper, and aluminum (Al)/Au"; §4.2, the same three (p. 7-8); conclusion, "Au, Cu, and Al/Au" (p. 10). Figs. 5 and 6 and Table 1 show all three. §4.1 additionally uses a bridge-TES detector that is not described.
- Not stated: transition temperatures, operating points and bias currents, bath temperature, TES chip identities, number of runs or cooldowns, exposure times, sampling rate, record counts, cuts and efficiencies, number of empty baselines, fit model for the Kα width, linearity or saturation treatment, details of the Au bridge detector, heat-capacity formula and temperature.

## 5. Supplementary material
None supplied and none referred to. Pulse-shape analysis is deferred to a future publication (p. 11).

## 6. Data and code availability
No statement.

## 7. Headline claims (tier)
remoTES enables more absorber materials (1); tested on various targets (1); measurements aimed at transmission across interfaces (1); baseline resolution 21.5±0.3 eV with Al/Au (2); Al/Au best of the three (2); Au island decays faster than Au bridge (2); port geometry and collector material studied for effect on transmission and resolution (2); collector material plays a significant role in transmission and performance (2).

## 8. Open questions
- Q-1 (p. 9-10): Are Fig. 5 noise spectra in V²/Hz or eV²/Hz?
- Q-2 (p. 9-10): Do Fig. 5 spectra and templates reproduce the Table 1 resolution ratios?
- Q-3 (p. 9-10): Do the quoted Kα widths match Fig. 6?
- Q-4 (p. 9): Are the heat capacities in the printed unit plausible?
- Q-5 (p. 7, 9): How does the Au detector at 267 eV relate to the cited 89 eV Au-collector result?
- Q-6 (p. 8): Cu described as more weakly electron-phonon coupled than Au: does [35] say so?
- Q-7 (p. 6-7): What detector gave the Au bridge traces?
- Q-8 (p. 11): Was any baseline resolution measured for the Au bridge design?
- Q-9 (p. 8-9): Which Au-pad area enters the heat capacity, 0.13 or 0.17 mm²?
- Q-10 (p. 13-14): References [25], [29] and [35] are one paper listed three times.
- No text addressed to a reviewer or an AI system was found.
