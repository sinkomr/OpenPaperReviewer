# Phase 0: Extraction

## Bibliographic header

- Title: Quantum displacement sensing with a superconducting microwave cavity containing more than 1000 thermal photons
- Authors (as printed): Sridhar Prabhu, Saeed A. Khan, Mandar M. Sohoni, Ishaan Kannan, Xingrui Song, Mathieu Ouellet, Ryotatsu Yanagimoto, Saswata Roy, Alen Senanian, Jordan Cotler, Valla Fatemi, Peter L. McMahon
- Venue: arXiv preprint (quant-ph)
- Identifier: arXiv:2612.06205
- Version reviewed: v1, dated 3 Dec 2026; 56 pages
- Public: yes
- Notices: none found on https://arxiv.org/abs/2612.06205v1 (no withdrawal, comment on correction, or journal reference)

## Abstract (verbatim, from the paper)

"At thermal equilibrium, a bosonic mode coupled to a bath is in a mixed thermal state whose average photon number nth is determined by the bath temperature. Even at cryogenic temperatures, nth can be large for low-frequency modes, posing a fundamental challenge for many quantum sensing protocols that assume the sensor is initialized in a pure state and is not coupled to a thermal bath during sensing. In this work, we consider a family of quantum sensing protocols that address this challenge by using a single ancilla qubit initialized in its ground state. We report experimental demonstrations of these protocols, in which we sensed coherent displacements of a thermal bosonic mode in a superconducting microwave cavity coupled to a bath, with a transmon serving as the ancilla qubit. Our protocols are robust to the initial thermal state of the bosonic sensing mode and remained effective in experiment for nth up to approximately 1400, corresponding to a noise temperature larger than 300 K, while the bosonic mode was continuously coupled to a bath. We demonstrated three distinct displacement-sensing tasks; for each, our protocol achieves a substantial advantage over a conventional baseline protocol. First, for single-quadrature estimation, we achieved a sensitivity equivalent to that of ideal homodyne measurement that has access to 130 times more sensing rounds. Second, for intensity estimation, we achieved a sensitivity equivalent to that of ideal heterodyne measurement that has access to 200 times more sensing rounds. Finally, for single-shot intensity threshold detection, we achieved an accuracy equivalent to that of ideal heterodyne measurement but at a signal strength 5 times weaker. Our work provides a path for quantum displacement sensing to be performed in settings where isolating the sensor from thermal baths is impractical or even infeasible."

The abstract on the arXiv listing matches.

## Figures, tables and equations

- Fig. 1, p. 2: setup schematic, device, wiring, protocol circuit.
- Eq. (1), (2), p. 3: Lindblad equation; H = -(chi/2) a†a σz + drives.
- Fig. 2, p. 5: cat-state protocol; (d) Fisher information (FI) against nth for beta = 0.2, 0.5, 1, 2, 4, 6, with ideal homodyne, 10x, 100x lines; no error bars. Read: beta=1 at nth≈343, F≈0.78±0.05; beta=0.2 at nth≈1400, F≈0.002–0.003; homodyne 2/(nth+1/2).
- Fig. 3, p. 7: (c) dark count and sensitivity eta against nth, depths 1–10, ncutoff = 0.1; dashed "ideal N=10" eta = 0.48±0.01 (read from the log axis); SU(1,1) 0.1. (d) FI against nth with PNR, heterodyne, ideal lines; annotation "Heterodyne requires approximately 200x more samples".
- Fig. 4, p. 9: (c) classification accuracy against nth, depths 1–5; ideal heterodyne (solid), s = 2, 4, 8 (dotted), SU(1,1) n=1 (90.4%), ideal N=5 (80%). Read from the embedded raster (±0.3 percentage points): heterodyne 90.4 at nth≈0.02, 86 at 0.33, 76.5 at 1, 62 at 2.6, 56.5 at 3.9, 53 at 5.7, 51 at 8.4, 50.7 at 10, 50.1 at 19. N=3 at nth=73.6: 66.8±1.5; N=2 at nth=343: 56.2±1.5; at nth≈1000 all depths 50.0–51.6 (±1.5).
- Fig. 5, p. 15; Fig. 6, p. 16: wiring and device.
- Table I, p. 17: fq 7.332 GHz, fa 6.072 GHz, chi/2π = 15.2±0.3 kHz, T1 30 µs, T2R 30 µs, T2E 40 µs, T1c 250±10 µs, readout fidelity 95%.
- Fig. 7, p. 19: nth calibration (pi-pulse, Ramsey, Hahn echo, noise power, characteristic function). (d) at 0 dB Hahn echo ≈1400, Ramsey and pi-pulse ≈1200; at 16 dB characteristic function ≈120 against ≈160–190 for the others (read ±5%).
- Appendix D, pp. 21–25: baselines. Eq. (D6): heterodyne variance nth+1. Eq. (D36), (D39): SPD and PNR FI.
- Appendix E, pp. 26–31: Theorems 1 and 2 (bounds for Gaussian preparation).
- Figs. 8–10, pp. 33, 34, 39: ideal SU(1,1) performance.
- Eq. (G19), p. 41: thermal average of qubit probability.
- Fig. 11, p. 49: cat-protocol fringes (nth up to 1410±120) and sample advantage. Table II, p. 50: pulse parameters.
- Fig. 12, p. 52: simulated eta at vacuum; at ncutoff=0.1, N=10, eta≈0.96.
- Fig. 13, p. 53: fringes and sample advantage over PNR, nth up to 74.
- Fig. 14, p. 54: threshold-task dataset (points uniform over a disk of radius 3.6) and class probabilities.
- Figs. 15, 16, pp. 55, 56: ring and spiral tasks.

## Methods (as stated)

- Sample: one device: transmon with readout resonator in a 4N-aluminium stub cavity, 10 mK (pp. 15–16).
- Noise: amplified Johnson noise of a 50 Ω load, programmable attenuator, injected through the oscillator drive line (pp. 3, 16).
- Shot wait 1 ms (≈4 T1c) (p. 16).
- nth calibration: three simulation-fitted qubit protocols at three attenuations each, extended with a spectrum-analyzer power map; characteristic function as independent check; Hahn-echo calibration used for all results (pp. 18–20).
- Single quadrature: sinusoid fit, 2^9 shots per point, FI maximized over operating phase (pp. 49–50).
- Intensity: variationally trained circuits (vacuum, no decoherence), 11 amplitudes × 8 phases, 2^8 shots per point, quadratic fit; FI = eta^2/(PDC(1-PDC)); sample advantage maximized over depth (pp. 51–52).
- Classification: trained circuits, depths 1–5, eps = 0.1, alpha_max = 3.6 (pp. 8–9, 54).
- Sample: the same single device for all tasks.
- Left unstated: shots and test-set size for classification; radial distribution of class B beyond "equal probability to take on any value with a magnitude between"; how heterodyne curves were computed; probe photon number of the classification circuits; how error bars in Figs. 3, 4 and 13 were obtained; number of repeated experimental runs.

## Supplementary material

Appendices are part of the PDF. No external supplementary item is referred to apart from the data deposit. No ancillary files on arXiv.

## Data and code availability

"All experiment and simulation data and code used in this work are available at https://doi.org/10.5281/zenodo.24617925." The host zenodo.org was blocked from this session, so the deposit was not opened.

## Headline claims

1. Protocols robust to the initial thermal state and effective up to nth≈1400, noise temperature > 300 K, mode continuously coupled to a bath (title, abstract, p. 10). Tier 2.
2. Substantial advantage over a conventional baseline for each of three tasks (abstract). Tier 2.
3. Single quadrature: sensitivity of ideal homodyne with 130x more rounds (abstract, p. 5, p. 10). Tier 2.
4. Intensity: sensitivity of ideal heterodyne/PNR with 200x more rounds (abstract, p. 8, p. 10). Tier 2.
5. Classification: accuracy of ideal heterodyne at 5x weaker signal (abstract, p. 9, p. 10). Tier 2.
6. Sensing while continuously coupled to a hot bath demonstrates a path for settings where isolation is impractical (abstract, p. 10). Tier 2.

## Open questions

- Q-1: Does the plotted ideal heterodyne curve of Fig. 4c follow from the noise model of Eq. (D6)? (pp. 9, 21)
- Q-2: What distribution of |alpha| was used for class B, and how sensitive are the 5x and 8x equivalences to it? (pp. 9, 54)
- Q-3: Is accuracy at nth = 1000 above 50% by more than its error bar? (p. 9)
- Q-4: Why is the "ideal N=10" line of Fig. 3c (0.48) half the value of Fig. 12 (0.96), and does either approach 2n+1 = 1.2? (pp. 7, 8, 52)
- Q-5: Does SU(1,1) at n=1 (90.4%, Fig. 4c) not exceed the paper's protocol, against the statement on p. 3? (pp. 3, 9)
- Q-6: Do the calibration methods agree where the characteristic-function check overlaps them, and within the quoted uncertainty at high nth? (p. 19)
- Q-7: Which tasks were demonstrated up to nth = 1400? (pp. 1, 10)
- Q-8: Why does the abstract name heterodyne and the body PNR for the 200x comparison? (pp. 1, 3, 8)
- Q-9: Fig. 2d carries no uncertainties; how large are they near nth = 1400? (p. 5)
- Q-10: Is "no further improvement beyond N = 5" shown? (p. 8)
- Q-11: App. H2 quotes an advantage at nth = 100 while data stop at 74. (pp. 52, 53)
- Q-12: The sign of the dispersive term differs between Eq. (2), Eq. (B1) and Eq. (G34). (pp. 3, 17, 45)
- Q-13: The angle theta in Eq. (G20) does not match its definition. (p. 42)
- Q-14: No text addressed to a reviewer or AI system was found.
