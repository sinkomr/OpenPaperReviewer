# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Always-on, highly efficient microwave photon detector based on a superconducting artificial molecule
- **Authors as printed:** Vyom Kulkarni, Mohammed Ali Aamir, Simon Sundelin, Simone Gasparinetti
- **Venue:** arXiv preprint (quant-ph). **Identifier:** arXiv:2608.12972v1, submitted 13 Aug 2026 (title page dated 14 Aug 2026). 14 pages, 10 figures. Publicly available.
- **Notices:** arXiv abstract page opened 2026-12-26: only v1 listed; no withdrawal, correction or ancillary files seen. No published version looked for beyond the arXiv page (no journal reference or DOI listed there).

## 2. Abstract (verbatim, from the listing; TeX as given)

"Efficient detection of single microwave photons is a key capability for emerging quantum technologies. Yet, it remains far less developed than its optical domain counterpart. Realizing detectors that simultaneously achieve high efficiency, low dark counts, and continuous operation has proved challenging. Existing detectors operate cyclically, forcing a trade-off between efficiency and duty cycle. Here, we demonstrate a continuously operated microwave single-photon detector based on a superconducting artificial molecule. In our scheme, an incoming photon is captured by a bright state of the molecule and then transferred to a long-lived dark state via a driven-dissipative process. Photon ``clicks'' are revealed as quantum jumps in the continuously monitored dark state. We observe a cyclic detection efficiency of $0.73$, and a continuous detection efficiency of $0.47$ over a $5\,\mathrm{MHz}$ instantaneous bandwidth, with a $1\,\mu\mathrm{s}$ temporal resolution and a $15\,\mu\mathrm{s}$ dead time. By overcoming the trade-off between efficiency and duty cycle, this approach establishes continuous microwave photon detection for quantum sensing, quantum thermodynamics, and fundamental physics."

The abstract in the PDF matches.

## 3. Figures, tables and equations

Values "read" were taken from panels rendered at 350 to 600 dpi.

- **Fig. 1 (p. 2):** level scheme, layout, symmetric-mode reflection at three probe powers with global fit, readout phase for g and a, reflection with pump at three powers (dip reaches about −35 dB at −18 dBm).
- **Fig. 2 (p. 3):** cyclic detection. (b) p_a vs mean photon number: inset linear fit gives η_cyc = 0.727; p_a(0) = 0.025; saturation about 0.80 to 0.83. (c,d) single-shot histograms. (e) η_cyc vs pulse duration 50 to 2000 ns: data 0.20 at 50 ns, about 0.79 ± 0.01 at 500 ns, about 0.83 ± 0.02 at 2000 ns; theory curve about 0.51 at 150 ns and 0.88 at 2000 ns. (f) η_cyc vs delay: about 0.82 ± 0.01 at zero delay, τ = 18.3 µs.
- **Fig. 3 (p. 5):** continuous detection. (b) 2 ms filtered trace, threshold 0.6, 10 jumps. (c) jump rate vs flux 0 to 10 kHz, slope η_cont = 0.47, intercept 1.3 kHz. (d) η_cont vs Γm/2π, seven points (read, ±0.01 MHz, ±0.005): (0.025, 0.216), (0.05, 0.342), (0.10, 0.470), (0.20, 0.438), (0.40, 0.395), (0.80, 0.315), (1.58, 0.231). Theory peaks 0.505 near 0.11; about 0.26 at 0.8 and 0.17 at 1.58.
- **Fig. 4 (p. 8):** wiring. **Fig. 5 (p. 9):** readout histograms; F = 0.9474, ε(g→a) = 0.005, ε(a→g) = 0.0476.
- **Fig. 6 (p. 10):** pump frequency (4.946 GHz), Γ2−/2π = 1.32 MHz, Ω_p/2π = 2.17 MHz.
- **Fig. 7 (p. 12):** η_cyc vs photon frequency, Lorentzian, peak about 0.70 ± 0.01, FWHM 5.37 MHz.
- **Fig. 8 (p. 12):** n̄ calibration, linewidth vs n̄ (0.33 to 4.1 MHz HWHM), histogram at n̄ = 2.6. **Fig. 9 (p. 13):** dwell times in a, τ = 15.02 µs, at flux 10⁴ /s and Γm/2π = 0.8 MHz. **Fig. 10 (p. 14):** 2χs/2π = 0.837 MHz.
- **Table I (p. 11):** Γs/2π 7.26, Γ2−/2π 1.32, Ω_p/2π 2.17, χa/2π 0.434, κr/2π 1.8 MHz; η 0.11; t_int 5 µs.
- **Eqs.:** (1) dark rate = κD η_cyc n_th/4 (p. 4); (2),(5) η_cont = F η_abs; (3),(4) reflection and power; (6) coherence decay; (7) H_eff; (8),(9) η_abs; (10) F = 1 − erfc(½√(ηΓφ t_int)); (11) η = SNR²/8β.

## 4. Methods

- **Sample:** one device (two coupled flux-tunable transmons, filter and readout resonators; Al on Si, p. 8). Every figure is from it. No sample list beyond this.
- **Setup:** dilution refrigerator at 8 mK; waveguides S (HEMT) and A (TWPA + HEMT); Presto transceiver; VNA.
- **Cyclic:** 50 µs pump, Gaussian pulse (500 ns) at end of window, single-shot readout (1 µs, App. C, 20000 shots per state).
- **Continuous:** continuous pump and readout; 1 µs bins; matched filter, five-tap exponential kernel (25 taps at the two lowest Γm); constant threshold; 1 s records (App. G, H).
- **Calibrations:** input attenuation from power-dependent reflection (App. B); n̄ from ac-Stark shift; η from SNR (App. G).
- **Unstated:** uncertainties on any efficiency, rate, bandwidth, dead time; threshold value rule and its choice; how close-spaced jumps are counted; whether pump and photon frequencies were retuned as the readout power (and ac-Stark shift) changed; how η_cyc is computed in Fig. 2e,f; the pulsed model behind the Fig. 2e curve; number of shots in Fig. 2b; record length and repetitions for Fig. 3c,d; pump-off dark counts in continuous or cyclic mode.

## 5. Supplementary material

None referred to and none supplied. Appendices A to I are in the PDF.

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims

1. Continuously operated single-photon detector demonstrated; clicks seen as quantum jumps (abstract; Sec. II C). Tier 2.
2. η_cyc = 0.73 (abstract). Tier 2.
3. η_cont = 0.47 (abstract, Sec. III). Tier 2.
4. Dark count 1.3 kHz (introduction, Sec. III). Tier 1.
5. 5 MHz instantaneous bandwidth in continuous detection (abstract). Tier 2.
6. 1 µs temporal resolution (abstract). Tier 2.
7. 15 µs dead time (abstract). Tier 2.
8. Existing detectors operate cyclically (abstract). Tier 1.
9. First continuous microwave photodetector that resolves single photons (Sec. III). Tier 3.
10. Overcomes the efficiency and duty-cycle trade-off (abstract). Tier 2.
11. Establishes continuous detection for sensing, thermodynamics, fundamental physics (abstract, Sec. III). Tier 2.

Phase 3 settled items 8 and 9 as framing claims, not headline claims (see D-01 and D-03).

## 8. Open questions

- Q-1: Why does η_cyc read 0.727 (Fig. 2b), about 0.79 (Fig. 2e, 500 ns), 0.82 (Fig. 2f, zero delay) and 0.70 (Fig. 7 peak)? (pp. 3, 12)
- Q-2: Does the model of App. E give unity for long pulses, as Sec. II B says? (p. 4)
- Q-3: What supports 1 µs temporal resolution when the filter and model use 5 µs? (pp. 5, 11)
- Q-4: Was the 5 MHz bandwidth measured with the readout on? (p. 12)
- Q-5: Is the 15 µs dead time valid at the Γm where η = 0.47? (p. 13)
- Q-6: Were drive frequencies retuned against the ac-Stark shift (0.84 MHz per photon on s)? (p. 14)
- Q-7: Why is |s⟩ given excess broadening w_φ/2 when App. I says it broadens comparably to |a⟩? (p. 11)
- Q-8: Is 33 mK computed from 100% or 80% of the dark counts? (p. 4)
- Q-9: Are there earlier continuous single microwave photon detectors? (abstract, p. 5)
- Q-10: Where are the data? (whole paper)
- No text addressed to a reviewer or AI system was found.
