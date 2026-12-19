# Phase 0: Extraction (S0073)

Scope check: the paper reports new measurements of its own (SAW S21 spectra and VOC concentration-response data for two coatings), so it is in scope and is reviewed. Intake: standard review; the intake question was not asked because the run is automated.

The paper is four pages, two columns. I read the full text (`pdftotext`, both layout and raw modes) and looked at every figure at 300 dpi or on the embedded raster images, upscaled (Figs. 1, 2b, 3). Fig. 3 is an embedded raster of 568 x 513 pixels, so its readings are limited by the image resolution (see Section 3).

## 1. Bibliographic header

- Title: Molecular Discrimination Using Core-Shell MOF-Coated SAW Devices
- Authors as printed: Balasubramanian Srinivasan, Aswin Shibu, Veda Sandeep Nagaraja, Alan O'Riordan (Tyndall National Institute, Cork, Ireland).
- Venue: arXiv preprint, cond-mat.mtrl-sci (cross-lists physics.app-ph, physics.chem-ph). Listing comments: "4 pages, 3 figures, conference". The PDF has the format of a conference paper and has no venue statement.
- Identifier: arXiv:2611.36314, version v1, submitted 26 Nov 2026. arXiv-issued DOI "pending registration" on the listing.
- Version reviewed: v1 (PDF downloaded 2026-12-19). Publicly available: yes.
- Notices: the arXiv abstract page shows no correction, withdrawal, replacement or retraction notice and no journal reference. It lists no ancillary files. (Page opened in this run: https://arxiv.org/abs/2611.36314v1.)
- Document properties of the PDF (not part of the paper's text): the embedded title field reads "Concentration-Response Signatures of MOF-Coated 300 MHz SAW Sensors for Methanol and Acetone", which differs from the printed title. Recorded as Q-14.

## 2. Abstract (verbatim, as printed in the PDF)

"A porous sensing layer influences more than mass loading in a surface acoustic wave (SAW) device: molecular adsorption also perturbs its local electrical environment. We investigate this coupling using 128° YX lithium niobate devices coated with ZIF-8 or core–shell ZIF-8@ZIF-67 metal–organic frameworks. The transmission coefficient was monitored at 301 MHz during methanol and acetone exposure (0.5–20 ppm). Changes in linear transmission magnitude followed sublinear power laws. For ZIF-8, fitted exponents were 0.254 for methanol and 0.058 for acetone; introducing the Co-based ZIF-67 shell reversed their ordering to 0.089 and 0.145, respectively. The core–shell coating increased the acetone response by approximately 1.8-fold at 0.5 ppm and 2.5-fold at 20 ppm, with a 4.8-fold enhancement in fitted local concentration sensitivity at 1 ppm. These results show that core–shell architecture modifies both response amplitude and molecule-dependent concentration scaling. Heterogeneous adsorption and altered electrical loading, potentially involving dielectric polarization and interfacial charge redistribution, offer a physical interpretation without directly establishing net molecular charge transfer experimentally. Concentration-response scaling thus complements signal magnitude as an electrical signature for molecular discrimination and real-time environmental monitoring."

The abstract on the arXiv listing is the same text, with plain hyphens in place of en dashes and "deg" in place of the degree sign.

## 3. Figures, tables and equations

Pages are those of the 4-page PDF.

**Fig. 1 (p. 2).** (a) SEM of ZIF-8@ZIF-67 "core-shell" MOF, scale bar 2 µm; (b) SEM of ZIF-8, scale bar 500 nm; (c) XRD of ZIF-8 and ZIF-8@ZIF-67, 2θ about 5 to 42°; (d, e) SEM of the SAW device before and after MOF coating, scale bars 400 µm.
- (a) and (b) are at different magnifications (2 µm vs 500 nm bars). (a) shows irregular aggregates and no resolvable individual core-shell particles; (b) shows near-spherical particles of the order of 100 to 200 nm (estimated from the 500 nm bar, ±30%).
- (c) The two patterns have peaks at the same positions (strongest at 2θ about 7.5°, then about 10.5°, 12.8°, 18°, read from the plot, ±0.3°). The relative intensity of the first peak is much larger in the core-shell trace. No peak assignment, no Co or Zn data and no elemental or cross-sectional image is shown.
- No EDS, XPS, ICP, TEM or any other composition measurement is shown or mentioned.

**Fig. 2 (p. 2).** (a) Schematic of the vapour-delivery and VNA setup. (b) S21 (dB) against frequency for an uncoated and a ZIF-8@ZIF-67-coated device, 265 to 325 MHz.
- Coated device: baseline about -2.0 dB (at 270 MHz), minimum about -3.1 dB near 300.7 MHz (text: 300.66 MHz); dip depth about 1.1 dB, full width at half depth of the order of 10 MHz (±2 MHz). Smooth trace.
- Uncoated device: baseline about -2.5 dB, minimum about -3.9 dB near 301.7 MHz; dip depth about 1.4 dB; several narrow dips between 292 and 299 MHz. All readings ±0.05 dB and ±0.5 MHz from the figure.
- The coated trace lies about 0.4 to 0.5 dB above the uncoated one over the whole span. No spectrum of a ZIF-8-coated device is shown. The text does not say whether the two traces are from the same device before and after coating.

**Fig. 3 (p. 3).** Relative shift in linear |S21| (%), log y axis (0.04 to 0.2), log x axis (0.5 to 20 ppm), four data sets with power-law lines. Error bars are visible on some points only; the caption does not say what they are or how many repeats they represent.
Values read from the embedded raster, upscaled x3 (y calibrated on the four labelled ticks; log-linear fit of tick pixel positions agrees to ±1 pixel; reading uncertainty about ±0.002 absolute, about ±2 to 4% relative):

| C (ppm) | Methanol, ZIF-8 | Methanol, core-shell | Acetone, ZIF-8 | Acetone, core-shell |
|---|---|---|---|---|
| 0.5 | 0.055 | 0.079 | 0.058 | 0.101 |
| 1 | 0.063 | 0.085 | 0.061 | 0.116 |
| 2 | no marker visible | 0.085 | 0.064 | 0.128 |
| 5 | 0.098 | 0.092 | 0.065 | 0.152 |
| 10 | 0.117 | 0.103 | 0.069 | 0.162 |
| 20 | 0.138 | 0.112 | 0.074 | 0.168 |

- At 2 ppm there is no open black marker for methanol on ZIF-8: the dotted line passes at about 0.078 there and the only black symbol is the filled core-shell one at 0.085 (Q-3).
- The error bars that are visible are of the order of ±0.005 to ±0.01 (±5 to 8%).
- Power-law lines reproduce Table I: from a least-squares fit of ln R on ln C to the values above I get beta = 0.256 ± 0.005 (ZIF-8 methanol, 5 points), 0.092 ± 0.011 (core-shell methanol), 0.058 ± 0.006 (ZIF-8 acetone), 0.143 ± 0.012 (core-shell acetone), where ± is the regression standard error from 5 or 6 points and excludes read-off error, repeatability and device-to-device variation. See `05_methods.md`.
- Residuals of the core-shell acetone fit have a systematic pattern (about -3%, +1%, +1%, +5%, +2%, -5% from 0.5 to 20 ppm), i.e. the 20 ppm point lies about 7% below the plotted line (0.168 against about 0.18).

**Table I (p. 3).** A (%), beta, S(1 ppm) (%/ppm): ZIF-8/methanol 0.066, 0.25, 0.017; ZIF-8/acetone 0.061, 0.058, 0.0035; core-shell/methanol 0.083, 0.090, 0.007; core-shell/acetone 0.115, 0.15, 0.017. No uncertainties.
- Text and abstract give beta as 0.254, 0.058, 0.089, 0.145 (abstract, conclusion) and 0.25, 0.058, 0.090, 0.15 (Table I, Sec. III.A).

**Table II (p. 4).** Relative change in |S21| (%) and phase shift (°): ZIF-8 methanol 0.138, +0.018; core-shell methanol 0.122, +0.021; ZIF-8 acetone 0.075, +0.041; core-shell acetone 0.168, +0.043. The table does not state a concentration; the text gives 20 ppm for acetone.
- Text values: "0.075% for ZIF-8 to 0.17% for ZIF-8@ZIF-67" and phase shifts "0.0414° and 0.0434°" (p. 4). The sign of the amplitude change is not given anywhere (R in Eq. 1 is an absolute value).
- Compared with Fig. 3 at 20 ppm: methanol ZIF-8 0.138 vs 0.138 (agrees); acetone ZIF-8 0.075 vs 0.074 (agrees); acetone core-shell 0.168 vs 0.168 (agrees); methanol core-shell 0.122 vs about 0.112 ± 0.002 (differs by about 9%; Q-4).

**Equations (p. 2-3).** (1) R(C) = 100 |10^((s(C)-s0)/20) - 1|, s in dB. (2) R(C) = A (C/Cref)^beta, Cref = 1 ppm. (3) S(C) = dR/dC = beta R(C)/C. (4) Freundlich: q_eq(p) = K_F (p/p_ref)^n. The unnumbered delta = (S21,g - S21,0)/S21,0 is defined on p. 4.

**Values stated in the text, by section.** k²_eff of the uncoated device 6.52 ± 0.46% and conductance-linewidth Q 42.1 ± 2.1; coated device minimum at 300.66 MHz and Q of about 40 ± 1.5 (p. 2-3). Core-shell acetone response "approximately 1.8- and 2.5-fold higher fitted responses at 0.5 and 20 ppm, respectively, with a 4.8-fold increase in local sensitivity at 1 ppm"; core-shell methanol response "becomes smaller than that of ZIF-8 above approximately 4.3 ppm" (p. 3). Conclusion: "2.24-fold at 20 ppm" (p. 4).

## 4. Methods

Samples and conditions:
- ZIF-8: Zn(NO3)2·6H2O 0.2933 g and 2-methylimidazole 0.6489 g, each in 20 mL methanol, stirred 24 h, room temperature, centrifuged 6000 rpm for 15 min, washed three times with 40 mL methanol, redispersed in 40 mL methanol (p. 2).
- ZIF-8@ZIF-67: ZIF-8 (0.25 g) in 50 mL methanol; Co(NO3)2·6H2O 2.91 g (0.01 mol) and 2-methylimidazole 3.08 g (0.0375 mol) each in 50 mL methanol; Co solution added to the ZIF-8 dispersion, then the linker solution; 24 h, room temperature; "light-purple precipitate", centrifuged and washed "repeatedly" (p. 2). Yield, Zn:Co ratio, shell thickness and washing volume are not given.
- Coating: drop-casting from methanolic dispersion at 40 °C with a glass slide above the device; vacuum-dried overnight at 50 °C; stored in a vacuum desiccator. Volume, concentration and mass of MOF per device are not given (p. 2).
- Devices: "a single two-terminal interdigital transducer fabricated on 128° YX LiNbO3, with a nominal operating frequency of 300 MHz"; each terminal connected to a separate calibrated VNA port; S21 monitored at 301 MHz (p. 2). Number of devices, finger pairs, aperture, metallization and device-to-device spread not given.
- Gas: dry N2 via two mass-flow-controlled lines (carrier and dilution); methanol or acetone from a syringe pump (Legato 200, Fig. 2a) into the vapour-generation line; 100 sccm total; chamber at 25 °C, "ambient pressure and humidity conditions"; 0.5 to 20 ppm (p. 2). The concentration points are 0.5, 1, 2, 5, 10, 20 ppm (from Fig. 3).
- Readout: VNA at -5 dBm (0.316 mW into 50 ohm); S21 in dB converted to linear magnitude; response relative to the preceding N2 baseline, Eq. (1) (p. 2).
- Characterization: SEM, XRD (Fig. 1); RF spectra (Fig. 2b); k²_eff and Q from "analysis of uncoated-device RF measurements".
- Analysis: power-law fit, Eq. (2), to 6 concentrations per data set; local sensitivity, Eq. (3); complex perturbation delta (p. 3-4).

Samples named across the paper: abstract, methods, results and conclusion all name two coatings (ZIF-8; ZIF-8@ZIF-67) and two analytes. Data are shown for all four coating-analyte combinations (Fig. 3, Tables I and II). The RF spectrum (Fig. 2b) is shown for an uncoated and a core-shell-coated device only.

Left unstated, that a reader would need:
1. Number of SAW devices per coating, number of exposure cycles per concentration, and what the error bars in Fig. 3 are.
2. Exposure and baseline durations, order of the concentrations, recovery behaviour, time constant or response time; whether the reading was taken at steady state.
3. VNA settings (IF bandwidth, averaging, number of points, sweep or CW), and baseline noise and drift of |S21| at 301 MHz.
4. How the nominal concentrations were generated and verified (syringe size, flow rate, any second dilution stage, independent measurement), and their uncertainty; humidity of the carrier (the text says "ambient ... humidity" with dry N2).
5. MOF loading and film thickness on each device; whether the two devices had the same operating point relative to their S21 minimum.
6. Whether the S21 minimum of the ZIF-8 device was at 301 MHz.
7. Fit procedure (weighting, uncertainties on beta and A).
8. Any exposure of an uncoated device, or of a blank (N2-to-N2 switch), to the same protocol.
9. How k²_eff and Q were obtained (the conductance is not shown).
10. Elemental or structural evidence for a shell (Q-1).

## 5. Supplementary material

None supplied and none referred to in the main text. The arXiv listing has no ancillary files. The paper has no published version that I could find a link to on the listing (no journal reference, no DOI), so nothing further was searched.

## 6. Data and code availability

No data or code availability statement. No repository is named.

## 7. Headline claims

1. Core-shell ZIF-8@ZIF-67 coatings were prepared and used (title, abstract). Tier 2. Abstract sentence 2; Fig. 1; Sec. II.A.
2. "Changes in linear transmission magnitude followed sublinear power laws." Tier 1. Abstract; Fig. 3.
3. Exponent ordering for methanol and acetone reverses when the ZIF-67 shell is introduced (0.254/0.058 to 0.089/0.145). Tier 2. Abstract; Table I; p. 3, 4.
4. The core-shell coating increases the acetone response (about 1.8-fold at 0.5 ppm, 2.5-fold at 20 ppm; 4.8-fold in local sensitivity at 1 ppm). Tier 2. Abstract; Table I.
5. Core-shell architecture "modifies both response amplitude and molecule-dependent concentration scaling". Tier 2. Abstract; p. 3-4.
6. At 20 ppm acetone the amplitude rises 2.24-fold while the phase shift stays comparable. Tier 2. Table II; p. 4.
7. The electrical origin: "Heterogeneous adsorption and altered electrical loading ... offer a physical interpretation". Tier 2. Abstract; Sec. III.B.
8. "Concentration-response scaling thus complements signal magnitude as an electrical signature for molecular discrimination and real-time environmental monitoring." Tier 2. Abstract; p. 4.
9. The reversal and the enhanced acetone transmission "demonstrate" that architecture reshapes the electrical signatures of adsorption (p. 4). Tier 2.

## 8. Open questions

- Q-1. What shows that the product is core-shell rather than a physical mixture or a Zn/Co solid solution? Fig. 1c shows the same pattern positions for ZIF-8 and ZIF-8@ZIF-67; no elemental map or cross-section is shown (p. 2).
- Q-2. How many devices and exposure cycles stand behind each curve in Fig. 3, and what are the error bars (p. 3)?
- Q-3. Why is there no ZIF-8 methanol marker at 2 ppm in Fig. 3 while a fit line passes there (p. 3)?
- Q-4. Why does Table II give 0.122% for core-shell methanol when Fig. 3 shows about 0.112% at 20 ppm; at which concentration is Table II taken (p. 3-4)?
- Q-5. What is the noise and drift of |S21| at 301 MHz over a measurement cycle? The smallest responses are 0.06% (0.005 dB) and the whole ZIF-8 acetone curve rises by only 0.015 percentage points over a 40-fold concentration range (p. 3).
- Q-6. Does a bare LiNbO3 device, or a blank N2 switch, give a response of the same size (p. 2)?
- Q-7. Is the amplitude change an increase or a decrease; Eq. (1) takes an absolute value, and the sign is not reported (p. 2, 4)?
- Q-8. Was the ZIF-8 device operated at the same distance from its S21 minimum as the core-shell device, and what is its spectrum (Fig. 2b shows only the core-shell and an uncoated device)?
- Q-9. How were the nominal 0.5 to 20 ppm vapour concentrations generated and checked? For 100 sccm, 0.5 ppm acetone needs about 0.15 nL/min of liquid (see `05_methods.md`) (p. 2).
- Q-10. Which coating mass and thickness were deposited on each device (p. 2)?
- Q-11. The abstract says 2.5-fold at 20 ppm (fitted) and the conclusion says 2.24-fold (measured); which is the result (p. 1, 4)?
- Q-12. The paper reports no response or recovery time, though "real-time" monitoring is claimed (abstract).
- Q-13. Exposure time per concentration and whether uptake had reached equilibrium (p. 2-3): the fixed-time response of a flexible-aperture ZIF to a molecule of kinetic diameter larger than the nominal 3.4 Å window may be kinetically limited.
- Q-14. The PDF's embedded title field differs from the printed title (document properties). Noted only as a bibliographic fact.
