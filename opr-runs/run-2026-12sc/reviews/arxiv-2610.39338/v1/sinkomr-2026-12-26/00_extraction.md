# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Position- and Temperature-Dependent Responsivity in a KID-Based Phonon-Mediated Detector
- **Authors (as printed):** Z.J. Smith, O. Wen, S.Q. Dang, E. Panner, J. Anczarski, T. Aralis, T. Dyson, S.W. Henderson, H. Magoon, A. Simchony, C. Stone-Whitehead, N. Tabassum, B.A. Young, M. Munaf, D. J. Temples, C. Cap, C.L. Chang, Y.-Y. Chang, M. Garcia-Sciveres, W. Ho, K. Li, X. Li, R. Linehan, M. Lisovenko, K. Okubo, Manabputra, K. Ramanathan, S. Ray, B. Sandoval, A. Suzuki, G. Wang, M. Williams, J.R. Xiong, V. Yefremenko, B. L. T. Plourde, S. R. Golwala, K. Stifter, N.A. Kurinsky
- **Server:** arXiv physics.ins-det; arXiv:2610.39338v1, submitted 29 Oct 2026 (PDF dated October 30, 2026). 37 pages, 21 figures. Publicly available.
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2610.39338v1) shows one version and no withdrawal, correction or journal reference. No ancillary files listed.
- **Scope check:** the paper reports new cryogenic measurements (MEMS position scans and temperature-dependent pulse data), so it is in scope for this batch.

## 2. Abstract (verbatim, from the PDF)

"We report on the position- and temperature-dependent response of a kinetic inductance phonon-mediated (KIPM) detector. To study position-dependence, we used a controllable mirror attached to a micro-electromechanical system (MEMS) to steer optical light with a 100 µm spot size over the backside of the cryogenic detector. With both pulsed and continuous operation of the LED, we observe features of the detector housing and find that the signal is strongest when the LED is pointed directly at the KID. The “off-KID” response is measured to be 34% of the “on-KID” response and is largely independent of direction. We model phonon propagation and collection in the KIPM detector with G4CMP and assert that the isotropic angular dependence is unlikely to be due to discrete phonon absorption “sinks,” such as the microwave feedline or the device mounting points, but can be explained instead by an isotropic energy loss in the crystal. We furthermore utilize the temperature flexibility of the MEMS and KIPM detector system to investigate temperature-dependent responsivity, both at the sensor level (i.e., frequency shifts in the KID) and at the detector level (i.e., position dependence). We fit the KID’s response to a two-component heat capacity and present the model as an alternative way to understand the KID’s response to absorbed energy. We show on- and off-KID data at a range of temperatures and show that the phonon dynamics are not temperature dependent. We comment on the resulting implication for KID dynamics and design improvements."

The arXiv listing abstract has the same content.

## 3. Figures, tables and equations

- **Fig. 1 (p.3):** device photos, MEMS optics, f_r map under CW scan; X marks on-KID and off-KID positions.
- **Fig. 2 (p.4):** L-scan and V-scan maps; radial ε_ph with G4CMP bands. Read from the panel (±0.02): L-scan horizontal 0.31–0.36 and vertical 0.29–0.34 at 5–8 mm; V-scan 0.36–0.43 at 5–8 mm; V-scan arm without clamp 0.36 at 12 mm, 0.33 at 14 mm; arm with clamp 0.30 at 12.5 mm, 0.27 at 13 mm, 0.17–0.20 at 14 mm.
- **Fig. 3 (p.6):** simulated ε_off-KID against η_on-KID and p_loss. At p_loss = 0.002, ε_off runs from about 0.34 (p_abs = 0.01) to 0.45 (p_abs = 1).
- **Eq. 2, 3 (p.5):** linearised δf_r/f_r; ε_ph definition. Text (p.5): ε_off-KID = 0.340 ± 0.005 from the 5–8 mm mean of the L-scan horizontal branch.
- **Fig. 4 (p.7):** f_r(T), Q_i(T). GS: Δ0 = 196.1 ± 0.7 µeV, Γ = 2.17 ± 0.06 µeV, α = 0.051 ± 0.003, χ²_ν = 0.82. MB: χ²_ν = 615.1 (table) / 615.81 (legend).
- **Fig. 5 (p.8):** pulse trajectories; 220 mK fit; peak Δf_r/f_r against T (on-KID 2.4e-7 to 3.4e-5; off-KID 9e-8 to 7.7e-7, ±15%).
- **Fig. 6 (p.9):** δ-deposit ΔT and inferred C against T. Read (±2 mK): on-KID ΔT about 36–46 at 10 mK, 27 at 30 mK, 41 at 90 mK, 47–49 at 110–170 mK, 49 at 200 mK, 32 at 250 mK, 31 at 260 mK, 34 at 280 mK, 17 at 340 mK. C0 = 34 µJ/mol/K (12%), ΔT = 51 mK, E_abs = 12.8 ± 1.2 keV (p.10).
- **Eq. 5, 6 (p.10):** ΔT = E_abs/C(T); thermal form of Δf_r/f_r.
- **Fig. 7 (p.11), Eq. 7:** ε_off against T. Fall-time corrected: 0.47–0.63 (ΔT) and 0.39–0.55 (Δf/f) for T ≤ 320 mK, 0.24–0.26 at 340 mK. Peak ratio falls from about 0.5 to 0.022.
- **Table I (p.15):** L-scan LED width 10 µs, 20 Hz; V-scan 12 µs, 0.5 Hz; temperature scan 12 µs, 2 Hz.
- **Fig. 11, Table III (p.22):** six loss models A–F. Read (±0.02) at 8 mm: A ≈ 0.12 horizontal; B ≈ 0.22–0.28 horizontal, 0.13–0.2 vertical; C ≈ 0.16 horizontal; D, E, F ≈ 0.29–0.38.
- **Table II (p.18):** p_abs Al 0.103, Nb 0.745, Cu 0.736; film areas 0.385, 7.39, 22.8 mm²; area fractions 4.0e-4, 7.6e-3, 2.4e-2 of 968 mm².
- **Fig. 15 (p.27):** L-scan in δf/f and in ΔT; App. E text: far-field ε_ph from ΔT is "higher ... by about 40%" (read ≈ 0.45 against 0.33).
- **Figs. 17–20 (pp.30–35):** pulse fits; off-KID τ_f1 about 1.7e-3 s at 10 mK and 1.3–2.5e-4 s above 110 mK.
- **Fig. 21 (p.37):** three-component C fit: C0 ≈ 0.030 mJ/mol/K, Schottky peak ≈ 0.037 near 22 mK and below 0.02 above about 50 mK. N = 7.4e9, E_TLS/h = 1.2 GHz.

## 4. Methods

- **Sample (one device in all sections):** one KIPM detector: 30 nm Al lumped-element resonator (80 µm × 5 mm meander, nine IDC fingers, V_s = 11,900 µm³) on 1 mm Si, 2.2 cm × 2.2 cm; 70 nm Nb CPW; gold-plated Cu housing (p.2). All figures show this device.
- **Scanner:** MEMS mirror, 625 nm LED at room temperature, ~100 µm spot (pp.2, 16). KG3 filter(s): two in Run 1, one in Run 2 (p.17).
- **Datasets:** Run 1 (31 Jan 2025 in the text's "January 31, 2025 to April 9, 2025"), Run 2 (16 May to 28 June 2025). f_r shifted 197 kHz and Q_i 20,000 between runs (p.3).
- **CW scan:** 26,404 randomised positions, 1 s wait, VNA fit, T = 16.8 ± 0.3 mK (p.3).
- **Pulsed L/V scans:** base 10–11 mK; 200 kHz sampling; quality cuts (median cut fraction 2.6% L, 25.0% V); amplitude = maximum of averaged, low-pass-filtered trace (pp.5, 16).
- **Temperature scan:** 10–340 mK, two batches two weeks apart, 40 min equilibration, 2.4 MHz, five repeats per temperature and position (pp.7, 16); non-linear S21 inversion, ring-up forward model, two-component fit with a global LED width of 8.5 µs (pp.8, 28–32).
- **Simulation:** G4CMP, 0.814 eV e–h pair, diffuse reflections, absorption probabilities as in Tables II, III (pp.21–22).
- **Left unstated:** photon number or energy per LED pulse; the filter used for "low-pass filtered" traces; which L-scan settings apply (text and Table I differ); statistical uncertainty of the simulations; fit χ² for the heat-capacity fits; Nb geometry in the simulation beyond "consistent with the mask"; noise or resolution of this device in this setup.

## 5. Supplementary material

None referred to; appendices A–G are part of the PDF.

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims

| # | Claim (short) | Location | Tier |
|---|---|---|---|
| H1 | Signal strongest with LED at the KID; housing features seen | Abstract | 1 |
| H2 | Off-KID response is 34% of on-KID | Abstract, III.B | 2 |
| H3 | Response largely independent of direction | Abstract, III.B | 2 |
| H4 | Discrete sinks (feedline, mounts) unlikely to be the cause; isotropic crystal loss can explain it | Abstract, III.C | 2 |
| H5 | Design is limited by unrecoverable losses in the crystal, not dead metal | Introduction | 2 |
| H6 | Two-component heat capacity fits the response | Abstract, V.A | 2 |
| H7 | Phonon dynamics are not temperature dependent | Abstract, V.B | 2 |
| H8 | Low-temperature response is thermal (constant ΔT), explained by extra heat capacities | V, VI | 3 |

H6 and H8 are presented in the abstract only as "an alternative way" of understanding the response, so the registry entries that carry them (E-03, E-05, E-09) are not marked headline.

## 8. Open questions

- Q-1: Which pulse width and repetition rate were used for the L- and V-scans (p.5 against Table I)?
- Q-2: Why does the clamped V-scan arm fall below the unclamped one beyond about 11 mm (Fig. 2)?
- Q-3: How large are the Nb and Cu sinks per surface encounter compared with the inferred 0.2% (Table II)?
- Q-4: Is the Nb area 7.39 mm² (Table II) consistent with 1.8×10⁵ µm³ at 70 nm (p.2)?
- Q-5: What do ε_off and p_loss become with the ΔT estimator (App. E says about 40% higher)?
- Q-6: Is ΔT constant between 150 and 280 mK (p.10 against Fig. 6)?
- Q-7: Is the response linear in deposited energy (one LED amplitude)?
- Q-8: Does the Schottky term dominate below 150 mK (Fig. 21)?
- Q-9: Is a flat heat capacity expected from TLS?
- Q-10: Does App. B's f_prompt ~3% follow from its own equations?
- Q-11: Why do the position scan (0.34) and the temperature data (≈0.5 at 10 mK) give different ε_off?
