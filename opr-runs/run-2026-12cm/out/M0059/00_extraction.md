# Extraction

## 1. Bibliographic header

- Title: Shear Flows Induce a Motility Transition of Chlamydomonas at Surfaces
- Authors as printed: Marc Lagoin, Florian Böhme, Oliver Bäumchen (University of Bayreuth)
- Server and identifier: arXiv:2612.36691v1 [cond-mat.soft], dated 22 Dec 2026; "compiled on December 23, 2026". Publicly available.
- Landing page https://arxiv.org/abs/2612.36691v1 (fetched this run): only v1 listed; no withdrawal, correction or ancillary files seen. Comment: "4 pages main text, 4 figures, 1 page material and methods, 2 pages bibliography".

## 2. Abstract (verbatim)

"Surface-associated motility enables many microorganisms to explore and colonize solid interfaces, but the effects of shear flow on this mode of locomotion remain poorly understood despite the prevalence of fluid flows in natural environments. Here, we investigate the surface motility of the photosynthetic microbe Chlamydomonas reinhardtii under controlled laminar shear by tracking individual cells in a microfluidic channel. In the presence of flow, we find that surface-attached cells adopt a walking gait with persistent net upstream motion. The mean upstream velocity exhibits a threshold-like increase before reaching a plateau, with a characteristic hydrodynamic load of approximately 20 pN, comparable to the forces involved in cilia-mediated surface adhesion. As the flow velocity increases, cell motion becomes predominantly transverse to the flow while maintaining a net upstream bias. High-resolution imaging reveals that the two cilia repeatedly switch between I- and V-shaped configurations in a hybrid locomotion cycle combining swimming-like ciliary actuation with gliding-like surface traction. In the V-shaped configuration, the ciliary traction forces can act cooperatively rather than opposing each other. Our observations suggest that external mechanical forces can induce a change in microbial locomotion through a reorganization of the existing propulsion machinery."

## 3. Figures, tables, equations

- Fig. 1 (p. 2): (A) setup; (B1) 4x field, ū = 3.7 mm/s, flow right to left; (B2) one trajectory; (C) speed vs lag τ for one cell with flow and one without. Read from the 600 dpi crop: with flow ≈ 1.15 ± 0.1 µm/s at all τ (0.2-50 s); no flow ≈ 0.13-0.16 µm/s (0.12 at 50 s).
- Eq. 1 (p. 2): Re = Hū/ν; highest ū = 2.8×10⁻² m/s, Re ≈ 2.8 (H = 100 µm).
- Eqs. 2-3 (p. 2): u(z) = 6(z/H − z²/H²)ū; ũ = average over 0 to 2R, R ≈ 5 µm.
- Fig. 2A (p. 3): ⟨vx⟩, ⟨vy⟩ vs ũ, filled H = 100 µm, open H = 20 µm, with error bars (meaning not stated) and the Eq. 7 curve. Read from 600 dpi crop: largest filled ũ ≈ (1.15 ± 0.05)×10⁴ µm/s; largest open ũ ≈ (4.2 ± 0.2)×10⁴ µm/s. ⟨vx⟩ plateau ≈ 0.37 µm/s; near ũ = (1.3-5)×10³ open points lie at ≈ 0.33-0.82 and filled at ≈ 0.1-0.4 µm/s.
- Fig. 2B (p. 3): PDFs of vx (blue) and vy (red) for ũ < 20 µm/s and ũ > 5×10³ µm/s (H = 100 µm), on a ±1 µm/s axis.
- Eqs. 5-8 (p. 3): threshold population model. Fit: V = 0.37 ± 0.03 µm/s, U = 238 ± 100 µm/s, σU = 500 ± 200 µm/s.
- Eq. 9 (p. 3): Stokes drag; ⟨Ui⟩ ≃ 499 µm/s; Fc = 22 ± 9 pN; ⟨Fi⟩ = 47 ± 15 pN.
- Fig. 3A (p. 3): angular distributions vs ũ; axis "P(θ) /°", flat level ≈ 0.16.
- Fig. 3B (p. 3): Ax, Ay, A⊥ vs ũ (≈13 to 8×10³ µm/s). Read from crop: Ax ≤ 0.16 ± 0.01, A⊥ ≤ 0.23 ± 0.01, A⊥ ≈ 0 below ≈ 400 µm/s. No error bars visible.
- Eqs. 10-14 (p. 5): definitions of Ax, Ay, A⊥.
- Fig. 4 (p. 4): (A) one trajectory at 40x, ũ = 2.0×10³ µm/s, 150 s; (B) snapshots of two cycles (a-d), 2.5 s colour scale.

## 4. Methods

- Strain: C. reinhardtii SAG 11-32b, TAP medium, light-dark cycles, ≈10⁶ cells/mL (p. 4).
- Samples named: abstract, "Chlamydomonas reinhardtii"; methods, "Wild-type ... (SAG 11-32b)"; results, same; conclusion, same species. Channels: W = 1500 µm, H = 100 or 20 µm (pp. 2, 4).
- Dark 30 min, blue light 10 min, flow 5 min, record 300 s at 40 fps (pp. 2, 5). Light 470 ± 10 nm (p. 2) / 470 ± 2 nm, FWHM 10 ± 2 nm (p. 4).
- IX83, 4x objective; 2448×2048 pixels of 3.45 µm; field 2100×1500 µm² (p. 5). 40x for Fig. 4.
- Tracking with trackpy; trajectories > 20 s retained (p. 5).
- Velocities: successive position increments over 1/40 s (p. 2). Uncertainty: bootstrap over trajectories, 2000 resamples, "error bars in Fig. 3" (p. 5).
- No-flow reference measurements before and after each series (p. 5).

Unstated: number of cells, trajectories, chips, cultures or experiments; position smoothing or averaging; localisation error; meaning of Fig. 2A error bars; which data enter the Eq. 7 fit and its weighting; number of cells imaged at 40x and number of I/V cycles; any 40x imaging without flow; flow-rate calibration; temperature.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

"Data and software will be made publicly available on Zenodo after acceptance of the manuscript."

## 7. Headline claims

1. Walking gait with net upstream motion under flow (abstract; tier 2).
2. Threshold-like rise and plateau of upstream velocity (abstract, Fig. 2A; tier 2).
3. Characteristic load ≈ 20 pN (abstract, p. 3; tier 2).
4. Load comparable to adhesion forces (abstract; tier 2).
5. Predominantly transverse motion with upstream bias (abstract, Fig. 3; tier 2).
6. Cilia switch between I and V configurations (abstract, Fig. 4; tier 2).
7. V configuration allows cooperative traction (abstract; tier 2).
8. External forces can change locomotion by reorganising propulsion (abstract; tier 2).

## 8. Open questions

- Q-1: Do the ũ values of Fig. 2A agree with the stated highest ū and Eqs. 2-3? (pp. 2-3)
- Q-2: How are sub-µm/s "instantaneous" velocities obtained from 25 ms steps at 4x? (pp. 2-3)
- Q-3: Are Fig. 2B and Fig. 3 the same velocities? (p. 3)
- Q-4: How does Fig. 1C's no-flow speed compare with reported gliding speeds? (p. 2)
- Q-5: Is the transition at ≈10² µm/s, as stated, or where the fit puts it? (p. 3)
- Q-6: Do V configurations occur without flow? (p. 4)
- Q-7: How many cells and experiments? (all)
- Q-8: Does H change the response at equal ũ? (Fig. 2A)
- Q-9: What near-wall drag correction applies to Eq. 9? (p. 3)
- Q-10: Placeholder "(REF)" (p. 4); "Farez" vs reference "Fares" (p. 3); two wavelength tolerances (pp. 2, 4); "P(θ) /°" units (Fig. 3A).
- No text addressed to a reviewer or AI system was found.
