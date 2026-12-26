# Extraction

## 1. Bibliographic header

- Title: Active isolation of transmon readout with a tunable inductive bridge
- Authors as printed: Chunyang Ding, Chuyao Tong, Paul Varosy, Nikitha Jain, Ziyi Zhao, Eric I. Rosenthal, Konrad W. Lehnert, David I. Schuster
- Venue: arXiv preprint, quant-ph. Identifier: arXiv:2610.27137v1, dated 19 Oct 2026. Publicly available.
- Notices: the arXiv abstract page (https://arxiv.org/abs/2610.27137v1, opened in this run) shows one version and no withdrawal or correction comment. Comments field: "10 pages, 9 figures". No ancillary files listed.

## 2. Abstract (verbatim, from the PDF)

"Scalable superconducting quantum computation requires fast, high-fidelity readout. Currently, this is assisted through cryogenic amplification of the readout signal. In traditional dispersive readout schemes, the amplifiers that are used to provide high signal-to-noise ratio also generate thermal noise that can decohere the qubits, demanding additional ferrite-based isolators to suppress this noise. Here, we integrate a chip-scale microwave switch, the tunable inductive bridge, into the readout chain of a fixed-frequency transmon. Flux-pulsing the switch, such that it transmits only during the readout, did not make a discernable difference to qubit coherence, residual excited-state population, or readout fidelity metrics. By injecting broadband noise that mimics amplifier thermal photons, we show that the switch suppresses the resulting qubit dephasing by more than 30 dB, consistent with its independently measured on-off ratio, establishing it as a potential chip-based integrated replacement for readout-chain isolators."

The listing abstract has the same wording.

## 3. Figures, tables, equations

- **Fig. 1a** (p. 2): wiring. Input line 70 dB; TIB between the package feedline output and a chain of three circulators; noise injected through a directional coupler into the third port of the first circulator, towards the TIB output; HEMT +30 dB.
- **Fig. 1b** (p. 2): transmission against Φu, Φg at fp = 7.142 GHz; transmitting point 0 dB, isolating point about -35 dB (text, p. 2).
- **Fig. 1c** (p. 2): on/off ratio 3-8 GHz, VNA, 0 dBm, 1 kHz RBW. Read at 400 dpi (±1 dB): about 20 dB at 5 GHz, 42 dB peak at 6.17 GHz, about 30 dB at 7.0 GHz, about 24.5-25 dB at 7.14-7.17 GHz (the noise-carrier and resonator frequencies), about 22-28 dB from 7.3 to 8 GHz; below 10 dB under about 3.9 GHz. Text: "20-40 dB" over 5-8 GHz, "25-30 dB" within 200 MHz of fres.
- **Fig. 1d** (p. 2): time traces, probe 7.160 GHz, 700 MHz ADC, 2.6 ns resolution. Pulsed (green) plateau about 1.2 dB below static (blue). Rise read at 1000 dpi: from the steep edge at about 0.433 µs to the flat level at about 0.470 µs (about 35-40 ns, ±5 ns); the static probe pulse's own leading edge takes a similar time. After the Φg pulse ends, the green trace sits at about -31 to -38 dB until the probe ends at 1.2 µs; the isolating trace (orange) is about -40 to -45 dB.
- **Fig. 2a** (p. 3): pulse sequence. **Fig. 2b,c**: echo and T1 decays, pulsed mode, no noise and Pd = +5 dBm.
- **Eq. (1)** (p. 4): n_tot = (κ_res² + χ_qr²)/(κ_r χ_qr²) Γφ, with κ_res = 0.11 MHz, χ_qr = 0.240 MHz.
- **Fig. 3a** (p. 4): n_th against detuning δd; static at -30 dBm and pulsed at +10 dBm nearly coincide; no points between about -10 and +8 MHz; dashed floor at about 1.7e-2.
- **Fig. 3b** (p. 4): n_th and Tφ against Pd at δd = -30 MHz. Read at 500 dpi (marker centres, about ±10%):
  - static: -35 dBm 0.06; -30 0.33; -25 1.8; -20 2.7; -16 9.5; -15 8; -10 16.5; -9 20; -8 27; -7 29; -6 39; -5 42; -4 62; -3 85; -2 125; -1 155; 0 145. Ramsey (×) from -16 dBm.
  - pulsed: -10 0.014; -9 0.026; -8 0.017; -7 0.018; -6 0.039; -5 0.017; -4 0.026; -3 0.038; -2 0.043; -1 0.053; 0 0.055; +5 0.155; +10 0.24.
  - right axis: n_th = 1 lines up with Tφ ≈ 11 µs.
  - annotation "~32 dB" near Pd = -5.5 dBm.
- **Fig. 4** (p. 5): resonator spectroscopy with qubit in g and e (dips at δd ≈ 0 and -0.23 MHz); ge and ef spectroscopy.
- **Fig. 5** (p. 6): g-e Rabi, static and pulsed. Maximum Pe about 0.96 static, 0.82 pulsed (±0.03); first maxima at about 0.26 and 0.15 µs.
- **Fig. 6** (p. 6): single-shot histograms, log counts: |+> (green), ground static (blue), ground pulsed (orange).
- **Fig. 7** (p. 7): e-f Rabi, static and pulsed; thermal-signal points scatter about ±0.3 (right axis) around fits of amplitude about 0.1.
- **Eqs. (C1)-(C3)** (p. 7): excited-state population from Rabi amplitude ratio; F = 94.4%.
- **Fig. 8** (p. 8): noise generation; spectrum at +10 dBm, peaked near fd; band power against LO power, slope 0.99, R² 0.9996.
- **Fig. 9** (p. 8): Ramsey and echo T2, switch transmitting. Read at 400 dpi (±10%), Ramsey/echo in µs: -25 dBm 10.3/8.1; -18 2.2/2.8; -16 1.5/2.2; -12 1.0/1.5; -9 0.57/0.98; -7 0.37/0.52; -5 0.19/0.37.
- **Eqs. (E1)-(E5)** (pp. 8-9): noise floor; minimum Γφ 1.6e-3 MHz, n_th 1.7e-2, T 84 mK.

Values in text (p. 3): readout fidelity 99.07% static, 99.82% pulsed; pe (single shot) 1±3% and 0.5±0.8% (35±21 and 30±10 mK); pe (e-f) 0.18±0.11% and 0.25±0.08% (25.87±2.36 and 27.26±1.47 mK); T1 139±33 and 138±30 µs; T2E 288±88 and 263±40 µs.

## 4. Methods

- Sample: one fixed-frequency transmon of six on a Lincoln Laboratory "standard candle" package; fres 7.1717 GHz, fge 3.393 GHz, fef 3.242 GHz, κres 0.11 MHz, χqr 0.240 MHz (p. 5). The same single qubit carries all qubit data. One TIB device.
- Fridge: Bluefors LD50; µ-metal container, IR filters; three circulators (LNF-DJ4_8 named for the first); 15 mK base, 2.9 K at HEMT.
- Modes: "static" (switch held transmitting) and "pulsed" (isolating except during readout); Φg pulse pads the 10 µs readout pulse by 150 ns each side. The π pulse is calibrated separately per mode.
- Readout: 10 µs at 7.171 GHz; fidelity from overlap of fitted Gaussians.
- Noise: 50 MHz AWG noise mixed with an LO at fd = fres + δd, gated during free evolution; δd = -30 MHz for the power sweep.
- Coherence: echo, replaced by Ramsey when coherence < 10 µs; total delay at least 1.5 times the decay time and never below 10 µs; 1/Tφ = 1/T2E - 1/(2 T1).
- Uncertainty: stated for pe, T1, T2E; no method given for T1/T2E errors; noise floor from T1 spread (p. 9). Monte Carlo of fit bias mentioned, not shown (p. 9).
- Unstated: number of repetitions and of repeated runs for coherence data; how T1 and T2E errors were obtained; which T1 enters Γφ at each noise power; TIB insertion loss; how F = 94.4% was measured and in which mode; flux-drift monitoring; circulator isolation as measured.

## 5. Supplementary material

None referred to; Appendices A-E are in the PDF.

## 6. Data and code

"Available from the corresponding author upon reasonable request." No code statement.

## 7. Headline claims

1. TIB integrated into the readout chain of a fixed-frequency transmon (abstract; tier 1).
2. Pulsing the switch makes no discernible difference to coherence (abstract, conclusion; tier 2).
3. No difference to residual excited-state population (abstract, conclusion; tier 2).
4. No difference to, or no degradation of, readout fidelity (abstract, conclusion; tier 2).
5. Suppresses injected-noise dephasing by more than 30 dB (abstract, conclusion; tier 2).
6. That suppression is consistent with, or matches, the on-off ratio (abstract, conclusion; tier 2).
7. Potential chip-based replacement for isolators and circulators, removing footprint, thermal load and magnetic shielding (abstract, conclusion; tier 2).
8. 25-40 dB on-off ratio across several GHz (conclusion; tier 1).
9. Actuates within about 5 ns (body p. 2, conclusion; tier 2).

## 8. Open questions

- Q-1 (p. 4): are κ and χ in Eq. (1) entered as ordinary rather than angular frequencies? Fig. 3b has n = 1 at Tφ ≈ 11 µs, and (κ²+χ²)/(κχ²) with 0.11 and 0.240 is 11.0.
- Q-2 (p. 4): does the linear relation of Eq. (1) hold at the photon numbers reported (up to about 150)?
- Q-3 (pp. 2, 4): the dephasing-based suppression (32 dB; "∼40dB" in the Fig. 3a caption) exceeds the on-off ratio near fres (about 25 dB read from Fig. 1c; "25–30 dB" in text). How are these consistent?
- Q-4 (p. 4): how many pulsed points in the -10 to 0 dBm window are above the noise floor?
- Q-5 (p. 9): delays of at least 10 µs are used; can coherence times of 0.07-0.7 µs be resolved?
- Q-6 (p. 3): 99.07% against 99.82% fidelity is a fivefold difference in error: is "unchanged" justified, and why is pulsed better?
- Q-7 (p. 6): why is the pulsed-mode Rabi maximum (0.82) below the static one (0.96)?
- Q-8 (p. 2): what shows a 5 ns actuation time?
- Q-9 (pp. 1-5): where is the insertion loss of the TIB, and a comparison with the switch absent?
- Q-10 (p. 8): Fig. 9 Ramsey and echo differ by up to a factor of about two; does that support "same dephasing rates"?
- Q-11 (p. 9): the delay-time bias is called both over- and underestimation, and is asserted to cancel; is that shown?
- Q-12 (p. 4): why are there no points near δd = 0 in Fig. 3a?
- Q-13 (p. 9): references 1 ("G. Quantum") and 34 ("D. S. I") have garbled author names.
- Q-14: no text addressed to a reviewer or AI system was found.
