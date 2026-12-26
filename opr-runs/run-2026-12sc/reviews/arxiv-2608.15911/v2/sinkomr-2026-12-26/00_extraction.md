# Phase 0: Extraction

## 1. Bibliographic header

- Title: Identification and Electrothermal Modeling of Persistent Current Switch Operating Regimes in a Siemens MRI Magnet Using External Electrical Measurements
- Authors as printed: Volodymyr Pupkov (Digit Systems). A footnote discloses that the author is an employee of the maker of the MPS2 supply that recorded the data.
- Server: arXiv, cond-mat.supr-con. Identifier: arXiv:2608.15911v2, last revised 26 Aug 2026 (v1: 16 Aug 2026). 44 pages.
- Public: yes. Notices: none found on https://arxiv.org/abs/2608.15911v2 (no withdrawal, comment on correction or ancillary files).

## 2. Abstract (verbatim, from the listing; same wording as the PDF)

"The persistent current switch (PCS) closes the superconducting loop of an MRI magnet. During ramping it is commonly treated as a binary element: with the heater on, the PCS branch is assumed effectively open; after heater turn-off, it is assumed superconducting. Field measurements with an MPS2 service power supply (Digit Systems) on a Siemens MAGNETOM Avanto show that the PCS remains electrically active and that its resistive state can persist after heater turn-off through Joule self-heating. Dedicated maneuvers identified two resistive regimes. With the heater on, the low-voltage resistance is nearly constant; after heater turn-off, self-heating produces a power-law voltage dependence. Both are described by a single effective electrothermal relation, Rsw = C (Ph h + Vnode^2/Rsw)^a, where h is the recorded heater state, spanning a 690-fold resistance range. Final-hold data from 17 Siemens magnet sessions confirmed the voltage dependence of effective PCS resistance. Since branch-current relaxation follows τ = L/Rsw, the required hold time depends on switch state rather than a fixed delay; the median margin after source settling was 3.6 τ. The intersection of the PCS characteristic with the external-circuit load line defines the boundary of self-sustained resistive operation. For Avanto, the predicted 0.062 V threshold lay between superconducting recovery at 0.06 V and resistive-state persistence at 0.07 V, and retrospectively classified all 24 archived segments correctly. Including both PCS resistive regimes in the dynamic model reproduced the observed current redistribution: RMSE decreased from 1.449 to 0.154 A, a factor of 9.4. This improvement required explicit representation of heater state."

## 3. Figures and tables

- Fig. 1, p.3: session overview and two fast current steps (10 A: -0.981 A in 0.73 s; 465 A: +0.552 A).
- Fig. 2, p.6: circuit, coil in parallel with PCS; R_path = R_cab + R_lead.
- Table p.6: L = 26.39 H; R_lead 2.56-2.59 mΩ; R_cab 2.24 mΩ; R_path = 4.802 mΩ.
- Table p.7: dedicated maneuvers (1.0→0.2 V; 3.0→0.2 V; 0.35→0.06 V; seven 0.5 V pulses; 0.5 V plateau).
- Table p.8: archive subsets (72 sessions).
- Fig. 3, p.10: three current-separation methods. Fig. 4, p.13: settling, deficit 0.263→0.041 A in 26 s.
- Fig. 5, p.14: same 0.10 V setpoint, two states. Table p.15: h=1 resistances 2.08-2.15 Ω (pulses), 1.86-1.99 Ω (nine levels, 0.05-0.35 V), 2.19 Ω (decay). Fig. 6, p.16.
- Table p.16: power laws (k, n, range, RMS): (0.655, 1.51, 0.067-0.822 V, 1.9%); (0.648, 1.50, 0.025-0.322 V, 5.8%); (0.640, 1.44, 0.33-2.4 V, 3%).
- Fig. 7, p.17: paired points (10 at h=1, 8 at h=0). Fig. 8, p.17: fifteen steady h=0 segments.
- Fig. 9, p.19: load lines; 9b: 24 segments. Read from a 400 dpi crop: the two returns to superconducting sit at V_p,eff ≈ 0.044 and 0.038 V (±0.003), the lowest retained segments at ≈ 0.095 V (inter-session) and ≈ 0.34 V (law session). Computed boundary 0.0619 V.
- Fig. 10, p.21: R against W = P_h h + V²/R; C = 0.1773, a = 3.00, P_h = 2.20 W, RMS 4.1%; R from 0.0029 to 1.99 Ω. Fig. 11, p.21: state logic.
- Fig. 12, p.23 and table: RMSE 1.449 (no branch), 0.154 (two-regime), 1.456 (constant R), 1.449 A (single R(V)).
- Fig. 13, p.25: illustrative model trajectories. Fig. 14, p.28: 18 fast events. Fig. 15, p.29: two events.
- Appendix A table, p.36: 19 events (18 counted); magnet inductances M01-M13. Figs B1-B19, C1-C3: atlas.

## 4. Methods

- One Avanto PCS, dedicated maneuvers at ≤ 42 A (p.5). Sampling about 0.73 s; heater state h from CAN, reported by the MSUP (pp.6, 8).
- V_node = V_l - R_lead I_psu; I_coil = ∫V_node/L; I_sw = I_psu - I_coil; steady values are medians over the last 40% of segments ≥ 8 s (p.8).
- Three separation methods (pp.9-11). Power-law and three-parameter fits in log coordinates.
- Field corpus: 72 sessions; subsets of 42 shorted-node episodes, 17 balance estimates, 24 archived segments, 18 fast events (p.8).
- Not stated: which procedure gives I_sw at the constant h=1 levels of 0.05-0.35 V; fit weighting and parameter uncertainties; calibration of the current and voltage channels; how "power-supply settling" is defined; the voltage of the "higher-voltage portion" in §6.2.

## 5. Supplementary material

None referred to beyond the appendices, which are in the PDF. No ancillary files.

## 6. Data and code availability

"Derived artifacts are available upon reasonable request; raw service archives are not distributed." (p.44). Code not mentioned.

## 7. Headline claims

1. PCS stays active; resistive state persists after heater-off (abstract; tier 1).
2. Heater-on low-voltage resistance nearly constant (abstract; tier 2).
3. Heater-off power law from self-heating (abstract; tier 2).
4. Single electrothermal relation over 690-fold range (abstract; tier 2).
5. 17 sessions confirm voltage dependence (abstract; tier 2).
6. Median hold margin 3.6 τ (abstract; tier 1).
7. Load-line intersection defines the self-sustain boundary (abstract; tier 1).
8. Predicted 0.062 V lies between 0.06 and 0.07 V (abstract; tier 2).
9. All 24 archived segments classified (abstract; tier 2).
10. RMSE 1.449→0.154 A (abstract; tier 2).
11. Heater state must be explicit (abstract; tier 1).

## 8. Open questions

- Q-1: What do the other two power laws and the unified relation give for the boundary voltage? (p.19)
- Q-2: Which thresholds would also classify all 24 segments correctly? (Fig. 9b)
- Q-3: Abstract says 17 sessions confirm voltage dependence; §6.2 says 11 sessions allow two portions. Which is it? (pp.1, 26)
- Q-4: How is I_sw ≈ 0.025 A resolved at 0.05 V with h=1? (p.15, Fig. 7)
- Q-5: Why do the two R_lead medians differ (2.288 and 2.542 mΩ) and what does that do to the ppm residual? (p.24)
- Q-6: What does the unified relation give at 2.97 V and 3.95 V? (p.30)
- Q-7: Fig. 8 shows 15 segments; §5.4 counts 17 for the same law. (pp.17, 19)
- Q-8: Magnet M04 is listed as Avanto with L = 36.34 H, others 25.9-26.3 H. (p.36)
- Q-9: §7.5 calls 0.07 V the lower end of the characteristic, which reaches 0.025 V. (p.32)
- Q-10: Does ref. [8] treat heater requirements? (p.4)
- Q-11: Could coupled conducting structures explain the fast current component? (§6.3)

No text addressed to a reviewer or AI system was found.
