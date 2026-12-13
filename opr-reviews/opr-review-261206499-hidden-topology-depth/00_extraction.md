# Phase 0: Extraction

## 1. Bibliographic header

- **Title (as printed):** Hidden topology and depth-dependent helicity of magnetic bubbles in ferrimagnetic DyCo3 thin films
- **Authors and affiliations (as printed):** Kauser Zulfiqar (1,2,3), Martin Lang (1,2), Swapneel Amit Pathak (1,2), Dieter Lott (4), Hans Fangohr (1,2,5), Guido Meier (1,2), Samuel J. R. Holt (1,2). 1 Max Planck Institute for the Structure and Dynamics of Matter, Hamburg; 2 Center for Free-Electron Laser Science, Hamburg; 3 Department of Physics, University of Hamburg; 4 Institute for Materials Research, Helmholtz-Zentrum Hereon, Geesthacht; 5 University of Southampton.
- **Venue:** arXiv preprint, cond-mat.mtrl-sci.
- **Identifier:** arXiv:2612.06499 (DOI 10.48550/arXiv.2612.06499).
- **Version reviewed:** v1, submitted 3 Dec 2026; PDF dated December 7, 2026; 13 pages.
- **Public:** yes.
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2612.06499v1), opened in this run, shows only v1, comment "13 pages", no journal reference, no ancillary files, and no correction, expression of concern or withdrawal notice.

## 2. Abstract (verbatim)

"Magnetic textures inferred from projected imaging contrast can conceal different three-dimensional spin structures and topologies. Motivated by X-ray imaging of a 50 nm-thick ferrimagnetic DyCo3 film, we use micromagnetic simulations to resolve the internal structure of magnetic bubbles in this system. At zero Dzyaloshinskii–Moriya interaction (DMI), we find two metastable bubble states with nearly identical out-of-plane magnetization profiles. One is a continuously wound type 1 bubble with topological charge |Q| ≃ 1 in every layer. The other is a type 2 bubble whose Bloch-line-like defects suppress Q in the film interior. Layer-resolved fitting shows that the type 1 bubble has an almost cylindrical core but a helicity that twists through the film thickness, driven by the depth-dependent demagnetising field. Interfacial DMI biases the wall towards Néel chirality and changes the bubble radius and wall width. A reduced parameter sweep maps the competition between effective anisotropy and DMI. Simulated imaging shows that normal-incidence X-ray microscopy cannot distinguish the two bubble states. In contrast, the differential contrast from opposite tilts in the xz plane separates them clearly, and Lorentz transmission electron microscopy provides a complementary fingerprint. These results offer an experimentally testable route to resolving hidden bubble topology in ferrimagnetic thin films."

(Eleven sentences; numbered Abs-1 to Abs-11 in the registry coverage table.)

## 3. Structure

| Section | Location | Content |
|---|---|---|
| I Introduction | pp. 1–2 | Skyrmion background; DyCo3 experiments of Refs. [26] (~40 nm textures at 90 K) and [27] (Néel walls in projection at 26 K); bubble terminology; type 1 vs type 2 bubbles; outline. |
| II A Model and parameters | pp. 2–3, Eqs. (1)–(3), Table I | Single effective magnetization; energy with exchange, uniaxial anisotropy, interfacial DMI, Zeeman, demag; parameter table. |
| II B Discretization | p. 3 | OOMMF and MuMax3 via Ubermag; 1000×1000×10 cells of 1×1×5 nm (depth-resolved); 1000×1000×1 cells of 1×1×50 nm (reduced); ℓex ≈ 7.3 nm. |
| II C Initial states, topology | p. 3, Eq. (4) | Type 1 from Bloch skyrmion ansatz (R = 50 nm, w = 10 nm); type 2 from cylindrical seed; Q per layer. |
| II D Profile fitting | p. 4, Eqs. (5)–(7) | Analytical skyrmion profile, fit along y = 0 line, per layer. |
| II E Depth-resolved DMI sweep | p. 4 | D from 0 to 1 mJ/m² in 20 steps at fixed Ku. |
| II F Reduced sweep and classification | p. 4 | 50×50 (Ku, D) grid, single-cell MuMax3; autoencoder (12-d latent) on central 800×800 mx; GMM with BIC → five clusters. |
| II G Simulated imaging | pp. 4–5 | mag2exp: X-ray normal incidence and ±30° tilt (difference, 50 nm FWHM blur); LTEM Fresnel (300 kV, −0.4 mm defocus); MFM (30 nm lift, 30 nm blur). |
| III A Two bubble states at D = 0 | pp. 5–6, Figs. 1–3, Table II | In-plane maps, energies, layer Q, line scans. |
| III B Depth dependence of type 1 | pp. 6–7, Fig. 4 | Per-layer fit of R, w, γ. |
| III C DMI dependence | pp. 7–8, Fig. 5 | γ(z), ⟨R⟩, ⟨w⟩ vs D. |
| III D Classification | pp. 8–9, Fig. 6 | Five classes in (Keff, D). |
| III E Fitted maps | p. 9, Fig. 7 | R, w, γ maps in positive Keff region; line cut at Keff ≈ 24 kJ/m³. |
| III F Comparison with experiment | pp. 9–10 | Experimental radius 35–42 nm vs Fig. 7(a); non-uniqueness. |
| III G Simulated imaging | pp. 10–11, Fig. 8 | X-ray, differential X-ray, LTEM, MFM for type 1 and type 2. |
| IV Conclusions | p. 11 | Summary. |
| Acknowledgments, author contributions, data availability, references [1]–[58] | pp. 11–13 | |

## 4. Figures, tables, equations

- **Eq. (1)** M = Ms m. Basis of single-effective-magnetization model (no sublattices).
- **Eq. (2)** Energy functional with interfacial DMI. Basis of all simulations.
- **Eq. (3)** Keff = Ku − μ0Ms²/2. Used to present parameters.
- **Eq. (4)** Layer topological charge. Basis of the Q-per-layer claim (Fig. 2).
- **Eqs. (5)–(7)** Skyrmion ansatz and line-scan form. Basis of R, w, γ extraction (Figs. 4, 5, 7).
- **Table I** Parameters: A = 6 pJ/m, Ms = 4.2×10⁵ A/m, μ0Hz = −0.110 T, Ku = 1.68×10⁵ (and 0–2.0×10⁵) J/m³, D = 0–1.0 mJ/m², α = 0.01 (MuMax3).
- **Fig. 1** mz and in-plane angle maps of type 1 and type 2 at z = 2.5, 27.5, 47.5 nm. Supports "nearly identical mz" and "continuous vs interrupted winding".
- **Table II** Total energies of FM, type 1, type 2 at D = 0; excess energies 2.541×10⁻¹⁹ J and 3.737×10⁻¹⁸ J. Supports metastability/energy ordering.
- **Fig. 2** Layer-resolved Q vs z: type 1 ≈ 1 everywhere; type 2 ≈ 0 in eight interior layers, ≈ 1 in the top and bottom layers. Supports topology claims.
- **Fig. 3** Line scans mx, my, mz along x, central layer, both states. Supports my sign difference.
- **Fig. 4** (a–c) fit at z = 22.5 nm; (d) R(z) 64.0–64.75 nm; (e) w(z) ~6 nm (interior) to ~10 nm (surfaces); (f) γ(z) from ~π/8 to ~7π/8. Supports cylindrical core and helicity twist.
- **Fig. 5** (a) γ(z) for several D; (b) ⟨R⟩ from ~64.5 to ~71.5 nm for D up to ~0.55 mJ/m²; (c) ⟨w⟩ from ~7.8 to ~7.2 nm. Supports DMI effects.
- **Fig. 6** (a) class map in (Keff ≈ −111 to +89 kJ/m³, D = 0–1); (b) representative mx, my, mz for classes 1–5. Supports parameter-space map.
- **Fig. 7** (a) R map ~35 to >90 nm; (b) w map ~5.5–9 nm; (c) γ map π/2 → π; (d) γ vs D at Keff ≈ 24 kJ/m³. Positive Keff only.
- **Fig. 8** (a,b) normal-incidence X-ray; (c,d) ΔI30 (type 1 two-lobed, type 2 four-lobed); (e,f) LTEM (ring vs broken ring); (g,h) MFM. Supports imaging claims.

## 5. Methods summary

- **System modelled:** 1 µm × 1 µm × 50 nm square film; only the DyCo3 layer is magnetic; Ta cap and Si3N4 substrate not modelled. Single net magnetization; Dy and Co sublattices not treated separately (Sec. II A).
- **Parameters:** Ms = 4.2×10⁵ A/m "to represent the DyCo3 system under the experimental conditions at 90 K [26]"; field −0.110 T "corresponding to the field at which isolated skyrmions were observed in the experiment at 90 K [26]". The exchange stiffness A = 6×10⁻¹² J/m and the anisotropy Ku = 1.68×10⁵ J/m³ are given without a source or justification (unstated). DMI treated as interfacial, Cnv, uniform through the thickness (Eq. 2), its value a control parameter.
- **Solvers:** OOMMF (depth-resolved runs, energy minimization) and MuMax3 (reduced sweep, α = 0.01), via Ubermag. Minimizer settings, convergence/stopping criteria and boundary conditions (open, no PBC presumed) are not stated.
- **Mesh:** 1×1×5 nm³ (10 layers) or 1×1×50 nm³ (single cell). ℓex ≈ 7.3 nm. No mesh-convergence test reported (e.g. finer z-cells, larger lateral size).
- **Initial states:** type 1 from Bloch skyrmion ansatz (R = 50 nm, w = 10 nm, γ = π/2); type 2 from a sharp cylindrical domain. Reduced sweep: all 2500 points from the same Bloch ansatz. No other seeds (e.g. opposite helicity, Néel seed, stripe) reported.
- **Analysis:** per-layer Q (Eq. 4); profile fitting along y = 0 line (Eqs. 5–7); fitting algorithm, weights and fit uncertainties not stated. Classification: convolutional autoencoder, 12-d latent, 30 epochs, Adam, MSE; GMM with BIC over 2–5 components chose 5 (the maximum tested); labels by inspection.
- **Imaging simulation:** mag2exp; X-ray: projection along beam, ±30° about y, 50 nm FWHM Gaussian; LTEM: 300 kV, −0.4 mm defocus, Tikhonov kc = 0.1; MFM: 30 nm lift, tip moment 10⁻¹⁶ A m², Q = 650, k = 3 N/m, 30 nm FWHM. No noise model; imaging done only for D = 0 states.
- **Statistics:** deterministic simulations; no uncertainties on fitted R, w, γ.

## 6. Supplementary material

None supplied and none referred to in the text. The arXiv page lists no ancillary files.

## 7. Data and code availability

"Data and code to reproduce all results will be made available together with the final publication." (p. 11). Not available at review time.

## 8. Headline claims

1. Two metastable bubble states at D = 0 with nearly identical mz profiles (Abstract; Sec. III A; Figs. 1, 3; Table II). Tier 2.
2. Type 1 has |Q| ≃ 1 in every layer (Abstract; Fig. 2). Tier 1–2.
3. Type 2 Bloch-line-like defects suppress Q in the interior (Abstract; Fig. 2). Tier 2.
4. Type 1 core almost cylindrical, helicity twists through thickness, driven by depth-dependent demag field (Abstract; Fig. 4). Tier 2.
5. Interfacial DMI biases wall to Néel and changes radius and wall width (Abstract; Fig. 5). Tier 1.
6. Reduced sweep maps Keff–DMI competition (Abstract; Figs. 6, 7). Tier 1–2.
7. Normal-incidence X-ray cannot distinguish the two states (Abstract; Fig. 8a,b). Tier 1.
8. Differential contrast from opposite xz tilts separates them clearly; LTEM gives complementary fingerprint (Abstract; Fig. 8c–f). Tier 2.
9. Results offer an experimentally testable route to resolving hidden bubble topology in ferrimagnetic thin films / in DyCo3 (Abstract; title; Conclusions). Tier 2.

## 9. Open questions

- Q-1: A = 6 pJ/m and Ku = 1.68×10⁵ J/m³ have no source. Are they measured for DyCo3 at 90 K, and how sensitive are the headline results to them?
- Q-2: The depth-resolved type 1 bubble at the chosen parameters has R ≈ 64.5 nm, whereas the experiment [26] reports 35–42 nm. Is the parameter set that produces the headline results the one that matches DyCo3?
- Q-3: The type 2 layer-Q jumps from ≈ 0 to ≈ 1 between adjacent layers near each surface (Fig. 2). In a continuous field this needs singular points (Bloch points) between layers; are they present, and are they resolved by 5 nm cells?
- Q-4: Fig. 4(e) shows w ranging from ~6 nm to ~10 nm, while the text says w "varies only slightly with depth". Which is intended?
- Q-5: Fig. 1 calls z = 27.5 nm the central layer, Fig. 4 calls z = 22.5 nm the central layer.
- Q-6: The DMI sweep is said to run from 0 to 1 mJ/m², but Fig. 5 shows only D ≲ 0.55–0.6 mJ/m². What happened at larger D?
- Q-7: No mesh-convergence or lateral-size test; no minimizer convergence criterion stated. Are the energies in Table II (differences at the 10⁻⁴ relative level of the total) converged?
- Q-8: Does the ±30° differential X-ray distinction hold for other orientations of the Bloch lines relative to the tilt axis, for the opposite helicity of type 1, for the experimental radius (~40 nm) and resolution, and with noise?
- Q-9: Imaging contrast is computed only at D = 0, whereas Ref. [27] reports Néel walls in projection, implying finite DMI. Do the X-ray and LTEM distinctions hold at the D that would match experiment?
- Q-10: Classes 3–5 extend to Keff ≈ −35 kJ/m³ in Fig. 6(a), while Sec. III E calls the analysed area "the positive-Keff isolated-skyrmion region" and Fig. 7 shows only positive Keff.
- Q-11: At Keff ≈ 57 kJ/m³, D = 0, the single-cell R in Fig. 7(a) appears smaller than the ten-layer value of 64.5 nm; how do the two models compare at the same parameters?
- Q-12: The BIC selected five clusters, the maximum tested (2–5). Was a larger number tested?
- Q-13: The paper is classified as concerning ferrimagnetic DyCo3, but the model has no ferrimagnetic physics beyond the net Ms. What in the results is specific to DyCo3?
- No text addressed to a reviewer or to an AI system was found.

## 10. Summary

The paper uses micromagnetic simulations of a 50-nm film with parameters partly taken from DyCo3 experiments. Without DMI it finds two stable bubbles that look the same in out-of-plane magnetization: a type 1 bubble whose wall winds once (topological charge about 1 in every layer) and a type 2 bubble with two Bloch-line-like defects (charge about 0 in the interior, about 1 in the surface layers). The type 1 wall twists from near-Néel at one surface through Bloch in the middle to the opposite Néel at the other, due to stray fields. Adding interfacial DMI pushes the wall towards Néel and enlarges the bubble. A single-layer parameter sweep, classified by machine learning, maps where in-plane, maze and bubble states occur. Simulated images show normal-incidence X-ray cannot tell the bubbles apart, while a differential ±30° tilted X-ray image and LTEM can.
