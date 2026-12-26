# Extraction

## 1. Bibliographic header

- Title: Quantification of ionic losses in perovskite solar cells by experimentally determining the "ion-free" voltage
- Authors as printed: Miguel Torre Cachafeiro, Sharun P. Shaji, Huagui Lai, Fuxiang Ji, Matthias Diethelm, Wolfgang Tress
- Server and identifier: arXiv:2612.16765v1 [cond-mat.mtrl-sci], submitted 10 Dec 2026; listing comment "Letter"
- Publicly available: yes. 16 pages, main text pp. 1-7, references pp. 8-9, Supplementary Information pp. 10-16
- Notices: none on the arXiv listing (https://arxiv.org/abs/2612.16765v1, checked 2026-12-26); no ancillary files

## 2. Abstract

"Lead halide perovskites are mixed ionic–electronic conductors, and their mobile ions remain a critical concern for the development of commercial perovskite solar cells (PSCs). Ionic accumulation is often considered to play an important role when analyzing the source of power conversion efficiency (PCE) losses, either initially after fabrication or with degradation during operation, and device design modifications often target it. However, quantifying the ion-induced performance loss requires a method to approximate the PCE of the equivalent device without ions. Here it is shown how to identify the 'ion-free' voltage (V_IF), i.e. the applied voltage at which the ion-induced change in the electrostatic potential is minimised, using transient ion current (TIC) measurements, commonly known as bias-assisted charge extraction (BACE). V_IF can be identified from the change in slope of the initial TIC signal as a function of preconditioning voltage, which marks the switch in polarity of the ionic accumulation, as demonstrated in drift-diffusion simulations. Equilibrating the device at V_IF and measuring fast before ions can respond provides an experimental route to quantify ionic PCE losses, or gains, relative to the condition at which the net ionic space charge is minimised. The analysis is used to evaluate the influence of thin interfacial layers, such as self-assembled monolayers (SAMs) and bathocuproine (BCP), on the built-in potential and V_IF of PSCs. These findings advance the understanding of electrostatics and ionic effects in PSCs and provide a simple method to experimentally quantify ion-dependent PCE changes."

The arXiv listing abstract ends "ion-induced PCE changes" where the PDF has "ion-dependent PCE changes".

## 3. Figures, tables, equations

Values marked "vector" were extracted from the PDF's vector drawing with the axis ticks as calibration (uncertainty about ±2 mV, ±0.02 %, ±0.3 nS/cm).

- **Fig. 1** (p. 2), simulation, ion density 10^17 cm^-3. (a) pulsed J-V for V_pre; (b) TIC; (c) potential partition; (d) Δφ_PSK vs V_pre, d_TL 5-50 nm, V_IF markers ≈0.92-1.12 V, V_BI = 1.2 V; (e) σ_app with σ_ion line at 6.4e-10 S/cm (read ±0.2e-10).
- **Eq. 1, 2** (p. 3): σ = J_initial/E_bulk,initial; σ_app = (dJ_initial/dV_pre) d_PSK.
- **Fig. 2** (p. 4). (b) V_BI = 1.0 V, ΔE_TL 50-250 meV (vector): V_IF = 0.98, 0.93, 0.85, 0.76, 0.66 V; V50% = 0.89, 0.93, 0.95, 0.87, 0.76 V for ΔE = 50, 100, 150, 200, 250 meV. (c) ΔE = 100 meV, V_BI 0.8-1.4 V (vector): V_IF 0.80, 0.88, 0.93, 0.95, 0.96, 0.96, 0.96 V. (d) 182 random samples, RMSE 0.08 V, r = 0.85.
- **Table S1** (p. 10): PSK 500 nm, ε 22; TL ε 3; anion and cation mobility both 4e-8 cm^2/Vs, densities both 1e17 cm^-3; V_BI 1.2 V.
- **Table S2** (p. 11): random-sweep ranges; 82 samples two mobile species, 101 one (the two add to 183, the figures say 182).
- **Fig. S1** (p. 13): linear-intersection estimate, n = 182, MAE 77 mV, bias -40 mV, RMSE 103 mV; fraction within ±100 mV 70 % (vector, recomputed; MAE and RMSE reproduce).
- **Fig. S2** (p. 14): J_initial vs t_pre at 1 V, one reference device: 0.0016, 0.014, 0.070, 0.180, 0.069, 0.034, 0.033 mA/cm^2 for 0.1 ms to 100 s (read ±0.003). (b) 100 ms transient (vector): J/J_0 = 0.67 at 1 ms, 0.36 at 5 ms, 0.19 at 10 ms; fraction of integrated charge 0.17, 0.55, 0.82.
- **Fig. S3** (p. 14): forward and reverse J_initial; at V_pre = 0.8 V about 0.053 vs 0.035, at 1.0 V 0.137 vs 0.109 mA/cm^2 (read ±0.004); horizontal offset about 0.05 V.
- **Fig. 3** (p. 6). (a-d) J_initial(V_pre); (e) V_IF (vector), mV: reference 714, 804, 826, 873, 880, 916 (mean 836, s.d. 72, n = 6); without SAM 721, 742, 745, 783, 854 (769, 53, n = 5); without BCP 644, 671, 672, 707, 742, 751 (698, 43, n = 6); without both 272, 322, 324, 366, 367, 372 (337, 39, n = 6).
- **Fig. S4** (p. 15): σ_app(V_pre) with baseline, "first observed peak" and V50% markers. Without SAM: two of five curves have a small peak or shoulder near 0.9 V and keep rising to 31 nS/cm at 1.4 V and 48 nS/cm at 1.5 V (vector).
- **Fig. S5** (p. 16): intersection vs V50% for one device per stack.
- **Fig. 4** (p. 7). (a-d) pulsed and QSS J-V, one representative device per stack. Vector values (V_oc in V; J at lowest V in mA/cm^2; P_max in mW/cm^2; FF), V_IF curve then QSS: (a) 1.040, 25.2, 21.5, 0.82 / 1.048, 24.5, 21.8, 0.85; (b) 0.703, 24.6, 11.8, 0.68 / 0.606, 18.7, 6.2, 0.55; (c) 1.012, 24.4, 18.7, 0.76 / 1.032, 23.7, 19.7, 0.80; (d) 0.300, 24.1, 4.1, 0.57 / 0.319, 22.2, 3.8, 0.54. (e) PCE_QSS - PCE_VIF in % (vector): reference mean +0.12 (s.d. 0.18, n = 6); without SAM -5.74 (1.26, n = 5); without BCP +1.17 (0.24, n = 6); without both -0.35 (0.81, n = 6).

## 4. Methods

- Samples: inverted p-i-n ITO/4PADCB/Cs0.05(FA0.95MA0.05)0.95Pb(I0.95Br0.05)3 (1.56 eV)/C60 25 nm/BCP 5 nm/Cu 165 nm, area ≈0.1 cm^2. Four stacks (reference, without SAM, without BCP, without both), "All four device types were fabricated in the same batch, with two substrates per condition" (p. 12). Abstract names SAMs and BCP; results and conclusion name the same four stacks.
- SAM is co-deposited from the perovskite solution (p. 12).
- Simulations: Setfos 6.0 (Table S1); random sweep (Table S2).
- TIC: Keithley 2636B; 100 ms at V_pre, then 0 V for 2 s at 50 µs sampling; V_pre -0.4 to 1.5 V (step 0.05 V in the figures); 10 s at 0 V between steps; 100 s after autoranging; FFT removal of 40-60 Hz and harmonics plus rolling average 5-13 points (pp. 12-13).
- Scan order: Methods, "executing the reverse scan prior to the forward scan" (p. 12); Fig. S3 caption, "first on a forward scan from negative to positive voltages, and subsequently in reverse" (p. 14).
- V_IF extraction: V50%, half-maximum of the first σ_app peak above the low-V_pre baseline (Fig. S4).
- Pulsed J-V: 1 sun AM1.5G, V_pre -0.05 to 1.2 V, 100 ms dwell, 5 ms pulse width, 50 ms period (p. 16).
- Unstated: instant within the 5 ms pulse at which current is read; the definition of σ_baseline; fit windows of the intersection method; which J_initial sweep (forward or reverse) is analysed; rule for choosing representative devices; exclusions (some stacks show 5 points of a possible 6 or more); absolute PCE, V_oc, J_sc, FF per device; illumination for J_sc calibration mismatch; temperature and atmosphere of measurements.

## 5. Supplementary material

Supplied within the PDF (Methods, Tables S1-S2, Figs. S1-S5). Nothing referred to is missing.

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims

1. V_IF can be identified from the change in slope of J_initial(V_pre) (abstract). Tier 2.
2. Random-parameter simulations: V50% within 100 mV of V_IF for most cases (p. 5). Tier 2.
3. Equilibrating at V_IF and measuring fast quantifies ionic PCE losses or gains (abstract). Tier 2.
4. The analysis evaluates the influence of SAM and BCP on V_BI and V_IF (abstract). Tier 2.
5. V_IF drops remarkably without both layers (p. 5). Tier 2.
6. Removing SAM or BCP produced opposite trends in ionic PCE change (p. 7). Tier 2.
7. TIC provides V_IF simply and reliably (p. 7). Tier 2.
8. The analysis compares contact properties independently of recombination (p. 7). Tier 2.

## 8. Open questions

- Q-1: Is the TIC preconditioning time of 100 ms an equilibrium, given that J_initial peaks there and falls on both sides? (p. 14)
- Q-2: Do ions stay frozen during a 5 ms pulse when the TIC decays on the same timescale? (pp. 14, 16)
- Q-3: How does V_IF change if the global rather than the first σ_app peak is used for the without-SAM devices? (p. 15)
- Q-4: Are differences of about 70 mV between stacks resolved, given device scatter and about 80-100 mV method error? (pp. 5, 6, 13)
- Q-5: Can a V_IF change be read as a V_BI change when offsets also move V_IF? (p. 4)
- Q-6: Is V_IF checked against any independent measurement on the same devices? (pp. 5-7)
- Q-7: Does the without-BCP PCE gain come from V_oc, as stated? (pp. 5, 7)
- Q-8: Which scan order was used? (pp. 12, 14)
- Q-9: Is σ_ion in Fig. 1e consistent with two equally mobile species in Table S1? (pp. 2, 10)
- Q-10: Where is data or code? Where are absolute PCE values? (p. 7)
- Q-11: Table S2 gives 82 + 101 = 183 samples against 182. (p. 11)
