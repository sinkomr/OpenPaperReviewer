# Phase 0: Extraction

## 1. Bibliographic header

- Title: Searching for electron-coupled dark matter with an ultrasensitive superconducting magnetometer
- Authors as printed: Ernst David Herbschleb, Daniel Gavilan-Martin, Rainer Körber, Elektra Dakogiannis, Younggeun Kim, Derek F. Jackson Kimball, Norikazu Mizuochi, Dmitry Budker, Arne Wickenbrock
- Server and identifier: arXiv:2612.06405v1 [hep-ph], submitted 3 Dec 2026; public. 36 pages.
- Version reviewed: v1.
- Notices: the arXiv abstract page (https://arxiv.org/abs/2612.06405v1) was opened; it shows no withdrawal, correction or comment, and no ancillary files.

## 2. Abstract (verbatim)

"Dark matter may consist of ultra-light particles such as axions or axion-like particles (ALP). The gradient of the ALP field acts on electron spins as an oscillating pseudomagnetic field. Most experiments probe this interaction through the spins of the sensor itself. In our work, the soft-ferromagnet inner-layer of a magnetically shielded room transduces the ALP field into a real magnetic field. The transduction efficiency is close to unity at low frequencies and drops at higher frequencies. We search for this field with a superconducting quantum interference device (SQUID) magnetometer at the Physikalisch-Technische Bundesanstalt in Berlin. We record eleven 6.5-hour runs, timed to the daily maxima of the sensitivity, with a noise floor down to 105 aT Hz−1/2. We analyse frequencies from 10 Hz to 4 MHz, covering over five orders of magnitude in a broadband search for ALPs (from 4.1×10−14 to 1.7×10−8 eV). Our statistical treatment considers the stochasticity of the ALP field and its time dependence. We find no evidence for dark matter and exclude the ALP–electron coupling down to gae > 1.0×10−10 at 95% confidence, which is up to two orders of magnitude below previous laboratory limits. With feasible sensor upgrades, the method could surpass current astrophysical bounds."

The arXiv listing's abstract matches (it writes the same text with TeX markup).

## 3. Figures, tables and equations

- Fig. 1 (p.2): shield cross section (two 3 mm mu-metal layers, 8 mm Cu-plated Al), transduction sketch, room and Earth geometry.
- Fig. 2 (p.5): (a) normalised sensitivity against date, runs 1–11; minimum 0.55 ± 0.02 of maximum (read). (b) 390-min time trace, range about ±0.7 nT. (c) power spectrum per bin, floor about 1 aT² near 10 kHz. (d) CLs sketch.
- Fig. 3 (p.6): filtered power against frequency with 95% global threshold; 1 − p panel; threshold near 1−p ≈ 5×10⁻⁹ (read). Filtered power near 1 MHz about 1.3×10⁴ aT².
- Fig. 4 (p.6): left, 95% limits on gae with mean (dark red) and an unlabelled lighter band; right, comparison. Read from the left panel at 500 dpi (reading uncertainty about 0.03 dex): mean line lower edge, median 1.7×10⁻¹⁰ for 3×10⁻¹²–10⁻¹¹ eV, lowest 1.6×10⁻¹⁰; band lower edge lowest 9.5×10⁻¹¹; mean about 3×10⁻⁹ below 10⁻¹³ eV and 2.5×10⁻⁸ near 1.5×10⁻⁸ eV. Right panel: electron g−2 line near 7×10⁻⁶, torsion-pendulum dipole–dipole line near 7.5×10⁻⁹, XENONnT (solid) near 1.9×10⁻¹², solar ν near 3×10⁻¹¹, red giants near 1.3×10⁻¹³; USTC curve about 3×10⁻¹⁰–10⁻⁹; caustic curve minimum about 8×10⁻¹².
- Fig. 5 (p.9): |T| against frequency; constant μ and Snoek-law μ(f). |T|(1 MHz) ≈ 0.055 (blue), 0.09 (orange).
- Fig. 6 (p.10): sensor layout, photograph.
- Fig. 7 (p.12): injection at 6 kHz into one file; bound floor about 2.5×10⁻¹⁰; 1σ noise about 1.7×10⁻¹⁰.
- Figs. 8, 9 (p.17–19): simulated ALP at 6 kHz, gae = 7×10⁻¹⁰.
- Fig. 10 (p.27): effect of the noise–ALP cross term on bounds.
- Figs. 11–13 (p.28–31): CLs sketch; simulated bounds without and with window.
- Fig. 14 (p.31): quadrature histograms at 20 Hz; lineshapes; combined-power histogram with gamma and normal curves (mean about 1000, strongly skewed).
- Fig. 15 (p.32): noise mean and variance against number of neighbours at 10 kHz.
- Fig. 16 (p.33): 100 injections, 40 min, mean and spread of recovered gae.
- Fig. 17 (p.33): the seven final candidates; 1-min-file baseline about 180 aT² near 0.8 and 1 MHz and about 120 aT² at 3.9 MHz; lineshape width about 2 Hz at 1 MHz; five candidates spaced 0.217 Hz.
- Main equations: (7) |Ba| ≈ 3×10⁻²¹ T at gae = 10⁻¹³ (p.3); (12)–(14) transfer function (p.8–9); (16)–(18) combination and CLs (p.11–12); (A25)–(A27) lineshape (p.19); (A104)–(A108) (p.27); (A112)–(A116) gamma (p.29); (A117)–(A121) window (p.30); (B16)–(B19) (p.35–36).

## 4. Methods

- Sensor: PTB multichannel SQUID system; magnetometer Z7, 48 mm pick-up coil, vertical axis; liquid-He dewar (p.10).
- Shield: PTB ZUSE MSR, inner volume (2.56×2.56×2.38) m³, shielding factor ≳100 at 0.1 Hz, active compensation (p.10).
- Acquisition: NI 4462 at 50 kHz, DC coupled, one 390-min file per run; NI 5922 at 10 MHz, 90 Hz high pass, 1-min files with about 0.5 s gaps (p.11).
- Calibration: test field 10 kHz–4 MHz; roll-off from about 1 MHz, −20% at 4 MHz (p.11).
- Sample lists: abstract "eleven 6.5-hour runs"; results "11 data runs of 390 minutes each" and "11 files total", "4,290 files total"; methods "390 minutes"; Fig. 2a shows runs 1–11 between about 24 June and 11 July 2026. They agree.
- Analysis: Hann window, DFT, lineshape-matched filter, per-run velocity weights, noise mean and variance from 2,500 neighbouring candidates each side spaced 10⁻⁵ fa, outliers removed, gamma distributions, CLs (p.11–12, 23–32).
- Candidate search: 95% global threshold; veto on more than twelve consecutive candidates; presence in all 11 data sets; lineshape comparison (p.4–5).
- Transfer model: closed spherical shell, R = 1.25 m, d = 3 mm, μ = 45000+1800i, σ = 1.5×10⁶ S/m, with Snoek-law μ(f) (p.8–9, 33–36).

Left unstated: absolute calibration accuracy; whether the roll-off is applied to the limits; calibration below 10 kHz; uncertainty of T; criterion for "present in the 11 datasets"; outlier-removal rule; what the light band in Fig. 4 is; detection efficiency of the candidate cuts; data and code availability.

## 5. Supplementary material

None referred to beyond the paper's own Methods and Appendices A and B, all included. No ancillary files.

## 6. Data and code availability

No statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | ALP field transduced by the shield; efficiency near unity at low f, drops at high f | Abstract | 2 |
| H2 | noise floor down to 105 aT Hz−1/2 | Abstract, p.11 | 1 |
| H3 | frequencies 10 Hz–4 MHz analysed | Abstract | 1 |
| H4 | no evidence for dark matter | Abstract, p.5 | 2 |
| H5 | gae > 1.0×10−10 excluded at 95% | Abstract, Fig. 4 | 2 |
| H6 | up to two orders below previous laboratory limits | Abstract, p.7 | 2 |
| H7 | feasible upgrades could surpass astrophysical bounds | Abstract, p.7 | 2 |

## 8. Open questions

- Q-1 (p.6): does the typical limit reach 1.0×10⁻¹⁰, or only fluctuations?
- Q-2 (p.6): what is the light band in Fig. 4?
- Q-3 (p.6): how does "previous laboratory limits" treat the XENONnT line drawn as laboratory?
- Q-4 (p.4–5): can a strong ALP signal survive the twelve-consecutive veto?
- Q-5 (p.4): what is the efficiency of requiring presence in all 11 data sets?
- Q-6 (p.11): is the calibration roll-off applied to the limits?
- Q-7 (p.9): how uncertain is T, and was it tested with a real field?
- Q-8 (p.29–31): does the combined power at 20 Hz have the shape the model predicts for 11 runs?
- Q-9 (p.30): is Eq. (A120) what was implemented?
- Q-10 (p.22, 31): are runs a day apart independent at the lowest frequencies?
- Q-11 (p.7): do sensor upgrades help where the noise is from the shield or outside?
- Q-12 (p.8): is the phase across the room ≲10⁻⁴?

No text addressed to a reviewer or AI system was found. The acknowledgments state that LLM agents assisted editing and the development of the Appendix B model.
