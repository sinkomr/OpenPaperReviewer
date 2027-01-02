# 00 Extraction

## 1. Bibliographic header

- Title: Neural-network-assisted photon-number-resolving detection of nanosecond optical pulses
- Authors (as printed): Donghwa Lee, Feiyang Yue, Axel Bogdan Bregnsbo, Zheng-Hao Liu, Jonas S. Neergaard-Nielsen, Ulrik L. Andersen
- Server and identifier: arXiv:2612.15220v1 [quant-ph], submitted 9 December 2026 (PDF dated December 10, 2026); 13 pages
- Public: yes. Landing page https://arxiv.org/abs/2612.15220v1: no correction, concern or withdrawal notice seen; no ancillary files listed.

## 2. Abstract (arXiv listing; matches the PDF)

"Photon-number-resolving (PNR) detection plays a central role in optical quantum information processing. By combining the responses of multiple pixels into a single electrical output, parallel superconducting nanowire single-photon detectors (P-SNSPDs) offer a scalable approach to spatially multiplexed PNR detection. However, for optical pulses longer than a pixel's electrical response, conventional peak-amplitude readout cannot reliably resolve photon number. Here, we demonstrate neural-network-based photon-number readout from full waveforms recorded with a 28-pixel P-SNSPD in response to 15 ns optical pulses. The one-dimensional convolutional network is trained on synthetic waveforms generated from experimentally characterized detector responses and noise. To quantify the role of neural-network readout, we introduce a stochastic map from the number of responding pixels to the reported photon-number outcome. By reconstructing the operational POVM for each readout method using coherent-state detector tomography, we show that neural-network readout increases the mean fidelity to the nominal detector response from 81.9% to 93.5% compared with peak-amplitude readout."

## 3. Figures, tables, equations

- Fig. 1 (p.2): concept; short pulse gives separated amplitude levels, long pulse does not.
- Eqs. (1)-(10) (pp.2-3): photon to click matrix C(N, eta).
- Eqs. (11)-(17) (p.3): waveform model, x = sum of c copies of h(t - tau_j) times A_j (uniform 0.9-1.1) plus AR(7) noise; tau_j drawn from I(t).
- Fig. 2 (p.4): (a) one-click h(t), dip about -7.4 (read +/-0.2), and I(t), full width at half maximum about 9 ns (read +/-1 ns); (b) 1000 one-click traces, trough about -5.5 to -8.5 (+/-0.5); (c)-(e) synthetic c = 2, 3, 4.
- Eqs. (18)-(27) (pp.4-6): CNN decision rule; POVM; Pi = T C.
- Fig. 3 (p.5): setup.
- Table I (p.6): synthetic recall 1.000, 1.000, 0.999, 0.998, 0.992, 0.978, 0.940, 0.909, 0.931 for c = 0..8; macro average 0.972.
- Fig. 4 (p.6): nominal Pi (N=28, eta=0.90) and QDT Pi for (SP,th), (LP,th), (LP,NN), n = 0..15; no colour bar.
- Text p.6: mean fidelity over n = 0..7: 95.1 % (SP,th), 81.9 % (LP,th), 93.5 % (LP,NN).
- Eq. (28) (p.7): T_eff = argmin ||T C_ref - Pi_fit||_F over n = 0..29.
- Fig. 5 (p.7): T_eff maps and diagonals with 95 % bootstrap intervals (1000 reconstructions). Text p.8: means over c = 0..7: 0.726 (SP), 0.533 (LP th), 0.806 (NN); T11 = 1, 0.918 (SP), 0.924 (NN); T33 = 0.930, 0.620, 0.713; T66 = 0.608 (NN), 0.105 (LP th).
- Fig. A1 (p.10): AIC/BIC (BIC minimum at order 3, AIC at 7); autocorrelation, AR(3) and AR(7).
- Fig. A2 (p.11): CNN, 110,505 parameters.
- Fig. A3 (p.12): test accuracy vs dataset size; CNN 90.51 % (10k) to 98.05 % (400k), 97.91 % at 200k; MLP about 71 % (+/-1) at 200k.
- Fig. A4 (p.12): confusion matrices; overall 97.19 % (CNN), 66.85 % (MLP).
- Fig. A5 (p.13): F_m; NN about 0.845, 0.76, 0.672, 0.58, 0.48, 0.38, 0.28, 0.29 (+/-0.01) for m = 0..7; F_2 = 0.325 (LP th), 0.672 (NN), 0.433 (SP); radial Wigner functions.

## 4. Methods

- Detector: 28 parallel nanowires, one output, in an ID281 system (ID Quantique); dead time "approximately 15 ns [27]"; dark counts about 100/s (p.3).
- Source: 1550 nm laser (NKT), intensity modulator, 10 MHz repetition; SP data 100 ps pulses, 10 ns window; LP data 15 ns pulses, 100 ns window.
- Calibration (p.5): 95:5 tap and power meter, calibrated e-VOA, loss -3.44 +/- 0.22 dB excluding e-VOA; check at mu = 0.05: predicted 432 +/- 21 kHz with nominal 90 % efficiency, measured 430 kHz.
- Acquisition: amplified, low-pass filtered, 3.2 GSa/s, 320 samples per 100 ns.
- Synthetic data: 2e5 waveforms, c = 0..8, 80:10:10; noise AR(7), phi = 0.8192, 0.1690, -0.1287, -0.0510, -0.1317, 0.1984, -0.1293, sigma_eps = 0.423 mV, rescaled to 0.781 mV RMS.
- Training (p.10): cross-entropy, Adam, batch 256, weight decay 1e-4, cosine schedule from 5e-3, early stopping.
- QDT: 140 probe intensities, mu about 0-15, 1e5 waveforms each, regularized maximum likelihood, Fock dimension 30.
- Sample list: one detector. No other samples are listed anywhere.
- Left unstated: the peak-amplitude threshold levels and how they were set; the low-pass filter cutoff; baseline correction details; the regularizer and its weight; whether the 140 intensities of SP data were calibrated as for LP; how I(t) was measured; how "15 ns" pulse duration is defined; constraints on T in Eq. (28); the factorization residual; a measured efficiency for this detector; any uncertainty on the fidelities.

## 5. Supplementary material

None referred to beyond Appendices A-C, which are in the PDF.

## 6. Data and code availability

No statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | Peak-amplitude readout cannot reliably resolve photon number for pulses longer than the pixel response | Abstract | 1 |
| 2 | NN photon-number readout of 15 ns pulses from a 28-pixel P-SNSPD demonstrated | Abstract; Conclusion | 2 |
| 3 | Mean fidelity to nominal response rises from 81.9 % to 93.5 % | Abstract; Sec. III.C | 2 |
| 4 | Mean diagonal of effective map rises from 53.3 % to 80.6 % | Introduction; Conclusion | 2 |
| 5 | The NN recovers response-number information lost by peak thresholding | Sec. III.C; Conclusion | 2 |

## 8. Open questions

- Q-1 (p.6-7): How much do the fidelities and T_eff depend on the assumed eta = 0.90?
- Q-2 (p.6): How were the thresholds for (LP,th) chosen?
- Q-3 (p.5): Is Pi compared with the model prediction T_syn C anywhere?
- Q-4 (p.7): What is the factorization residual?
- Q-5 (p.3): Has the linear-superposition waveform model been checked against measured multi-click waveforms?
- Q-6 (p.3, p.8): The dark-count probability is given as 1e-6; which window does this refer to?
- Q-7 (p.10): Does +/-10 % cover the amplitude spread in Fig. 2(b)?
- Q-8 (p.12): Why does the MLP give 66.85 % in Fig. A4 and about 71 % at 200k in Fig. A3?
- Q-9 (p.1): Do refs. [28]-[30] and [13] support the sentences they are cited for?
- Q-10 (p.13): Is F_m independent of an assumed input distribution?
