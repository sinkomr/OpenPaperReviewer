# Extraction

## 1. Bibliographic header

- Title: Autonomous cooling of Kerr-cat qubits to minutes-long bit-flip times
- Authors: Sergey Hazanov, Mikhail Svintsov, Uri Goldblatt, Barkay Guttel, Fabien Lafont, Serge Rosenblum
- Venue: arXiv preprint (quant-ph), arXiv:2611.04868v1, submitted 3 Nov 2026 (dated 4 Nov 2026 in the PDF); publicly available; 32 pages.
- Landing page https://arxiv.org/abs/2611.04868v1: no correction, withdrawal or retraction notice; only v1; no ancillary files listed.
- Scope check: the paper reports new measurements (experiment). Reviewed.

## 2. Abstract (verbatim, from the PDF)

"Quantum error correction becomes more hardware efficient when physical noise is strongly biased towards one error channel [1–4]. Cat qubits realise such a bias by encoding information in two opposite coherent states of a superconducting oscillator, so that bit flips are exponentially suppressed with photon number while phase-flip rates increase only linearly [5, 6]. In Kerr-cat qubits, a driven double-well potential confines these states and enables fast coherent control, but excitations can induce interwell switching, limiting bit-flip times to milliseconds [7–9]. Here we show that the nonlinear interaction generating the confinement can also cool these excitations. When an intrawell transition becomes resonant with a lossy readout mode, excitations are transferred out of the qubit and dissipated, as established by spectroscopy and relaxation measurements. We observe the predicted exponential scaling of Kerr-cat bit-flip times with photon number, reaching 450 s—over five orders of magnitude beyond previous demonstrations. Phase-flip rates remain consistent with intrinsic photon loss at operating points with seconds-long bit-flip times. We further demonstrate fast Z gates without measurable degradation of bit-flip protection and single-shot readout with a bit-flip probability below 10−6 per measurement. Autonomous cooling thus brings minutes-long bit-flip protection to Kerr-cat qubits while retaining fast coherent control, without additional cooling drives or circuit elements."

The listing abstract differs only in spelling (realize) and omits the citation marks.

## 3. Figures, tables, equations

- Fig. 1 (p.2): schematic of the double well, cooling cycle, circuit, drive plane.
- Eq. (1) (p.3): beam-splitter term 2 g21 √n̄ Î⊗(d b† + h.c.).
- Fig. 2a (p.3): spectroscopy at δb/2π = 93.5 MHz, K/2π = 1.97 MHz; avoided crossings at ω01 = δb and near ω02 = 2δb. Fig. 2d: T1 of first excited manifold against ε2/K; filled points fall to ≈0.6 ± 0.1 µs near ε2/K ≈ 6.5 (read); grey lines at κb⁻¹ (≈0.25 µs) and (κb/2)⁻¹ (≈0.49 µs); off resonance filled points 1–2.9 µs; open symbols 0.25–0.6 µs.
- Fig. 3a (p.4): TX colour map in (δb, εsq) at one flux bias; resonance markers; n̄ contours 10–50; hatched cells TX > 1 min. Fig. 3b: TX = 519 ± 38 ms (n̄ = 22.4), 15.4 ± 1.9 s (n̄ = 27.3), > 100 s (n̄ = 33.8).
- Fig. 4a (p.5): TX against n̄ at 19 points, 11 readout-resonance and 8 Purcell-resonance, plus one open diamond (448 s). Read at 300 dpi (±0.1 decade, n̄ ±0.2): readout (7.4, 5.1e-5 s), (10.3, 1.1e-4), (13.5, 8.2e-4), (16.3, 3.5e-3), (16.8, 6.7e-3), (17.2, 2.6e-2), (19.4, 0.18), (22.4, 0.52), (24.2, 3.5), (29.2, 3.1), (32.7, 44); Purcell (20.3, 2.7e-2), (22.3, 0.30), (25.6, 0.74), (28.6, 26), (28.8, 16), (29.4, 1.2e2), (32.7, 1.6e2), (33.7, 2.1e2). Stated: 52 ± 3 µs at n̄ = 7.4; factor 1.82 ± 0.06 per photon.
- Fig. 4b (p.5): TZ (ns, read ±5 ns) at (7.4, 377), (10.3, 357), (13.5, 353), (16.3, 324), (16.8, 233), (17.2, 140), (19.4, 212), (22.4, 208), (24.2, 113); dashed line Eq. (5) with T1 = 8.2 ± 1.6 µs, nth = 0.185.
- Fig. 5 (p.6): a, Z Rabi map, 62.64 ± 0.03 MHz, decay 94 ± 1 ns, |⟨Y⟩| ≲ 0.07; b, TX = 0.64 ± 0.03 s idle, 0.65 ± 0.04 s driven; c, 2.3e8 readouts of 4 µs at n̄ = 33.8; d, TX against readout interval, QND-ness 99.99995 %.
- Eq. (5) (p.10): TZ = T1 / {2[(1+2nth,a) n̄ + nth,a]}.
- Table S1 (p.14): ωa/2π = 3.757 GHz (5.70 V); L/2π = 216 MHz (36.2–281.5); K/2π = 1.97 MHz (1.52–1.99); g21/2π = 0.74 ± 0.10 MHz; κb/2π = 0.645 MHz; κp/2π = 0.85 MHz; T1 = 6.9 ± 0.8 µs (5.70 V), per-flux means 3.4–9.9 µs; p1 = 12.6–13.9 %.
- Fig. S4 (p.19): fitted drive calibration against simulated transmission. Fig. S5: click records; 13 flips in 11 ks at D = 10 ms. Fig. S6 (p.21): readout histograms and spectra. Fig. S7: two X(π/2) gates. Fig. S9: p1 measurement. Fig. S10: n̄ at resonance against L/5K. Fig. S11: readout correlation map with unassigned resonance lines. Fig. S12–S13: multilevel anticrossings and simulated time to first readout-photon loss (no oscillator decay). Fig. S14: filter anticrossings.

## 4. Methods

- Sample: one device (Al on Si), SNAIL oscillator ωa/2π = 3.667–3.789 GHz, readout ωb/2π = 7.297 GHz, filter ωp/2π = 7.187 GHz; 10 mK.
- Samples list: abstract and conclusion name no sample; Methods and SI describe one device; all data figures are from it.
- Readout: cat-quadrature, 4 µs; "dynamical" protocol (read at a higher squeeze amplitude, ramp 1.2 µs, hold, ramp back).
- T1 (Fig. 2d): π pulse, 120 ns ramps, dispersive readout, single-exponential fit.
- TX: single exponential with zero offset to ⟨Z(t)⟩.
- TZ: Ramsey with Kerr-refocusing X(π/2) gates played at lower amplitude; cross-checked against a phase-modulated gate at n̄ = 13.5 (354 ± 45 and 351 ± 67 ns).
- Scaling fit: unweighted least squares of ln TX against n̄, both resonances together.
- Click records: 62 flips in 15 h for D > 10 ms; Poisson maximum-likelihood fit, TX0 = 448 ± 57 s, pflip = (5.2 ± 0.3)e-7, quoted (5 ± 1)e-7 after scaling by √(25.5/5).
- n̄: two-mode diagonalisation fitted to spectroscopy (free: g21, drive calibration); uncertainty from K (≥5 %).

Not stated: hold-time range and number of repetitions for the individual Fig. 4a and Fig. 3a lifetime traces; per-operating-point T1, K, g21 table for Fig. 4; readout-mode thermal occupation nth,b; number of cooldowns; lifetime data with the cooling absent at matched (Δ, n̄).

## 5. Supplementary material

Supplementary Information (Secs. S1–S10, Figs. S1–S14, Table S1) is part of the PDF and was read. Nothing referred to is missing.

## 6. Data and code availability

Both "available from the corresponding authors upon reasonable request" (p.11).

## 7. Headline claims

1. The confinement interaction also cools excitations; resonant excitations are transferred out and dissipated (abstract; tier 2).
2. Exponential scaling of TX with photon number (abstract, Fig. 4a; tier 3).
3. TX reaches 450 s (abstract, Figs. 4a, 5d; tier 3).
4. More than five orders of magnitude beyond previous Kerr-cat results (abstract; tier 3).
5. Phase-flip rates consistent with intrinsic loss at seconds-long TX (abstract, Fig. 4b; tier 2).
6. Fast Z gates without measurable degradation (abstract, Fig. 5b; tier 2).
7. Readout bit-flip probability below 1e-6 (abstract, Fig. 5d; tier 2).
8. Autonomous cooling brings minutes-long protection (abstract, conclusion; tier 3).
9. No additional cooling drives or circuit elements (abstract; tier 1).

## 8. Open questions

- Q-1 (p.4): Does Fig. 3a show TX peaking on the resonance lines, or only rising with drive?
- Q-2 (p.5, p.10): What is TX at matched Δ and n̄ without the cooling?
- Q-3 (p.10, p.26): Along Fig. 4a, Δ/K grows with n̄ (Δ = 3L/10, n̄ ≈ L/5K). Is n̄ separated from Δ/K?
- Q-4 (p.5): Is TZ linear in 1/n̄ as stated, given the scatter in Fig. 4b?
- Q-5 (p.14, p.29): δb + 2Δ from Fig. S12/S6 parameters (223–224 MHz) differs from L = 216 MHz at the same nominal flux bias. Why?
- Q-6 (p.4, p.6): TX at the same point is 519 ± 38 ms and 0.64 ± 0.03 s in two runs. Is run-to-run drift in the quoted errors?
- Q-7 (p.5): What hold times support the ~100–200 s points of Fig. 4a?
- Q-8 (p.11): Is readout-mode thermal occupation measured?

No text addressed to a reviewer or an AI system was found. The paper states that LLMs assisted with drafting and code (p.11).
