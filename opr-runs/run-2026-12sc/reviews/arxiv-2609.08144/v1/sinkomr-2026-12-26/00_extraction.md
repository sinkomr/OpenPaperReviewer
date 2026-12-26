# Phase 0: Extraction

## 1. Bibliographic header

- Title: "Search for Axion Dark Matter around 15.6 µeV with a Broadly Tunable High-Temperature Superconducting Cavity"
- Authors: Jiwon Lee, Jinsu Kim, Ohjoon Kwon, Saebyeok Ahn, Seonjeong Oh, Sergey Uchaikin, Boris Ivanov, Arjan Ferdinand van Loo, Yasunobu Nakamura, Dojun Youm, SungWoo Youn, HyoungSoon Choi
- Server: arXiv:2609.08144v1 [hep-ex], submitted 8 Sep 2026 (paper dated 9 Sep 2026); comment "For PRL submission". Publicly available.
- Landing page https://arxiv.org/abs/2609.08144v1, checked 2026-12-26: no correction, concern or withdrawal notice; only v1 listed. No ancillary files. The listing title carries raw LaTeX (\texorpdfstring).

## 2. Abstract (verbatim)

"We report an axion dark matter search in the mass range of 15.30–15.85 µeV using a broadly tunable high-temperature superconducting (HTS) haloscope. By soldering substrate-stripped rare-earth barium copper oxide (REBCO) films onto a copper shell, we achieved a quality factor 3–4 times higher than in copper cavities across its tuning band in an 8-T magnetic field. We set robust Frequentist 90% confidence-level exclusion limits on the axion–photon coupling down to 1.3 times the KSVZ coupling, while a complementary Bayesian analysis achieves KSVZ-level sensitivity."

The arXiv listing abstract is the same.

## 3. Figures, tables, equations

- Fig. 1 (p. 2): simulated TEM leakage. (a) |E| of TM010 with the rod off-axis; inset arrows labelled "Current J_s" crossing a seam. Rod centre offset read from the panel ≈ 16 ± 1 mm (scaled to the 103 mm diameter), i.e. near maximum offset. (b) Q_leak of one gap vs seam angle: ≈6×10^11 at 0°, ≈6×10^7 at 5°, minimum ≈5×10^5 near 95°.
- Fig. 2 (p. 2): (a) measured mode map, 3.6–4.1 GHz axis, 0–165 steps; TM010 traced from ≈3.90 to ≈3.68 GHz. (b) Q0, Q_L, β, 3.700–3.833 GHz only: Q0 ≈ (1.7–2.3)×10^5, Q_L ≈ (0.5–0.75)×10^5, β ≈ 1.6–2.9 (all ±0.05×10^5 or ±0.1).
- Fig. 3 (p. 3): (a) readout chain; cavity labelled 47 mK. (b) T_sys and JPA gain, 3.70–4.00 GHz. Pixel reading (±0.01 K): in 3.700–3.833 GHz, min 0.37 K, median 0.39 K, max ≥1.15 K (spike 3.765–3.785; one point off scale); in 3.833–4.00 GHz, median 0.32 K, min 0.27 K. Gain ≈13–16 dB at 3.70–3.765 GHz, 5–12 dB near 3.77 GHz.
- Fig. 4 (p. 5): (a) grand spectrum, threshold 3.718σ, largest excess ≈5.0σ near 3.746 GHz. (b) histogram with Gaussian. (c) 90% C.L. limits / KSVZ. Pixel reading (±0.03): Frequentist envelope median 1.74, minimum 1.28 (15.83 µeV); Bayesian envelope (narrow gap lines excluded) median 1.55, 1st percentile 1.12, minimum 1.06 (15.80 µeV); spike to ≈3.2 near 15.60 µeV. Inset: exclusion 1–30 µeV; RBF&UF near 15.6 µeV ≈5×10^-13 GeV^-1 (±30%), this work ≈(0.7–1.1)×10^-14 GeV^-1.
- Eq. (1) 1/Q_total = 1/Q0 + Σ 1/Q_leak,i. Eq. (2) 1/Q0 ≈ 1/Q_HTS + 1/Q_seam + 1/Q_normal. Eq. (3) T_sys = (T_rx + T_MXC^eff) r/(η_c G_JPA). Eq. (4) Lorentzian fit of JPA gain vs current.

## 4. Methods

- Cavity: inner diameter 103 mm, height 220 mm, "Veff ≈ 1.68 L" (p. 2). Rod: 30 mm copper pipe with caps, axis offset 8 mm from centre ("16-mm eccentric orbit"), Attocube rotator, 1:5 gear, 3.21–4.05 GHz (p. 3). Bottom copper pivot pin; "sapphire tuning axle" (p. 3).
- Tapes: EuBCO 2.5 µm, Ag 1.5 µm, Cu 20 µm; Hastelloy 50 µm mechanically removed (p. 2). Indium soldering at 156 °C onto OFHC 0.5 mm sheet; In-Bi (72 °C) seams (pp. 2–3).
- Operation: mixing chamber ≈35 mK; 8 T NbTi magnet; field ramped to 7.7 or 7.4 T to move the rod (p. 4); check T_cav < 47 mK.
- Readout: flux-driven JPA, G 15–18 dB, HEMT, T_rx ≈2.5–3.0 K by Y-factor (p. 3).
- Data: 25 Dec 2025 – 8 Apr 2026; 3.700–3.833 GHz; 20 kHz steps; 780 s per step; 1.28 MHz/day (p. 4).
- Analysis: 4th-order SG baseline; signal efficiency ⟨η⟩ = 76.04% (Monte Carlo); 19 spurious regions masked ±10 kHz; ρ_a = 0.45 GeV/cm³; threshold 3.718σ, 21 candidate clusters rescanned 50–100 min; target SNR 5.0; Bayesian 10% prior update; systematics 2.2, 0.5, 5.4, 2.0% → 3.1% (p. 4).
- Samples: one cavity, one run; data in Figs. 2–4 are from it.

Not stated: form factor C (only its 2% uncertainty); field average over the cavity; SG window; rod-to-endcap gaps; number of inter-tape seams and their width in this cavity; COMSOL geometry, gap width and depth; copper reference Q; masking criterion; rescan outcomes; T_sys uncertainty per step; η_c definition.

## 5. Supplementary material

None supplied; the text refers to none.

## 6. Data and code availability

"The data that support the findings of this study are available from the corresponding author upon reasonable request." No code statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | Axion search over 15.30–15.85 µeV | Abstract, summary | 2 |
| 2 | Soldered stripped REBCO on copper gives Q 3–4 times copper across the tuning band at 8 T | Abstract | 2 |
| 3 | Broadly tunable (3.21–4.05 GHz) HTS haloscope | Title, abstract, p. 1 | 2 |
| 4 | Frequentist 90% limits down to 1.3 × KSVZ | Abstract | 2 |
| 5 | Bayesian analysis reaches KSVZ-level sensitivity | Abstract | 2 |

## 8. Open questions

- Q-1: What copper Q is the factor 3–4 measured against? (p. 1)
- Q-2: Q0 is shown for 3.70–3.833 GHz only; what supports "across its tuning band" and "3.7–4.0 GHz"? (pp. 1, 3; Fig. 2b)
- Q-3: In a geometry uniform along z, TM010 has no azimuthal wall current or E_φ; what makes Fig. 1 leak? (p. 2)
- Q-4: Fig. 1 appears drawn at ≈16 mm rod offset; does it apply to the search band? (Fig. 1)
- Q-5: Is "well below 400 mK" consistent with Fig. 3b in the search band? (p. 3)
- Q-6: Does the Bayesian envelope reach KSVZ? (Fig. 4c)
- Q-7: "Q0 ∼ 1.4×10^7" (p. 1) and "1.3×10^7" (p. 2), both citing [19]: which? 
- Q-8: C and the average field are not given; is the limit consistent with the radiometer equation? (p. 4)
- Q-9: Does the quadrature sum give 3.1%? (p. 4)
- Q-10: "15.63 µeV (3.77 GHz)": 3.77 GHz is 15.59 µeV. (p. 4)
- Q-11: Is "V_eff ≈ 1.68 L" an effective or a vacuum volume? (p. 2)
- Q-12: What are the rescan results of the 21 candidates, including the ≈5σ cluster? (p. 4)

No text addressed to a reviewer or an AI system was found.
