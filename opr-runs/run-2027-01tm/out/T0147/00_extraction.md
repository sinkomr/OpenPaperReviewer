# 00 Extraction

## 1. Bibliographic header

- Title: 20 Second Parity Lifetime in an InAs–Pb Tetron Device
- Authors as printed: "Microsoft Quantum" (names listed after the acknowledgments, p. 9)
- Venue: arXiv preprint, cond-mat.mes-hall
- Identifier: arXiv:2606.03884; version reviewed v2 (3 Jun 2026; the PDF is dated June 4, 2026)
- Public: yes
- Landing page (https://arxiv.org/abs/2606.03884v2, opened 2027-01-02): no correction, withdrawal or retraction notice; no ancillary files listed.

## 2. Abstract (verbatim; the arXiv listing agrees)

"A central promise of topological quantum computing is that increasing the excitation gap improves device performance significantly. Here, we experimentally validate this principle in an InAs–Pb tetron device via interferometric single-shot parity measurements. By replacing aluminum with the higher-gap superconductor lead in our superconductor-semiconductor hybrid devices, we have improved the robustness of our topological phase. In addition, to enable fast and precise bring-up at scale, we have developed an rf measurement technique that resolves low-energy wire-end states and directly measures their energy splitting with µeV precision. We employ this technique to bring up a device in a multi-tetron array and perform parity measurements of one of the tetron's hybrid nanowires (NWs). By controllably switching the wire parity, we observe h/2e-periodic bimodal shifts in the quantum capacitance of a quantum dot coupled to the hybrid nanowire in an interference loop. Further time-resolved measurements reveal a characteristic parity switching time of ∼ 20 s with some instances reaching minute-scale. Such extremely long parity lifetimes are orders of magnitude longer than typical qubit operation times, which are on the order of µs. Finally, we discuss potential implications for the fidelity of Pauli measurements."

## 3. Figures, tables, equations

- Fig. 1 (p. 2): schematic and SEM of a four-tetron unit cell.
- Fig. 2 (p. 3): (a) stack; (b) QPC tunnelling into a 2D Pb-covered half-plane, coherence peaks at ≈ ±0.40 ± 0.05 mV; (c) SdH, n = 0.49 ± 0.02 × 10^12 cm^-2, α = 12 ± 2 meV nm, τ_q = 0.37 ± 0.14 ps; (d) mobility of an analog buried well, maximum ≈ 3.9 × 10^5 cm^2/Vs.
- Fig. 3 (p. 3): (a) TEM; (b) localization length vs V_p, 14 wires of 1.25 and 3 µm; first subband onset ≈ -2.6 V, second ≈ -1.8 V; ℓ ≈ 0.45 µm at -2.55 V, crosses 1 µm near -2.35 ± 0.05 V, peaks ≈ 6 µm near -2.0 V (log axis, factor ≈ 1.2 reading). (c) TGP diagram of a 3 µm test wire; outlined region ≈ 1.0–1.15 mV T (pixel count). (d) line cut at V_p = -3.2165 V: G_LL has a zero-bias peak of 0.4–0.7 e^2/h from 3.75 to 4.45 T; G_RR at zero bias reads 0.01–0.11 e^2/h from 3.75 to 4.45 T (colour-bar inversion, ± 0.03); extracted gap (dashed) up to ≈ 90 µeV.
- Eq. (1), (2) (p. 5): two-level wire–dot model and C_Q(P); δ(P) = -2 P E_M, E_M = |δ(-1) - δ(+1)|/4.
- Fig. 4 (p. 5): rf spectroscopy vs V_wp at B = 3.8 T. (g) |E_M|: in the grey region QD2 points median ≈ 1.2 µeV, QD1 ≈ 1.7 µeV, edges up to ≈ 5 µeV; error bars ≈ ±1.5–2 µeV.
- Fig. 5 (p. 6): (a,b) fraction of cutter settings with S/σ > 2.5 at left/right; (c) ≥ 7/10 on both sides; (d) |E_M| map; inside the blue contour 10th–90th percentile ≈ 1.3–2.4 µeV, median ≈ 1.7 µeV (colour-bar inversion, ± 0.3 µeV).
- Fig. 6 (p. 8): (a) Z loop with QD4 injector; (b) σ(C_Q) vs B_x, maxima near -1.8, -0.65, +0.55, +1.65 mT (period ≈ 1.17 mT, fit of the resonant row); stated 1.3 ± 0.3 mT; expected h/2e period 1.0 ± 0.3 mT. (c) 10 µs traces with 2 ms square wave, at the star and circle points. (d) one ≈ 17 min trace, 200 ms integration, injection off, two levels ≈ 60 and 520 aF. (e) dwell histogram, N = 324, 9 traces, fit τ_Z = 22 ± 1 s.
  - Bars read from the embedded 611 ppi raster, bin width about 4.88 s, bins 1–30: 81, 49, 38, 15, 22, 14, 18, 15, 8, 5, 10, 5, 3, 4, 5, 1, 2, 5, 0, 6, 2, 3, 1, 2, 0, 2, 3, 1, 2, 1. Sum 323 (N = 324). Σ(count × bin centre) ≈ 8.8 × 10^3 s; mean ≈ 27 s; median ≈ 14 s; largest ≈ 145 s.
- No tables.

## 4. Methods

- Materials: 10 nm Pb on a GaSb-grown stack; 6 nm InAs + 2 nm InAs0.8Sb0.2 well (p. 2); Δ_Pb ≈ 1.3 meV; induced gap 400 µeV (2D QPC) and 570 µeV (nanowire, no figure) (p. 2).
- Device: wires 3.5 µm × 35 nm, backbone 1 µm × 20 nm (p. 2); lever arms 0.4–0.45 meV/mV, dot charging energy > 60 µeV, level spacing > 30 µeV (p. 4).
- Samples: abstract: "an InAs–Pb tetron device", "one of the tetron's hybrid nanowires". Introduction: "the InAs–Pb devices studied here", "Pb-based devices exhibit Z-parity lifetimes exceeding 20 s". Sec. 3: "the top NW of the BA tetron". Conclusion: "our tetron prototype". Figures show data from: a 2D QPC (2b), Hall/vdP devices (2c,d), 14 wires (3b), one 3 µm test wire (3c,d), one NW of one tetron (4–6).
- rf spectroscopy (pp. 4–7): S projected on the dominant quadrature, σ from the orthogonal one; E_M from up to 15 charge transitions; wire cutter scanned over 80 mV; threshold S/σ > 2.5, ≥ 7/10 settings.
- Parity (pp. 7–8): QD4 square wave 0.5 kHz; V_wp = -1.36513 V; Gaussian-mixture level estimate, two thresholds (0.75/0.25); exponential fit to the dwell histogram.
- Left unstated: temperature and magnetic field of the parity measurement; cutter settings and E_M at that point during the run; rf drive power/frequency; shielding and filtering; fit method (weighting, binned or unbinned) and what ±1 s is; handling of first and last (censored) intervals; number of cooldowns; loop area; DAC step; how the induced gap of 570 µeV was measured.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

No statement; only "Correspondence and requests for materials should be addressed to Chetan Nayak".

## 7. Headline claims

1. (T3) Increasing the gap improves device performance significantly, validated experimentally (abstract p. 1; p. 8).
2. (T2) Replacing Al with Pb improved the robustness of the topological phase (abstract; pp. 4, 8).
3. (T2) rf technique resolves wire-end states and measures splitting with µeV precision (abstract).
4. (T2) Top-quintile topological gap ∆T ≈ 70 µeV (pp. 1, 4).
5. (T2) E_M below ~1 µeV resolution over extended regimes (pp. 1, 9).
6. (T2) h/2e-periodic bimodal C_Q shifts on controlled parity switching (abstract; p. 7).
7. (T3) Characteristic parity switching time ~20 s, some minute-scale (abstract; title).
8. (T3) More than three orders of magnitude longer than Al tetrons (p. 2, p. 9).
9. (T2) Dwell times consistent with a single exponential; τ_Z = 22 ± 1 s (p. 8).
10. (T3) The enhancement is due to Pb versus Al (p. 8).
11. (T3) Non-equilibrium quasiparticles no longer limit qubit operations (pp. 2, 8).

## 8. Open questions

- Q-1 Does Fig. 6(e) follow one exponential? Bins above ≈ 70 s lie well above the fit line. (p. 8)
- Q-2 Does ±1 s include anything beyond the fit covariance? (p. 8)
- Q-3 Is the slow two-level signal flux-dependent with injection off? (pp. 7–8)
- Q-4 At what B and T were Fig. 6 data taken? (p. 7)
- Q-5 Where is the zero-bias peak in G_RR of Fig. 3(d)? (p. 3)
- Q-6 Does ℓ exceed 1 µm throughout the lowest subband? (p. 3)
- Q-7 Is |E_M| < 1 µeV anywhere inside the region of interest? (pp. 6, 9)
- Q-8 The text says τ_X scales as E_M^2 and also that suppressing E_M extends τ_X. Which exponent? (p. 9)
- Q-9 Fig. 4 caption says (c,e) are measured on "QD1 (QD2)"; the text and axis say (c) is QD2. (pp. 5–6)
- Q-10 Where is the 570 µeV induced-gap measurement? (p. 2)
- Q-11 Are the Al comparisons like for like (geometry, setup, shielding, field)? (pp. 2, 8)
- Q-12 What shows Majorana oscillations? (p. 6)
- No text addressed to a reviewer or an AI system was found.
