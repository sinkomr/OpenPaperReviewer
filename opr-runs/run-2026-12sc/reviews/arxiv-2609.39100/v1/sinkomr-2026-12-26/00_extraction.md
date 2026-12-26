# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** The Simons Observatory: Design and Initial Performance of the Detector Readout System for the Large-Aperture Telescope
- **Authors (as printed):** Thomas P. Satterthwaite, Tristan Pinsonneault-Marotte, Shawn W. Henderson, Zeeshan Ahmed, Kam Arnold, Declan Baker, Andrew Bazarko, Josh Borrow, Michael L. Brown, Mark Devlin, Simon Dicker, Peter N. Dow, Shannon M. Duff, Daniel Dutcher, John C. Groh, Saianeesh K. Haridas, Kathleen Harrington, Erin Healy, Johannes Hubmayr, Bradley R. Johnson, Brian Keating, Anna M. Kofman, Adrian T. Lee, Alex Manduca, Aashrita Mangu, Jenna E. Moore, Michael D. Niemack, Sandra O'Neill, John Orlowski-Scherer, Yudai Seino, Mufan Shao, Carlos Sierra, Max Silva-Feaver, Suzanne Staggs, Eve M. Vavagiakis, Yuhan Wang, Edward J. Wollack
- **Server:** arXiv (astro-ph.IM), arXiv:2609.39100v1, 30 September 2026. "Draft version October 1, 2026". Publicly available.
- **Notices:** none seen on the arXiv abstract page (https://arxiv.org/abs/2609.39100v1), opened in this run. No ancillary files are listed. No published version is known.
- **Length:** 18 pages, 13 figures, 1 numbered equation, no tables.

## 2. Abstract (verbatim)

"We present the design, implementation, and initial performance of a highly multiplexed cryogenic superconducting detector readout system in the context of its deployment to the Simons Observatory large-aperture telescope (LAT). The Simons Observatory is a cosmic microwave background experiment located at 5,200 m in Chile's Atacama Desert. In addition to its 6 m LAT, whose broad range of science goals spans probing large-scale structure to searching for new Solar System objects, the observatory also currently includes three 0.42 m small-aperture telescopes, which search for signatures of primordial gravitational waves. Nearly 100,000 optically-coupled transition-edge sensor bolometers have been deployed across the observatory's four telescopes to enable these science goals. The readout systems for these telescopes use microwave frequency multiplexing to simultaneously read out 860 optically-coupled bolometers per transmission line. This is enabled by the large-scale fabrication of multiplexing chips which house radio-frequency superconducting quantum interference devices for each detector, and the development of room-temperature electronics to read out these bolometers. This has enabled the largest deployment of superconducting sensors for astronomical observations to date. This paper focuses on the design and implementation of the readout system for the 63,000 detectors in the LAT's cryogenic receiver. We present performance results from an early phase in the telescope's operation. We show that the readout system's performance enables the instrument to meet key benchmarks, including successful readout of 81.4% of its optically-coupled bolometers, which exceeds projections, and readout noise-equivalent current consistent with pre-deployment specifications."

## 3. Figures, tables, equations

- **Fig. 1 (p. 4):** circuit schematic. TES R_N target 8 mΩ, R_sh 400 µΩ, bias line ≈16 kΩ.
- **Fig. 2 (p. 5):** RF and DC chain block diagram. Printed labels: "6 x Optics tubes", "4 x SMuRF servers", "4 x ATCA crates", "Up to 6 x Carriers", "18 x Cryostat cards", "3 x UFMs", "860 x TESs"; attenuators 6 dB (300 K), 6 dB (40 K), 3 dB (4 K), 1 dB (100 mK). Caption: "of a total of 39 modules across all passbands".
- **Fig. 3 (p. 6):** 13 OT positions; 2 installed 2023, 4 in 2024, 7 in 2026; 8 MF, 4 UHF, 1 LF; six marked "Upgrade".
- **Fig. 4 (p. 7):** photographs/cutout of crates and cryostat-card enclosure.
- **Fig. 5 (p. 8):** resonator transmission on one UFM, two AMCs, 4–6 GHz.
- **Fig. 6 (p. 9):** one resonance before and after IQ rotation.
- **Fig. 7 (p. 10):** flux ramp, tracked frequency (≈4653.025–4653.125 MHz) and tracking error over 1 ms (4 ramp periods).
- **Fig. 8 (p. 11):** (a) I–V of one 90 GHz detector; (b) R/R_N against voltage for all detectors on one MF and one UHF UFM.
- **Fig. 9 (p. 12):** channel counts. Percentages: resonators located 93.1% (LF 95.1, MF 92.6, UHF 94.1); tracked 86.3% (83.5, 85.6, 87.9); transition 81.4% (66.0, 80.9, 83.0). Vector coordinates of the drawn levels, converted with the plot's own y ticks (±10 channels): designed 65,471 / 64,481 / 62,190; measured 60,950 / 55,630 / 50,620. MF measured 41,070 / 37,385 / 34,104; UHF 19,127 / 17,595 / 16,034.
- **Fig. 10 (p. 13):** bias-line noise spectra. 90 GHz: white 85.42 (0.1 V0.5) and 96.41 (0.5 V0.5) pA/√Hz; low-frequency fits 49.87 f^-0.26 and 65.40 f^-0.40. 150 GHz: white 87.35 and 101.81; fits 28.14 f^-0.49 and 102.24 f^-0.50. In-transition on-sky white 497.51 (90) and 352.90 (150).
- **Fig. 11 (p. 14):** open-SQUID spectra. Dark stare: white 33.97, fit 13.80 f^-0.52, knee 0.18 Hz. CMB scan: white 34.78, fit 5.62 f^-0.88, knee 0.13 Hz (values read from 300 dpi crop).
- **Fig. 12 (p. 15):** median normal NEI against (up, down) attenuation for one band of 228 channels; minimum ≈66.2 pA/√Hz at (18, 24); range ≈66–74.
- **Fig. 13 (p. 16):** histograms of inferred readout NEI (peak ≈60 pA/√Hz, median stated 68.1) and on-sky in-transition NEI (peak ≈380 pA/√Hz, long tail), 37 UFMs.
- **Eq. (1) (p. 15):** NEI_Johnson = sqrt[4 k_B (T_sh R_sh + T_TES R_TES)/(R_sh + R_TES)^2].

## 4. Methods

- **System:** microwave SQUID multiplexing; SMuRF carriers, 2 AMCs (4–6 GHz, 500 MHz bands), RTM, cryostat card (§3, p. 3–4).
- **Samples as listed:**
  - Abstract: "Nearly 100,000 optically-coupled transition-edge sensor bolometers have been deployed across the observatory's four telescopes"; "63,000 detectors in the LAT's cryogenic receiver".
  - §1 (p. 2): "41,000 have mid-frequency (MF) passbands … 21,000 have ultra-high-frequency (UHF) passbands … and 700 have low-frequency (LF) passbands".
  - §2 (p. 3): 13 OTs, three UFMs each; "Eight of these OTs contain MF detectors, four contain UHF detectors, and one contains LF detectors"; 1,720 optically coupled per MF/UHF UFM, 236 per LF UFM.
  - §3 (p. 3): MF/UHF UFM: 1,848 resonators, 1,820 SQUID-coupled, 1,756 TES-coupled (1,720 optical + 36 dark). LF: 264 / 260 / 244 (236 optical).
  - §6.1 (p. 12): one UFM with a readout-chain fault omitted from measurement and design count.
  - §6.3.2 (p. 16): Fig. 13 covers 37 UFMs.
  - §7: "63,000 detectors".
  - Data shown: Fig. 9 (38 UFMs); Figs. 10, 11 (one UFM); Fig. 12 (one band); Fig. 13 (37 UFMs).
- **Setup procedures:** tuning (30–45 min, once per cooldown), tracking (4 kHz flux ramp, 5 Φ0, 3 harmonics; 10–200 kHz and 50 kHz cuts; ≈5 min), I–V (18 V LF/MF, 35 V UHF over-bias; 0.025 V per 0.1 s; ≈10 min, each elevation change and at least every 4 h), bias to R_frac ≈ 0.5 median per bias line, 4 kHz down-sampled to 200 Hz with IIR low-pass (§5).
- **Yield analysis:** 1 May – 1 July 2026; per UFM the CMB observation with most optically coupled detectors at 0.2 < R_frac < 0.8; preceding tune, track, I–V; transition = I–V passes R_frac = 0.9 with 2 < R_n < 20 mΩ (§6.1).
- **Bias-line noise:** 500 s streams at 0, 0.1 and 0.5 V0.5Rfrac with aluminium plate; quadrature subtraction; per-bin median over channels; fits 0.01–0.1 Hz and 10–30 Hz (§6.2).
- **Open-SQUID noise:** 20 min dark stare and 54 min CMB scan, one UFM (§6.3.1).
- **Readout noise:** attenuation grid (30 s per point); then 15 min at bath ≈200 mK, median ASD 10–30 Hz, subtract Johnson term in quadrature; on-sky comparison scans 26 April – 15 June 2026, 1.1 < PWV/sin(el) < 1.5 mm (§6.3.2).
- **Left unstated:** Welch segment length and averaging; treatment of negative differences in the quadrature subtraction; number of channels per spectrum in Fig. 10; which UFM was omitted; why Fig. 13 uses 37 UFMs; T_bath and R_N values used; uncertainty on any headline number; which passband and UFM Figs. 11 and 12 use.

## 5. Supplementary material

None supplied; the text refers to none.

## 6. Data and code availability

No data availability statement. pysmurf and sodetlib are linked (§5); "Some of the software developed to produce this analysis can be found publicly available on the Simons Observatory GitHub organization".

## 7. Headline claims

1. Each transmission line reads out 860 optically coupled bolometers (Abstract; §3). Tier 2.
2. Largest deployment of superconducting sensors for astronomical observations to date (Abstract). Tier 2.
3. 81.4% of the LAT's optically coupled bolometers are successfully read out (Abstract; §6.1; §7). Tier 2.
4. That yield exceeds projections (Abstract; §6.1). Tier 2.
5. Readout NEI is consistent with pre-deployment specifications (Abstract; §6.3.2). Tier 2.
6. The system meets key performance benchmarks (Abstract; §7). Tier 2.
7. Minimal low-frequency noise contribution from the TES bias lines (§6.2; §7). Tier 2.
8. Percent-level readout contribution to white noise (§6.3.2; §7). Tier 2.
9. Successful deployment and commissioning of the readout for the 63,000 detectors (§7). Tier 1.

## 8. Open questions

- Q-1: Does the design count in Fig. 9 include dark detectors, although the abstract gives 81.4% of optically coupled bolometers? (p. 12)
- Q-2: What is the yield if the omitted UFM is counted? (p. 12)
- Q-3: Is the yield comparable with the 70%/80% projection criteria, which may be defined for operating detectors? (p. 12)
- Q-4: Do Fig. 2's counts (6 OTs, 4 crates, 4 servers, 18 cryostat cards) match the 13-OT system described? (p. 5)
- Q-5: Is the 85–102 pA/√Hz "white noise" in Fig. 10 bias-line noise, or the residue of subtracting two noisy spectra? (p. 13)
- Q-6: Is 68.1 pA/√Hz, with no uncertainty, within a 65 pA/√Hz target, and is that target defined the same way? (p. 16)
- Q-7: Does a common-mode bias-line noise average down across the detectors on a line? (p. 14)
- Q-8: Why does Fig. 13 use 37 UFMs when Fig. 9 omits one of 39? (p. 16)
- Q-9: Section 2 says seven OTs were installed as part of the upgrade; Fig. 3 says six. Which? (p. 3, p. 6)
- Q-10: What required knee frequency does "several orders of magnitude below" refer to? (p. 14)
- Q-11: Why is the readout noise of detector channels (68.1) twice that of open SQUIDs (34–35)? (p. 16)
- Q-12: The tuning text says minimum attenuation, then "this maximal value"; which is meant? (p. 15)
