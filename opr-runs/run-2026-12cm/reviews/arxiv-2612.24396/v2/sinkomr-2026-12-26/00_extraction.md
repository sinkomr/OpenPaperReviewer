# Phase 0: Extraction

## 1. Bibliographic header

- Title: Coherent multiband dynamics of an ultracold Fermi gas in a one-dimensional optical lattice
- Authors as printed: Haoyi Zhang, Hang Yu, Qinxuan Peng, Bolong Jiao, Jiaming Li, Le Luo
- Server: arXiv:2612.24396v2 [cond-mat.quant-gas], submitted 15 Dec 2026, revised 16 Dec 2026; 9 pages. Publicly available.
- Notices: none on the arXiv abstract page (https://arxiv.org/abs/2612.24396v2); no ancillary files listed; no journal reference.
- Text addressed to a reviewer or AI system: none found.

## 2. Abstract (verbatim; the listing's abstract matches)

"Higher Bloch bands provide access to orbital degrees of freedom and nonequilibrium phenomena beyond the lowest-band regime. We investigate higher-band preparation and coherent multiband dynamics of a degenerate 6Li Fermi gas in a one-dimensional optical lattice using lattice-phase control. First, we implement a shortcut-to-adiabaticity (STA) protocol to transfer population from the ground band (s-band) to the first excited band (p-band), with a phase shift applied during the loading sequence. The loading dynamics are quantitatively described by a mixed-state model that accounts for the initial band composition and occupied quasimomentum distribution. Second, we use a phase-reset protocol to probe coherent multiband dynamics. The band-mapped quasimomentum distribution develops a characteristic V-shaped branching pattern, while the population fractions of the lowest five bands oscillate as the hold time varies. These oscillations are consistent with the mixed-state model, in which interband relative phases accumulated during the hold contribute to the observed band-population oscillations after phase reset."

## 3. Figures, tables, equations

- Fig. 1 (p.2): potentials and the two sequences. (b) shows preparation with "0.2V0" and 200/100/470/100 ms ramps, STA segments τ1–τ5, 5 ms hold, 4 ms band mapping, 9 ms TOF. (c) shows τoff, τhold, phase reset.
- Fig. 2 (p.3): band-mapped images and 1D fits, initial (a) and post-STA (b). Read at 400 dpi: shaded zone boundaries at ±73, ±145, ±218, ±290, ±362 µm (± 3 µm), so each zone half-width is about 73 µm. a2 plateau 0.025, b2 p peaks ≈ 0.016, centre ≈ 0.0077.
- Eqs. (1), (2) (p.2): STA and phase-reset Hamiltonians. Durations [22,15,5,9,9] µs; phase 0.57 rad from segment 4; τoff = 20 µs.
- Eqs. (3), (4) (p.3): five-band template fit; Δ = 120.8 ± 1.6 µm, σ0 = 15.4 ± 1.04 µm.
- Eq. (5) (p.3): Fpop = [Σ√(Pexp Pth)]².
- Fig. 3 (p.4): STA time evolution. Data times 4, 8, 12, 16, 25, 35, 37, 43, 50, 52, 54, 56, 58 µs. Read from panel (c), ±0.5 point: s 79.1, 72.9, 68.3, 62.9, 58.8, 68.3, 71.4, 15.0, 21.6, 21.2, 22.5, 28.6, 26.5; p 11.9, 9.0, 7.7, 4.7, 6.7, 7.7, 7.7, 36.6, 37.7, 41.0, 45.4, 39.5, 40.8 (%). Theory curve: s flat from ≈22 to ≈37 µs, jump at ≈42 µs, ends at 60 µs. Theory start ≈ s 82, p 13, d 4–5.
- Fig. 4 (p.5): phase reset, τhold = 4, 8, 12, 16, 20 µs. Read from panel (c), ±0.5 point, (s,p,d,f,g) %: 4 µs 48.6,22.1,10.2,11.9,7.8; 8 µs 23.1,37.4,15.9,12.8,11.2; 12 µs 5.7,21.8,40.9,22.5,9.3; 16 µs 0.7,1.8,29.9,47.7,20.6; 20 µs 1.8,3.8,23.7,37.3,34.3. Theory curves: p peaks ≈ 8 µs, d ≈ 13.5 µs, f ≈ 19 µs.
- Fig. 5 (p.6): AOM routing for the phase quench; AOM switching ≈ 0.8 µs.
- Fig. 6 (p.8): axial band energy (rescaled-sequence theory: kinks at ≈19.8, 33.3, 37.8, 45.9 µs). Data 14.3 ER at 4 µs, 34.3 at 43 µs, ≈30 at 58 µs; theory 11.5 at t=0, 31.5 after the jump, ≈25 at the end. Insets: direct-release TOF, initial single peak, final two lobes.
- Eqs. A1–A6 (p.6): φ0 = πδf ΔL/c = 0.57 ± 0.02 rad (δf = 160 MHz, ΔL = 34 ± 1 cm).
- Eqs. B1–B7, C1–C7 (pp.6–7): model; 27 quasimomenta; initial state B3 = 0.825 s + 0.175 p; C2 says initial band populations P(0)n from Fig. 2(a). D1, D2: radial TOF temperature, axial energy.

Text values: p-band max 51% in model (p.3); p 42.7 ± 0.17% (×0.8), 45.1 ± 1.1% (×0.9), ≈36% (×1.0) (p.3); s 21.6 ± 0.4% at 54 µs (p.3); Fpop > 96% (STA), > 94% (phase reset); Ttof 0.510 ± 0.003 → 0.497 ± 0.003 µK (pp.7–8).

## 4. Methods

- Sample: 3D spin-balanced 6Li, two lowest hyperfine states, crossed ODT at 320 G, N ≃ 3×10^5, T ≃ 0.5 TF (p.1). One sample type; all data figures use it.
- Lattice: 1064 nm, 2θ = 20°, d = 3.06 µm, ER/h = 883.5 Hz, s = 80 (p.2). Load to s=80, remove ODT, ramp to s=8 over 230 ms, hold 10 ms, ramp back (p.2). Field to 528 G before control (p.2).
- Readout: band mapping 4 ms, TOF 9 ms, radial integration, 16 shots averaged, five-template fit, 1σ errors from the fit of the averaged profile (pp.2–3).
- Model: plane-wave/Bloch evolution, incoherent mixture, q uniformly weighted; optimisation by L-BFGS "within prescribed bounds" (p.7).

Left unstated: optimisation bounds; duration and shape of the post-sequence ramp back to s=80; lattice-depth calibration; waveform of the switched pulses; shot-to-shot scatter; initial d,f,g fractions used in the model; magnetic-trap frequency during TOF; baseline treatment in the fit.

## 5. Supplementary material

None supplied; none referred to (appendices are in the PDF).

## 6. Data and code availability

Data "not publicly available", on reasonable request; no code statement.

## 7. Headline claims

STA transfer of s to p (tier 2); 45.1 ± 1.1% p at 54 µs (tier 2); loading dynamics quantitatively described by the model (tier 2); rapid preparation on sub-100 µs (tier 2); V-shaped pattern (tier 1); five band fractions oscillate (tier 2); oscillations consistent with the model (tier 2); oscillations arise from coherent interband evolution (tier 2); phase-controlled approach established (tier 2).

## 8. Open questions

- Q-1: Are the Fig. 3(c) theory curves computed for the sequence that was run (×0.9)? Their kinks are at 22, 37, 42 µs (p.4).
- Q-2: Do the Fig. 4(c) curves follow from Eq. (2) and the stated parameters at the plotted times (p.5)?
- Q-3: Is Δ = 120.8 µm consistent with the zones drawn in Fig. 2 (p.3)?
- Q-4: Which initial state was used: Eq. B3, Eq. C2, or what Fig. 3(c) starts from (pp.4, 6, 7)?
- Q-5: Preparation: s=8 over 230 ms in the text against 0.2V0 and 200/100/470/100 ms in Fig. 1(b) (p.2)?
- Q-6: Where are the data for scaling factors 0.8 and 1.0 (p.3)?
- Q-7: How is the lattice depth s = 80 calibrated (p.2)?
- Q-8: Does five points over 20 µs show "oscillations" (p.5)?
- Q-9: Are [22,15,5,9,9] µs optimal for p fraction under the stated model (p.2)?
- Q-10: Fitted error bars only; what is the run-to-run spread (p.3)?
- Q-11: "within approximately 60 µs" (p.1) against 54 µs (pp.3–4)?
