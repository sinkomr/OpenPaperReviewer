# Phase 0: Extraction

Review mode: standard. The intake question was not asked because the run is automated (see `prompt.md`).

Material read: the PDF from https://arxiv.org/pdf/2609.10500v1 (15 pages), its text (`pdftotext`), every page as an image, and each data panel cropped from a 400 dpi render. The figures are embedded raster images of about 200 to 240 ppi, so readings below carry the stated uncertainty. Values marked "digitized" were read by colour-masking the cropped panel and calibrating on the axis ticks.

## 1. Bibliographic header

- **Title:** Phonon-Bottleneck-Governed Ultrafast Hot-Carrier Super-Diffusion in Transition Metal Dichalcogenides
- **Authors as printed:** Yuwei Zhang, Dongyang Wan, Tao Zhou, Hao Wu, Junpeng Lu, Zhenhua Ni
- **Venue:** arXiv preprint, cond-mat.mes-hall
- **Identifier:** arXiv:2609.10500 (https://arxiv.org/abs/2609.10500v1)
- **Version reviewed:** v1, submitted 9 September 2026
- **Publicly available:** yes
- **Notices:** the arXiv abstract page (opened 2026-12-20) shows one version, no comment field, no journal reference, no withdrawal or correction notice, and no ancillary files.

## 2. Abstract (verbatim)

> Two-dimensional transition metal dichalcogenides (TMDCs) are promising for low-power optoelectronics, yet their operational speed is widely considered constrained by low room-temperature mobilities and carrier transit delays. Here, by combining on-chip terahertz optoelectronic sampling with thermally evaporated Ohmic contacts, we eliminate external parasitic delays and directly capture the intrinsic interfacial photoresponse in unencapsulated TMDCs under zero bias. The devices achieve ultrafast relaxation lifetimes of 48.5 ps in MoS2/Au and 14.2 ps in MoSe2/Ag, translating to intrinsic 3-dB bandwidths of 4.4 GHz and 7.5 GHz, respectively. Spatial scanning and bias-dependent measurements show that this response is position-independent and bias-immune, ruling out conventional drift-limited transport and identifying hot-carrier super-diffusion driven by an interfacial electron temperature gradient as the operative mechanism. Furthermore, ultrafast pump-probe spectroscopy reveals that the macroscopic response time is quantitatively synchronized with the microscopic optical-to-acoustic phonon scattering lifetime governed by the intrinsic phonon bottleneck. Our findings establish phonon engineering as a viable paradigm to tailor non-equilibrium optoelectronic dynamics, offering a blueprint for zero-bias, ultrafast, self-powered devices.

The abstract on the arXiv listing is the same text.

## 3. Figures and tables

The paper has four figures, no tables and no numbered equations.

**Fig. 1 (p. 5). Device schematic, zero-bias transients, and their spectra.**
- 1a: schematic. Three electrodes (bias, ground, readout); LT-GaAs switch in the readout line. No micrograph, no dimensions.
- 1b: normalized transients, MoS2/Au and MoSe2/Ag, labelled 48.5 ps and 14.2 ps. Window about -14 to 150 ps. Digitized:
  - MoS2/Au: 0.19 at -12 ps, 0.49 at -5 ps, peak at 0 to 1 ps; 0.81 at 5 ps, 0.59 at 20 ps, 0.44 at 50 ps, 0.37 at 65 ps, 0.25 at 100 ps, 0.15 at 149 ps (each ±0.02). Time from peak to 1/e: 65 ± 3 ps without a baseline.
  - MoSe2/Ag: 0.12 at -12 ps, 0.24 at -5 ps, peak at 1.5 ps; 0.46 at 10 ps, 0.22 at 20 ps, 0.17 at 30 ps, 0.14 at 50 ps, 0.10 at 65 ps (each ±0.02); 1/e at 14 ± 1 ps after the peak. After about 90 ps the trace is a few straight segments.
  - Rise: both traces climb from about 0.2 to the peak over roughly 8 to 12 ps.
- 1c: "Current (a.u.)" against frequency, log-log, 0.2 to 100 GHz. A dashed horizontal line sits at 0.50 ± 0.01 of the low-frequency value; dashed verticals at 4.4 and 7.6 GHz. Digitized crossings: MoS2/Au falls below 0.707 at 3.1 ± 0.2 GHz and below 0.5 at 4.3 ± 0.2 GHz; MoSe2/Ag below 0.707 at 5.1 ± 0.3 GHz and below 0.5 at 7.4 ± 0.3 GHz. The first plotted points are at 0.24, 0.97, 1.70 and 2.43 GHz (spacing 0.73 ± 0.03 GHz). The MoS2/Au curve has a minimum near 7.5 GHz and maxima near 10 and 16 to 20 GHz.
- Text values (p. 4): "48.5 ps", "14.2 ps", "4.4 GHz and 7.5 GHz"; LT-GaAs lifetime "<2 ps"; pump 680 nm, 1 mW (caption).

**Fig. 2 (p. 7). Ohmic against Schottky device; position scan.**
- 2a: band schematics (MoS2/Au "Ohmic", WSe2/Au "Schottky"). No measured band alignment.
- 2b: normalized transients to 350 ps. The MoS2/Au trace has the same fine structure as the MoS2/Au trace of Fig. 1b (shifted by about 4 ps), so it is the same measurement on a longer window. Digitized: late level (t > 200 ps) 0.117 ± 0.006; level before the rise (t < -8 ps) 0.06 to 0.18, mean 0.12. Single exponential plus constant fitted from 6 to 345 ps: τ = 54 ± 5 ps, constant 0.11. WSe2/Au: rises to 0.88 by 10 ps, stays between 0.82 and 0.99 out to 345 ps.
- 2c: transients at -4, -2, 0, +2, +4 µm, in pA, to 400 ps. Digitized peaks: 131, 170, 234, 165 and about 82 pA (±5 pA). The 0 µm trace levels at about 25 pA (200 to 400 ps). Reviewer fits of a single exponential plus constant to the digitized traces: about 68, 62, 55, 55 and 41 ps (±10 ps; traces overlap, which limits this reading).
- 2c inset: "Relaxation time" against position, 11 points from -5 to +5 µm, no error bars. Read: 50, 48, 44, 42, 44, 38, 42, 42, 44, 44, 46 ps (±2 ps). Dashed line labelled 44.6 ps.
- 2d: peak current against position, 13 points from -6 to +6 µm, no error bars. Digitized: 6, 37, 98, 68, 180, 200, 235, 224, 162, 34, 12.5, 13, -5 pA (±2 pA; the +3 µm point ±3 pA). Negative positions are labelled Au, positive MoS2.
- Text values (p. 6): scan range "±4 μm"; lifetime "~44.6 ps".

**Fig. 3 (p. 8). Bias dependence.**
- 3a, 3b: transient at +0.3 V on 200 ps and 1000 ps windows, with a two-component fit. Data peak about 212 pA near 15 to 30 ps; fitted fast component peaks at about 160 pA near 18 ps; fitted slow component peaks at about 88 pA near 70 ps and is about 33 pA at 1000 ps.
- 3c, 3d: the same at -0.3 V. Data peak about +87 pA at 10 ps, cross zero near 30 ps, settle near -78 pA; fitted fast component peaks at about 128 pA; slow component about -82 pA. Between about 40 and 120 ps the data lie 15 to 25 pA above the fitted line.
- 3e: y axis "PTE Current (pA)", 100 to 200; 21 points from -1.0 to +1.0 V; flat fit line at 157 pA. Read (±2 pA): -1.0 to -0.1 V: 150, 157, 151, 154, 159, 153, 151, 160, 158, 154; 0 V: 160; +0.1 to +1.0 V: 166, 165, 164, 163, 166, 160, 168, 165, 166, 156. The caption calls this panel "Extracted response time of the fast component".
- 3f: "PC Current (pA)" against bias, linear: about -520 pA at -1.0 V, about 0 at 0 V, +450 pA at +1.0 V; about +150 and -160 pA at ±0.3 V (±15 pA).

**Fig. 4 (p. 10). Pump-probe and lifetime comparison.** The figure has panels a, b, c.
- 4a: normalized ΔR/R for flakes labelled 5 nm, 13 nm, 30 nm, to 150 ps, with fit lines. Digitized (±0.01): 5 nm: 0.85 at 10 ps, 0.53 at 50 ps, 0.37 at 100 ps, 0.28 at 148 ps; 13 nm: 0.59, 0.37, 0.20, 0.14; 30 nm: 0.47, 0.13, 0.05, 0.03. Time to 1/e: about 100, 50 and 16 ps.
- 4b: schematic of relaxation (e-ph fast, ph-ph slow).
- 4c: τ_PTE (with error bars) and τ_ph-ph (no error bars) at 5, 13, 30 nm. Read (±1 ps): τ_PTE = 29 (24 to 34), 45 (42 to 47.5), 70 (63.5 to 76) ps; τ_ph-ph = 32, 45, 65 ps.
- Text (p. 9): thicknesses "5 nm, 13 nm, and 30 nm"; phonon gap "~1.0 THz". The text cites "Fig. 4a" for the phonon dispersion, "Fig. 4c" for the pump-probe comparison and "Fig. 4d" for the lifetime correlation.

## 4. Methods

As stated (pp. 4, 11, 12):

- Flakes: mechanically exfoliated MoS2 and MoSe2 on 285 nm SiO2 on degenerate Si; thickness by optical microscopy and AFM; unencapsulated.
- Contacts: e-beam lithography; thermal evaporation below 1 × 10⁻⁴ Pa; Ni/Au 10/200 nm for MoS2, Ag 150 nm for MoSe2; rates 0.05 nm/s (Ni), 0.03 nm/s (Au, Ag); lift-off in acetone.
- Sampling: LT-GaAs switches, 2 µm MBE film grown at about 300 °C, carrier lifetime "<2 ps". Laser 680 nm, about 100 fs, 80 MHz, split into pump and probe. Pump chopped at 1 kHz, 50× objective, NA 0.5, average power 1.0 mW, focused at the metal-semiconductor edge. Probe through a delay line onto the switch. Lock-in detection, ambient, "strict zero bias".
- Pump-probe: Ti:sapphire 800 nm, 80 MHz, 150 fs; 400 nm pump (BBO), 680 nm probe (OPO, doubled), coaxial through a 50× objective; pump fluence 10 times the probe's; lock-in at 1 kHz; balanced detector; "bi-exponential relaxation function".
- Analysis: "Deconvolution yields characteristic relaxation lifetimes" (p. 4); FFT of "background-subtracted transient pulses" (p. 4); "Bi-exponential fitting" of biased transients (p. 6); error bars on τ_PTE "extracted from exponential fits" (Fig. 4 caption).

Lists of samples, each time one is given:

- Abstract: "MoS2/Au and MoSe2/Ag".
- Introduction (p. 3): "unencapsulated MoS2/Au and MoSe2/Ag configurations".
- Results (p. 4): "Ni/Au for MoS2 and Ag for MoSe2". Results (pp. 5-6): "asymmetric Schottky-contacted devices", shown as WSe2/Au in Fig. 2. Results (p. 9): "MoS2 flakes of varying thicknesses (5 nm, 13 nm, and 30 nm)".
- Methods (p. 11): "High-quality flakes of MoS2 and MoSe2"; "Ni/Au (10 nm/200 nm) for MoS2 channels and Ag (150 nm) for MoSe2 channels".
- Data shown: MoS2/Au (Figs. 1b-c, 2b-d, 3, 4a, 4c); MoSe2/Ag (Fig. 1b-c only); WSe2/Au (Fig. 2b only). The Methods do not describe the WSe2 device.

Left unstated:

- Number of devices and flakes measured; whether Figs. 1 to 3 come from one MoS2 device.
- Flake thickness for the devices of Figs. 1 to 3, for the MoSe2 device and for the WSe2 device.
- Channel length, electrode geometry, stripline geometry, and the distance from the device to the switch.
- Any current-voltage curve, contact resistance or transfer curve.
- The instrument response of the sampling circuit, how it was measured, and the deconvolution procedure.
- Pump spot size, pulse fluence at the sample, and whether 1.0 mW is before or after the objective.
- The fit functions (rise terms, constants), fit windows, and how the background was subtracted before the FFT; the record length used for the FFT.
- Which component of the bi-exponential pump-probe fit is called τ_ph-ph, and the fitted values of the other component.
- Photocurrent transients for the 5, 13 and 30 nm devices.
- Pump fluence and spot size for the pump-probe measurement, and whether it was taken on the channel or at the contact.
- How the "~1.0 THz" phonon gap was obtained.
- Gate voltage in Figs. 2 to 4 (0 V is stated for Fig. 1 only).

## 5. Supplementary material

None was supplied and the main text refers to none. The arXiv listing has no ancillary files.

## 6. Data and code availability

"The data that support the findings of this study are available from the corresponding author upon reasonable request." (p. 13). No code statement.

## 7. Headline claims

| # | Claim (short), location | Tier |
|---|---|---|
| H-1 | On-chip sampling with thermally evaporated Ohmic contacts removes external parasitic delays and captures the intrinsic interfacial photoresponse at zero bias (Abstract; p. 4) | 2 |
| H-2 | Relaxation lifetimes of 48.5 ps (MoS2/Au) and 14.2 ps (MoSe2/Ag) (Abstract; p. 4; Fig. 1b) | 2 |
| H-3 | These translate to intrinsic 3-dB bandwidths of 4.4 and 7.5 GHz (Abstract; p. 4; Fig. 1c) | 2 |
| H-4 | The response is position-independent (Abstract; p. 6; Fig. 2c-d) | 2 |
| H-5 | The fast response is bias-immune in polarity, amplitude and lifetime (Abstract; p. 6; Fig. 3) | 2 |
| H-6 | Drift-limited transport is ruled out (Abstract; pp. 5-6) | 2 |
| H-7 | The mechanism is hot-carrier super-diffusion driven by an interfacial electron-temperature gradient (Title; Abstract; p. 6) | 3 |
| H-8 | The response time is quantitatively synchronized with the optical-to-acoustic phonon scattering lifetime (Abstract; p. 9; Fig. 4c) | 3 |
| H-9 | A hot-phonon bottleneck set by the Mo/S mass disparity sustains the hot carriers for tens of picoseconds (Title; Abstract; p. 9) | 3 |
| H-10 | MoSe2 is faster because its phonon gap is narrower (p. 9) | 2 |
| H-11 | The extraction circumvents the speed limit set by low band-edge mobility (Abstract; pp. 4-5; p. 11) | 2 |
| H-12 | Phonon engineering is established as a design paradigm for zero-bias ultrafast devices (Abstract; pp. 10-11) | 2 |

## 8. Open questions

- Q-1 (p. 4): What are the uncertainties of 48.5 ps and 14.2 ps, and from how many devices do they come?
- Q-2 (p. 4, Fig. 1b): Both traces take roughly 8 to 12 ps to rise; what is the measured time resolution, given "sub-picosecond temporal resolution" from a "<2 ps" switch?
- Q-3 (p. 4, Fig. 1b-c): Do 4.4 and 7.5 GHz follow from 48.5 and 14.2 ps? The lifetime ratio is 3.4 and the bandwidth ratio 1.7.
- Q-4 (Fig. 1c): Is the plotted quantity a current amplitude or a power? The "3-dB" line is drawn at 0.5.
- Q-5 (Fig. 1b-c): What record length went into the FFT? The visible window is about 165 ps, whose reciprocal is about 6 GHz.
- Q-6 (Fig. 2b, 2c): What is the constant level of about 0.12 of the peak, before and long after the pulse, at zero bias?
- Q-7 (p. 4): Where is the evidence that the contacts are Ohmic and that no built-in field exists? No current-voltage curve is shown.
- Q-8 (pp. 5-6, Fig. 2b): Is a WSe2/Au device a control for a MoS2/Au device, when the semiconductor differs as well as the contact?
- Q-9 (Fig. 2c, 2d): Why is the +4 µm peak about 82 pA in Fig. 2c and about 12.5 pA in Fig. 2d?
- Q-10 (p. 6, Fig. 2d): Is the fall-off "exponential"? The MoS2-side points are 235, 224, 162, 34, 12.5, 13 pA.
- Q-11 (Fig. 2d): What produces 98 to 200 pA when the pump is 1 to 4 µm onto a 210 nm thick metal electrode, and what is the spot size?
- Q-12 (p. 6 against Fig. 2): The text gives a scan of ±4 µm; the panels show ±5 and ±6 µm.
- Q-13 (Fig. 3e): The caption says response time, the axis says current. Where is the fast lifetime against bias?
- Q-14 (Fig. 3e): Is the 9 pA difference between negative-bias and positive-bias amplitudes real?
- Q-15 (Fig. 3a-d, 3e, 3f): Why are the fitted components at ±0.3 V (fast 160 and 128 pA, slow +88 and -82 pA) different from the panel e and f values at ±0.3 V (about 164 and 160 pA; +150 and -160 pA)?
- Q-16 (Fig. 3c-d): The fit misses the data by 15 to 25 pA between 40 and 120 ps at -0.3 V. How well constrained are the components?
- Q-17 (p. 9, Fig. 4): The text cites Fig. 4a as a phonon dispersion and cites a Fig. 4d; neither exists. Was a panel removed?
- Q-18 (Fig. 4a against 4c): The curve labelled 5 nm decays slowest and the one labelled 30 nm fastest, while Fig. 4c gives τ_ph-ph rising from 32 to 65 ps with thickness. Which component is τ_ph-ph?
- Q-19 (p. 9): What identifies the fitted time as an optical-to-acoustic phonon lifetime and not carrier recombination, trapping, diffusion or lattice cooling?
- Q-20 (p. 9): Why would an intrinsic phonon-decay lifetime double between 5 nm and 30 nm?
- Q-21 (p. 9): Where does "~1.0 THz" come from, and does a gap of that size block the two-acoustic-phonon decay channel?
- Q-22 (pp. 4, 9): What are the thicknesses of the MoS2 device of Fig. 1 and of the MoSe2 device? The MoS2 lifetime alone spans 29 to 70 ps with thickness.
- Q-23 (p. 9): Is there pump-probe data on MoSe2?
- Q-24 (p. 9, Fig. 4c): Where are the photocurrent transients for the three thicknesses?
- Q-25 (p. 2): Reference [7] is titled "Ultrafast response of monolayer molybdenum disulfide photodetectors" and is cited for microsecond-to-millisecond response times. Does it say that?
- Q-26 (pp. 2-3): Is zero-bias picosecond electrical read-out of TMDC photocurrent an "experimental blind spot", given references [7] and [15]?
- Q-27 (p. 12): What is the pump fluence? 1.0 mW at 80 MHz is 12.5 pJ per pulse into a spot that an NA 0.5 objective can make about 1 µm wide.
- Q-28 (Figs. 3, 4; p. 6): The figures call the fast signal "PTE"; the text calls it "super-diffusion". Are these the same mechanism?
- Q-29 (p. 4): Is the "hundreds of picoseconds" for cold-carrier diffusion over a micron consistent with the stated mobility?
- Q-30 (p. 13): Data are available on request only.
- Q-31 (References): Klemens (1966) and Ridley (1989) are listed with "et al."; are the records right?
- Q-32: No text addressed to a reviewer or to an AI system was found in the paper.
