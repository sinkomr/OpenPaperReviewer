# Phase 0: extraction

## 1. Bibliographic header

- Title: Multi-stage Quantum Amplifier Readout Chain
- Authors as printed: L. Howe, A. Giachero, M. Vissers, C. Shiu, S. Duff, J. Austermann, J. Hubmayr, J. Ullom
- arXiv:2607.07614v2 (quant-ph), 11 Nov 2026 (dated November 13, 2026 on the PDF). Public: yes.
- Notices: none on the arXiv abstract page (https://arxiv.org/abs/2607.07614v2). No ancillary files listed.

## 2. Abstract (arXiv listing; same wording as the PDF)

Multi-stage cryogenic readout chains with a wide bandwidth and added noise within a few quanta of the quantum limit are frequently constructed using traveling-wave parametric amplifiers (TWPAs) as the first stage, and a semiconductor amplifier as the second stage. Unfortunately, for highly-scaled superconducting detector arrays, or quantum information systems, and space-based observatories, the power dissipation of the semiconductor amplifier becomes problematic from the perspective of available cryogenic cooling power near 3 K. Here we demonstrate a readout chain based on a two-stage kinetic inductance TWPA (KTWPA). This quantum-amplifier-based-readout-chain (QARC) provides sufficient gain that a cryogenic semiconductor follow-on amplifier can be eliminated without degradation of the system noise. Due to the ultra-low dissipation of KTWPAs and their higher output-power-to-total-power ratio, the QARC dissipates approximately three orders of magnitude less power than readout chains containing semiconductor amplifiers while adding noise of less than 2 quanta over a 1 GHz bandwidth. In addition, by leveraging the high power handling of kinetic inductance technology, the QARC maintains an input compression point of -93 dBm, which exceeds that of many contemporary Josephson-junction-based parametric amplifiers.

## 3. Figures, tables, equations

- Fig. 1 (p. 2): simplified schematic. KTWPAs at 0.05 K; HEMT (semi-QARC) or double isolator (QARC) at 4.5 K; SNTJ at input.
- Eq. (1) (p. 3): beta = OP1/(Pdiss+OP1). Eqs. (2)-(5): KTWPA principle.
- Fig. 2 (p. 4): VNA true gain and compression. (a) semi-QARC tuning: chain gain about 18-23 dB from 5 to 8 GHz; KTWPA1 about 7-9 dB (±1.5 dB) at 6-7 GHz. (b) QARC tuning: chain gain about 40 dB (ripple 8-10 dB), 5-7 GHz. (c) at 6.5 GHz IP1 = -93 dBm (chain), -76 dBm (KTWPA1, gain about 22-23 dB), -75 dBm (KTWPA2, about 18 dB); chain gain 40 dB at low power.
- Eqs. (6)-(12) (pp. 4-5): noise model; Eq. (12) keeps the idler term G_I/G N_1,in.
- Eqs. (13)-(17) (pp. 5): SNTJ noise; Eq. (16) N_chain,out = G_sys N_SNTJ; Eq. (17) N_in = eta N_SNTJ + (1-eta) N_Tf, eta = 0.8.
- Fig. 3 (p. 6): SNTJ noise sweeps. (a) N_sys,ex; (b) QARC uncertainty, about 0.1-0.2 quanta mid-band; (c) G_sys.
  Read from panel (a) at 600 dpi (median of trace pixels; about ±0.2 quanta): semi-QARC 1.2 at 5.5, 2.2-2.3 at 6.5-7.0, 0.75 at 8.4 GHz; QARC 7.5 at 5.1, about 3 at 5.9, 0.9-1.0 at 6.3-7.3, 2.4 at 7.7, 5.9 at 8.5 GHz.
- Fig. 4 (p. 7): MR noise source. (a) N_out vs bias at 7 GHz (caption; the text says 6 GHz): fit curve 39.9 Gquanta at 0, 41.7 at ±0.5, 46.8 at ±1, 54 at ±1.5, 62.8 at ±2 mV (±0.3). (b) N_out/G_sys vs N_in: data from N_in = 10.5 to 16.2; fit line slope 1.34, intercept 1.00. (c) semi-QARC N_sys,ex: MR about 1.1-1.2 at 6.5-7.5 GHz, SNTJ about 2.1-2.2. (d) MR uncertainty about 0.25-0.4 mid-band. (e) G_sys.
- Eqs. (18)-(20) (p. 8): hot-electron noise and high-bias limit.
- Fig. 5 (p. 10): full schematic. Pump lines: 20 dB attenuator at 4.45 K, then the -20 dB port of a directional coupler at 0.05 K. Each KTWPA bias line: 1 kOhm at 293 K and 1 kOhm at 4.45 K on both leads.
- Fig. 6 (p. 11): coupler about -0.36 dB, bias tee -0.15 to -0.33 dB, reference-cable discrepancy +0.05 to +0.2 dB.
- Eqs. (B1)-(B7) (pp. 9-11): two-stage fit and uncertainty.

## 4. Methods

- Devices: two nominally identical NbTiN KTWPAs (refs 7, 40, 41); one SNTJ (41.8 Ohm); one Cu diffusive nanowire "MR" (25 nm x 100 nm x 3 um, 41.2 Ohm). Samples are named the same way throughout.
- Cooldowns: semi-QARC and QARC separately (p. 3); SNTJ and MR semi-QARC "two sequential cooldowns" (p. 8).
- Tunings: semi-QARC maximizes gain-bandwidth product; QARC maximizes gain; the MR run uses the QARC-like tuning.
- Acquisition: 10 Hz triangle SNTJ bias; spectrum analyzer zero span, 8 MHz resolution bandwidth.
- Analysis (App. B): stage 1 fit Y = G_sys N(V, T0, V0); stage 2 fit Y/G_sys = a N_in + N_sys,ex on V >= 1.0 mV; N_in = eta N + (1-eta)/2 with "eta_1 = 0.7"; HAC covariance, block bootstrap, 0.1 dB transmission uncertainty.
- Unstated: pump frequencies and pump powers as used; dc bias currents as used (0.5 mA is given as an estimate); fitted T0 of SNTJ and MR; how the SNTJ noise at the idler port enters the fit; sideband/idler frequency; number of repeated sweeps or cooldowns behind each curve.

## 5. Supplementary material

None referred to beyond Appendices A and B, which are in the PDF.

## 6. Data and code availability

No statement.

## 7. Headline claims

| # | Claim (location) | Tier |
|---|---|---|
| 1 | QARC dissipates about three orders of magnitude less power (Abstract) | 2 |
| 2 | Higher output-power-to-total-power ratio (Abstract; Sec. I) | 2 |
| 3 | No degradation of system noise on removing the HEMT (Abstract) | 2 |
| 4 | Added noise below 2 quanta over 1 GHz (Abstract) | 2 |
| 5 | Input compression -93 dBm (Abstract) | 1 |
| 6 | Exceeds many Josephson parametric amplifiers (Abstract) | 1 |
| 7 | nQL performance without semiconductor follow-on inside the cryostat (Conclusion) | 2 |
| 8 | Cooling burden reduced by orders of magnitude; scalability (Conclusion) | 2 |

## 8. Open questions

- Q-1 (p. 2): With 20 dB at 4 K and a 20 dB coupler, what power enters the 4 K attenuator for -40 dBm at the KTWPA?
- Q-2 (p. 10): Do the 1 kOhm resistors at 4.45 K carry the KTWPA bias current?
- Q-3 (pp. 5, 9, 10): Is eta 0.8, 0.7 or -0.7 dB (0.85)?
- Q-4 (p. 9): Eq. (B1) has no amplifier-noise term; what was fitted?
- Q-5 (p. 9): How is the SNTJ noise at the idler port treated?
- Q-6 (p. 7): What T0 does the fit in Fig. 4(a) use?
- Q-7 (pp. 6, 8): Excess noise is given as 0.8 ± 0.7 (p. 6) and about 1.3 quanta (p. 8) for the same limit; which holds?
- Q-8 (p. 8): "below 2 quanta" (Conclusion) or "below 5 quanta" (Sec. III.C)?
- Q-9 (pp. 7, 8): Fig. 4(a) at 6 or 7 GHz; Fig. 4(d,e) QARC (text) or semi-QARC (caption)?
