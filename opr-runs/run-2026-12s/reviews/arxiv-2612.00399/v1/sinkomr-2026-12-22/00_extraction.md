# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Fabrication and performance limits of dc nanoSQUID-on-tip sensors
- **Authors (as printed):** C. Zhang, E. Redekop, C. L. Tschirhart, O. I. Sheekey, T. B. Arp, B. A. Foutty, R. Zhang, W. Zhou, G. Babikyan, D. Gong, A. Keough, M. E. Huber, A. F. Young
- **Venue:** arXiv preprint (cond-mat.supr-con; physics.ins-det)
- **Identifier:** arXiv:2612.00399, version v1, submitted 30 November 2026; 6 pages, 4 figures
- **Publicly available:** yes, https://arxiv.org/abs/2612.00399v1
- **Notices:** the abstract page, opened 2026-12-22, shows no withdrawal, correction or ancillary files.

## 2. Abstract (verbatim from the PDF, p. 1)

"nanoSQUID-on-tip (nSOT) sensors fabricated on the apex of pulled quartz pipettes are excellent tools for lowtemperature scanning magnetometry, combining nanoscale spatial resolution with high magnetic sensitivity. We report an optimized fabrication procedure for indium nSOT sensors along with structural and electrical characterization of the resulting devices. Our cryogenically cooled evaporation yields a polycrystalline film with nanoscale grain structure. Above the 1/ f noise knee of 2 kHz, our sensors show flux sensitivity as good as 25 nΦ0 Hz−1/2, corresponding to magnetic field noise of a few nTHz−1/2 for 150 nm diameter tips. Notably, we find a flux noise of 500–600 nΦ0 Hz−1/2 at 1 Hz, several times better than in literature studies of planar SQUIDs. Time-domain measurements reveal that the regime of negative differential conductance results from self-heating rather than the intrinsic nonlinearity of junctions, leading to dramatically reduced measurement bandwidth. Our results motivate further improvements in nSOT magnetometry with lower on-tip dissipation."

The arXiv listing differs slightly: "high magnetic field sensitivity", "for typical 150 nm diameter tips", "we find a flux noise of 500-600 nΦ0 Hz−1/2 even at 1 Hz".

## 3. Figures, tables, equations

No tables or numbered equations.

- **Fig. 1 (p. 1):** (a) three-angle deposition; (b) cooled evaporation assembly; (c) SEM of an In nSOT, scale bar 300 nm; (d) TEM cross-section; (e) AFM height histograms, tip film and flat chips at 5, 30, 70, 120 K, inset Rq(T) with linear fit. Tip point: Rq ≈ 0.81 nm at T_eff = 114 K. No uncertainty on T_eff.
- **Fig. 2 (p. 2):** (a) SSAA readout; (b) It(B, Iin), ∅160 nm, 2.6 K, period 103 mT (text p. 3); (c) numerically extracted (∂It/∂B); (d, e) field and flux noise 0–6 kHz for ∅140, 160, 240, 280, 350 nm; (f) field noise vs diameter with flux isograms, "extracted at f ≈ 1.5kHz". Read from (f), p. 2 (±15 % on noise, ±5 % on diameter): lowest point ≈ (125 nm, 4.4 nT/√Hz) ≈ 26 nΦ0/√Hz; high points ≈ (202 nm, 22 nT) ≈ 340 nΦ0/√Hz and (132 nm, 31 nT) ≈ 205 nΦ0/√Hz; points near 150–170 nm span ≈ 3–13 nT. Literature squares ≈ (39 nm, 74 nT) and (160 nm, 5 nT); planar diamonds ≈ (80 nm, 120 nT) and (800 nm, 1 nT).
- **Fig. 3 (p. 3):** (a, b) current and flux noise 0.05–50 Hz, ∅340 nm, at 9, 32, 53 mT and (a only) the current state. At 1 Hz from (b) (±15 %): 53 mT ≈ 0.55–0.6, 9 mT ≈ 0.8, 32 mT ≈ 1.0 µΦ0/√Hz. (c) 1 Hz noise: this work (∅ ≈ 0.16 µm, 0.50) and (∅ ≈ 0.34 µm, 0.60); Anton 2013 ≈ 0.9; Zakosarenko 2024 ≈ 1.7; Bylander 2011 ≈ 2.1; Sendelbach 2008 ≈ 3.5 µΦ0/√Hz.
- **Fig. 4 (p. 4):** (a, b) It–Iin and It–Vt at 0.36, 0.25, 0.15 Φ0, ∅160 nm, 1.6 K; (c) step response at 1.59 K, 0.25 Φ0; (d, e) steady-state curve and t = 7.5 µs curves at 1.59–1.85 K; (f) |∂It/∂Φ| vs frequency at three working points with "3 dB" arrows at ≈ 2.4, 5.4 and 7.3 kHz (±10 %); plateaus ≈ 0.75, 0.36, 0.25 mA/Φ0; (g) current noise; (h) flux noise (≈ 0.2 µΦ0/√Hz near 1 kHz, ≈ 0.4–0.5 at 10 Hz). Panels a–e in He gas (0.5–2 mbar), f–h in vacuum (< 1e-5 mbar).

## 4. Methods

- **Fabrication (pp. 1–2):** grooved quartz pipette; 10 nm Cr/50 nm Au contacts; 10 nm Cr/15 nm Pt shunt; O2 plasma 0.3 mTorr, 50 W, 30 s; three-angle thermal evaporation of In (> 99.99995 %) at 0.5–1 Å/s on a LHe flow cryostat with LN2 shield, Al cap, baffles; He gas 5e-3 mbar between depositions; ~8 h warm-up.
- **Characterisation:** SEM (0.2 nA, 10 kV), TEM, AFM ~1 mm from apex over 1 µm².
- **Readout (p. 3):** quasi-voltage bias, Rs = 3–8 Ω, SSAA in flux-locked loop; noise from audio spectrum analyser (or lock-in) divided by differential transfer function.
- **Bandwidth test (p. 5):** ac current in a micron-scale wire 150 nm below the tip.
- **Samples.** Abstract: "indium nSOT sensors", no count. Introduction: "report performance of ∼ 50 sensors". Results: "Comprehensive statistics for 47 measured nSOTs are shown in Fig. 2(f)". Conclusion: no count. Data shown: five sensors in Fig. 2d,e; one ∅160 in Fig. 2b,c; ∅340 (and ∅160 as a point) in Fig. 3; a ∅160 in Fig. 4a–e; the sensor of Fig. 4f–h is not identified.
- **Unstated:** fabrication yield and how the 47 were chosen; In thickness; how the transfer function used at 1.5 kHz and above was calibrated (static sweep or ac); temperature of Fig. 3 data; sensor identity for Fig. 4f–h; uncertainties on any number; Fig. 4 time-domain electronics response; definition of the "3 dB" arrows.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Optimised cryogenic In deposition gives a smooth polycrystalline film with nanoscale grains (abstract, p. 1; summary, p. 5). Tier 1.
2. White-noise flux sensitivity as good as 25 nΦ0/√Hz above a 2 kHz knee (abstract; p. 3). Tier 2.
3. A few nT/√Hz for 150 nm tips (abstract). Tier 2.
4. 1 Hz flux noise of 500–600 nΦ0/√Hz (abstract). Tier 2.
5. Several times better than planar SQUIDs at 1 Hz (abstract; summary). Tier 3.
6. Negative differential conductance results from self-heating (abstract; p. 4–5). Tier 2.
7. Self-heating dramatically reduces bandwidth (abstract; summary). Tier 2.
8. Size-independent white noise floor (summary, p. 5; p. 3). Tier 2.

## 8. Open questions

- Q-1: Were the Fig. 2 noise values, extracted at 1.5 kHz and above, calibrated with a static or an ac transfer function (pp. 2–3, 5)?
- Q-2: Fig. 2 values are "extracted at f ≈ 1.5kHz" but the white floor is "above 2 kHz"; which holds (pp. 2–3)?
- Q-3: Does 500–600 nΦ0 at 1 Hz agree with the 600–1000 quoted for the ∅340 sensor (pp. 1, 3)?
- Q-4: Which planar values make "several times better" hold, given Anton 2013 at ≈0.9 (p. 3)?
- Q-5: Is the "universal bound of 1–4 µΦ0 Hz1/2" what refs 29–32 and 35–37 report, and what are the units (p. 3)?
- Q-6: Is flux noise independent of diameter given the order-of-magnitude scatter in Fig. 2f (p. 2)?
- Q-7: Is "below 5 nT/√Hz not previously reported" true (p. 3)?
- Q-8: Do the Fig. 4f "3 dB" arrows sit at the 3 dB points (p. 4)?
- Q-9: Do the µs-scale relaxation (Fig. 4c) and the kHz roll-off (Fig. 4f) have a common time constant (pp. 4–5)?
- Q-10: Are the t = 7.5 µs curves isothermal (p. 5)?
- Q-11: Is the apex temperature "5–6 K" shown by a Pb transition at 7.2 K (p. 2)?
- Q-12: Can slow thermal relaxation cause hysteresis in slow dc sweeps (p. 5)?
