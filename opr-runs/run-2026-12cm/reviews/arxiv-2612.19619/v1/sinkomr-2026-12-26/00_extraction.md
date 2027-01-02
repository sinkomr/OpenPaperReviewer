# Phase 0: Extraction

## 1. Bibliographic header

- Title: Collective behavior of the ultrafast-swimming bacterium Thiovulum builds plumes, fronts, and hollow funnels
- Authors (as printed): Yujia Qi, George A. Schaible, Trey Johnson, Alexander Cohen, Erik Beahrs, Fridtjof Brauns, Jean-Marie Volland, Ousmane Kodio
- Server: arXiv cond-mat.soft, arXiv:2612.19619v1 (12 Dec 2026); publicly available. 29 pages including the SI Appendix.
- Notices: none found on https://arxiv.org/abs/2612.19619v1 (no withdrawal, correction or comment about one). No ancillary files listed.

## 2. Abstract (from the listing; matches the PDF)

"Bioconvection arises when cells heavier than water swim upward and crowd into a layer that becomes unstable and falls back in plumes. For gravitactic microorganisms that swim against the direction of gravity, bioconvection is well studied. In contrast, little is known when the cells also seek a preferred oxygen level. Here, we study suspensions of the free-swimming bacterium Candidatus Thiovulum citatum. These bacteria prefer low oxygen, while at the same time consuming it. They thus form a narrow layer, or front, near the water surface. How such a front becomes unstable, and which of its structures need biology rather than physics alone, remains unclear. We confine the system in a Hele-Shaw chamber, allowing us to image and model the quasi-2D dynamics. We find three structures, each resulting from a different element of the cells' behavior. Plumes require only upward swimming. A model that ignores oxygen predicts how their wavelength changes with cell density and chamber geometry, and laying the chamber flat removes them but leaves the front. The front comes from the oxygen preference and rests where consumption balances diffusive supply, nearer the surface in denser suspensions. Funnels need the oxygen preference and gravitaxis, which holds the front in water richer in oxygen than the cells prefer. When that water sinks in a plume, the cells swim laterally out of it to avoid the high oxygen concentration pulled down from the surface, leaving a hollow funnel that carries oxygen down its core and cells down its sheets into anoxic water."

## 3. Figures, tables, equations

- Fig. 1 (p. 2): photos of a plume (A) and a funnel (B), model schematic (C), h_C(c) (D). Front "only ∼ 200 µm below the free surface".
- Table I (p. 4): Pe_cell ≈ Lz/b; S = Vc/Vsed; Pe_oxy; Λ = λ n0 Lz/Vc; α_g; c* = 0.04; α_∇.
- Eqs. (1)–(4): Darcy–buoyancy flow, cell and oxygen transport, swimming law. Eqs. (5)–(7) S, Pe_cell, Pe_oxy. Eq. (9) base state. Eq. (10) S(φ) = S0/cos φ. Eq. (11) H = sqrt(D_oxy/(2 λ n_b)) (1−c*)/c*. Eq. (12) front oxygen level.
- Fig. 2 (p. 6): λ against (A) density, measured 5.3, 3.9, 3.5 mm, LSA ≈ 6.8, 4.4, 3.15 mm (±0.2 mm reading); (B) relative height 1/8–1, measured 9.5, 7.0, 6.4, 3.5 mm, LSA ≈ 21, 11, 6.6, 4.4 mm (±5 % reading); (C) gap b/b_ref 1–47, measured 2.0, 3.3, ≈26, 15, 17.5 mm, LSA ≈ 2.2, 4.8, 7.5, 11, 16–17 mm; (D) tilt 0–60°, measured 8, 6, 7.3, 13 mm, runs at 0° 6.3 and 10.8 mm, LSA 8, 9, 10.5, 13 mm. Caption: Pe_cell = 50 in (A), ≈6 to 50 in (B), ≈79 to 1.7 with S from 1 to 4×10⁻⁴ in (C), S0 = 2.5 and Pe_cell = 50 in (D).
- Fig. 3 (p. 7): simulation from anoxic start; H arrow ≈ 0.2 Lz (±0.03) at t = 20.
- Fig. 4 (p. 8): (A) oxic-start simulation t = 4 to 245, H arrow ≈ 0.23 Lz; (B) experiment at 1.5–7.2 min; (C) H against n_b: means (17, 0.244), (73, 0.208), (108, 0.171), (160, 0.100), (213, 0.138) in (cells/µL, mm), read ±0.003 mm; dashed H ∝ n_b^−1/2.
- Fig. 5 (p. 9): four simulated variants (S = 2); (E) front oxygen level against α_g with Eq. (12).
- Fig. 6 (p. 10): (A) laser-sheet section with resazurin; (B) deep oxygen and deep cell fraction, simulations; the α_g = 0.1 no-advection cell fraction ends near 0.09 at t = 15 (±0.01).
- SI: Fig. S1 (LSA vs simulation), S2 (σ_max vs 1/τ), S3 (dilution), S4 (α_g sweep), S5 (dye unmixing). Table S1 scales. Sec. 2.3: Vc ≈ 600 µm/s, b = 2 mm, Lz ≈ 7.6 cm, Δρ/ρ ≈ 0.05–0.1, n0 ∼ 10⁶–10⁷ cells/mL, experimental Pe_cell ≈ 40, Pe_oxy ≈ 2×10⁴.

## 4. Methods

- Strain: Ca. Thiovulum citatum ST-3, non-axenic (six co-occurring bacterial species).
- Hele-Shaw (p. 11): density, height, gap, tilt scans in chambers "lateral width Lx = 7.6 cm and height 5.1 cm (3 by 2 inches)"; b = 3 mm (density, height, tilt), 0.127–6.0 mm (gap). Oxic-start: b = 2 mm, Lx = 3.8 cm, Lz = 7.6 cm. No reducing agent. 1 frame/s (0.29 s for Fig. 4B).
- n_b: 90 µL of front withdrawn, fixed in 1 % PFA, 10 µL in Neubauer chamber, six 1 mm squares, counted three times.
- Light sheet: aquarium 110 × 130 × 150 mm, 1 % agarose with 20 mM Na2S, 1 µM resazurin, 450 and 532 nm sheets.
- Simulation: Dedalus v3, Lx = Lz = 1, Nx = 100, Nz = 600; defaults S = 1, Pe_cell = 50, Pe_oxy = 5000, Λ = 0.1, α_g = 0, c* = 0.04, α_∇ = 1. LSA: Nz = 64 Chebyshev.
- Samples: density scan n0/n0,ref = 0.5, 1, 2 (two runs); height 1/8, 1/4, 1/2, 1 (two runs); gap five widths (three runs at three widest, one at two narrowest); tilt 0, 30, 45, 60° (two runs) and 90° (photo). n_b: five densities, several chambers each.
- Unstated: absolute n0 of each scan; how H was measured (imaging, optics, resolution); number of chambers per n_b point in text; temperature, salinity; surface oxygen; how formation time τ and plume count were defined operationally; how α_g was chosen; cell swimming speed measurement; replication of horizontal and oxic-start runs.

## 5. Supplementary material

SI Appendix included in the PDF. Movies S1–S9 are referred to and are not in the arXiv files (the abstract page lists no ancillary files); they were not available to this review. No published version exists to search.

## 6. Data and code availability

Movies S2–S5, S8, S1 as the data; simulation code at Zenodo 10.5281/zenodo.25027842 (opened: simulation and plotting scripts; no stability-analysis script).

## 7. Headline claims

1. Plumes require only upward swimming (tier 2).
2. An oxygen-free model predicts how wavelength changes with density and geometry (tier 2).
3. A flat chamber removes plumes and leaves the front (tier 1).
4. The front comes from the oxygen preference (tier 1).
5. It rests where consumption balances diffusive supply (tier 2).
6. It sits nearer the surface in denser suspensions (tier 2).
7. Funnels need oxygen preference and gravitaxis (tier 2).
8. Cells leave oxygen-rich sinking water sideways, leaving a hollow funnel (tier 2).
9. The funnel carries oxygen down its core (tier 2).
10. It carries cells down its sheets into anoxic water (tier 2).

## 8. Open questions

- Q-1 (pp. 6, 11): Which chamber height did the LSA curves use, 5.1 cm (Methods) or 7.6 cm (SI 2.3)?
- Q-2 (p. 6): Is S = 1 at b = 0.127 mm in panel C consistent with S = 1 at b = 3 mm in panels A and B?
- Q-3 (p. 6): Does "the same direction" hold between b = 1.5 and 3 mm?
- Q-4 (p. 8): Are n_b values of 17–213 cells/µL consistent with n0 ∼ 10⁶–10⁷ cells/mL?
- Q-5 (p. 8): How was H measured?
- Q-6 (p. 8): Does the model's own front obey Eq. (11) at the simulated parameters?
- Q-7 (p. 2): Does reference [28] report upward orientation by sulfur globules?
- Q-8 (p. 10): Does pink resorufin measure dissolved oxygen?
- Q-9 (p. 10): In Fig. 6B2, does the α_g = 0.1 no-advection curve reach zero?
- Q-10 (p. 8): Has the experimental oxic-start front reached its resting depth at 7.2 min?
- Q-11 (p. 6): Is the tilt dip at 30–45° larger than the run-to-run spread?
- Q-12 (p. 12): Can evaporation from the open surface make particle-depleted downflows here?
