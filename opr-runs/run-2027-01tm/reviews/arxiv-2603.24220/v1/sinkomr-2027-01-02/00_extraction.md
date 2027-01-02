# Phase 0: Extraction

## 1. Bibliographic header

- Title: Topological insulator single-electron transistors for charge sensing applications
- Authors as printed: Omargeldi Atanov, Junya Feng, Jens Brede, Oliver Breunig, Yoichi Ando
- Server: arXiv:2603.24220v1 [cond-mat.mes-hall], 25 Mar 2026. Publicly available.
- Notices: none found on https://arxiv.org/abs/2603.24220v1 (one version listed; no withdrawal; no ancillary files).

## 2. Abstract (verbatim)

"We present topological insulator (TI)-based single-electron transistors (SETs) as magnetic-field-compatible charge sensing devices that are easily integrable with TI-superconductor hybrid platforms. We observe well-resolved Coulomb diamonds in the charge-stability diagrams of our devices confirming the charge quantization and single-electron transport. In some devices, the Coulomb resonances show persistent shifts corresponding up to ∼ e/2 charge. An axial magnetic field further displaces these shifts to higher or lower gate voltages. We find that the axial magnetic-field dependence of the shifts is consistent with the Zeeman shift of a trap state coupled to the SET, and we reproduce the observations using numerical simulations. The resonance shifts are therefore identified as a consequence of the sensitivity of our TI-SET devices to charges in proximity. Establishing this charge sensing capability is a first step toward integrating TI-SETs as charge sensors in more complex TI-based hybrid devices, with the overarching goal of detecting and braiding Majorana zero modes."

The arXiv listing abstract is the same text.

## 3. Figures, tables, equations

- Fig. 1 (p. 2): a SEM of device; b diamonds and zero-bias trace, 29-60 mV (peaks near 31, 36, 41.5, 47, 52, 57 mV); c zero-bias G(Vbg, B), 0.3-1.9 T; d diamonds at 0.8-1.2 T. Diamond half-height in d about 0.25-0.3 mV (±0.05).
- Fig. 2 (p. 3): zero-bias G over 0-290 mV, 0-6 T (B range differs by segment), three drawn lines; inset 250-290 mV, 0-0.3 T. Caption: inset shifts "correspond to ∼ e/5 charge".
- Eq. 1 (p. 3): e αt ∂Vbg/∂B = g µB ΔSz. Text: slope1 = −4.2 T/V, αt = 1.38×10⁻⁵; slope2 = 37.14 T/V, αt = 2.15×10⁻³; g = 2, ΔSz = ±1/2.
- Eq. 2 (p. 4): ΔVbg = βt δVbg. Trap 2: 2.5 mV, βt = 0.5; trap 1: 2.3 mV, βt = 0.46.
- Fig. 3, Eq. 3 (p. 4): circuit; charge parabolas at 5.0 T (U ≈ 0.08-0.12 meV); trap occupation map.
- Fig. 4 (p. 5): a-c data, d-f simulation, 4-6 T, 25-68 mV.
- Fig. S1 (SI p. 1): FFT, single period δVbg ≈ 5 mV with harmonics, over −10 to 10 V.
- Fig. S2 (SI p. 2): Devices 2, 3, 4. Zero-bias peak periods read from the plot: about 4.3, 3.5 and 1.0 mV (±0.2).
- Fig. S3 (SI p. 3): Device 3 in (Vbg, B); a 170-250 mV, b 1.95-2.06 V.
- Fig. S4 (SI p. 4): back gate and side gate maps, Devices 1 and 2.
- Table S1 (SI p. 7): EC 0.34 meV; Cg 32 aF; Cs 280 aF; Cd 160 aF; αt 2.15×10⁻³; βt 0.5; Cts 100 aF; Cc 100.43 aF; Ctg 0.43 aF; T 120 mK; γ 6×10⁸; γt 5×10⁵.

## 4. Methods

- Samples: BSTS2 flakes on 300 nm SiO2 / doped Si, etched into nanowires, "widths 100-150 nm and lengths 1-2 µm" (p. 1); AlOx (ALD) under Pt/Au (5/35 nm) leads. Side gate.
- Sample lists: abstract "our devices", "some devices"; p. 2 "a single device (Device 1) throughout the paper ... 3 more devices fabricated identically"; p. 3 "Out of the 4 devices measured, we found the same resonance shifts in one more device"; conclusion "The devices". SI: Devices 2-4 on the same chip as Device 1. Field data shown for Devices 1 and 3 only; side gate for 1 and 2.
- Measurement: ~20 mK dilution refrigerator, 6-1-1 T vector magnet, lock-in, I/V converter, bias offset compensated numerically, Fig. 1b line cut smoothed (7-point Savitzky-Golay, 3rd order).
- Analysis: slopes of lines in Fig. 2; FFT of gate trace; Pauli master equation simulation (SI S5).
- Not stated: nanowire thickness; excitation amplitude vac; how the slopes were fitted and their uncertainty; how diamond height was read; how Cs and Cd were split; number of devices fabricated; value of the gate offset K and background charge q0; B-sweep history.

## 5. Supplementary material

Included in the PDF (S1-S5). Data and code: Zenodo 10.5281/zenodo.19098398 (TINW_SET.zip, md5 a0c0ef353f968e07d911c5236c6d2c30), downloaded in this run and used in Phases 3-5. Notebooks were read as text, not executed.

## 6. Data and code availability

"The data and code used in the generation of the main and supplementary figures are available on Zenodo with the identifier 10.5281/zenodo.19098398." (p. 6)

## 7. Headline claims

1. TI SETs with Coulomb diamonds, single-electron transport (abstract; Fig. 1b). Tier 1.
2. Magnetic-field compatible, stable to 6 T (abstract; summary). Tier 2.
3. Resonance shifts up to ~e/2, displaced by axial field (abstract; Figs. 1c, 2). Tier 2.
4. Field dependence consistent with Zeeman shift of a trap (abstract). Tier 2.
5. Simulations reproduce the observations (abstract; Fig. 4). Tier 2.
6. Shifts reflect sensitivity to nearby charges / charge sensing capability (abstract; summary). Tier 2.
7. Easily integrable with TI-superconductor platforms (abstract). Tier 2.
8. Highly reproducible SET devices (introduction). Tier 2.

## 8. Open questions

- Q-1: Does αt = 1.38×10⁻⁵ follow from −4.2 T/V and Eq. 1? (p. 3)
- Q-2: Is 2EC = 0.33 meV consistent with CΣ = 243 aF, α = 0.13 and EC = 0.34 meV in Table S1? (pp. 2, SI 7)
- Q-3: Which charging energy does the simulation code use? (SI; Zenodo)
- Q-4: How similar are the four devices' gate periods? (Figs. S1, S2)
- Q-5: Is the trap-1 shift 2.3 mV (β 0.46) or ~e/5? (pp. 3, 4)
- Q-6: If the two region-2 lines are parallel, why is the lever arm said to change? (p. 3)
- Q-7: Do the raw data follow the trap-1 line between 100 and 250 mV? (Fig. 2)
- Q-8: Is a trap inside the nanowire favoured over one in the lead tunnel barrier? (p. 6)
- Q-9: Is any charge sensitivity (noise, e/√Hz, sensing of an external object) given? (whole paper)
- Q-10: Does the measured suppression move with B as the simulated one does? (Fig. 4)
