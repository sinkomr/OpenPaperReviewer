# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Radiation Response of NbN Superconducting Nanowire Single-Photon Detectors Under 210Po Alpha-Particle Irradiation
- **Authors (as printed):** Francesca Incalza, Matteo Castellani, Alejandro Simon, Emma Batson, Karl K. Berggren
- **Server:** arXiv, physics.app-ph. **Identifier:** arXiv:2611.21762. **Version:** v1, dated 16 Nov 2026. 7 pages, 5 figures. Publicly available.
- **Notices:** none found on the listing https://arxiv.org/abs/2611.21762v1 (no withdrawal or correction, no journal reference, no ancillary files).

## 2. Abstract (verbatim)

"Superconducting nanowire single-photon detectors (SNSPDs) are attractive for space applications because they combine high detection efficiency, low noise, and fast timing, but their radiation tolerance remains less established than that of conventional semiconductor detectors. Here we study NbN SNSPDs exposed to alpha-particle Po-210 irradiation by combining cryogenic electrical and photon-counting measurements with SRIM and Geant4 radiation-transport calculations. For the estimated fluence corresponding to the 200-hour 210Po exposure, the air-inclusive Geant4 calculation predicts an average ionizing dose of 8.49 Mrad in the active NbN layer and a displacement-damage estimate of 5.67 × 10−7 displacements per atom. Measurements before and after irradiation show no systematic degradation of the superconducting transition, switching current, retrapping current, dark-count behavior, or photon-count response. These results indicate radiation resilience of thin-film NbN SNSPDs under a multi-Mrad alpha-particle exposure and support their use in photon-counting systems for radiation environments."

The listing abstract is the same text.

## 3. Figures, tables and equations

- **Fig. 1 (p. 1):** irradiation geometry (8.5 mm air gap) and Geant4 trajectories, 30 of 200 primaries.
- **Fig. 2 (p. 2):** SEM of a representative device; bias and readout schematic (4.2 K, 10 kΩ).
- **Fig. 3 (p. 3):** depth profiles. (a) dose: both codes about 14 Mrad near the surface (sapphire bins), peak about 30 Mrad near 10 µm. (b) DPA: near the surface Geant4 about 3.8e-7, SRIM about 1.6e-7 (first SRIM point about 8e-8); peaks about 2e-5 near 11.5 µm. Reading uncertainty about 10 % on the log axes.
- **Eq. (1), (2) (pp. 3-4):** geometric collection factor fΩ = (1/2π)∫ d/(x²+y²+d²)^{3/2} dA over the source area; layer-averaged DPA.
- **Fig. 4 (p. 4):** (a) I-V and (b) R-T of one irradiated device; (c) Tc and ΔTc, one value per device before and after; (d) Isw and Ir, two values per device before and after. Values below are read from the vector graphics of the PDF (marker centres against axis lines), uncertainty about ±0.003 K and ±0.05 µA:
  - Tc (K), irradiated: 10.488 → 10.455 and 10.444 → 10.335. Controls: 10.394 → 10.407 and 10.389 → 10.422.
  - ΔTc (K), irradiated: 0.583 → 0.500 and 0.570 → 0.600. Controls: 0.576 → 0.536 and 0.556 → 0.534.
  - Mean Isw (µA), irradiated: 17.58 → 18.26 and 16.74 → 17.05. Controls: 19.87 → 20.20 and 18.75 → 19.02.
  - Mean Ir (µA), irradiated: 5.40 → 5.46 and 4.84 → 4.88. Controls: 6.19 → 6.09 and 5.47 → 5.84.
- **Fig. 5 (p. 5):** (a) normalized LCR−DCR vs Ib/Ic; (b) DCR vs current; (c) slopes of log10 DCR over 1e3-1e5; (d) Δ(Ib/Ic) at 20, 50, 70 % (legend: blue 20 %, dark red 70 %, bright red 50 %). Caption normalization currents before/after (µA): C1 19.9/19.4, C2 18.5/18.4, I1 17.2/18.1, I2 17.8/18.4. Values from the vector graphics:
  - (c) slopes before → after: C1 1.17 → 1.30, C2 1.19 → 0.92, I1 1.34 → 1.15, I2 1.37 → 1.15 (decades/µA).
  - (d) bars at 20/50/70 %: C1 +0.010/−0.006/+0.008; C2 −0.010/−0.051/−0.024; I1 +0.024/−0.011/+0.023; I2 −0.008/+0.007/+0.001. Values assume the linear scale running from 0.04 (top tick) to −0.06 (bottom tick); the middle tick label "−0.04" sits where that scale gives −0.02.
  - Crossings recomputed from the points of (a) (first upward crossing, linear interpolation, fraction of the sweep maximum), after − before at 20/50/70 %: C1 +0.015/+0.007/+0.015; C2 −0.007/−0.024/−0.024; I1 −0.027/−0.023/−0.016; I2 −0.004/+0.001/+0.015.
  - (b) every device's after curve lies at lower current than its before curve at DCR 1e4 Hz, by (line fits over 1e3-1e5, isolated C1 point excluded) C1 0.31, C2 0.65, I1 0.36, I2 0.56 µA. The third panel's y tick labels 10^6, 10^4, 10^2, 10^0 are not equally spaced on its log axis (minor ticks give one decade per 14.2 pt, five decades from top to bottom).
  - Sweeps in (b) extend to about 20.7-22.3 µA (controls) and 18.4-19.6 µA (irradiated).
- **Numbers in text:** fluence 1.27e12 cm−2 (p. 3); 2.03e5 alphas per 4 µm × 4 µm (p. 3); 4.513 MeV at surface; 8.49 Mrad, 1.762 keV per alpha, 52.3 % primary (p. 5); 5.672e-7 DPA at Ed = 30 eV (p. 5); Δ(Ib/Ic) range −0.055 to 0.025 (p. 5).

## 4. Methods

- Films: 5 nm NbN on sapphire, about 7 nm HSQ left on top; wires 100 nm, 4 µm × 4 µm, fill about 33 %; pre-fabrication Tc about 12 K (p. 2).
- Samples: "Two NbN SNSPDs were characterized before and after alpha-particle irradiation ... Two nominally identical unirradiated devices ... used as controls" (p. 2); "The original 10 mm×10 mm chip, containing four NbN SNSPDs, was diced in half into two 5 mm × 10 mm chips, each containing two devices. All four devices were characterized before irradiation. Two devices were placed under the alpha-particle source for a 200 hour exposure." (pp. 2-3). Abstract: "NbN SNSPDs"; conclusion: "NbN SNSPDs". Figs. 4c, 4d, 5 show all four; Fig. 4a,b one irradiated device.
- Irradiation: room temperature, devices unbiased (bias state not stated), Po-210 (Images SI PO-210-500), 22.2 × 25.4 × 6.4 mm, 500 µCi nominal, Au and Ag foils not modelled, 8.5 mm air, active area 1 cm × 2 cm "based on a visual estimate" (pp. 2-3).
- Fluence: Φ = (A0/As) exp(−λ t_elapsed) fΩ [1 − exp(−λ t_exp)]/λ, "Assuming emission into the forward hemisphere" (p. 3).
- Simulation: SRIM from 4.513 MeV at surface; Geant4 from 5.304 MeV with air; 0.5 nm bins; NRT DPA with Ed = 30 eV, sensitivity "over the range 20-35 eV" (p. 4).
- Measurement: dip probe in liquid He, 780 nm CW, LCR − DCR (p. 2); DCR slope fit 1e3-1e5 counts/s; Δ(Ib/Ic) definition (p. 3).
- **Unstated:** date of the source's activity calibration and t_elapsed; optical power and whether it was the same before and after; counting integration time; how Tc, ΔTc, Isw, Ir are defined; R-T measurement set-up; bias state during irradiation; which devices share a chip and how they were assigned; time from end of exposure to remeasurement; Geant4 version, physics list and number of primaries for the dose; SRIM version and damage mode; Ed for sapphire.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. The 200 h exposure corresponds to an estimated fluence of 1.27e12 alpha/cm2 (p. 3). Tier 2.
2. Average ionizing dose in the NbN layer 8.49 Mrad (abstract, conclusion). Tier 2.
3. Displacement damage 5.67e-7 DPA (abstract, conclusion). Tier 1.
4. No systematic degradation of Tc, Isw, Ir (abstract, Sec. III-B). Tier 2.
5. No systematic degradation of dark-count behaviour (abstract, Sec. III-C). Tier 2.
6. No systematic degradation of photon-count response (abstract, Sec. III-C). Tier 2.
7. Radiation resilience under a multi-Mrad alpha exposure (abstract). Tier 2.
8. Support for use in photon-counting systems for radiation environments (abstract, conclusion). Tier 2.

## 8. Open questions

- Q-1 Does fΩ, normalized to 2π, count the alphas emitted into the backing as if they reached the samples? (p. 3)
- Q-2 What is t_elapsed, and does the fluence follow from the stated inputs? (p. 3)
- Q-3 Do the Fig. 5d bars agree with the curves of Fig. 5a, in sign for Irradiated 1? (p. 5)
- Q-4 Is the Fig. 5d tick label "−0.04" right? (p. 5)
- Q-5 Are the y labels of the third Fig. 5b panel right? (p. 5)
- Q-6 Does the Control 1 before slope in Fig. 5c follow from the plotted points? (p. 5)
- Q-7 Do irradiated Tc changes (both down) stay within the control changes (both up)? (p. 4)
- Q-8 Do irradiated Isw values lie "within the range defined by the control devices"? (p. 4)
- Q-9 Is detection efficiency (absolute count rate) compared before and after? (p. 5)
- Q-10 Where are the results for Ed = 20-35 eV? (p. 4)
- Q-11 Are the before/after normalization currents consistent with Fig. 4d and the Fig. 5b sweeps? (p. 5)
- Q-12 Irradiated and control devices are on different chip halves: is chip confounded with treatment? (pp. 2-3)
- Q-13 Is the silicon dose "tens of Mrad(Si)" at this fluence? (p. 5)
- Q-14 Do the 30 keV He+ works show "preserved or improved" performance at several hundred Mrad? (p. 5)
