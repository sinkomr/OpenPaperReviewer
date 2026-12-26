# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** A Versatile Analytical Model for Fast and Accurate Determination of Feedline-Coupled Resonators for Superconducting Qubit Readout
- **Authors (as printed):** Zhen Luo, Léa Richard, Ivan Tsitsilin, Christian M.F. Schneider, Marco Dietz, Stefan Filipp, Amelie Hagelauer
- **Server / venue:** arXiv quant-ph, arXiv:2607.00490v1 (submitted 1 Jul 2026). The listing gives the journal reference IEEE Trans. Microw. Theory Techn. 73(10), 8059-8070 (2025), doi:10.1109/TMTT.2025.3578414.
- **Version reviewed:** arXiv v1 (12 pages, 12 figures). The IEEE version was not opened. Publicly available: yes.
- **Notices:** none found on the arXiv abstract page or in the Crossref and OpenAlex records of the published DOI.
- **Ancillary files:** none listed.

## 2. Abstract (verbatim)

"Superconducting quantum chips commonly utilize quarter-wavelength (λ/4) transmission line resonators as readout circuits. An analytical model for the accurate determination of resonance frequencies and coupling Q-factors of feedline-coupled superconducting resonators is introduced. The model leverages four-port microwave network analysis, integrating boundary conditions and conformal mapping techniques to compute even- and odd-mode impedances in edge-coupled coplanar waveguide (CPW) structures. Its versatility allows application to both planar and three-dimensional heterogeneous architectures, making it a powerful tool for resonator design. To validate the model, a test chip with λ/4 resonators of varying geometries is fabricated and measured in a cryogenic environment. Comparisons with finite element method (FEM) simulations and experimental measurements confirm the model's accuracy, with resonance frequencies and coupling Q-factors aligning closely across configurations. This proposed model facilitates the design of superconducting resonators in readout circuits for more effective, scalable, and adaptable quantum computing architectures."

The listing abstract differs only in typography ("3-D" for "three-dimensional").

## 3. Figures, tables, equations

- **Fig. 1** (p. 2): device, cross-section, layout, distributed-element circuit.
- **Fig. 2** (p. 3): partial capacitances, even and odd modes.
- **Fig. 3** (p. 4): conformal mapping steps.
- **Eqs. (1)-(2)** (p. 3): 4-port impedance matrix; single θ = βl_c.
- **Eqs. (3)-(18)** (pp. 3-5): partial capacitances, ε_eff and Z0 per mode. Eq. (16): C_d = ε0·C_p (no ε_r factor printed).
- **Eqs. (19)-(29)** (pp. 5-6): S-matrix conversion and reduced two-port S'21. Feed line stated as ports 1 and 2.
- **Eqs. (22)-(23)** (p. 5): ε_eff and Z of the isolated top-grounded CPW.
- **Eqs. (30)-(31)** (p. 6): lumped stub model of the coupling pad.
- **Fig. 4, Fig. 5, Eqs. (32)-(35)** (pp. 6-7): planar, backside-metal and broadside variants (no validation data).
- **Table I** (p. 7): w = 10 µm, g = 9 µm (resonator and feed line), t = 150 nm, h_s = 10 µm, h_t = h_b = 525 µm.
- **Fig. 6** (p. 7): Z0e, Z0o, calculation vs Q2D. Fig. 6(c) at d = 1 µm: Z0e calc ≈ 57.15 Ω, Q2D t=150 nm ≈ 55.45 Ω, Q2D t=0 ≈ 56.45 Ω (each ±0.05 Ω); at d = 5 µm calc Z0e ≈ 54.3 Ω, Z0o ≈ 48.0 Ω.
- **Fig. 7** (p. 8): model vs HFSS, d = 5 µm, l_t = 4200 µm, l_c = 400 µm. Read at 600 dpi: f_r difference 28-63 MHz; Q_c (model/sim, ×10³): l_s=0: 44.2/42.2; 500: 36.8/32.5; 3000: 11.6/9.4; 3500: 10.7/9.0; 3800: 10.5/11.9 (±0.2).
- **Fig. 8** (p. 9): SEM of test chip; edge gaps 9.344 µm and 10.240 µm.
- **Fig. 9** (p. 9): cryogenic setup.
- **Table II** (p. 10): ten resonators; l_c = 400 and l_s = 578.5 µm for all; d = 2-10 µm varied together with l_o; pads on Res. 6-10. f_r model/sim (GHz) and Q_c model/sim (×10³): 1: 8.01/8.05, 17.1/16.4; 2: 7.61/7.65, 30.7/27.5; 3: 7.21/7.25, 50.7/45.7; 4: 6.81/6.85, 79.8/72.3; 5: 6.41/6.45, 122.1/105.6; 6: 6.16/6.21, 30.7/30.2; 7: 5.92/5.96, 54.1/43.3; 8: 5.67/5.71, 86.9/82.2; 9: 5.42/5.45, 132.9/129.3; 10: 5.16/5.20, 197.3/186.0.
- **Fig. 10** (p. 10): measured S21 5-8.2 GHz (extra dip at ≈7.6 GHz); Res. 6 zoom: measured dip 6.1650, model ≈6.1670, simulation ≈6.2100 GHz (±0.0002); fit f_r = 6.165 GHz, Q_c ≈ 19.9×10³.
- **Fig. 11** (p. 11): f_r and Q_c, simulation / model / measurement. Measured Q_c read from panel (b) at 600 dpi (×10³, ±1.5), Res. 1-10: 14.6, 17.0, 33.1, 66.9, 103, 19.8, 33.7, 71.2, 93.5, 173. Inset labels "60 MHz".
- **Eqs. (37)-(38)** (pp. 8, 10): notch-resonator fit functions. **Eqs. (39)-(40)** (p. 11): kinetic inductance.
- **Fig. 12** (p. 11): (a) fitted spacing plane, ≈11.7 µm at (0, 6 mm) to ≈9.2 µm at (8, 0 mm); (b) f_r of Res. 6 vs h_s 9.5-11.5 µm: model 6.195→6.098, sim 6.240→6.137 GHz; (c) Q_c: model 32.4→26.5, sim 33.2→25.1 (×10³).

## 4. Methods

- Substrate 525 µm Si, ε_r = 11.45 [23]; Nb 150 nm on both chips; SU-8 spacers; indium bumps (50 µm pitch); flip-chip process adapted from [7] (p. 7, p. 9).
- 2D: Ansys Q2D Extractor. 3D: Ansys HFSS; Nb as PEC (p. 7).
- Measurement: Bluefors LD400, ≈20 mK; Keysight N5224B VNA; -80 dB input attenuation; HEMT, two isolators, 3.1 GHz high-pass; VNA output -20 dBm, ≈-100 dBm at sample (pp. 9-10).
- Fit: complex notch model with environment factors and asymmetry phase [24], [28], [29].
- Spacing: SEM images at chip-edge positions, plane fit (p. 11).
- Samples: abstract and conclusion say "a test chip"; Sec. IV: one chip with ten λ/4 resonators. Figs. 10-11 show all ten; Fig. 10(b-d) and Fig. 12(b-c) show Res. 6.

Left unstated: number of chips and cooldowns; uncertainties on f_r, Q_c, h_s; Q_i and Q_l; fit windows; number of SEM positions; HFSS mesh, convergence, boundary conditions; how h_s entered the model for each resonator; electrical length used for each mode; numerical values and use of g0; code and data.

## 5. Supplementary material

None referred to and none supplied.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Closed-form expressions for S21 are derived and allow accurate determination of f_r and Q_c (abstract; conclusion). Tier 2.
2. The model applies to planar and 3D heterogeneous architectures (abstract). Tier 2.
3. Δf/f_sim < 1% (conclusion). Tier 2.
4. ΔQ_c/Q_c,sim < 20% (conclusion). Tier 2.
5. Measured resonance frequencies align closely with the model (abstract). Tier 2.
6. Measured coupling Q-factors align closely with the model (abstract). Tier 2.
7. The model determines parameters with high speed and few resources (title; conclusion). Tier 1.

## 8. Open questions

- Q-1: Eq. (2) has one electrical length although ε_eff differs between modes; which was used? (pp. 3, 5)
- Q-2: Are Eqs. (16) and (23) complete as printed? (p. 5)
- Q-3: Do the port labels of Eq. (2) match "feedline is connected to port 1 and port 2"? (pp. 3, 5)
- Q-4: Res. 7 gives (54.1-43.3)/43.3 = 25%; how does this fit "< 20%"? (pp. 10, 12)
- Q-5: Why is measurement closer to a model that omits kinetic inductance than the paper's own correction would allow? (pp. 10-11)
- Q-6: Can h_s account for measured Q_c, given Fig. 12(c)? (p. 11)
- Q-7: Is the frequency shift for Res. 6 60 MHz or 45 MHz? (p. 10)
- Q-8: "standard range of 0.5 µm ± 1 µm": should this read 10.5 µm? (p. 11)
- Q-9: l_c and l_s are constant in Table II; how were "four critical parameters" varied? (p. 9)
- Q-10: Is the 7.6 GHz feature near Res. 2 affecting its fit? (p. 10)
