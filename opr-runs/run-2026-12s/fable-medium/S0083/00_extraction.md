# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Phonon-Bottleneck-Governed Ultrafast Hot-Carrier Super-Diffusion in Transition Metal Dichalcogenides
- **Authors as printed:** Yuwei Zhang, Dongyang Wan, Tao Zhou, Hao Wu, Junpeng Lu, Zhenhua Ni
- **Venue:** arXiv preprint, cond-mat.mes-hall
- **Identifier:** arXiv:2609.10500
- **Version reviewed:** v1, submitted 9 September 2026 (15 pages, PDF downloaded from https://arxiv.org/pdf/2609.10500v1 on 2026-12-20)
- **Publicly available:** yes
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2609.10500v1) was opened on 2026-12-20. It shows one version (v1), no withdrawal, correction or comment line, no journal reference and no DOI of a published version. No notice found.

The whole paper was read as extracted text (`pdftotext`), and all four figures were viewed as page images and as panels cropped from 300 dpi renders. The figures are embedded raster images.

## 2. Abstract (verbatim)

> Two-dimensional transition metal dichalcogenides (TMDCs) are promising for low-power optoelectronics, yet their operational speed is widely considered constrained by low room-temperature mobilities and carrier transit delays. Here, by combining on-chip terahertz optoelectronic sampling with thermally evaporated Ohmic contacts, we eliminate external parasitic delays and directly capture the intrinsic interfacial photoresponse in unencapsulated TMDCs under zero bias. The devices achieve ultrafast relaxation lifetimes of 48.5 ps in MoS2/Au and 14.2 ps in MoSe2/Ag, translating to intrinsic 3-dB bandwidths of 4.4 GHz and 7.5 GHz, respectively. Spatial scanning and bias-dependent measurements show that this response is position-independent and bias-immune, ruling out conventional drift-limited transport and identifying hot-carrier super-diffusion driven by an interfacial electron temperature gradient as the operative mechanism. Furthermore, ultrafast pump-probe spectroscopy reveals that the macroscopic response time is quantitatively synchronized with the microscopic optical-to-acoustic phonon scattering lifetime governed by the intrinsic phonon bottleneck. Our findings establish phonon engineering as a viable paradigm to tailor non-equilibrium optoelectronic dynamics, offering a blueprint for zero-bias, ultrafast, self-powered devices.

The abstract on the arXiv listing is the same text.

## 3. Figures and tables

The paper has four figures, no tables and no numbered equations. Values marked "read" were read from panels cropped at 300 dpi; the uncertainty given is the reading uncertainty.

**Fig. 1 (p. 5). Device schematic, zero-bias photocurrent transients, and their spectra.**
- 1a: schematic. Three electrodes (bias, ground, readout), LT-GaAs switch in the readout line, pump at the metal edge, probe on the switch.
- 1b: normalised photocurrent against delay, −15 to 150 ps, MoS2/Au (labelled 48.5 ps) and MoSe2/Ag (labelled 14.2 ps). Text values (p. 4): 48.5 ps and 14.2 ps, from "deconvolution"; no uncertainty given. Read: both traces are already at 0.05 to 0.15 at −15 ps (non-zero level before the pulse); 10% to 90% rise takes about 7 ± 2 ps (MoS2) and 5 ± 2 ps (MoSe2). MoS2 trace: 0.44 ± 0.03 at 50 ps, 0.22 ± 0.03 at 100 ps, 0.14 ± 0.03 at 150 ps. MoSe2 trace: falls to about 0.2 by 20 ps, then a tail of 0.10 to 0.18 from 25 to 75 ps.
- 1c: FFT amplitude ("Current (a.u.)", log scale 0.01 to 1) against frequency, 0.25 to 100 GHz (log scale). Dashed horizontal line at 0.50 ± 0.02 of the low-frequency value; dashed verticals at the labelled 4.4 GHz (MoS2/Au) and 7.5 GHz (MoSe2/Ag). Read: the first plotted points are at about 0.25, 1.0, 1.7, 2.4, 3.1 GHz, a spacing of about 0.7 GHz. Caption: VBias = 0 V; Vgate = 0 V; 680 nm; 1 mW.

**Fig. 2 (p. 7). Ohmic versus Schottky device, and position dependence.**
- 2a: schematic of the two proposed mechanisms.
- 2b: normalised transients, −20 to 350 ps, "MoS2/Au (Ohmic)" and "WSe2/Au (Schottky)". Read: the MoS2/Au trace falls to 0.12 ± 0.02 by about 170 ps and stays between 0.10 and 0.13 out to 350 ps; before the pulse it is between 0.04 and 0.13. The WSe2/Au trace stays between 0.82 and 1.0 from 10 to 350 ps.
- 2c: transients (pA) at −4, −2, 0, 2, 4 µm, with fits. Read peak values: 0 µm 235 ± 5 pA; −2 µm 170 ± 8; 2 µm 162 ± 8; −4 µm 115 ± 8; 4 µm 85 ± 5. The 0 µm trace stays at 20 to 30 pA from 200 to 400 ps; the others return to 0 to 10 pA.
- 2c inset: relaxation time against position, eleven points from −5 to +5 µm in 1 µm steps, no error bars. Read: values between 38 ± 2 ps (at 0 µm) and 50 ± 2 ps (at −5 µm); dashed line labelled 44.6 ps. Text (p. 6): "virtually constant at ~44.6 ps".
- 2d: peak current against position, −6 to +6 µm, Au side shaded for negative positions. Read (± 5 pA): −6: 5; −5: 37; −4: 98; −3: 68; −2: 180; −1: 200; 0: 235; +1: 225; +2: 162; +3: 34; +4: 12; +5: 12; +6: −6 pA.

**Fig. 3 (p. 8). Bias dependence, MoS2/Au.**
- 3a, 3b: transient at VBias = +0.3 V over 200 ps and 1000 ps, data (squares), overall fit (black), fast component (yellow) and slow component (cyan). Read from 3a: data peak 210 ± 5 pA; fit peak 222 pA; fast component peaks at 160 ± 3 pA near 18 ps and is 90 ± 5 pA at 50 ps and 25 ± 4 pA at 100 ps; slow component reaches 88 ± 3 pA; data lie 15 to 20 pA above the fit between 60 and 170 ps.
- 3c, 3d: the same at VBias = −0.3 V. Read from 3c: data peak 88 ± 4 pA and cross zero at 27 ± 2 ps; the fit crosses zero at 36 ± 2 ps; fast component peaks at 127 ± 3 pA near 13 ps and is 38 ± 4 pA at 50 ps and 3 ± 3 pA at 100 ps; slow component reaches −82 ± 3 pA.
- 3e: ordinate labelled "PTE Current (pA)", 100 to 200, against VBias from −1 to +1 V, 21 points labelled Ifast, with a horizontal "Fitting" line at 157 ± 1 pA. Read: points between 150 and 168 pA; mean about 154 pA for negative bias and about 165 pA for positive bias. The caption calls this panel "Extracted response time of the fast component (Ifast) as a function of the applied bias voltage".
- 3f: "PC Current (pA)" against VBias, linear, −520 ± 10 pA at −1 V to +450 ± 10 pA at +1 V; about ±150 pA at ±0.3 V.

**Fig. 4 (p. 10). Pump-probe kinetics and lifetime comparison.** The figure has three panels.
- 4a: normalised ΔR/R against delay, 0 to 150 ps, MoS2 thicknesses 5, 13 and 30 nm, with fits; pump 400 nm, probe 680 nm. Read by colour from the cropped panel (± 0.02): 5 nm: 0.73 at 20 ps, 0.54 at 50 ps, 0.37 at 100 ps, 0.28 at 145 ps. 13 nm: 0.52, 0.36, 0.20, 0.13. 30 nm: 0.31, 0.12, 0.05, 0.03. Time to fall to 1/e: about 99 ps (5 nm), 49 ps (13 nm), 17 ps (30 nm).
- 4b: schematic of carrier relaxation.
- 4c: lifetime (ps) against thickness. Read: τPTE 29 (bar 24 to 34), 45 (42.5 to 47.5), 70 (63.5 to 76) ps; τph-ph 32, 45, 65 ps (± 1), no error bars. Caption: "Error bars for the PTE response times are extracted from exponential fits."
- The text (p. 9) cites "Fig. 4a" for the phonon dispersion, "Fig. 4b" for the energy-reservoir picture, "Fig. 4c" for the comparison of kinetics and "Fig. 4d" for the lifetime correlation. No phonon dispersion is shown and there is no panel d.

## 4. Methods

As stated (pp. 4, 11, 12):

- **Samples.** Mechanically exfoliated, unencapsulated flakes of MoS2 and MoSe2 on 285 nm SiO2 on degenerate Si; thickness by optical microscopy and AFM. Contacts by electron-beam lithography and thermal evaporation below 1 × 10⁻⁴ Pa: Ni/Au 10 nm/200 nm for MoS2, Ag 150 nm for MoSe2, at 0.05 nm/s (Ni) and 0.03 nm/s (Au, Ag).
- **Lists of samples.** Abstract: "MoS2/Au and MoSe2/Ag". Results, p. 4: "Ni/Au for MoS2 and Ag for MoSe2". Results, p. 6 and Fig. 2: a "WSe2/Au" Schottky device, which the Methods do not mention. Results, p. 9: "MoS2 flakes of varying thicknesses (5 nm, 13 nm, and 30 nm)". Methods: "High-quality flakes of MoS2 and MoSe2". Data are shown for: one MoS2/Au transient (Fig. 1b), one MoSe2/Ag transient (Fig. 1b), one WSe2/Au transient (Fig. 2b), one MoS2/Au position scan (Fig. 2c, d), one MoS2/Au bias series (Fig. 3), three MoS2 thicknesses in pump-probe (Fig. 4a), and three lifetime pairs (Fig. 4c). The number of devices is not stated, nor which figures share a device.
- **On-chip sampling.** LT-GaAs photoconductive switch, 2 µm film grown by MBE at about 300 °C on semi-insulating GaAs, carrier lifetime "<2 ps". Laser 680 nm, about 100 fs, 80 MHz, split into pump and probe. Pump chopped at 1 kHz, focused by a 50× objective (NA 0.5), 1.0 mW average. Probe through a delay line onto the switch. Lock-in detection, ambient conditions, zero bias.
- **Pump-probe.** Ti:sapphire oscillator 800 nm, 80 MHz, 150 fs; 400 nm pump from frequency doubling; 680 nm probe from a frequency-doubled OPO; collinear through a 50× objective; pump fluence ten times that of the probe; chopped at 1 kHz; balanced detector; "bi-exponential relaxation function" for the fits.
- **Analysis.** "Deconvolution" for the lifetimes of Fig. 1b; FFT of "background-subtracted" pulses for Fig. 1c; "bi-exponential fitting" into fast and slow components for Fig. 3.

Left unstated, which a reader would need:

- current-voltage curves or any other contact characterisation for the devices called Ohmic and Schottky; channel length and device geometry; how the WSe2/Au device was made;
- flake thickness for the devices of Figs. 1 to 3, and for the MoSe2 device;
- the number of devices, and repeat measurements;
- the pump spot size on the sample, and the absolute fluences in either experiment;
- the instrument response of the sampling circuit and how the deconvolution was done; the fit functions (in particular how the rise is modelled) and the fitted parameters with uncertainties;
- the length of the time record, any zero padding or windowing, and the background subtracted before the FFT; what defines "3-dB";
- which component of the bi-exponential pump-probe fit is called τph-ph, and why that component measures phonon-phonon scattering;
- how the on-chip LT-GaAs switch and transmission line are connected to the device on SiO2/Si (the switch is on a GaAs substrate, the flakes on SiO2/Si);
- gate-dependent data, although Fig. 1a describes a back gate.

## 5. Supplementary material

None was supplied and the main text refers to none. The arXiv listing has no ancillary files.

## 6. Data and code availability

"The data that support the findings of this study are available from the corresponding author upon reasonable request." No code statement.

## 7. Headline claims

1. The on-chip sampling removes external parasitic delays and captures the intrinsic interfacial photoresponse at zero bias (Abstract). Tier 2.
2. Relaxation lifetimes of 48.5 ps (MoS2/Au) and 14.2 ps (MoSe2/Ag) (Abstract; p. 4; Fig. 1b). Tier 2.
3. Intrinsic 3-dB bandwidths of 4.4 GHz and 7.5 GHz (Abstract; p. 4; Fig. 1c). Tier 2.
4. The relaxation lifetime does not depend on where the pump is placed (Abstract; p. 6; Fig. 2c inset). Tier 2.
5. The fast component does not depend on applied bias (Abstract; p. 6; Fig. 3). Tier 2.
6. These observations rule out conventional drift-limited transport (Abstract). Tier 2.
7. The operative mechanism is hot-carrier super-diffusion driven by an interfacial electron temperature gradient (Title; Abstract; p. 6). Tier 3.
8. The electrical response time tracks the optical-to-acoustic phonon scattering lifetime across thicknesses (Abstract; p. 9; Fig. 4c). Tier 2.
9. The hot-phonon bottleneck is the rate-limiting step for charge extraction (Title; Abstract; p. 9). Tier 3.

## 8. Open questions

- Q-1 (p. 4): What evidence shows that the contacts are Ohmic and free of built-in fields? No current-voltage data are shown.
- Q-2 (p. 4, Fig. 1b): The lifetimes 48.5 ps and 14.2 ps have no uncertainties; how many devices do they represent, and what are the flake thicknesses?
- Q-3 (p. 4, Fig. 1c): Do 4.4 GHz and 7.5 GHz follow from 48.5 ps and 14.2 ps? What is the "3-dB" criterion, given the dashed line at half amplitude?
- Q-4 (Fig. 1b, 1c): The transients span 165 ps but the spectra have points every 0.7 GHz; what record length or zero padding was used?
- Q-5 (p. 4, Fig. 1b): Is "sub-picosecond temporal resolution" demonstrated? The traces rise over several picoseconds.
- Q-6 (p. 6, Fig. 2b): Is the MoS2/Au decay "free of slow drift tails", given the level of about 0.12 out to 350 ps?
- Q-7 (p. 6, Fig. 2b): The Schottky control is WSe2/Au, a different semiconductor; can it isolate the effect of the contact?
- Q-8 (Fig. 2c, 2d): The 4 µm trace in Fig. 2c peaks near 85 pA, but Fig. 2d gives about 12 pA at +4 µm; which is right?
- Q-9 (Fig. 2d): Why is there a photocurrent of 100 to 200 pA with the pump on the Au electrode, 2 to 4 µm from the edge, with the same lifetime?
- Q-10 (p. 6; Figs. 2c, 2d): The text says the scan covered ±4 µm; the inset shows ±5 µm and Fig. 2d ±6 µm.
- Q-11 (pp. 4, 6; Figs. 1b, 2c, 4c): MoS2/Au lifetimes of 48.5 ps, about 44.6 ps, about 38 ps at 0 µm and 29 to 70 ps appear; which devices and thicknesses are these?
- Q-12 (Fig. 3e): The caption says response time against bias, the axis says PTE current in pA; where is the lifetime against bias shown?
- Q-13 (Fig. 3a, 3c): Do the fast components drawn at +0.3 V and −0.3 V have the same amplitude and decay time?
- Q-14 (Fig. 3c): The fit departs from the data between 10 and 100 ps; how well determined is the decomposition?
- Q-15 (p. 6): Is any diffusion coefficient, carrier temperature or spatial spreading measured to support "super-diffusion"?
- Q-16 (Fig. 4a, 4c): The normalised ΔR/R decays faster in thicker flakes, while τph-ph in Fig. 4c is longer in thicker flakes; how are the Fig. 4c values obtained from Fig. 4a?
- Q-17 (p. 9): What shows that the ΔR/R decay measures optical-to-acoustic phonon scattering and not the carrier or exciton population?
- Q-18 (p. 9; Fig. 4): The text cites a phonon dispersion in Fig. 4a and a panel 4d; neither exists in the figure.
- Q-19 (p. 9): Does a gap of about 1 THz between acoustic and optical branches block the decay of an optical phonon into two acoustic phonons?
- Q-20 (p. 9): The MoSe2 device differs from the MoS2 device in metal and possibly thickness, and no MoSe2 pump-probe data are shown; can the comparison isolate the phonon spectrum?
- Q-21 (Methods): The photocurrent pump is 680 nm and the pump-probe pump is 400 nm; are the two lifetimes compared under comparable excitation?
- Q-22 (References): Do references [14], [21] and [28] exist as cited? They carry the super-diffusion argument and the MoSe2 cooling statement.
- Q-23 (p. 2): Reference [7] is cited for microsecond to millisecond response times; what does it report?
- Q-24 (Methods, Fig. 2b): The WSe2/Au device is absent from the Methods.
- Q-25 (Methods): With 1 mW at 80 MHz through an NA 0.5 objective, what is the fluence, and is the response linear in power?

No text addressed to a reviewer or to an AI system was found in the paper.
