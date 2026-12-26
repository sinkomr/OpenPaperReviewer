# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Degenerate Parametric Amplification in a Superconducting Millimeter-Wave Nanowire Resonator
- **Authors (as printed):** Mohammad Farhan Rawnak, Debadri Das, Kevin Multani, Amir H. Safavi-Naeini, Emilio Nanni
- **Server / identifier:** arXiv:2612.05234v1 [quant-ph], dated 3 Dec 2026; 16 pages. Publicly available at https://arxiv.org/abs/2612.05234v1
- **Notices:** none seen on the arXiv abstract page (no withdrawal or comment of correction). No ancillary files listed.

## 2. Abstract (verbatim)

"Low-noise parametric amplification at millimeter-wave (mm-wave) frequencies is an important capability for extending superconducting quantum measurements and ultrasensitive detection beyond the conventional microwave regime. Here, we demonstrate a resonant nanowire kinetic-inductance parametric amplifier (NKIPA) operating near 91 GHz at a device temperature of 1.2 K. The amplifier is realized using a lumped-element NbTiN resonator coupled to a WR-10 waveguide through a tapered slotline transition. From the power-dependent resonance shift, we extract a Kerr nonlinearity of K/2π ≈ −2 kHz/photon. Using two pump tones symmetrically placed about the resonator operating frequency, we activate four-wave mixing and obtain phase-insensitive gain approaching 18 dB with an average gain–bandwidth product of 37 MHz. The amplifier exhibits a 1-dB compression power of P1dB ≈ −77 dBm at the device input, with an uncertainty set by the input-line attenuation calibration. In the degenerate configuration, we additionally observe phase-sensitive amplification and deamplification arising from coherent interference between the signal and idler fields. These results establish kinetic-inductance nonlinearity as a practical route to resonant parametric amplification in the W-band and provide a pathway toward low-noise mm-wave amplification for high-frequency superconducting-qubit readout, quantum interconnect via mm-wave, and darkmatter detection."

## 3. Figures, tables, equations

- **Fig. 1 (p. 2):** package CAD, chip, SEM of resonator and nanowire, circuit model, two-pump scheme.
- **Fig. 2a (p. 3):** |S21| at −91, −80, −67, −63, −61 dBm, offset 25 dB; fits to Eq. (3). Dip positions read: 91.213, 91.210, 91.197, 91.168, 91.153 GHz (±0.001); jump in the −61 dBm trace.
- **Fig. 2b (p. 3):** Δf_r vs photon number, 200–2850; line from 0 to about −2.67 MHz (slope ≈ −1.0 kHz/photon).
- **Fig. 3a (p. 5):** gain spectra, five pump settings, P_tot −55.15 to −54.87 dBm; highest data ≈ 17.1 ± 0.2 dB.
- **Fig. 3b (p. 5):** normalized gain vs time, 0–135 s. Maxima ≈ +6.5 dB; lowest point ≈ −25.3 dB (one, at 62.5 s), other dips bottom out in samples at about −9 to −19.5 dB; fitted curve minima −23.7 dB. Fitted-curve minima near 0.9, 20.8, 39.2, 62.9, 81.3, 104.8, 122.9 s (±0.3 s).
- **Fig. 3c (p. 5):** gain vs signal power; ≈17.7 dB at low power, 16.7 dB near −76.8 dBm, 16.3 dB at −75.2 dBm.
- **Fig. 4a (p. 6):** spectrum traces, RBW 300 Hz; pump-off floor ≈ −91.5 dBm after a +17 dB shift, pump-on floor ≈ −108 dBm (±1 dB); both peaks ≈ −71 dBm.
- **Fig. 4b (p. 6):** ΔSNR vs gain: (2.0, 1.2), (3.2, 2.7), (3.8, 3.4), (5.0, 4.7), (7.7, 7.4), (17.0, 16.4) dB.
- **Fig. 5 (p. 8):** setup. Pump pair made by an IQ mixer whose LO is the ×6 source; VNA ×6 extender supplies the probe.
- **Fig. 6 (p. 12):** spectra and fits; measured gain 7.45–17.13 dB; κ/2π = 66.71 MHz; φ = 0.263 rad; GBP 36–39 MHz; κc'/4π reference 39–40 MHz.
- **Fig. 7 (p. 13):** temperature dependence, gain at ≈90.856 GHz at 1.2 K; retuned peaks ≈17 dB at 1.2, 1.62, 2.376 K.
- **Fig. 8 (p. 14):** single-pump gain vs detuning, pump −63 to −60.5 dBm; lowest-power trace peaks ≈7 dB, dips ≈ −8 dB.
- **Equations:** (1) Lk(I); (2) Kerr Hamiltonian; (3) hanger S21; (4) ωs+ωi=ωp1+ωp2; (5) gs(ν); (6) ε; B1–B46; C1–C3; D1–D7.

## 4. Methods (as stated)

- **Sample:** one device. 14.5 nm sputtered NbTiN on 100 µm sapphire; nanowire 500 nm × 2 µm; Lk0 ≈ 14 pH/□, Tc ≈ 10 K (measured separately, not shown). Every list of samples in the abstract, methods, results and conclusion is this one amplifier; all figures show it.
- **Fabrication:** e-beam lithography with HSQ, photolithography, SF6/O2 RIE, NMP, BOE, GE varnish into Cu package (p. 3).
- **Cryogenics:** BlueFors LD400; MXC heater holds > 1 K (p. 7).
- **Single tone:** VNA + ×6 extender, 45 dB + 30 dB attenuators, stainless WR-10, cables/transitions 25–30 dB; calibration ±3 dB (pp. 4, 7).
- **Two tone:** SSG5085A + HP 83558A ×6 as LO of IQ mixer, AWG-driven; 3 dB coupler; probe attenuation ≈100 dB; Δ/2π = 130 MHz (pp. 5, 7, 11).
- **Readout:** isolator, LNF cryogenic LNA, room-temperature LNA (~40 dB), VDI receiver, VNA or RSA5065N; 10 MHz Rb reference.
- **Fits:** five spectra jointly, ωr/2π = 91.039 GHz, Qi = 5.4×10⁴, Qc = 1400 fixed, K/2π = −2.0 kHz fixed, shared φ and power imbalance (p. 11).
- **Phase-sensitive:** δf ≈ 25 mHz, VNA CW, IFBW 10 Hz; fit Eq. (D7) with free Gmax(t), Gmin(t), δΦ(t) (p. 13).
- **Left unstated:** pump-tone imbalance value and the operating frequency Ω0 for Figs. 3, 4, 6; IQ-mixer LO suppression; probe power in Figs. 3a, 3b; fitted Gmax(t), Gmin(t), δΦ(t); number of cooldowns and repeats; single-tone data of the later cooldown; how Fig. 3a gain is normalized.

## 5. Supplementary material

None referred to; Appendices A–F are part of the paper.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Resonant NKIPA demonstrated near 91 GHz at 1.2 K (abstract; Sec. IV), tier 2.
2. K/2π ≈ −2 kHz/photon (abstract; Sec. III A; Fig. 2), tier 2.
3. Phase-insensitive gain approaching 18 dB (abstract; Figs. 3, 6), tier 2.
4. Average GBP 37 MHz (abstract; App. C), tier 2.
5. P1dB ≈ −77 dBm (abstract; Fig. 3c), tier 2.
6. Phase-sensitive amplification and deamplification (abstract; Fig. 3b), tier 2.
7. Practical route to resonant parametric amplification in W-band (abstract), tier 2.
8. Pathway toward low-noise mm-wave amplification (abstract), tier 2.

## 8. Open questions

- Q-1: Is the ±3 dB calibration error consistent with the quoted K range of 1–3 kHz/photon? (p. 4)
- Q-2: Do the Fig. 3b samples follow Eq. (D7) between the extrema? (p. 5)
- Q-3: Why do the spacings between minima in Fig. 3b alternate? (p. 5)
- Q-4: How much LO leaks through the IQ mixer at Ω0? (pp. 5, 7)
- Q-5: Are the stated K, Δ and P_tot mutually consistent with the gain? (p. 11)
- Q-6: Does the text of App. F match Fig. 8 at low power? (p. 14)
- Q-7: Do refs. [8], [13], [18], [24] support the sentences citing them? (pp. 1–2)
- Q-8: What is the added noise? (stated as not determined, p. 6)

No text addressed to a reviewer or an AI system was found.
