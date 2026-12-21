# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Phonon-Bottleneck-Governed Ultrafast Hot-Carrier Super-Diffusion in Transition Metal Dichalcogenides
- **Authors (as printed):** Yuwei Zhang, Dongyang Wan, Tao Zhou, Hao Wu, Junpeng Lu, Zhenhua Ni (Southeast University, Nanjing)
- **Venue:** arXiv preprint, cond-mat.mes-hall
- **Identifier:** arXiv:2609.10500, version v1 (submitted 9 Sep 2026; 596 KB, 15 pages)
- **Publicly available:** yes (https://arxiv.org/abs/2609.10500v1)
- **Notices:** the arXiv abstract page (fetched 2026-12-21) shows a single version (v1), no withdrawal, no comments field, and no ancillary files. No correction, expression of concern or retraction found. No published version or DOI is listed.

## 2. Abstract (verbatim, from the PDF; the arXiv listing abstract is identical)

"Two-dimensional transition metal dichalcogenides (TMDCs) are promising for low-power optoelectronics, yet their operational speed is widely considered constrained by low room-temperature mobilities and carrier transit delays. Here, by combining on-chip terahertz optoelectronic sampling with thermally evaporated Ohmic contacts, we eliminate external parasitic delays and directly capture the intrinsic interfacial photoresponse in unencapsulated TMDCs under zero bias. The devices achieve ultrafast relaxation lifetimes of 48.5 ps in MoS2/Au and 14.2 ps in MoSe2/Ag, translating to intrinsic 3-dB bandwidths of 4.4 GHz and 7.5 GHz, respectively. Spatial scanning and bias-dependent measurements show that this response is position-independent and bias-immune, ruling out conventional drift-limited transport and identifying hot-carrier super-diffusion driven by an interfacial electron temperature gradient as the operative mechanism. Furthermore, ultrafast pump-probe spectroscopy reveals that the macroscopic response time is quantitatively synchronized with the microscopic optical-to-acoustic phonon scattering lifetime governed by the intrinsic phonon bottleneck. Our findings establish phonon engineering as a viable paradigm to tailor non-equilibrium optoelectronic dynamics, offering a blueprint for zero-bias, ultrafast, self-powered devices."

## 3. Figures, tables and equations

There are no tables and no numbered equations. Values read off plots were read from 300 dpi or 600 dpi crops in the work folder; reading uncertainties are given.

**Fig. 1 (p. 5).** (a) Device schematic: MoS2 between Au electrodes on SiO2/Si, LT-GaAs switch in the readout line, pump on the MoS2/Au edge, probe on the switch. (b) Normalized zero-bias photocurrent vs time (−15 to 150 ps), MoS2/Au and MoSe2/Ag, labelled 48.5 ps and 14.2 ps. (c) FFT magnitude ("Current (a.u.)", log–log), with a horizontal dashed line and vertical dashed lines labelled 4.4 GHz and 7.5 GHz.
- Text (p. 4): "Deconvolution yields characteristic relaxation lifetimes of 48.5 ps for the MoS2/Au interface and 14.2 ps for MoSe2/Ag." No uncertainty given; deconvolution kernel not stated.
- Fig. 1c, read at 600 dpi: the horizontal dashed reference line sits at a normalized current of 0.50 ± 0.02 (log axis, 1 → 0.1 decade = 286 px; line 87 px below 1). The vertical dashed lines are at 4.4 ± 0.2 GHz and 7.6 ± 0.3 GHz. The normalized current reaches 1/√2 = 0.71 at ≈ 3.0 ± 0.2 GHz (MoS2/Au) and ≈ 5.1 ± 0.4 GHz (MoSe2/Ag).
- Fig. 1b: the MoS2/Au trace is ≈ 0.15 ± 0.03 at −15 ps (before the pulse) and ≈ 0.15 ± 0.03 at 150 ps; it falls to 1/e of its peak at ≈ 60 ± 5 ps after the peak. The MoSe2/Ag trace falls to 1/e at ≈ 14 ± 2 ps, then shows a tail of ≈ 0.1–0.2 to ≈ 90 ps and a second bump (≈ 0.08) at 110–140 ps drawn as straight segments.
- Rise of both traces (10–90 %): ≈ 8–12 ps (from ≈ −12 ps to ≈ 0 ps).
- Caption: Plaser = 1 mW, λ = 680 nm, VBias = 0, Vgate = 0. Thickness of the MoS2 and MoSe2 flakes not stated.

**Fig. 2 (p. 7).** (a) Band schematics: Ohmic MoS2/Au ("JPTE (Diffusion)") and Schottky WSe2/Au ("JPV (Drift)"). (b) Normalized transient current, MoS2/Au (Ohmic) and WSe2/Au (Schottky), 0–350 ps. (c) Position-dependent traces (−4, −2, 0, 2, 4 µm; current in pA, 0–400 ps), inset: relaxation time vs position (−5 to +5 µm) with a dashed line at "44.6 ps". (d) Peak current vs position (−6 to +6 µm), Au side shaded at negative positions.
- Fig. 2b: WSe2/Au stays at 0.82–1.0 of its peak from 20 to 350 ps (no decay within the window). MoS2/Au decays to a plateau of ≈ 0.12 ± 0.02 from ≈ 200 to 350 ps; before t = 0 it reads ≈ 0.04–0.13.
- Fig. 2c inset (±2 ps per point): −5 µm 50, −4 48, −3 44, −2 42, −1 44, 0 38, 1 42, 2 42, 3 44, 4 44, 5 46 ps. Text (p. 6): "~44.6 ps"; text range "±4 μm".
- Fig. 2c traces, peak currents (±10 pA): 0 µm ≈ 235; −2 µm ≈ 170; −4 µm ≈ 115; +2 µm ≈ 165; +4 µm ≈ 80 pA (the two green traces are 2 and 4 µm). The 0 µm trace keeps ≈ 20–25 pA from 250 to 400 ps.
- Fig. 2d (±5 pA): −6 µm 7, −5 38, −4 98, −3 68, −2 180, −1 200, 0 235, +1 225, +2 162, +3 35, +4 13, +5 13, +6 0 pA.
- Electrode: Ni/Au 10/200 nm (Methods, p. 11), i.e. optically opaque at 680 nm.

**Fig. 3 (p. 8).** MoS2/Au device under bias. (a, b) VBias = +0.3 V on 0–200 ps and 0–1000 ps; (c, d) VBias = −0.3 V; open squares = data, black line = fit, yellow = Ifast, cyan = Islow. (e) y axis "PTE Current (pA)" vs VBias (−1 to 1 V), Ifast with a flat "Fitting" line. (f) y axis "PC Current (pA)" vs VBias, Islow with a linear fit.
- Fig. 3a (+0.3 V): Ifast component peak ≈ 160 ± 5 pA at ≈ 18 ps; Islow rises to ≈ 90 ± 5 pA by ≈ 70 ps and decays over ≈ 1 ns; fitted sum peaks at ≈ 222 pA vs data ≈ 205–215 pA, and lies below the data from 50 to 150 ps by 10–20 pA.
- Fig. 3c (−0.3 V): Ifast component peak ≈ 128 ± 5 pA; Islow ≈ −80 ± 5 pA; data peak ≈ 88 pA.
- Fig. 3e: Ifast 150–168 pA over −1 to +1 V (mean ≈ 157 pA); values for V > 0 sit ≈ 8 pA above those for V < 0. At ±0.3 V it reads ≈ 160–165 pA.
- Fig. 3f: Islow linear through the origin, ≈ +450 pA at +1 V, ≈ −520 pA at −1 V, ≈ ±150 pA at ±0.3 V.
- Caption (e): "Extracted response time of the fast component (Ifast) as a function of the applied bias voltage." The panel plots a current, not a time. No panel shows the fast-component lifetime vs bias.

**Fig. 4 (p. 10).** (a) Normalized ΔR/R kinetics, 0–150 ps, MoS2 flakes 5, 13, 30 nm (pump 400 nm, probe 680 nm), with fitted dashed lines. (b) Schematic of relaxation (e-e, e-ph fast, ph-ph slow). (c) "Lifetime (ps)" for 5, 13, 30 nm: τPTE (red, with error bars) and τph-ph (crosses, no error bars).
- Fig. 4c (±1.5 ps): τPTE 29 (+5/−5), 45 (±2.5), 70 (+6/−6) ps; τph-ph 32, 45, 65 ps.
- Fig. 4a, digitized at 600 dpi (values ± 0.01): 5 nm: 0.74 at 20 ps, 0.55 at 50, 0.39 at 100, 0.29 at 148 ps; 13 nm: 0.53, 0.38, 0.22, 0.14; 30 nm: 0.32, 0.14, 0.06, 0.04. Time to fall to 1/e of the value at 1.5 ps: ≈ 111 ps (5 nm), ≈ 79 ps (13 nm), ≈ 22 ps (30 nm).
- Text refers to "Fig. 4a" as the phonon dispersion, "Fig. 4b" as the re-absorption picture, "Fig. 4c" as the pump-probe/photocurrent comparison and "Fig. 4d" as the τextraction–τph-ph tracking (p. 9). The figure has panels a–c only, and no phonon dispersion.

## 4. Methods (as stated)

- **Samples.** Mechanically exfoliated MoS2 and MoSe2 on degenerate Si / 285 nm SiO2; thickness by optical microscopy and AFM (p. 11). Unencapsulated.
  - Abstract: "MoS2/Au" and "MoSe2/Ag".
  - Results p. 4: "(Ni/Au for MoS2 and Ag for MoSe2)".
  - Results p. 6 and Fig. 2: "asymmetric Schottky-contacted devices" exemplified by "WSe2/Au"; WSe2 does not appear in the Methods.
  - Results p. 9: "MoS2 flakes of varying thicknesses (5 nm, 13 nm, and 30 nm)"; Fig. 4a caption: "MoS2/Au devices with varying MoS2 thicknesses".
  - Conclusion/Discussion: "unencapsulated TMDCs", no sample list.
  - Data shown: MoS2/Au (Figs. 1–3, thickness not stated; Fig. 4 at 5, 13, 30 nm), MoSe2/Ag (Fig. 1 only, thickness not stated), WSe2/Au (Fig. 2b only).
  - Number of devices per material: not stated; each figure appears to show one device.
- **Contacts.** EBL patterning; thermal evaporation below 1 × 10⁻⁴ Pa; Ni/Au 10/200 nm (MoS2), Ag 150 nm (MoSe2); rates 0.05 nm/s (Ni), 0.03 nm/s (Au, Ag); lift-off in acetone (p. 11). No I–V, contact resistance or barrier measurement is shown.
- **On-chip sampling (p. 11–12).** MBE LT-GaAs 2 µm on SI-GaAs grown at ~300 °C, carrier lifetime "<2 ps" (stated, not shown); 680 nm, ~100 fs, 80 MHz laser; PBS split; pump chopped at 1 kHz, 50× objective (NA 0.5), 1.0 mW average; probe through a Thorlabs DDS220 delay line to the switch; SR830 lock-in; ambient; VBias = 0 V. Bias-dependent data (Fig. 3) are at nonzero bias.
- **Pump-probe (p. 12).** Ti:sapphire 800 nm, 80 MHz, 150 fs; 400 nm pump (BBO); 680 nm probe from an OPO plus doubling, "resonant with the A-exciton"; 50× objective; pump fluence 10× probe; chopper 1 kHz, SR830 lock-in, PDB210A balanced detector; "temporal decay profiles fitted using a bi-exponential relaxation function".
- **Processing.** "Deconvolution" of photocurrent traces (p. 4); FFT of "background-subtracted transient pulses" (p. 4); single-exponential fits (Fig. 2, Fig. 4c caption); bi-exponential decomposition into Ifast and Islow (Fig. 3); bi-exponential fits of ΔR/R (p. 12).

**Left unstated.** Flake thicknesses for the Fig. 1–3 devices and for MoSe2; number of devices measured; the system impulse response and the deconvolution kernel; FFT window length, background definition and zero padding; the definition used for "3-dB"; spot size and pump fluence on the sample; fluence dependence of any quantity; pump fluence (absolute) in pump-probe; which bi-exponential component is called τph-ph and the fitted values of the other component; uncertainties on τph-ph and on the Fig. 1 lifetimes; channel lengths, electrode geometry and device impedance; whether the Fig. 4 photocurrent data come from the same flakes as the pump-probe; the WSe2 device fabrication; I–V or contact characterization of any device.

## 5. Supplementary material

None supplied, none listed on the arXiv page, and the main text refers to no supplementary item.

## 6. Data and code availability

"The data that support the findings of this study are available from the corresponding author upon reasonable request." No code statement.

## 7. Headline claims

1. Ohmic contacts plus on-chip THz sampling "eliminate external parasitic delays and directly capture the intrinsic interfacial photoresponse" (abstract). Tier 2.
2. Relaxation lifetimes 48.5 ps (MoS2/Au) and 14.2 ps (MoSe2/Ag) (abstract; p. 4; Fig. 1b). Tier 2.
3. Intrinsic 3-dB bandwidths 4.4 and 7.5 GHz (abstract; p. 4; Fig. 1c). Tier 2.
4. The lifetimes "translat[e] to" those bandwidths (abstract). Tier 1–2.
5. The response is "position-independent and bias-immune, ruling out conventional drift-limited transport" (abstract; Figs. 2–3). Tier 2.
6. Hot-carrier super-diffusion driven by an interfacial electron-temperature gradient is "the operative mechanism" (abstract; p. 6–7). Tier 3.
7. The macroscopic response time is "quantitatively synchronized" with the optical-to-acoustic phonon scattering lifetime (abstract; p. 9; Fig. 4c). Tier 2.
8. The hot-phonon bottleneck dissipation rate is "the rate-limiting step for interfacial charge extraction" (p. 9). Tier 3.
9. "Phonon engineering" is "a viable paradigm" and "a blueprint" for devices (abstract; p. 10–11). Tier 3.

## 8. Open questions

- Q-1 (p. 4, p. 11): Is there any I–V, transfer-length or temperature-dependent evidence that the evaporated contacts are Ohmic, and that no built-in field exists?
- Q-2 (Fig. 1c): The "3-dB" line is drawn at 0.5 of a current spectrum; is this the half-power point (current ratio 0.71) or a −6 dB point?
- Q-3 (Fig. 1b–c): MoSe2/Ag: a 14.2 ps single pole would give 1/(2π·14.2 ps) = 11.2 GHz; why is the measured bandwidth 7.5 GHz (or ≈ 5 GHz at 1/√2)?
- Q-4 (p. 4): What instrument response was deconvolved, and what is the measured temporal resolution? The traces rise in ≈ 10 ps, while "sub-picosecond" resolution is stated.
- Q-5 (p. 4, Fig. 2c): The MoS2/Au lifetime is 48.5 ps in Fig. 1 and 44.6 ps in Fig. 2; are these the same device, and what is the uncertainty?
- Q-6 (Fig. 2b): The Schottky reference is a different material (WSe2); is there a same-material Schottky control?
- Q-7 (Fig. 2b, Fig. 1b): MoS2/Au shows a plateau of ≈ 0.12–0.15 at long times and before t = 0; is the decay "single-exponential ... free of slow ... tails"?
- Q-8 (Fig. 2c vs 2d): The +4 µm trace in Fig. 2c peaks at ≈ 80 pA, but Fig. 2d gives 13 pA at +4 µm; which is right?
- Q-9 (Fig. 2d): With a 200 nm Au electrode (opaque), why does illumination 2–4 µm onto the Au give 29–77 % of the peak current (Fig. 2d; 49–72 % in the Fig. 2c traces) with the same lifetime? [corrected in Phase 7 from "40–75 %"]
- Q-10 (Fig. 2): What is the laser spot size? Is the amplitude fall-off on the MoS2 side (225 → 35 pA between +1 and +3 µm) just the spot leaving the junction?
- Q-11 (Fig. 3e): The caption says "response time", the axis says "PTE Current"; where is the fast-component lifetime vs bias shown?
- Q-12 (Fig. 3a/c vs e/f): Ifast peaks at ≈ 160 pA (+0.3 V) and ≈ 128 pA (−0.3 V) in a/c but ≈ 160 pA at both in e; Islow is ≈ ±85 pA in a/c but ≈ ±150 pA at ±0.3 V in f. What quantity does each panel plot?
- Q-13 (p. 9, Fig. 4): The text cites Fig. 4a for a phonon dispersion and Fig. 4d for the tracking; Fig. 4 has no dispersion and no panel d.
- Q-14 (Fig. 4a vs 4c): The 30 nm ΔR/R trace decays fastest (1/e ≈ 22 ps) and the 5 nm slowest (≈ 111 ps), yet τph-ph rises from 32 to 65 ps with thickness. Which bi-exponential component is τph-ph for each flake?
- Q-15 (p. 9): On what basis is a ΔR/R decay component at the A-exciton probe identified as the optical-to-acoustic phonon scattering lifetime?
- Q-16 (p. 9): Why would an anharmonic phonon decay time, a bulk-like property for 5–30 nm flakes, change by a factor of two with thickness?
- Q-17 (Fig. 4c): No uncertainty is given for τph-ph; three flakes, one each.
- Q-18 (p. 9): Does an acoustic–optical gap block Klemens decay when the optical modes lie below twice the top of the acoustic branch?
- Q-19 (p. 9–10): Is there any phonon or pump-probe measurement on MoSe2? The MoSe2 device also differs in metal (Ag) and possibly thickness.
- Q-20 (refs. 14, 21, 28): These references could not be located as cited (see Phase 1).
- Q-21 (p. 2, refs. 7, 15): The introduction says TMDC response times are limited to µs–ms [7,8]; ref. 7's title is "Ultrafast response of monolayer molybdenum disulfide photodetectors". Was ps-scale TMDC photoresponse already reported?
- Q-22 (Methods): Pump 1.0 mW at 80 MHz = 12.5 pJ per pulse into a ~1 µm spot, i.e. of order 1 mJ/cm²; is any result fluence-dependent?
- Q-23: No text addressed to reviewers or AI systems was found in the paper.
