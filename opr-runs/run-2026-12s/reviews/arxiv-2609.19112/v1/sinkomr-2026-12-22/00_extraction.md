# Extraction

## 1. Bibliographic header
- Title: Divergence between long- and short-wavelength magnon damping in spinel ferrites
- Authors: Christopher T. Parzyck, Octave Duros, Hari Paudyal, Noah M. Edmiston, Katya Mikhailova, Lerato Takana, Daisy O'Mahoney, Sauviz P. Alaei, Daniel J. Foster, Hiroki Suga, Naoya Kurahashi, Jun Miyawaki, Michael E. Flatté, Georgi Dakovski, Yuri Suzuki, Durga Paudyal, Wei-Sheng Lee
- arXiv:2609.19112v1 (cond-mat.mtrl-sci), 16 Sep 2026; public. 8 pages (listing says 9).
- Notices: none on the abstract page https://arxiv.org/abs/2609.19112v1.
- Scope check: reports new FMR and RIXS measurements, so it is in scope.

## 2. Abstract
"The realization of practical, high-speed magnonic devices requires engineering magnetic materials with low dissipation over wide frequency ranges. While optical and microwave probes are used to infer the damping of low energy/long wavelength modes, the degree to which these q ∼ 0 properties translate into higher-energy, finite-momentum modes remains an important open question. Here, we utilize a combination of ferromagnetic resonance (FMR) and resonant inelastic x-ray scattering on spinel ferrites Li0.5AlxFe2.5−xO4 to probe magnons in both the short- and long-wavelength limits. We observe that aluminum substitution both markedly reduces the magnon bandwidth and drastically shortens the high-q magnon lifetimes, in sharp contrast to the ultralow magnon damping inferred from FMR. These findings demonstrate a disparity between how non-magnetic substituents impact magnon damping in the long- and short-wavelength limits, providing a new perspective for assessing candidate materials for magnonic devices."
The listing abstract is the same.

## 3. Figures, tables, equations
- Fig. 1 (p. 2): structure; 15 GHz FMR traces (14 nm LFO: H 2933 Oe, HWHM 10.4 Oe; 33 nm LAFO: 2592, 7.6); linewidth vs frequency. Legend αg 6.42±0.01e-4 (LFO), 4.78±0.01e-4 (LAFO). Drawn lines read: LFO 7.3→15.1 Oe over 0-30 GHz; LAFO 4.9→10.9 (±0.1 Oe).
- Fig. 2 (p. 3): Fe L3 RIXS maps, PFY, resonance profiles, integrated spectra. α 46, β 74, δ 120, η 156, ζ 245 meV. α′ marker about 52±3, δ′ marker about 76±3 meV.
- Eq. (1) (p. 3): DHO, χ″ = γħω/[(ħ²ω²−ε²)² + 4γ²ħ²ω²].
- Fig. 3 (p. 4): momentum series along (001), L = 0.25-0.94; fitted εq and calculation. LFO (q, ε): (0.19,72), (0.28,83), (0.36,94.5), (0.51,111), (0.70,123) ±2. LAFO ε: 41, 59, 58, 89, 89; peak: 22, 41, 47, 82, 86. Calculated at X: LFO 117, LAFO 60 and 67 (±2). LAFO polarization labels: π, π, π, σ, σ.
- Fig. 4 (p. 5): γ and FWHM vs q. LFO γ 7.5, 6.3, 4.5, 8, 5.5; FWHM 22-26. LAFO γ 51, 49, 36, 24, 23; FWHM 54, 63, 66, 53, 52. Resolution 16.5-18 meV (all ±2). Fig. 4(a): σ, θ = 78°, Ω = 150°.

## 4. Methods
- Samples: LFO (x=0) on MgGa2O4, 14 nm; LAFO (x=1) on MgAl2O4, 33 nm; pulsed laser deposition. Abstract names the family Li0.5AlxFe2.5−xO4; results and conclusion name LFO and LAFO; all figures show these two, one film each. Stated strain +0.7 % (LFO), +1 % (LAFO).
- FMR: broadband, about 5-29 GHz.
- RIXS: BL02U NanoTerasu, resolution about 17 meV FWHM, 710.45 eV for the momentum series.
- Fits: DHO convolved with Gaussian; elastic and phonon peaks (α, β, α′) with fixed energies.
- DFT: VASP, PBE+U, Wannier, TB2J, linear spin-wave theory.
- Not stated: growth conditions, FMR geometry and g factor, temperature of RIXS, scattering angles for the momentum series, spectrum counts, U value, model cell for LAFO, fit ranges and constraints.

## 5. Supplementary material
Ref. [32] (synthesis, characterization, calculation details, more Fe L and O K RIXS). Not in the arXiv listing (no ancillary files); no published version known. Not available.

## 6. Data availability
In the paper and supplement; raw data "will be made publicly available upon publication through the Stanford Digital Repository."

## 7. Headline claims
A-01 low GHz damping in both films (tier 1); A-04 Al does not degrade it (tier 2); C-10 zone-edge softening (tier 2); D-01 shorter high-q lifetimes (tier 2); D-06 low q~0 damping need not extend to finite q (tier 2); D-07 substituents alter high-q but not long-wavelength behaviour (tier 2). Ids as in the registry.

## 8. Open questions
- Q-1: Do the legend αg values follow from the fit lines (p. 2)?
- Q-2: Is LAFO overdamped, given Fig. 4(b) (p. 3)?
- Q-3: Is 1 r.l.u. = 0.186 Å-1 (p. 4)?
- Q-4: How was q varied along the specular direction at these angles (p. 4)?
- Q-5: Why does LAFO polarization change between momenta (Fig. 3(b))?
- Q-6: Can two branches explain the LAFO width (Fig. 3(d))?
- Q-7: Do refs [56], [57] match the order "manganites [56] and YIG [57]" (p. 5)?
- Q-8: Does ref [24] cover LFO (p. 5)?
- Q-9: Refs [23] and [26] appear to be the same work (p. 7-8)?
- No text addressed to a reviewer or AI system was found.
