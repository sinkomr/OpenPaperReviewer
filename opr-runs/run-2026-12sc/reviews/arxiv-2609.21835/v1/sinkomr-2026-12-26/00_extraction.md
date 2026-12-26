# Phase 0: Extraction

## Bibliographic header

- Title: Failure of Conventional Roughness Metrics in Assessing Field-Limiting Mesoscopic Topography in SRF Nb Films on Cu
- Authors as printed: Eric M. Lechner, Brandi Redman, Theodore S. Cahall, Anne-Marie Valente-Feliciano
- Server: arXiv cond-mat.supr-con, arXiv:2609.21835v1, submitted 18 Sep 2026; 13 pages. Publicly available.
- Landing page https://arxiv.org/abs/2609.21835v1: no correction, withdrawal or retraction notice; no ancillary files listed.

## Abstract (verbatim)

"A characteristic corrugated surface morphology of Nb films on Cu is identified, with mesoscopic features comparable to the London penetration depth and coherence length, and its impact on superconducting radio-frequency cavity performance metrics is examined. Magnetic field enhancement factors and superheating field suppression factors are calculated within the London model for a representative corrugated geometry. These results demonstrate that roughness trends derived from buffered chemical polished and electropolished Nb cavities do not capture the impact of nanoscale surface morphology on SRF Nb thin film performance, as even surfaces that possess low average roughness can contain geometric features that generate substantial local field enhancement and significantly suppress the Bean–Livingston barrier. The influence of surface roughness on impurity diffusion is also investigated, which highlights the roles of increased surface area and local geometric confinement in modifying near-surface impurity distributions. Tracking the effect of impurity diffusion on the evolution of magnetic field enhancement, we show that geometrically confined impurity distributions can mitigate nanoscale magnetic field enhancement substantially."

The listing abstract matches.

## Figures, tables, equations

- Fig. 1 (p. 2): (a) 5 µm × 5 µm TM-AFM topograph, colour range about −28 to +33 nm; Ra = 6.7 nm, Rq = 8.3 nm (text). (b) line profile over 400 nm: troughs at d ≈ −115, 47, 185 nm (spacing 138–162 nm); peak-to-valley 15 ± 3 nm, read from a 600 dpi render. Text: wavelength ≈150 nm, amplitude ≈30 nm. (c) slope map, colour bar to ≈34°; pixel colours give median ≈10°, 95th percentile ≈22°.
- Eqs. 1–7 (p. 3): triangle wave Ra = δ/4, Rq = δ/√12, Rsk = 0, Rku = 9/5.
- Fig. 2 (p. 4): conformal-map geometry; Eqs. 11–18: London image-vortex model, nucleation at ξ from the groove tip.
- Fig. 3 (p. 5): η(δ, θ) for ξ = 40, 13.3, 3 nm; (a) periodic corrugation, (b) isolated groove.
- Fig. 4 (p. 5): isolated groove vs Kubo formula at θ = 5°, 70°, ξ = 40 nm.
- Fig. 5 (p. 5): local η map, isolated-groove model, colour 0.65–1. Pixel colours: median ≈0.89, 1st percentile ≈0.75, about 0.9 % of pixels below 0.75.
- Fig. 6, 7 (p. 6): field distribution (θ = 45°, δ = λ); β(δ/λ, θ), about 1.4 at δ/λ = 4, θ = 45°.
- Fig. 8 (p. 7): local β map, colour 1–1.2. Pixel colours: median ≈1.05, 99th percentile ≈1.13.
- Figs. 9–11 (pp. 7–8): finite-source diffusion; relative dose at top and trough.
- Fig. 12 (p. 10): β vs L_D, δ/λ0 = 4, θ = 45°, four doses; curves coincide up to L_D ≈ 5–8 nm; minima ≈1.26 (3.5 at.% nm) and ≈1.17 (14 at.% nm).
- Fig. 13 (p. 10): β_min/β_clean(δ, θ), lowest ≈0.89.
- Eqs. 23–24 (p. 9): ℓ = σ/(a c), λ = λ0 √(1 + ξ0/ℓ); λ0 = 30 nm, ξ0 = 40 nm, σ = 0.37e-15 Ω m², a = 4.5e-8 Ω m, 10 ppma background.

## Methods as stated

- AFM (p. 2): Dimension 3100, tapping mode, tip radius < 10 nm, half-cone angles 20–30° (10° at apex); 10, 5 and 1 µm scans at 512 × 512 pixels.
- Samples (p. 2): "The Nb film examined in this work" (one): ECR energetic condensation on OFHC Cu, mechanically polished and electropolished, 360 °C for 24 h; growth at 360 °C, 5 min at 244 eV then 37 min at 64 eV. Abstract: "Nb films on Cu"; conclusion: "corrugated topography common among Nb films deposited on Cu". Data shown: one 5 µm scan.
- Local depth (p. 4, 6): peak plane (top 5 %) and trough plane (bottom 5 %) within 160 nm radius.
- Unstated: film thickness, number of films, scans and positions; image levelling and filtering; slope-map kernel; mesh and convergence of the numerical solutions; T; any uncertainty.

## Supplementary material

The text (p. 7) refers to supplemental material for boundary conditions and the infinite-source and constant-flux results. None is in the PDF and arXiv lists no ancillary files; there is no published version to check. No headline claim depends on it.

## Data and code availability

No statement.

## Headline claims

A-02 (corrugated morphology, tier 2), B-04 (BCP/EP roughness trends do not capture it, tier 2), C-05 (η ≈ 0.65, tier 2), D-02 (β ≈ 1.2, tier 2), D-03 (low-Ra surfaces can enhance field and suppress barrier, tier 2), F-03 (impurities mitigate enhancement substantially, tier 2), G-02 (corrugations a key factor limiting gradient and Q0, tier 3), G-03 (results explain Nb/Cu deviation, tier 3).

## Open questions

- Q-1: Does Fig. 1(b) support an amplitude of 30 nm? (p. 2)
- Q-2: Is the image-vortex London model valid for ξ = 40 nm, λ = 30 nm, δ ≈ 15–30 nm? (pp. 3–4)
- Q-3: How much of η ≈ 0.65 comes from using the isolated-groove model on a periodic surface? (p. 4)
- Q-4: How typical are η ≈ 0.65 and β ≈ 1.2 across the map? (Figs. 5, 8)
- Q-5: "Conservative" is used for both an underestimate and a worst case; which bound is meant? (p. 4)
- Q-6: Can RMS slope with Ra fix a triangle wave completely? (p. 3)
- Q-7: Why are the Fig. 12 curves independent of dose at small L_D? (p. 10)
- Q-8: Is any cavity or RF measurement of this film available? (pp. 4, 11)
- Q-9: Why does the conclusion call the depth an "intergranular step height"? (p. 11)
