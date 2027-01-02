# Extraction

## 1. Bibliographic header
- Title: Microwave calibration and temperature response of granular aluminum grown on room-temperature and cooled substrates (the arXiv listing has "substrate", singular)
- Authors: Aron Klevansky, Shay Hacohen-Gourgy
- arXiv:2612.17653v1 [quant-ph], submitted 10 Dec 2026; public
- Notices: none found on the arXiv abstract page (opened 2026-12-26). No ancillary files listed.

## 2. Abstract (verbatim)
"Accurate kinetic-inductance estimates are essential for granular-aluminum microwave circuits. We compare the standard transport estimate with resonator measurements for six films grown on room-temperature or cooled substrates, each supplying a Hall bar and eight coplanar-waveguide resonators. With measured device widths, a coupling-capacitance correction and the midpoint transition temperature, the two determinations agree within 8% for all six films. Microwave values reach 4.01 nH/□ for a room-temperature film and 2.06 nH/□ for a cooled-substrate film, at resistivities up to 2.4 × 10^4 µΩ cm. In the three most resistive films the low-temperature frequency decrease exceeds the Mattis–Bardeen prediction for a gap near the weak-coupling value tenfold at 0.3 K; interpreted inductively, its logarithmic slope is about 3 below 0.3 K and steepens with temperature, so no single power law describes it. Agreement of the low-temperature inductance with transport thus coexists with a temperature response beyond the activated description, relevant to both circuit design and the electrodynamics of granular superconductors."
The listing abstract has the same content.

## 3. Figures, tables, equations
- Eq. (1), p.1: L_tr = ħR_n/(πΔ0), Δ0 = 1.764 k_B T_c,50.
- Fig. 1, p.3: R(T) of six Hall bars with logistic fits. At 4 K the fit lines sit about 4% above the data for C, D, E (read at 600 dpi: D 25.2 vs 24.2, E 17.8 vs 17.0, C 11.9 vs 11.45, in 10^3 µΩ cm, ±0.2).
- Fig. 2, p.3: resonance frequency vs ℓ/w; A 5.1–6.6, B 3.6–4.8, C 1.5–2.1, D 1.35–1.8, E 1.7–2.3, F 4.0–5.2 GHz.
- Eq. (2), p.3: f0 = ½[(C'ℓ+2C_c)(L'_g+L/w)ℓ]^(-1/2). Eq. (3): η_s.
- Table 1, p.4: t, w_HB, w, ρ, R, T_c, ΔT_c, L_tr, L_mw, ratio. L_tr/L_mw (nH/□): A 0.320/0.312; B 0.685/0.738; C 4.16/4.01; D 1.97/2.06; E 1.34/1.37; F 0.291/0.285.
- Fig. 3, p.5: L_mw vs L_tr; η_s vs ρ, with design-dimension values.
- Table 2, p.8: Δ_MB/k_B 3.95, 3.80, 3.21, 3.00, 3.03, 3.98 K (A–F); b C 3.3, D 3.1, E 3.5; b_0.30 3.0, 3.0, 3.3; b_0.40 3.7, 3.6, 3.9; χ²ν,MB; ΔAIC.
- Fig. 4, p.7: 1−Θ(T)/Θ(Tb) for F, C, E, D with power-law and MB fits (vector graphic).
- Fig. 5, p.9: δf/f for A, B, F below 0.4 K.
- Eqs. (4)–(8), pp.9–14: resistance ratio test; Pearl length; coupling Q; stiffness from frequency; MB low-T form.
- Supp. Figs. 1–6 (TEM grains, EDS line scans, SEM, resonator fits, window dependence, baseline bias); Supp. Tables 1–7.

## 4. Methods
- Films: e-beam Al with admitted O2; A–C room temperature, 22–24 nm, lift-off; D–F 96–99 nm, ~113 K, wet etch (pp.11).
- Samples by section: abstract "six films"; methods A–F; results and conclusion A–F. TEM: sample C and one other 150 nm cooled film (not among the six). Figures show: Fig.1–3 all six; Fig.4 C, D, E, F; Fig.5 A, B, F.
- Transport: four-terminal 0.5–4 K; R_n at 4 K; logistic fit midpoint (p.12).
- Resonators: eight half-wave CPW per chip, "aluminum feedline and ground plane"; base 12–16 mK (74 mK E); circle fits for f_r; least-squares notch fits for Q; VNA −70 to −40 dBm, line attenuation uncalibrated (p.12).
- Temperature sweeps: 28 temperatures to 600 mK, 46 resonators; frequency floors 100 kHz (A–C), 50 kHz (D–F) (p.14).
- Left unstated: how and when the Al feedline and ground plane were deposited and patterned; substrate surface preparation; Hall-bar measurement current; thermometer calibration; raw data (on request).

## 5. Supplementary material
Supplied in the same PDF (Notes 1–7, Figs. 1–6, Tables 1–7). Nothing referred to is missing.

## 6. Data and code availability
"available from the corresponding author upon reasonable request" (both).

## 7. Headline claims
1. Transport and microwave L agree within 8% for all six films (Abstract; p.4). Tier 2.
2. Microwave values reach 4.01 and 2.06 nH/□ at up to 2.4×10^4 µΩ cm (Abstract). Tier 2.
3. Low-T frequency decrease in C, D, E exceeds MB tenfold at 0.3 K (Abstract; p.6). Tier 2.
4. Log slope about 3 below 0.3 K, steepening; no single power law (Abstract; p.6). Tier 2.
5. Inductance agreement coexists with a temperature response beyond the activated description (Abstract). Tier 2.

## 8. Open questions
- Q-1: When was the Al feedline/ground layer made, and did it add bakes or etches to the resonator chips that the Hall bars did not see? (p.12)
- Q-2: Feedline gaps on etched chips are narrower than drawn although wet etching widens gaps; is the feedline a separate layer? (p.S2)
- Q-3: Do the listed D–F pressures (6.6, 6.9, 7.1) and resistivities (24140, 16920, 4932) support "does not order"? (p.11)
- Q-4: Does the logistic fit of R(T) describe the data well enough for the 10/90% points? (Fig.1)
- Q-5: Does an activated term plus a power law describe C, D, E? (p.6–8)
- Q-6: Is the O signal at the silicon interface of the cooled film an oxide layer? (Supp. Fig. 2b)
- Q-7: Are χ²ν values meaningful with an assigned error floor? (p.14)
