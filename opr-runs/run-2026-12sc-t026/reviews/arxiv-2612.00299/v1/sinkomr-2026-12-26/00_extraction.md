# Phase 0: Extraction map

## 1. Bibliographic header

- Title: Position-Dependent response of a SuperCDMS HVeV detector using a MEMS-based calibration system
- Authors (as printed): Hope Fu, Aditi Pradeep, Aviv Simchony, Qihua Wang, Caitlyn Stone-Whitehead, James L. Ryan, Madeleine J. Zurowski, Sidney Stevens, Alexis Spence, Betty Young, Astrid Anker, Taylor Aralis, Jadyn Anczarski, Zoe Smith, Noah Kurinsky, Kelly Stifter, Giana Perez, Kyle Kennard, Enectali Figueroa-Feliciano, Miao Yu, Brian Lenardo, Daniel Baxter, Elspeth Cudmore, Ziqing Hong, Matthew J. Wilson, Blas Cabrera, Bruce A. Hines, Martin E. Huber, Rupak Mahapatra, Mark Platt, Manish Jha
- Server: arXiv physics.ins-det; identifier arXiv:2612.00299v1 [submitted 30 Nov 2026; PDF dated 2 December 2026]. Publicly available.
- Landing page https://arxiv.org/abs/2612.00299v1: no withdrawal, correction or retraction notice seen; comment field "19 pages, 19 figures". No ancillary files.

## 2. Abstract (verbatim)

"Cryogenic detectors with Transition Edge Sensor (TES) readout are a widely employed technology in direct dark matter searches, offering well-characterized, low-noise operation and excellent energy resolution. Spatial uniformity of detector response and rejection of irreducible surface backgrounds (those that cannot be mitigated through material selection or fabrication alone) are critical to maximizing the sensitivity of any direct detection experiment. Robust position reconstruction is key to improving this frontier. We report on the deployment of a Micro-Electro-Mechanical System (MEMS)-based cryogenic optical calibration source to steer a focused LED beam across the surface of a two-channel TES-based detector, enabling a position-resolved mapping of its response and physical properties. We demonstrate spatially uniform energy resolution, phonon collection efficiency, and charge transport probabilities across the detector bulk. Near the detector edges, however, energy resolution degrades, consistent with enhanced vibrational coupling at the mechanical clamping points. Similarly, charge transport measurements reveal increased trapping near the edges, which we attribute to crystallographic defects and inhomogeneities at the detector boundaries. We further show that position information encoded in pulse shapes and amplitudes can be extracted from reconstructed quantities to enable event-by-event position reconstruction and fiducial volume definition. By comparing multiple fiducial selection methods based on signal acceptance and surface-event rejection, we establish an optimization framework that maximizes effective exposure for future dark matter searches."

## 3. Figures, tables, equations

- Fig. 1 (p.2): CAD model and photo of MEMS module and detector assembly.
- Fig. 2 (p.5): radial profile of (inner - outer)/total, data vs G4CMP, 0/50/100 V; bands are standard deviations; a constant vertical shift is applied to the simulation.
- Fig. 3 (p.5): maps of sum and difference of OFL A, photograph. Offset of detector vs mount "≲ 1 mm" (p.4).
- Fig. 4 (p.7): left, 100 V summed spectrum with CTII fit; middle, resolution (red), P_ct, P_st, P_ii vs radius, seven bins r ≈ 0.5 to 6.3 mm; right, collection efficiency vs radius. Read from 300 dpi crop (±0.05 eV, ±0.005 in probability):
  - resolution (eV): 5.98, 5.83, 5.68, 5.61, 5.70, 6.09, 5.78 (error bars ≈ 0.04 to 0.17 eV)
  - P_ct: 0.17, 0.24, 0.28, 0.29, 0.30, 0.33, 0.36
  - P_st: 0.21, 0.25, 0.26, 0.29, 0.31, 0.31, 0.32
  - P_ii: 0.050, 0.052, 0.049, 0.050, 0.053, 0.057, 0.065
  - efficiency ≈ 0.19 in all bins, both peaks; bars about ±0.08 (1 e-h) and ±0.04 (2 e-h).
- Fig. 5 (p.9): inner vs outer amplitude at 0 and 100 V; right, inner/outer ratio vs true square side; example cut 0.83 (crosses the curves near 4.2 ± 0.3 mm).
- Fig. 6 (p.10): ROC, ML, inner/outer truth; AUC 0.948 (0 V), 0.946 (50 V), 0.914 (100 V), 0.924 (90 V, test only).
- Fig. 7 (p.11): surface rejection R and bulk acceptance A vs integrated passage fraction f; analytic (solid) and ML (dotted); 0 V red; 100 V 1,2,3 e-h purple, cyan, green. Read from the embedded image (±0.01):
  - f = 0.2: analytic R = 0.95, 0.92, 0.94, 0.95 (red, purple, cyan, green); A = 0.69, 0.68, 0.77, 0.78
  - f = 0.5: analytic R = 0.80, 0.76, 0.80, 0.81; A = 0.72, 0.76, 0.79, 0.80
  - 3 e-h (green), ML dotted: R = 0.92, 0.85, 0.68, 0.58 and A = 0.80, 0.74, 0.72, 0.73 at f = 0.4, 0.5, 0.64, 0.7; solid: R = 0.88, 0.81, 0.61, 0.51 and A = 0.83, 0.80, 0.79, 0.79
- Table I (p.8): three analytic cuts (Diff vs Sum, Inner vs Outer, dt).
- Table II (p.14): MEMS volts to mm conversion.
- Table III (p.18): ML event counts: 0 V 1,843,497; 50 V 493,651; 100 V 970,303; total 3,307,451; 70/15/15. No 90 V count.
- Fig. 8 (p.14): baseline-corrected amplitude vs baseline, e-h peak bands. Fig. 9 (p.15): traces passed/failed. Fig. 10 (p.15): fitted equivalent voltage vs time, ~100 V falling to ~40-50 V over ~300 h; slopes -188, -199, -220 mV/h.
- Fig. 11 (p.15): noise PSD, Run 21 vs Run 16. Predicted resolution 3.54 / 3.57 eV (inner / outer), p.14-15.
- Figs. 12, 13 (p.15-16): simulation geometry; initial phonon spectrum.
- Fig. 14, 15 (p.17): 2D maps of amplitude difference and time delay, simulation vs data.
- Fig. 16 (p.18): network and loss curves. Fig. 17 (p.19): ROC for square fiducial regions. Fig. 18 (p.19): r_pred vs r_true; r_pred ≈ 1.5-2 mm at r_true < 1 mm and saturates at ≈ 4.3-5 mm for r_true ≥ 4.5 mm.
- Fig. 19 (p.19): R and A for all four cuts, 0 V and 100 V.
- Eq. 1: E_n = n_e V + n_γ E_γ. Eq. 2: ε = E_abs/E_n. Eq. 3: E_abs from TES current pulse.

## 4. Methods

Sample: one detector, "NFC", 1 cm x 1 cm x 4 mm Si HVeV, two equal-area channels (p.2-3), held at its corners, unintentionally ~5% off-center (p.3). The abstract, methods, results and conclusion all refer to this one device.

- Optics: OAP pair, fixed mirror, MEMS mirror; 3 cm x 3 cm range; ~100 µm (4σ) spot at 625 nm; LEDs of 625 and 810 nm (p.3). Measurements at 365, 530, 625 nm are mentioned for the bright spot (p.4).
- Cryostat: ProteoxMX, ~15 mK; mounted directly on the MC plate, no vibration isolation (p.3, p.6).
- Scans: horizontal (sequential), random raster, Poisson-disk; 30 or 60 s per pixel; LED at 10 or 20 Hz (p.3-4).
- Readout: SQUID array, DCRC, OF with average template; delay binned at 1.6 µs.
- Data sets: 0, 50, 100 V (p.4); ML also evaluates 90 V (p.9).
- Cuts (p.13-14): off-chip, duplicate, baseline correction, 3σ baseline, 3σ χ², HV (space-charge) correction.
- Response-model fit per pixel at 100 V; fits outside 2σ in NLL or χ² removed; "over 4200 pixels out of a total of 4765 pass" (p.6).
- Simulation (p.4, p.15-17): G4CMP; Al absorption probability tuned per bias to 90, 50, 35%.
- ML (p.9, p.17-18): 64-32 ReLU network regressing radius; inputs OF amplitude, pre-pulse baseline, delay (both channels), bias; 30 epochs; 100 V training used only the first continuous period.

Left unstated: which LED wavelength and which scan mode produced each data set and figure; mean photon number per pulse in data (λ = 2 quoted for the simulation); 90 V event count; whether the train/test split is by event or by pixel; which events Fig. 7's ML curves are evaluated on; definition of the radial-bin error bars in Fig. 4 middle; values of V_bias, R_L and T in Eq. 3; what "energy resolution" refers to (peak, zero peak or a fit parameter).

## 5. Supplementary material

None supplied and none referred to (appendices are in the PDF).

## 6. Data and code availability

No statement found in the paper.

## 7. Headline claims

| # | Claim (short) | Where | Tier |
|---|---|---|---|
| H1 | MEMS source deployed to map position-resolved response of the HVeV detector (first such deployment) | Abstract, Intro | 1 |
| H2 | Energy resolution spatially uniform across bulk | Abstract | 2 |
| H3 | Phonon collection efficiency uniform | Abstract, V.A.2 | 1 |
| H4 | Charge transport probabilities uniform across bulk | Abstract | 2 |
| H5 | Resolution degrades near edges, from clamping vibration | Abstract, V.A.1 | 2 |
| H6 | Trapping increases near edges, from dicing/crystal defects | Abstract, VII | 2 |
| H7 | Position information enables event-by-event reconstruction and fiducial definition | Abstract | 2 |
| H8 | ML cut outperforms analytic cuts (with stated limits) | VII | 2 |
| H9 | MEMS-informed cuts give ~2.5x exposure without sacrificing background rejection | VII | 3 |
| H10 | Framework for surface-event rejection that maximizes effective exposure | Abstract, VII | 2 |
| H11 | Simulations agree quantitatively with data and confirm the transport modeling | IV, V | 2 |

## 8. Open questions

- Q-1 (p.6-7): How can the mean resolution be 5.33 eV when all radial bins of Fig. 4 lie at 5.6-6.1 eV?
- Q-2 (p.7): Does Fig. 4 show worse resolution at the edge than at the center?
- Q-3 (p.7): P_ct rises from 0.17 to 0.36 monotonically; how is this "largely uniform" near center?
- Q-4 (p.11): Is rejection really constant out to f ≈ 0.5?
- Q-5 (p.11): Are the ML and analytic curves of Fig. 7 computed on the same events? f = pA + (1-p)(1-R) must hold.
- Q-6 (p.6 vs p.14): Previous resolution 0.6 eV or 0.90 eV?
- Q-7 (p.2 vs p.7): Previous collection efficiency ~45% or 61 ± 20%?
- Q-8 (p.7): Is 20 ± 6% consistent with 61 ± 20%?
- Q-9 (p.3-4): Which wavelength(s) were used?
- Q-10 (p.19): Why is the dt cut worse than random at 0 V?
- Q-11 (p.9, p.17): Could baseline as ML input encode scan time and hence position?
- Q-12 (throughout): All LED events are absorbed at the illuminated face; what does the study say about depth or face-surface rejection?
- Q-13 (p.6): Does the removal of >500 pixels by the NLL/χ² cut depend on radius?
- Q-14 (p.6): Is the P_ct radial trend affected by the time-dependent space charge and scan order?
- Q-15 (p.12-13): Reference 9 is dated 2027; is the record correct?
- No text addressed to a reviewer or AI system was found.
