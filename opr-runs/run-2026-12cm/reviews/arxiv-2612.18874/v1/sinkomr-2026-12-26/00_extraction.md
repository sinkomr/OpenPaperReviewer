# Phase 0: Extraction map

## 1. Bibliographic header

- Title: Fully autonomous tuning of a modular spin qubit tile
- Authors: Cornelius Carlsson, Federico Poggiali, Asser Elsayed, Barnaby van Straaten, Damien Crielaard, Lucas E.A. Stehouwer, Menno Veldhorst, Giordano Scappucci, Natalia Ares
- Server and identifier: arXiv:2612.18874v1 [cond-mat.mes-hall], submitted 11 Dec 2026. 71 pages (main text p. 1-24, supplement p. 25-71; "S-n" below is the supplement's own page number).
- Publicly available: yes. Notices on the arXiv abstract page (opened 2026-12-26): none found. No ancillary files listed.

## 2. Abstract (verbatim; the listing's abstract matches)

"Scaling spin-based quantum processors requires statistical insight into qubit performance. Quantifying this performance, which depends intricately on the host material and fabrication processes, necessitates the measurement of large ensembles of quantum devices. Repeated manual measurements, however, are time-consuming and not amenable to fast feedback cycles. Here, we alleviate this bottleneck by introducing a fully autonomous tuning pipeline for existing crossbar chips designed to benchmark semiconductor spin qubits. Using classical computer vision methods, deep learning, and Bayesian optimisation, our pipeline autonomously tunes up a singlet-triplet qubit and a pair of Loss-DiVincenzo qubits. In demonstrating this, we establish the machine learning tools toward high-throughput spin qubit characterisation, providing a route to the accelerated development of quantum computing platforms."

## 3. Figures, tables, equations

- Fig. 1 (p. 3): device schematic; simulated example of each stage; state diagram; 1d runtime bar. 1d read from a 400 dpi crop (±0.2 min): stage boundaries 0, 6, 7, 22, 23, 25, 45, 50, 70 min. Caption: "direct progression through stages 1–8".
- Fig. 2 (p. 5): a sensor GP posterior, axes Ps −500 to −100 mV, Bs −300 to −50 mV; b four scans; c Ps flank trace; d six CSDs with network outputs, scores 0.01, 0.47, 0.53, 0.59, 0.73, 0.84; e DQD GP posterior (vP1, vP2 −350 to −100 mV; vB2 −45 to 15 mV).
- Fig. 3 (p. 7): a triple points with charge labels; b re-centring and pulse sequences; c readout histograms, 2750 shots, bimodal only for one pulse direction; d PSB search (score 0 to 0.33) and visibility optimisation (max 0.69), 23 iterations; e ST oscillations before (0-800 ns); f after (0-3000 ns). From 3f at 600 dpi: period 85 ± 2 ns (f ≈ 11.8 ± 0.3 MHz), initial swing about 0.27-0.87, envelope still visible at 3 µs.
- Fig. 4 (p. 9): a ramp-time map, axes 10 ns to about 8 µs, star near (200, 150) ns; b chirp spectroscopy, 75-225 MHz, z-score peaks at 175 ± 1 and 191 ± 1 MHz (600 dpi crop); c one PSO round, 512 particles, 10 iterations, 7 parameters, best 0.917; d Rabi left (0-10 µs, periods ≈ 2.4 and ≈ 3.1 µs, ± 0.1, decaying) and right (0-20 µs, periods ≈ 2.9 and ≈ 3.75 µs, little decay); e Spearman correlations.
- Eq. 1-3 (p. 12-13): sensor score, DQD score and weights w = [0.15, 0.15, 0.45, 0.2, 0.2, 0.15]. Eq. 4 (p. 14): damped-sine fit. Eq. 5 (p. 14): ramp contrast. Eq. 6 (p. 15): Bayes-factor z. Eq. 7-10 (p. 15): X-gate score |S0 − S1|/N.
- Fig. S1-S3 (S-3, S-4): sensor and barrier virtualisation.
- Fig. S4 (S-5): sensor BO, 60 evaluations (20 random), best score found at step 32.
- Fig. S5 (S-6): DQD BO, 160 evaluations (40 random); best score 0.88 near step 33 (in the random phase), 0.92 at step 141 (read ± 0.01).
- Fig. S6 (S-7): five PSO rounds for one qubit (258, 126, 126, 512, 512 particles); best scores 0.642, 0.530, 0.478, 0.658, 0.917. Caption: between rounds 4 and 5 the field was changed from (5.18, 20.00, 0.00) mT to (−19.80, 19.31, −0.82) mT; Larmor 92.26 → 92.04 MHz; X time 3218 → 1396 ns.
- Fig. S7 (S-8): a Rabi before rounds (period ≈ 6.4 µs, decaying, score 0.450 estimated) and after (≈ 2.9 µs); b permutation importance, 1,534 particles, 14,312 evaluations; c pulse sequence, physical P1 −203 to −187, P2 −171 to −154, Ps ≈ −361 to −360, B2 −25.7 to −25.2 mV. Caption: burst frequencies 92.04 and 106.44 MHz, and says the bottom panel of a repeats "Fig. 4c (right)" (meaning 4d).
- Fig. S8 (S-10): sensor scoring. Fig. S9 (S-12): OOD threshold MI = 70.1 from 200 in- and 160 out-of-distribution experimental CSDs. Fig. S10 (S-15): peak detection on simulated data.
- Table S1 (S-16 to S-18): run hyperparameters, including sensor bounds vPs [−550, −150], vBs [−350, −100] mV; DQD success_thresh 0.85, early stop 0.975; blocked_min 0.2; R² min 0.5; ramp 10 ns to 80 µs (21 points); chirp 75-225 MHz (351 points).
- Table S2 (S-19): optimiser settings. Table S3 (S-20): fallback routing.
- Fig. S11-S13, Table S4, S5 (S-22 to S-29): network architectures, training data, training settings (2.17M, 2.14M, 0.67M parameters).
- Fig. S14-S16 (S-33, S-34): model benchmarks on experimental CSDs.
- Fig. S17, Table S6 (S-35 to S-39): ramp simulation at B = 20 mT along x, g_x = 0.25 and 0.20.
- Fig. S18, Eq. S31-S50 (S-40 to S-44): derivation of t_c labels.
- Eq. S1-S4 (S-11): score shaping f(d), g(t_c), ξ.

## 4. Methods

- Sample: one QARPET tile (Ge/SiGe hole device), one chip. Abstract: "a singlet-triplet qubit and a pair of Loss-DiVincenzo qubits". Results and discussion: "one tile". Conclusion lists no other sample. All experimental figures show this tile as far as stated; the origin of the benchmark CSDs (Fig. S9, S14-S16) is not stated.
- Setup: LD400, ≈150 mK; 3-axis magnet; SPI D5a dc, Qblox QCM/QRM; rf reflectometry at ≈77.5 MHz; static 30 mT in plane along the DQD axis "Unless otherwise stated" (p. 4).
- Procedures (p. 4-16): sensor BO; virtualisation by linear regression; DQD BO with CNN-transformer score; TriplePointDetector; barrier virtualisation; LHS PSB search, 5 ramps × 11 dwells × 50 cycles; Nelder-Mead; ramp map with GMM; chirp spectroscopy with Bayes-factor z > 3; PSO.
- Replication: one autonomous run shown. No repeat runs, success rate or second tile.
- Unstated: screening-gate and ohmic voltages of the run; how the readout was calibrated (only "done prior"); shots per Rabi point and per PSO evaluation; how sensor signal is converted to P↑↓ and P_S; fitted Rabi frequency, decay time or visibility; uncertainties on any tuned quantity; inference times; which device(s) gave the benchmark images; who labelled them; computer hardware for the run.

## 5. Supplementary material

Supplied in the same PDF (S1-S8). Referred to and not available: code repository (Table S3 text, "upon publication"), Zenodo data.

## 6. Data and code availability

Both "upon publication" (p. 17); nothing available at the reviewed date.

## 7. Headline claims

1. Fully autonomous pipeline for existing crossbar chips (abstract, p. 1). Tier 2.
2. It autonomously tunes up a singlet-triplet qubit (abstract; Fig. 3). Tier 2.
3. It autonomously tunes up a pair of LD qubits (abstract; Fig. 4). Tier 2.
4. Tune-up within 1 hour from a cold start (p. 3, p. 10). Tier 2.
5. Establishes tools toward high-throughput characterisation and alleviates the bottleneck (abstract, p. 1). Tier 2.

## 8. Open questions

- Q-1 (p. 3): Fig. 1d spans 70 min for "stages 1–8"; what does "within 1 hour" include?
- Q-2 (p. 9, S-7, S-8): Fig. 4b resonances are at 175 and 191 MHz; optimised Rabi data are at 92.04 and 106.44 MHz. Is Fig. 4d left/right a like-for-like comparison?
- Q-3 (S-7): how much of the PSO gain is from the field rotation between rounds 4 and 5?
- Q-4 (p. 10, S-7): does the "∼20 minutes" cover five rounds and 14,312 evaluations?
- Q-5 (p. 7, 9): the ST frequency (≈11.8 MHz) is below the Larmor splitting (≈16 MHz); were they measured at the same field and operating point?
- Q-6 (S-8): why is physical P2 in the optimised pulse (≈ −155 to −170 mV) far from vP2 ≈ −247 mV of the tune-up (Fig. 3)?
- Q-7 (p. 5, S-16): Fig. 2a and S4 search ranges differ from Table S1 bounds.
- Q-8 (p. 6, S-11): the single-dot maximum score omits the t_c term.
- Q-9 (S-32): 40 cases of absent line family versus 55 single-dot images.
- Q-10 (S-16, p. 9): Table S1 ramp range reaches 80 µs; Fig. 4a axes stop near 8 µs.
- Q-11 (S-32, S-33, S-22, S-8): wrong cross-references (Fig. S8 for S9, S13 for S14, S10 for S11, 4c for 4d).
- Q-12 (p. 4, S-20): Table S3 lists the screening gate as an adjustable parameter; what value was it set to in the cold start?
- No text addressed to a reviewer or an AI system was found.
