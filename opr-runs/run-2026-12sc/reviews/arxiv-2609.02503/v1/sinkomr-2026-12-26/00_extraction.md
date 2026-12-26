# Extraction

## 1. Bibliographic header

- Title: Single-Shot Fidelity Reveals Hard and Soft Limits: A Universal Yardstick for Photon-Number-Resolving Detectors
- Authors: Tetsuya Tsuruta, Akio Yoshizawa, Daiji Fukuda (AIST)
- Venue: arXiv preprint (quant-ph), arXiv:2609.02503v1, 2 Sep 2026; 28 pages; publicly available
- Notices: none found on the arXiv abstract page (https://arxiv.org/abs/2609.02503v1); no ancillary files listed.

## 2. Abstract

In the paper:

> Photon-number-resolving (PNR) detectors are central to both discrete-variable (DV) and continuous-variable (CV) photonic quantum computing, where a single measurement outcome must herald a specific Fock state in real time. Yet the fidelity conventionally reported for these detectors comes from a curve fit accumulated over many shots – a population estimate that converges to the correct answer however badly neighboring photon-number peaks overlap, so a detector can be certified as accurate even though any single trial may be more likely wrong than right. We close this gap by composing a resolution-driven confusion matrix, built directly from a detector’s continuous energy response, with its conventional (efficiency-only) POVM, keeping the two origins of error structurally separate while recombining them into a single-shot fidelity that reports, directly, the probability of correctly heralding a given photon number. This separation exposes a stark asymmetry: detection-efficiency loss is an unrecoverable, hardware-fixed floor, whereas resolution-driven misidentification can be converted into a heralded erasure by narrowing the accept region, trading generation rate for confidence. Because the resulting fidelity is defined identically regardless of how a detector encodes photon number, it also puts energy-resolving detectors such as transition-edge sensors – whose efficiency and resolution contributions have not previously been disentangled – on equal footing with multiplexed click-based detectors for the first time. Applying the framework to real calibration data from three architecturally distinct detectors, we demonstrate direct, single-metric comparison across the photon-number regimes relevant to both DV and CV computing. Presupposing neither a detector principle nor an application, the framework generalizes prior singledetector analyses into one common, universally comparable metric.

The arXiv listing has a differently worded abstract:

> Photon-number-resolving (PNR) detectors are essential for photonic quantum computing, where a single measurement outcome must reliably herald a specific quantum state. However, detector fidelity is conventionally evaluated using ensemble-averaged statistics obtained from many measurements, which can remain high even when individual photon-number assignments are frequently misidentified. Here we introduce a universal single-shot fidelity that directly quantifies the probability of correctly identifying a photon number in a single measurement. The framework combines an efficiency-based POVM with a resolution-driven confusion matrix derived from the detector response, allowing photon loss and photon-number misidentification to be treated separately and then recombined into a single operational metric. This distinction reveals two fundamentally different limitations. Detection-efficiency loss represents an unrecoverable hardware constraint, whereas resolution-driven misidentification can be reduced by introducing a rejection region, trading generation rate for confidence. Because the metric is defined independently of detector architecture, it enables direct comparison between energy-resolving detectors such as transition-edge sensors and multiplexed click-based detectors on the same footing. Applying the framework to calibration data from three distinct detector architectures, we demonstrate quantitative comparison across photon-number regimes relevant to both discrete-variable and continuous-variable photonic quantum computing. The resulting benchmark provides a common operational metric for evaluating photon-number-resolving detectors and connecting detector performance to photonic quantum-computing requirements.

## 3. Figures, tables, equations

- Fig. 1 (p. 7): schematic of R_ab around a = 3.
- Fig. 2 (p. 8): Pexp (eta = 0.97), R (FWHM 0.6 eV), product; illustrative.
- Fig. 3 (p. 11): F_n for eta = 0.999, 0.99, 0.95, 0.9 and for FWHM1 = 0.2-0.6 eV. Resolution-only at n = 16, read ±0.005: 1.00, 0.992, 0.954, 0.889, 0.816.
- Fig. 4 (p. 13): schematic accept regions, tau = 1 and 8.
- Fig. 5 (p. 15): C_16 against yield; 0.6 eV curve from 0.816 (yield 1) to 0.949 (yield 0.10); stars called "knee" in the legend, optimum in the caption.
- Fig. 6 (p. 18): contours in (FWHM1, eta), n = 4 and 16. n = 4, 0.99 contour: eta about 0.9975 at small FWHM, reaching 1.000 near 0.435 eV. n = 16, 0.99 contour flat near eta = 0.9994.
- Fig. 7 (p. 23): TES baseline k = 1..16 (0.942, 0.951, 0.951, 0.946, 0.945, ..., 0.745 at 15, 0.761 at 16; ±0.005 where read); TES optimum (0.989 at k = 1, 0.841 at 16); SNSPD 0.871, 0.748, 0.654 and optimum about 0.91, 0.82, 0.73; MSPD 0.975, 0.874, 0.734, 0.405.
- Eqs. (1)-(2) POVM; (3) binomial loss; (4) Gaussian response; (5) R_ab; (6) Pss = Pexp R; (7) F_k := Pss(k|k); (8)-(10) accept region; (11)-(12) Y_n, C_n; (13) rate; (14) detected-number distribution for breeding (p. 17); (15) SNSPD F1-F3 (p. 20).

## 4. Methods

- Stated: TES with system detection efficiency 99 % [37]; Gaussian fits; maximum-likelihood Pexp; R from the same fits; Eq. (6). MSPD values from Ding et al. [31]; SNSPD values from Schapeler et al. [33].
- Sample lists: the abstract says "three architecturally distinct detectors"; p. 16 "three PNR-detector architectures with published characterization data"; the conclusion lists multiplexed SNSPD, rising-edge SNSPD, TES. Data are shown for all three.
- Not stated: TES size and temperature; wavelength of the calibration data (1550 nm appears for Figs. 2 and 3); light source, mean photon numbers, shot numbers; pulse processing; fitted mu_n, sigma_n; maximum-likelihood constraints; matrices; uncertainties; tau* values.

## 5. Supplementary material

None supplied, none referred to, no ancillary files on arXiv.

## 6. Data and code availability

No statement.

## 7. Headline claims

A-01 (tier 1), A-03 (2), B-02 (2), B-03 (2), D-01 (1), D-02 (1), F-01 (2), F-08 (2), F-10 (2), F-13 (2), G-01 (3). Locations are in the registry.

## 8. Open questions

- Q-1: Is Pss(k|k) the probability that a herald of k is correct? (pp. 1, 3, 9)
- Q-2: Why is TES F1 = 94.2 % when eta = 99 % and the resolution error is 1.61 %? (pp. 20-21)
- Q-3: Do the open markers of Fig. 7 use the same loss treatment as the solid ones? (p. 22)
- Q-4: Can F16 = 0.99 be reached at eta = 99.9 %? (p. 17)
- Q-5: Which neighbour limits tau? (pp. 13-14)
- Q-6: What uncertainty does eta carry into F_k? (p. 20)
- Q-7: Does any TES detector other than [37]'s supply the calibration data? (p. 20)
- Q-8: Does prior TES tomography already separate loss from resolution? (p. 1)

No text addressed to a reviewer or an AI system was found.
