# Phase 0: Extraction

Paper text: `pdftotext` of the arXiv v1 PDF (15 pages). Page numbers below are PDF pages. Figures were viewed as images; values read off plots come from the panel rendered at 300–400 dpi and cropped. Page map: abstract p. 1; introduction pp. 2–3; results pp. 4–10 (Fig. 1 p. 5, Fig. 2 p. 7, Fig. 3 p. 8, Fig. 4 p. 10); discussion pp. 10–11; methods pp. 11–12; data availability p. 13; references pp. 13–15.

## 1. Bibliographic header

- Title: Phonon-Bottleneck-Governed Ultrafast Hot-Carrier Super-Diffusion in Transition Metal Dichalcogenides
- Authors as printed: Yuwei Zhang, Dongyang Wan, Tao Zhou, Hao Wu, Junpeng Lu, Zhenhua Ni (Southeast University, Nanjing, China)
- Venue: arXiv preprint, cond-mat.mes-hall
- Identifier: arXiv:2609.10500, version reviewed v1 (submitted 9 Sep 2026)
- Publicly available: yes (https://arxiv.org/abs/2609.10500v1)
- Landing page (opened 2026-12-19): no correction, expression of concern, retraction or withdrawal notice; no ancillary files listed; no comments or journal reference listed.

## 2. Abstract (verbatim; the arXiv listing abstract is identical to the one in the PDF)

"Two-dimensional transition metal dichalcogenides (TMDCs) are promising for low-power optoelectronics, yet their operational speed is widely considered constrained by low room-temperature mobilities and carrier transit delays. Here, by combining on-chip terahertz optoelectronic sampling with thermally evaporated Ohmic contacts, we eliminate external parasitic delays and directly capture the intrinsic interfacial photoresponse in unencapsulated TMDCs under zero bias. The devices achieve ultrafast relaxation lifetimes of 48.5 ps in MoS2/Au and 14.2 ps in MoSe2/Ag, translating to intrinsic 3-dB bandwidths of 4.4 GHz and 7.5 GHz, respectively. Spatial scanning and bias-dependent measurements show that this response is position-independent and bias-immune, ruling out conventional drift-limited transport and identifying hot-carrier super-diffusion driven by an interfacial electron temperature gradient as the operative mechanism. Furthermore, ultrafast pump-probe spectroscopy reveals that the macroscopic response time is quantitatively synchronized with the microscopic optical-to-acoustic phonon scattering lifetime governed by the intrinsic phonon bottleneck. Our findings establish phonon engineering as a viable paradigm to tailor non-equilibrium optoelectronic dynamics, offering a blueprint for zero-bias, ultrafast, self-powered devices."

## 3. Figures, tables and equations

The paper has four figures, no tables and no numbered equations.

**Fig. 1 (p. 5): On-chip sampling of GHz-bandwidth interfacial photocurrents.**
- 1a: device schematic: MoS2 flake on 285 nm SiO2/Si, Ni/Au (10 nm/200 nm) electrodes, three electrodes (bias, ground, current readout), 2-µm LT-GaAs switch in the readout circuit. No channel length or width is given anywhere.
- 1b: normalized photocurrent vs time, MoS2/Au and MoSe2/Ag, VBias = 0, Vgate = 0, 680 nm, 1 mW. Labelled decay times 48.5 ps and 14.2 ps. Read from the panel: MoS2/Au trace rises from ≈0.15 (normalized) at −15 ps to 1.0 at 0 ps, is ≈0.42 at 50 ps and ≈0.12–0.15 at 150 ps (non-zero pedestal); MoSe2/Ag rises from ≈0.1 at −15 ps to 1.0 at ≈0–1 ps, is ≈0.25 at 20 ps and noisy near 0.1 afterwards. Reading uncertainty ±0.03 in amplitude, ±2 ps in time. The 10–90 % rise appears to span ≈10 ps for both traces (±3 ps).
- 1c: FFT amplitude vs frequency on log–log axes, with the horizontal guide line at 0.5 of the low-frequency amplitude; crossings at 4.4 GHz (MoS2/Au) and 7.5 GHz (MoSe2/Ag) as labelled. Reading uncertainty ≈ ±0.3 GHz. At the 0.707 level the crossings read ≈3.3 GHz (MoS2/Au) and ≈5 GHz (MoSe2/Ag), ±0.5 GHz.
- Text (p. 4): "Deconvolution yields characteristic relaxation lifetimes of 48.5 ps for the MoS2/Au interface and 14.2 ps for MoSe2/Ag. Fast Fourier transforms (FFT) of the background-subtracted transient pulses reveal intrinsic 3-dB bandwidths of 4.4 GHz and 7.5 GHz". No deconvolution kernel or instrument response function is shown. No uncertainty on 48.5 ps, 14.2 ps, 4.4 GHz or 7.5 GHz.

**Fig. 2 (p. 7): Mechanistic and spatial origins.**
- 2a: band-diagram schematic for Ohmic (MoS2/Au, "J_PTE (Diffusion)") and Schottky (WSe2/Au, "J_PV (Drift)") contacts.
- 2b: normalized transient current, MoS2/Au (Ohmic) vs WSe2/Au (Schottky), 0–300 ps. MoS2/Au decays to ≈0.1 by ≈150 ps and stays ≈0.1–0.13 to 300 ps. WSe2/Au rises to ≈0.9 within ≈20 ps and stays at ≈0.82–0.95 to 300 ps (a plateau, no decay in the window). Reading ±0.03.
- 2c: transient current (pA) vs time for pump at −4, −2, 0, 2, 4 µm (negative = on the Au electrode, positive = on MoS2). Peak at 0 µm ≈ 235 pA. Inset: decay lifetime vs position, 13 points from ≈−6 to +6 µm, all between ≈40 and ≈48 ps (reading ±3 ps), dashed line at "44.6 ps"; points are shown on both the Au side and the MoS2 side.
- 2d: peak current vs position (pA), read ±8 pA: −6 µm ≈5; −5 ≈35; −4 ≈100; −3 ≈70; −2 ≈180; −1 ≈200; 0 ≈235; +1 ≈225; +2 ≈165; +3 ≈35; +4 ≈13; +5 ≈13; +6 ≈0. The signal on the Au side (−4 µm) is ≈40 % of the peak.
- Text (p. 6): "the peak photocurrent decreases exponentially as the excitation beam moves away from the junction into the TMDC channel, the extracted relaxation lifetime remains virtually constant at ~44.6 ps across the entire spatial profile". The text does not mention the Au-side data. The paper does not say which flake or thickness the Fig. 2c device has, nor whether it is the Fig. 1b device (48.5 ps).

**Fig. 3 (p. 8): Decoupling PTE and photoconductive effects (MoS2/Au device).**
- 3a, 3b: VBias = +0.3 V on 200 ps and 1000 ps windows; open squares are data, solid black line the overall fit, Ifast (yellow) and Islow (cyan) the components. Ifast peaks ≈160 pA at ≈17 ps and falls to ≈20 pA by ≈100 ps (decay time from the falling edge ≈30–40 ps, ±8 ps). Islow rises over ≈60 ps to a plateau of ≈90 pA and then decays with a time of the order of 1 ns (3b). Total data peak ≈215 pA. In 3a the fit lies above the data at 30–60 ps and below it at 100–170 ps by ≈10–20 pA.
- 3c, 3d: VBias = −0.3 V. Ifast peaks ≈127 pA at ≈13 ps and falls to ≈5 pA by ≈70 ps (decay time ≈20 ps, ±5 ps); Islow plateaus at ≈−80 pA. In 3c the data lie above the fit at ≈20–60 ps.
- 3e: y-axis "PTE Current (pA)" vs VBias (−1 to +1 V), points of "Ifast" lie between ≈150 and ≈168 pA, drifting up by ≈10 % across the range; flat fitted line at ≈157 pA. The caption of 3e says "Extracted response time of the fast component (Ifast) as a function of the applied bias voltage": the axis shows an amplitude, not a response time.
- 3f: Islow amplitude ("PC Current") vs VBias: linear through zero, ≈−510 pA at −1 V to ≈+450 pA at +1 V.
- Text (p. 6): "the fast component exhibits complete bias immunity: its polarity, amplitude, and relaxation lifetime remain virtually unchanged regardless of the sign or magnitude of the applied bias (Fig. 3c-f)". No numeric lifetimes of Ifast and Islow are given in text or caption.

**Fig. 4 (p. 10): Phonon bottleneck.**
- 4a: normalized ΔR/R vs time (0–150 ps), MoS2/Au devices of 5, 13 and 30 nm, pump 400 nm, probe 680 nm, with fits (dashed). At 150 ps the signal is ≈0.29 (5 nm), ≈0.14 (13 nm), ≈0.03 (30 nm); the time to fall to 0.37 is ≈100 ps (5 nm), ≈55 ps (13 nm), ≈15 ps (30 nm) (±10 %). That is, the decay is slowest for the thinnest flake and fastest for the thickest.
- 4b: schematic of relaxation (e–e, fast e–ph, blocked ph–ph).
- 4c: lifetime vs thickness for τPTE (red dots with error bars) and τph-ph (crosses, no error bars). Read (±1.5 ps): 5 nm: τPTE ≈29 (bar ≈24–34), τph-ph ≈32; 13 nm: τPTE ≈45 (bar ≈42.5–47.5), τph-ph ≈45; 30 nm: τPTE ≈70 (bar ≈64–76), τph-ph ≈65. Both series increase with thickness.
- Text (p. 9) refers to "Fig. 4a" for the phonon dispersion, "Fig. 4b" for the bottleneck schematic, "Fig. 4c" for the pump–probe kinetics and "Fig. 4d" for the τextraction–τph-ph comparison. The figure has panels a–c only; the phonon dispersion is not shown; the kinetics are in 4a, the comparison in 4c.
- The on-chip photocurrent traces behind τPTE for the three thicknesses are not shown. The method that turns ΔR/R decays into a single "τph-ph" (the paper says the ΔR/R decays "were fitted using a bi-exponential relaxation function", p. 12) is not given: which of the two time constants, or what combination, is τph-ph is not stated.

**Numbers stated in text only.** Mobility "typically 10-100 cm2V-1s-1" [5,6] (p. 2); LT-GaAs carrier lifetime "<2 ps" (p. 4); "acoustic-optical phonon bandgap of ~1.0 THz" (p. 9); 3-dB bandwidths; τextraction ≈ τph-ph (p. 9).

## 4. Methods (pp. 4, 11–12)

Samples and devices (as stated):
- Abstract: MoS2/Au (48.5 ps, 4.4 GHz) and MoSe2/Ag (14.2 ps, 7.5 GHz); "unencapsulated TMDCs".
- Results/methods: exfoliated MoS2 and MoSe2 flakes on 285 nm SiO2/degenerate Si; EBL-defined contacts, thermal evaporation at <1×10⁻⁴ Pa: Ni/Au (10 nm/200 nm) for MoS2 (the contact metal touching MoS2 is Ni; the paper calls it "Au"), Ag (150 nm) for MoSe2; rates 0.05 nm/s Ni and 0.03 nm/s Au and Ag.
- Results list of devices shown: Fig. 1: MoS2/Au device and MoSe2/Ag device (thicknesses not given); Fig. 2b: a WSe2/Au "Schottky" device (not mentioned in the abstract or methods; no fabrication details); Fig. 2c,d: a MoS2/Au device (thickness not given; ≈44.6 ps); Fig. 3: MoS2/Au device (thickness not given); Fig. 4: MoS2 flakes of 5, 13 and 30 nm for pump–probe, and on-chip τPTE at the same three thicknesses (their traces are not shown). The number of devices of each kind is not stated.
- Quantities not given anywhere: flake thicknesses for Figs 1–3, channel length and width, contact separation, device resistance or I–V curves, carrier density or doping, repeat measurements.

On-chip sampling: femtosecond laser, 680 nm centre wavelength, ≈100 fs, 80 MHz; split by a polarizing beam splitter; pump chopped at 1 kHz, 50× objective (NA 0.5), average power 1.0 mW, focused at the metal–semiconductor edge; the probe passes a motorized delay line (DDS220) and triggers the 2-µm MBE-grown LT-GaAs switch (grown at ≈300 °C, carrier lifetime <2 ps); lock-in (SR830) detection, ambient conditions, VBias = 0 V. Spot size, spot position control, pump fluence, probe power, transmission-line geometry and impedance, and the way the instrument response was determined are not given.

Pump–probe: Ti:sapphire 800 nm, 80 MHz, 150 fs; 400 nm pump (BBO), 680 nm probe from an OPO plus doubling ("resonant with the A-exciton transition"); both focused through a 50× objective on the device channel; pump fluence "10 times that of the probe" (absolute fluences not given); chopper 1 kHz; balanced photodetector; bi-exponential fits.

Statistics and analysis: none described beyond "Error bars for the PTE response times are extracted from exponential fits" (Fig. 4 caption). No replicate devices, no uncertainties on 48.5 ps, 14.2 ps, 44.6 ps.

Left unstated that a reader would need: the instrument response function and the deconvolution procedure; device geometry and resistance; I–V characteristics supporting "Ohmic" and "Schottky"; power (fluence) dependence of the transient; gate dependence (a back gate exists but only Vgate = 0 is shown); thickness of each device; the definition of τph-ph and τPTE (which exponential component); the definition used for "3-dB"; the number of devices; how the traces were background-subtracted; whether the 80 MHz repetition rate (12.5 ns period) leaves residual signal from the previous pulse (the Fig. 1b MoS2/Au trace has a non-zero pedestal).

## 5. Supplementary material

None supplied and none referred to in the main text. No ancillary files on the arXiv page.

## 6. Data and code availability

"The data that support the findings of this study are available from the corresponding author upon reasonable request." (p. 13); no code statement.

## 7. Headline claims (location, tier)

1. H1. Ohmic-contacted unencapsulated TMDC devices read out by on-chip terahertz sampling at zero bias capture the "intrinsic" interfacial photoresponse, free of parasitic delays (Abstract; p. 4; Discussion p. 10). Tier 2.
2. H2. Relaxation lifetimes of 48.5 ps (MoS2/Au) and 14.2 ps (MoSe2/Ag) (Abstract; Fig. 1b). Tier 2.
3. H3. These translate to intrinsic 3-dB bandwidths of 4.4 and 7.5 GHz (Abstract; Fig. 1c). Tier 2.
4. H4. The response is position-independent and bias-immune, "ruling out conventional drift-limited transport" (Abstract; Figs 2c,d, 3). Tier 2.
5. H5. The operative mechanism is hot-carrier super-diffusion driven by an interfacial electron-temperature gradient (Abstract; pp. 6, 10). Tier 3 (invokes non-equilibrium transport beating the mobility limit).
6. H6. The device response circumvents the band-edge mobility limit and the multi-GHz response in low-mobility TMDCs is enabled by hot carriers (pp. 4, 6, 10). Tier 3.
7. H7. The macroscopic extraction lifetime is "quantitatively synchronized" with the microscopic optical-to-acoustic phonon scattering lifetime (τextraction ≈ τph-ph), across three thicknesses (Abstract; p. 9; Fig. 4c). Tier 3.
8. H8. A hot-phonon bottleneck, from the acoustic–optical phonon gap, is the rate-limiting step for charge extraction (p. 9). Tier 3.
9. H9. MoSe2's faster response follows from a smaller phonon gap and a weaker bottleneck (p. 9). Tier 3.
10. H10. "Phonon engineering" is established as a design paradigm for ultrafast optoelectronics (Abstract; pp. 9–10). Tier 3.

## 8. Open questions

- Q-1. What is the instrument response function (LT-GaAs switch plus transmission line plus pad geometry), and how was the "deconvolution" for 48.5 and 14.2 ps done? The MoSe2/Ag trace's rise (≈10 ps) is comparable to its decay (14.2 ps) (Fig. 1b, p. 5).
- Q-2. No device geometry or resistance is given. What are the electrical RC constants of the measured circuits, and do they differ between the MoS2 and MoSe2 devices (pp. 4, 11)?
- Q-3. A single-exponential decay of 48.5 ps gives f(−3 dB, I/I0 = 0.707) = 1/(2πτ) ≈ 3.3 GHz and f(I/I0 = 0.5) = √3/(2πτ) ≈ 5.7 GHz; for 14.2 ps, ≈11.2 GHz and ≈19.4 GHz. The paper reports 4.4 and 7.5 GHz, a ratio of 1.7 against a lifetime ratio of 3.4. Which definition of "3-dB" and which transfer function does the FFT represent (Fig. 1c, p. 5)?
- Q-4. Is the response linear in pump power? 1 mW at 80 MHz is 12.5 pJ per pulse; no power dependence is shown (p. 12).
- Q-5. Why is a photocurrent of ≈100 pA, with the same ≈44.6 ps decay, obtained with the pump 4 µm inside the Au electrode (Fig. 2c,d, p. 7), where there is no MoS2 under the spot? The text describes only the MoS2 side (p. 6).
- Q-6. Fig. 2d does not show an exponential decrease with distance on the MoS2 side (≈225 pA at +1 µm, ≈165 at +2, ≈35 at +3 µm): what is the spatial profile of the spot and what does it say about the origin (p. 6)?
- Q-7. The Ifast lifetime reads ≈30–40 ps at +0.3 V and ≈20 ps at −0.3 V in Fig. 3a,c, against 44.6 and 48.5 ps in Figs 1–2, and the Ifast peak at −0.3 V (≈127 pA, Fig. 3c) is below the ≈150–165 pA of Fig. 3e at the same bias. Are Figs 2, 3 and 1 the same device, and is the lifetime "unchanged" with bias (p. 6, p. 8)?
- Q-8. Fig. 3e's caption says response time and its axis says current; no Ifast lifetime vs bias is plotted (p. 8).
- Q-9. Fig. 4a shows the slowest ΔR/R decay for the thinnest flake and the fastest for the thickest, while Fig. 4c shows τph-ph increasing with thickness. How was τph-ph obtained (p. 10, p. 12)?
- Q-10. The τph-ph points carry no error bars and coincide with τPTE within ≈5 ps (differences ≈3, 0 and 5 ps) at the three thicknesses; are they independent measurements (Fig. 4c)? The on-chip traces for the three thicknesses are not shown.
- Q-11. Text calls Fig. 4a a phonon dispersion and cites a Fig. 4d that does not exist; the phonon dispersion and the "~1.0 THz" gap are not shown (p. 9).
- Q-12. The electrical pump is at 680 nm (1.82 eV) and the pump–probe pump at 400 nm (3.1 eV): how much excess energy do the electrical-measurement carriers have, given the Methods call the 680 nm probe of the pump–probe experiment "resonant with the A-exciton transition" (p. 12)?
- Q-13. No I–V curves support "Ohmic" or "Schottky"; the contact on MoS2 is Ni (10 nm) under Au; the WSe2/Au device in Fig. 2b has no fabrication details; the "built-in field" is inferred from the contact metal alone (pp. 4–5).
- Q-14. MoS2 and MoSe2 devices differ in contact metal, thickness, geometry and the number of devices (one each?); can the 48.5 vs 14.2 ps difference be assigned to phonon gaps (p. 9)?
- Q-15. References: [7] is cited for µs–ms response times while it reports ≈3 ps; [10] is cited for transient nanosecond tails while it is a steady-state scanning photocurrent study; [14], [21], [25], [28] do not match their records (Phase 1).
- Q-16. Data are "available upon reasonable request"; no raw traces or fits are deposited (p. 13).
