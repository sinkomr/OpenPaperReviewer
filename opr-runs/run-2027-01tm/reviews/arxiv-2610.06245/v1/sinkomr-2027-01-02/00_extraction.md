# Phase 0: Extraction

## 1. Bibliographic header

- Title: Probing Quantum Anomalous Hall Transport Under Microwave Irradiation Using a Topological Circulator
- Authors (as printed): Athul Ashok, Frank Jin, Nick Du, Luis A. Martinez, Jenny Zhou, Sean O'Kelley, Zachary J.-R. Espley, Gang Qiu, Kang L. Wang, Dong-Xia Qu
- Venue: arXiv preprint (quant-ph, cond-mat.mtrl-sci). Identifier arXiv:2610.06245v1, submitted 5 Oct 2026 (paper dated 4 Oct 2026). Publicly available.
- Landing page https://arxiv.org/abs/2610.06245v1, opened in this run: one version listed; no correction, withdrawal or other notice seen; no ancillary files.

## 2. Abstract (verbatim from the paper; the listing's abstract reads the same)

"Edge magnetoplasmons (EMPs) provide a platform for probing chiral charge dynamics and nonreciprocal microwave transport in topological quantum materials. However, detecting small perturbations to EMP propagation remains challenging because their signatures in conventional microwave scattering measurements can be weak. Here, we investigate microwave-photon-induced perturbations of EMP transport using a quantum anomalous Hall topological circulator. Pump–probe measurements reveal a strongly frequency-selective response: while microwave irradiation substantially modifies the EMP transmission at several pump frequencies, the transmission remains nearly unchanged at selected frequencies, including 4 and 7 GHz. We further exploit the non-Hermitian mode hybridization of the coupled EMP–resonator system to probe the response near an exceptional point (EP). The pump-induced change in transmission magnitude near the EP is approximately twice that observed away from the EP, demonstrating an enhanced microwave response to perturbations. These results reveal the interplay among chiral EMP transport, microwave-photon-induced perturbations, and non-Hermitian dynamics, and demonstrate the potential of topological circulators as a promising platform for enhanced microwave spectroscopy and sensing."

## 3. Figures, tables, equations

- Fig. 1 (p. 1): pump–probe wiring. CW pump from "Keysight N5182B MXG" into P1; QICK DAC probe through RCDAT into P2; P3 to LNA and ADC.
- Fig. 2 (p. 2): |S31|, |S32| and their difference vs frequency (0.4–0.8 GHz) and "input power" (about −80 to −58 dBm); line cuts at −68 dBm. Caption writes |S32|−|S31| for panel (c); panel titles and text write |S31|−|S32|. Line-cut contrast peak about 55 dB near 0.645 GHz; second feature about 25 dB near 0.55 GHz.
- Eq. 1 (p. 2): EMP dispersion, cited to Ref. 19.
- Fig. 3 (p. 3): |S31|−|S32| map with extracted branches and Eq. 2 fit; minimum splitting about 80 MHz near −82 dBm.
- Eq. 2 (p. 3): f±(P) = f0 + β(P−P0) ± ½ sqrt([α(P−P0)]² + (2gf)²). Fit gf = 39.66 ± 1.18 MHz.
- Fig. 4 (p. 4): |S32| vs probe frequency 500–700 MHz, pump 1–9 GHz in 1 GHz steps, pump −80 to −15 dBm; lines at 551.5 and 642.3 MHz.
- Fig. 5 (p. 5): |S32| at 551.5 MHz (solid) and 642.3 MHz (dashed, offset −6 dB) vs pump power. Read from the embedded raster (1010 ppi), reading uncertainty about ±0.3 dB for smooth traces:
  - 551.5 MHz: about −20 dB at low power; at −15 dBm: 1 GHz −8.4, 2 −9.1, 3 −10.2, 5 −8.7, 6 −11.5, 8 −9.4, 9 −5.6; 4 and 7 GHz stay within about 0.5 dB of −20.
  - 642.3 MHz (plotted values, add 6 dB): low power scattered between about −44 and −58; at −15 dBm: 1 GHz −22.3, 2 −23.1, 3 −24.3, 5 −22.5, 6 −25.8, 8 −23.4, 9 about −20; 4 GHz about −47.5, 7 GHz about −57 (falls from about −48 over the last three powers).
- Fig. S1 (p. 8): branches and splitting at 58 mK; gf = 30.92 ± 1.11 MHz.
- Eqs. S1–S6 (pp. 7–8): coupled-mode matrix, eigenvalues (losses dropped in S2), fit form, strong-coupling criterion, cooperativity.
- Table I (p. 8): linewidths and thresholds for QLC = 24, QEMP = 13 (threshold 14.8–17.8 MHz at 500–600 MHz). Text: C ≈ 6 at 550 MHz.
- Fig. S2 (p. 9): same at 260 mK; gf = 21.43 ± 0.10 MHz.
- Fig. S3 (p. 10): |S32| spectra at pump 3.5, 4.0, 4.5, 6.5, 7.0, 7.5, 9.0, 9.5, 10.0 GHz. The 642.3 MHz notch first deepens and then fills as pump power rises: deepest near −55 dBm (9–10 GHz), about −60/−55 dBm (3.5 GHz), −40 (6.5), −30 (7.5), −20 (4.5), −15 (7.0, about −49 dB); 4.0 GHz shows no trend.

## 4. Methods

- Sample: one device (p. 2): 100 µm-radius six-quintuple-layer Cr0.12(Bi0.26Sb0.62)2Te3 disk on GaAs(111)B, three lumped LC resonators (L = 180 nH), "same three-port QAH circulator architecture reported previously in Ref.5". All figures show this device type; no second device is mentioned.
- Fabrication (p. 7): MBE, photolithography, CF4/Ar RIE, Ti/Au 10/100 nm.
- Cryogenics (p. 7): Bluefors BF-LD400; input attenuation 20+10+10 dB; 15 dB isolation and 40 dB HEMT on output; sample attached to the mixing-chamber flange and facing the still stage, circulator at about 50 mK, mixing chamber below 10 mK. Main text (p. 3): "mixing chamber stage (∼ 50–300 mK)".
- Instruments: VNA (static spectra); RFSoC ZCU111 with QICK (probe, up to 1 GHz); RCDAT attenuator; ZX60 amplifier; Keysight N5182B for pump, 1–10 GHz stated.
- Procedure: CW pump on P1, 2.2 µs probe pulse on P2, detect at P3 (pp. 3–4). Temperature "maintained at a constant value while the pump power is swept" (p. 4).
- Data reduction: branch extraction (method not given); "change in |S32| expressed in dB … relative to its low-power value" (p. 5).
- Left unstated: probe power in the pump–probe runs; reference plane of "input power" and "pump power"; pump line attenuation and transmission vs frequency; whether the −80 to −15 dBm is the generator setting; averaging, number of repeats, noise; S-parameter calibration; temperature reading during the pump sweep; how QEMP and QLC were obtained; how branch frequencies were extracted; QAH characterisation (transport) of this device.

## 5. Supplementary material

Supplied in the same PDF (Sections I–IV, Figs. S1–S3, Table I). No other item is referred to.

## 6. Data and code availability

None stated.

## 7. Headline claims

1. Microwave irradiation substantially modifies EMP transmission at several pump frequencies (abstract; Sec. IV). Tier 2.
2. The transmission remains nearly unchanged at selected frequencies including 4 and 7 GHz (abstract; Sec. IV; Conclusion). Tier 2.
3. The response is a frequency-selective coupling of the applied field to the QAH device and its electromagnetic environment, not a frequency-monotonic heating effect (Sec. IV). Tier 2.
4. The 642.3 MHz response is near an exceptional point and 551.5 MHz is away from it (Sec. III, IV). Tier 3.
5. The pump-induced change near the EP is about twice that away from it (abstract; Sec. IV; Conclusion). Tier 2.
6. This demonstrates an EP-enhanced microwave response to perturbations (abstract; Sec. IV). Tier 3.
7. Strong nonreciprocal transmission (contrast above 50 dB) (Sec. III; Conclusion). Tier 2.
8. Avoided crossing shows strong LC–EMP coupling, gf = 39.66 MHz (Sec. III; Supp. II). Tier 2.

## 8. Open questions

- Q-1 (p. 5): Does the factor of two at 642.3 MHz survive when the change is expressed in linear amplitude or power, or relative to the noise?
- Q-2 (p. 3): What shows that any operating point is near an EP, given a fitted minimum splitting of about 80 MHz?
- Q-3 (pp. 3–4): Is the pump power at the device known as a function of pump frequency?
- Q-4 (p. 1): Can a Keysight N5182B produce 7–10 GHz?
- Q-5 (p. 4): What probe power was used in the pump–probe runs, given that mode frequencies depend on input power?
- Q-6 (p. 5): Are 4 and 7 GHz insensitive, or only pumped less strongly (the notch at 642.3 MHz moves at the highest powers at 7 GHz)?
- Q-7 (p. 2): Is Ref. 19 (Hatano–Nelson) the right source for the EMP dispersion, Eq. 1?
- Q-8 (p. 9): Is a change of gf from 39.66 to 30.92 MHz between about 50 and 58 mK reproducible?
- Q-9 (p. 2): Which sign convention does Fig. 2(c) use?
- Q-10 (p. 4): Does Ref. 24 support the statement it is cited for?
- Q-11 (p. 7): Where is the sample mounted and at what temperature were the pump–probe data taken?
- Q-12 (p. 5): What does Ref. 18 report on the frequency dependence of breakdown, including the role of line transmission?
