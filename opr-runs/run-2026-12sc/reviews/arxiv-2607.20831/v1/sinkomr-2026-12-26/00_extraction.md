# 00 Extraction

## 1. Bibliographic header

- Title: SQUID Readout of a High-Q Superconducting LC Resonator
- Authors: Roman Kolevatov, Saptarshi Chaudhuri, Lyman Page
- Venue: arXiv preprint (physics.ins-det), 10 pages, 6 figures, 1 table
- Identifier: arXiv:2607.20831v1, submitted 23 July 2026; publicly available
- Notices: none found on https://arxiv.org/abs/2607.20831v1 (no withdrawal or erratum; v1 only; no ancillary files)

## 2. Abstract (verbatim, p. 1)

"We demonstrate the readout of a superconducting LC resonator, with Q ≈ 2 × 10^6 at approximately 250 kHz, using a dc SQUID followed by a SQUID series-array amplifier readout chain. We find that Q depends on the SQUID flux-bias point, increasing near the shallow-slope point of the SQUID modulation curve and decreasing near the steep-slope point, consistent with the previously observed SQUID damping effects. From this variation, we infer the SQUID effective input impedance. We further infer the effective temperature of the resonator circuit from the resonance peak in the noise spectrum and show that it also depends on the SQUID flux-bias point, suggesting a possible contribution from SQUID back-action noise. This system provides a working prototype for future experiments based on lumped-element resonators with SQUID readout, in particular low-mass axion searches within the DMRadio program."

The arXiv listing abstract has the same content (PDF prints "≈ 250 kHz").

## 3. Figures, tables, equations

- Fig. 1 (p. 2): circuit: injection loop, resonator (L0, C0, R0), pickup loop Lr, SQUID, series array, LNA. Caption: Q0 is measured with a separate direct room-temperature readout loop not shown.
- Table I (p. 2): L0 = (750 ± 1) µH; C0 = (546.7 ± 0.7) pF; R0 = (0.65 ± 0.03) mΩ; Q0 = (1.79 ± 0.09)×10^6; fr,0 = (248552.219 ± 0.001) Hz; Minj = (98 ± 4) nH; Mr = (68.85 ± 0.02) nH; Lr = (609.2 ± 0.2) nH; Min = 690 pH; Mfb = 30 pH; MSA,in = 104 pH. The last three carry no uncertainty; caption cites [28].
- Fig. 2a (p. 3): smoothed V(Φ) over two periods. Fig. 2b: noise spectrum 10 kHz–1.5 MHz at the shallow-slope point, left axis µΦ0/√Hz, right axis nV/√Hz. Band ≈ 0.45 µΦ0/√Hz; spurs near 14, 35, 250 kHz and 1.35 MHz (read ± 5%). Decade length measured at 600 dpi: left 276 ± 3 px, right 303 ± 3 px.
- Fig. 3 (p. 4): Q, fr, |dV/dΦ|norm against flux bias at 307 mK. Q from 1.51 to 1.99 (×10^6, ± 0.01); fr from 248551.840 to 248551.944 Hz (± 0.003), p-p 104 ± 4 mHz (smoothed curve ≈ 91 mHz); |dV/dΦ|norm maxima 1.0 (near Φ = 0.99) and 0.54 (near 0.33), minima near 0.12 and 0.73.
- Fig. 4 (p. 4): RSQ from −5.6 to +8.1 mΩ (± 0.2); zero crossings near Φ = 0.18 and 0.75. LSQ − ⟨LSQ⟩ from −16 to +33 nH (± 1); smoothed curve −13.5 to +29.5 nH.
- Fig. 5 (p. 5): noise peaks. Shallow (0.6): Tfit = 7.2 K, Qfit = 2×10^6, floor 0.39 µΦ0/√Hz, peak ≈ 31 µΦ0/√Hz. Steep (1.0): Tfit = 4.8 K, Qfit = 1.6×10^6, floor 0.69, peak ≈ 23. Dashed: expectation at 307 mK and R0 = 0.65 mΩ, peak ≈ 6.
- Fig. 6 (p. 7): SQUID plus input coil replaced by series RSQ, LSQ.
- Eqs. (1) (main text, unnumbered) and (A4), (A5): RSQ ≃ −(Lr²/Mr²) R0 δQ/Q0; LSQ ≃ −2 (Lr²/Mr²)(L0 − Mr²/Lr) δfr/fr0. Eqs. (2), (3), (A6), (A7): flux average of LSQ and its range −33 to 16 nH. Eq. (4) (p. 6): Lorentzian noise model, sqrt(4 kB Teff/R) (Min Mr/Lr) / sqrt(1 + (2Q (f−fr)/fr)²). Eqs. (A1)–(A3): equivalent impedance.

## 4. Methods

- Sample: one resonator, one SQUID channel of an 11-channel multiplexer plus series array [28, 29]. NbTi rectangular solenoid (N ≈ 120, A ≈ 7740 mm², l ≈ 121 mm) on sapphire rods with Al 1100 frame; Al 1100 parallel-plate capacitor (197 mm, 0.6 mm gap); 5N Al shield; 307 mK sorption fridge (p. 2–3). The same single device is used everywhere; no sample list differs between sections.
- Q sweep: feedback current 0 to ≈ 140 µA (≈ 2 Φ0), 200 points; |dV/dΦ| from a 0.02 Φ0pp calibration tone; ringdown with ≈ 1 µA injection at 248510 Hz; mixed to 1 kHz; adaptive number of averages; points with |dV/dΦ|norm ≲ 0.01 excluded (p. 4).
- Q0: after the sweep, SQUID unbiased, five coherently averaged ringdowns (p. 4).
- Noise: two bias points; 2.2 h per point; fs = 3 MHz, N = 256×1024×1024 (89 s, 11 mHz); window ± 1.25 kHz; each trace fitted with Eq. (4) plus floor; 2σ MAD rejection on Q, fr, Teff, floor; traces aligned by fitted fr, PSD averaged, refitted (p. 6).
- Filter test: cold current filter at resonator input; Q = (9.7 ± 0.3)×10^5, Teff ≃ 2 K; no data shown (p. 6).
- Left unstated: uncertainties on Teff, Qfit, per-point Q and fr; number of traces taken and retained; how fr is obtained from ringdown; filter design and temperature; how Min, Mfb, MSA,in were obtained; source of L0, Lr, Mr uncertainties; time stability between the two noise runs; SQUID parameters (inductance, shunt resistance, bias).

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Readout of a resonator with Q ≈ 2×10^6 near 250 kHz through SQUID + series array (abstract, conclusion). Tier 2.
2. Comparably high Q not previously reported for SQUID-coupled resonators at hundreds of kHz (p. 1). Tier 2.
3. Q depends on flux bias: higher at shallow, lower at steep slope (abstract, Fig. 3). Tier 2.
4. SQUID effective input impedance inferred from the variation (abstract, Sec. III A). Tier 2.
5. Effective temperature inferred from the noise peak (abstract, Sec. III B). Tier 2.
6. Teff depends on flux bias, suggesting SQUID back-action (abstract, conclusion). Tier 2.
7. Q remains sufficient for a low-mass axion search (conclusion). Tier 2.
8. The system is a working prototype for such experiments (abstract). Tier 1.

## 8. Open questions

- Q-1: Does Ref. [28] give the values of Min and MSA,in in Table I? (p. 2)
- Q-2: Appendix calls δQ/Q0 ≃ 0.3 the largest deviation; Fig. 3 and Table I give 0.16. Which is meant? (p. 5, 8)
- Q-3: δfr/fr0 ≃ 2×10^-7 against |fr − fr,0|/fr,0 ≈ 1.1–1.5×10^-6 from Fig. 3 and Table I? (p. 5)
- Q-4: LSQ p-p 44 nH against extrema −16 to 33 nH (49 nH); fr p-p 111 mHz against 104 mHz read from Fig. 3. (p. 5)
- Q-5: Is the flux-bias dependence of Teff more than the change of damping at constant noise EMF? (p. 6)
- Q-6: Is intrinsic SQUID back-action large enough for a several-kelvin Teff? (p. 6)
- Q-7: With the input filter, why does the SQUID-induced Q modulation vanish if RSQ is in the readout loop? (p. 6)
- Q-8: Why does the flux-noise floor rise (0.39 to 0.69 µΦ0/√Hz) at the point of higher gain? (Fig. 5)
- Q-9: Do the two axes of Fig. 2b describe one linear conversion? (p. 3)
- Q-10: Is the thermometer on top of the shield (p. 6) or on the copper plate under the resonator (Fig. 5 caption)?
- Q-11: Why is Q0 here (1.79×10^6) below the (2.06 ± 0.02)×10^6 reported for the resonator in [27]?
- Q-12: Do [5], [6] concern resonators used in low-field MRI? (p. 1)

No text addressed to a reviewer or an AI system was found.
