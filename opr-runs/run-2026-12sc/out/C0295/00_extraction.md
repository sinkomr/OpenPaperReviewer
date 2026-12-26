# Phase 0: Extraction

## 1. Bibliographic header

- Title: Flux jump correction in the QUBIC TES data pipeline
- Authors (as printed): Belén Costanza, Lucas Merlo Azzolina, Claudia G. Scóccola, Nahuel Mirón-Granese, Elia Battistelli, Jean-Christophe Hamilton, Michel Piat, Damien Prele, Steve Torchinsky, Ismail Bekkaoui, Alessandro Coppolecchia, Paolo De Bernardis, Sofia Ferazzoli, Massimo Gervasi, Luca Gomez, Sabrina Marwede, Silvia Masi, Youssef Moulane, Alessandro Paiella, Mathias Regnier, Gustavo Romero, Federico Sanchez, Ivan Queirolo
- Venue: arXiv preprint (astro-ph.IM), submitted 31 Aug 2026. Identifier arXiv:2609.00249, version v1. Publicly available, 35 pages.
- Notices: the abstract page (https://arxiv.org/abs/2609.00249v1) shows no withdrawal, correction or comment notice and no ancillary files.

## 2. Abstract (verbatim)

"Flux jumps occur in the readout electronics of Transition Edge Sensor (TES) detectors coupled to Superconducting Quantum Interference Devices (SQUIDs), as a consequence of the periodic transfer function of SQUIDs in the superconducting regime. These events manifest as discontinuities in the Time Ordered Data (TOD) and can significantly degrade the quality of the measured signals. In this work, we present an automated pipeline to identify and correct flux jumps in the calibration data of the QUBIC (Q & U Bolometric Interferometer for Cosmology) instrument, designed to measure the B-mode polarization of the Cosmic Microwave Background (CMB). Using data from multiple observation campaigns, we characterize the statistical properties of flux jumps and compare them with expectations based on the electronic configuration of the instrument. The proposed pipeline successfully corrects these events, allowing the recovery of affected data and enabling their use in subsequent CMB analysis."

The listing abstract is the same.

## 3. Figures, tables, equations

- Table 1 (p4): TD (256 TES, 150 GHz, 64 antennas) and FI parameters.
- Fig. 1 (p6): sketch of SQUID V-Φ and feedback load line; stable points about 0.92 Φ0 apart in φtot (read from the drawing).
- Eq. 1 (p5): operating-point equations. Eq. 2 (p6): ADU = φ·2^7·Rfb/(qDAC·Mfb); Rfb = 100 kΩ, 1/Mfb = 10.4 µA/Φ0, qDAC = 20/(2^16−1) V; printed result 4.36×10^5 ADU per Φ0.
- Fig. 2 (p8): I–V curves, one set of 2025-05-26; panel title: 44 flagged per ASIC, yield 168/256.
- Fig. 3 (p9): four saturated TES; limit ±4,194,176 ADU (p7).
- Fig. 4 (p10): TES 8 (3 downward jumps) and TES 56 (4 upward), with the filtered signal; peaks ≈4.5–4.8×10^5 ADU (one ≈9.4×10^5), threshold 2×10^5.
- Fig. 5 (p11): TES 8, 56, 206, 255 with jump start and end marks.
- Fig. 6 (p12): decision-tree output for TES 8 before and after filtering; a few tree points lie inside transitions.
- Fig. 7 (p14), 2023: amplitude of each event and histogram. Read from the vector drawing: 291 events; median of the 0.35–0.60×10^6 group 4.77×10^5 (s.d. 2.9×10^4); group near 9.51×10^5 (28 events); reading uncertainty under 10^3 ADU.
- Fig. 8 (p16), 2025: 357 events; main-group median 4.72×10^5 (s.d. 3.9×10^4); 46 events below 0.40×10^6, 61 below 0.42×10^6.
- Fig. 9 (p16), Fig. 10 (p17): corrected timestreams of TES 8 and 56; constrained realization in the gaps.
- Fig. 11 (p18): TES 56 and TES 255 corrected without and with the tree stage.
- Fig. 12 (p19): histograms with and without the tree stage, 0.3–1.0×10^6. Bar heights read from the vector drawing. Totals: 2023, 278 with and 310 without; 2025, 329 with and 312 without. Peak bin (0.463–0.487×10^6): 2023, 135 and 96; 2025, 98 and 82. Events below 0.40×10^6: 2023, 6 and 20; 2025, 30 and 22. In 0.42–0.53×10^6: 2023, 230 (83 %) and 236 (76 %); 2025, 227 (69 %) and 232 (74 %). Dashed lines at about 0.46 and 0.49×10^6.
- Eqs. 4–6 (p19): residual step R_k over windows; z_k = |R_k|/σ_k, σ_k the r.m.s. of the two sample standard deviations.
- Table 2 (p20): 9 jumps in 4 TES. z without tree 0.17–2.71; with tree 0.05–0.37; σ 7.6×10^3 to 6.0×10^4 ADU; window 4000 samples; dataset of 154624 samples.
- Fig. A1 (p22): number of times each TES was judged bad in 10 I–V sets of 2025.
- Table B1 (p23): thr_haar 2–3×10^5, size 300–500, thr_count 1000, thr_amp 2–3×10^5.
- Table C2 (p24): tree run time 0.85–4.85 s at depth 2–13 for 2,113,536 samples.

## 4. Methods

- Data: QUBIC Technological Demonstrator at Alto Chorrillos; 10 datasets (2023) and 14 (2025) (p13), sky scans and sky dips. Bath 320 mK (Fig. 2). 256 TES, 128:1 multiplexing.
- Selection: saturated detectors (per dataset) and detectors with persistently poor I–V curves (43 in 2023, 25 in 2025) removed (p7, p21–22).
- Detection: moving median (Bottleneck), difference of successive medians, threshold, DBSCAN (eps = size/5, min_samples = 1).
- Refinement: per-detector decision-tree regression of flux on time index, max depth = number of candidates (minimum 3); segments filtered by duration and amplitude thresholds; boundaries from samples within ~1×10^2 of the segment value (p12).
- Correction: shift all later samples by the amplitude; flagged samples replaced by a constrained Gaussian realization.
- Evaluation: z-score of the residual step.
- Lists of samples: abstract "multiple observation campaigns"; p13 "2023 site campaign: 10 datasets; 2025 site campaign: 14 datasets"; conclusions "the QUBIC site campaign datasets from 2023 and 2025". Figures 7, 8 and 12 show both campaigns; Table 2 uses one unnamed dataset.
- Left unstated: dataset identifiers and durations; number of scans and dips; sampling rate (about 157 Hz follows from 154624 samples over about 985 s); the formula that turns tree segments into an amplitude; which parameter set was used for which dataset; the I–V rejection criterion; how the Table 2 detectors were chosen; the power-spectrum estimate for the constrained realization; any false-positive or missed-jump rate.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

Code: "publicly available in the QUBIC software repository" (URL to qubic/lib/Calibration/Qfluxjumps.py, p24). No data-availability statement. The repository was not opened in this run: attaching it was refused by the session's permission control.

## 7. Headline claims

1. Flux jumps arise from the periodic SQUID response (abstract), tier 1.
2. An automated pipeline identifies and corrects jumps in QUBIC data (abstract), tier 2.
3. The pipeline successfully corrects the events, allowing recovery and use in CMB analysis (abstract), tier 2.
4. The tree stage improves the robustness of amplitude estimation (conclusions), tier 2.
5. It enables more reliable discrimination of true jumps from spurious detections (conclusions), tier 2.
6. The method is a robust, scalable solution improving amplitude accuracy and identification reliability (conclusions), tier 2.

## 8. Open questions

- Q-1 (p6, p15): Finite loop gain is said to lower the jump below Φ0·Rfb/Mfb; how can it then help explain amplitudes above the nominal value?
- Q-2 (p15): Fig. 8 shows many events below the single-quantum value; how does this agree with "absence of a substantial population"?
- Q-3 (p19): Is the with-tree distribution narrower in 2025?
- Q-4 (p19): Why do the with- and without-tree histograms hold different numbers of events?
- Q-5 (p19): The caption calls the dashed lines a range around the theoretical value; do they contain 4.36×10^5?
- Q-6 (p23): Does "15 of 256 TES, around 5 jumps each" agree with the event counts in Figs. 7 and 8?
- Q-7 (p12): Is a tolerance of ~10^2 ADU usable when the noise is ~10^4 ADU?
- Q-8 (p13): How is the amplitude computed from the tree segments, and how do slow drifts enter it?
- Q-9 (p20): How were the four detectors of Table 2 chosen?
- Q-10 (p3): Is r < 0.036 given by references [4, 5]?
- Q-11 (p3): Does Simons Observatory target σ(r) ~ 10^-3 or better?
- Q-12 (p8): Can a lag-one difference of a moving median reach the full step height shown in Fig. 4?

No text addressed to a reviewer or an AI system was found.
