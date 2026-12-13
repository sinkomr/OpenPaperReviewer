# 00 Extraction

## 1. Bibliographic header

- **Title:** Coherent Electronic Lensing in Proximitized Graphene
- **Authors (as printed):** Ivan Villani, Samuele Fracassi, Niccolò Traverso Ziani, Maura Sassetti, Matteo Carrega*, Vaidotas Mišeikis, Camilla Coletti, Fabio Beltram, Kenji Watanabe, Takashi Taniguchi, Sergio Pezzini*, Stefan Heun* (* corresponding)
- **Affiliations (as printed):** (1) Istituto Nanoscienze-CNR, NEST-Scuola Normale Superiore, Pisa, Italy; (2) Dipartimento di Fisica, Università di Genova, Italy; (3) CNR-SPIN, Genova, Italy; (4) Center for Nanotechnology Innovation, Laboratorio NEST, Istituto Italiano di Tecnologia, Pisa, Italy; (5) Research Center for Electronic and Optical Materials, NIMS, Tsukuba, Japan; (6) Research Center for Materials Nanoarchitectonics, NIMS, Tsukuba, Japan.
- **Venue:** arXiv preprint, cond-mat.mes-hall (cross-lists cond-mat.supr-con, quant-ph).
- **Identifier:** arXiv:2610.38476 (arXiv DOI 10.48550/arXiv.2610.38476).
- **Version reviewed:** v1, submitted 28 Oct 2026. 19 pages: main text pp. 1–9, Supporting Information pp. 10–15, references pp. 16–18, acknowledgments p. 19.
- **Public:** yes.
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2610.38476, opened 2026-12-12) lists only v1, no journal reference, no ancillary files, and no correction, withdrawal or other notice.

## 2. Abstract (verbatim)

"Spatially resolved control of coherent electron transport offers a route to understanding and engineering interference phenomena in hybrid superconducting devices. Here, we use Scanning Gate Microscopy (SGM) to investigate Fabry-Pérot (FP) interference in the n-p-n cavity of a ballistic graphene Josephson junction. Spatial maps of the superconducting switching current and normal-state conductance reveal circular interference fringes arising from two distinct effects of the SGM tip potential. A global shift of the Fermi wave vector modulates the FP resonances of the cavity, while a local perturbation produces additional oscillations that persist at fixed Fermi wave vector as the tip bias is varied. An analytical model identifies the origin of this local response with coherent electron lensing, in which the tip modifies the phase accumulated along interfering trajectories. The measured fringe patterns in the switching current indicate that this mechanism affects superconducting transport, consistent with tip-induced shifts of the resonance conditions for Andreev bound states. These results establish SGM as a tunable local lens for controlling interference in superconducting ballistic graphene devices."

## 3. Structure

The main text has no section headings; locations are given by page and paragraph.

| Location | Content |
|---|---|
| p. 1–2, paras 1–6 | Introduction: electron quantum optics, graphene p-n junctions, FP interferometry, SGM, graphene Josephson junctions; novelty statement (p. 2 para 6). |
| p. 2 paras 7–8 | Device (CVD graphene, hBN encapsulation, Nb edge contacts) and SGM set-up (300 mK, tip-to-graphene distance 100 nm). |
| p. 2–4 | Fig. 1: SGM maps of Isw and G at VBG = −20 V, Vtip = 10 V; background modulation and circular fringes; Isw–G correlation; switch to lock-in G. |
| p. 4–6 | Fig. 2: back-gate sweep, n-p-n cavity from Nb Fermi-level pinning, G(VBG, Vtip) with tip at junction centre, effective CNP shift, crossings at constant effective chemical potential, Lc extraction by FFT. |
| p. 6–7 | Analytical model, Eqs. (1)–(3): tip potential = average + local Lorentzian part; local part gives phase δθ ("coherent lensing"); comparison with data in Fig. 2g; tip-radius dependence. |
| p. 7–8 | Fig. 3: G(Vtip, xtip), SGM G maps at four Vtip, circular fringes explained by equipotentials of ⟨Vtip⟩, tight-binding simulations of maps. |
| p. 8–9 | Superconducting regime: lensing said to determine Isw fringe pattern via Andreev bound states going off resonance; concluding sentence. |
| SI p. 10 | Fabrication methods; Fig. S1 (Isw map at Vtip = −10 V). |
| SI p. 10–12 | Lock-in vs DC conductance maps, Pearson-correlation alignment (Fig. S2). |
| SI p. 12 | Polynomial background removal (Fig. S3). |
| SI p. 12–13 | Analytical model derivation, Eqs. (S4)–(S10); tip-radius dependence (Fig. S4). |
| SI p. 13–15 | Numerical (Kwant, coarse-grained tight-binding) model, Eq. (S11), Table S1, Fig. S5. |

## 4. Figures, tables and numbered equations

- **Fig. 1a,b:** device schematic; optical image (L = 600 nm, W = 3 µm). Device geometry.
- **Fig. 1c:** SGM map of Isw (5 × 3.6 µm², VBG = −20 V, Vtip = 10 V); background reduction plus intersecting circular fringes. Basis of the superconducting-fringe claims.
- **Fig. 1d:** two V–Ibias curves on a fringe maximum and minimum: Isw = 225 vs 193 nA; G = 110.2 ± 0.1 vs 106.5 ± 0.1 e²/h (fit 300–400 nA). Quantifies fringe contrast.
- **Fig. 1e:** G map from the same V–Ibias dataset; same fringes.
- **Fig. 1f:** line cuts of Isw and G (average of three lines around ytip = 0) with dotted lines marking aligned extrema. Basis of "equivalent to consider either G or Isw".
- **Fig. 2a:** back-gate sweep without tip, CNP at −6.3 V, electron–hole asymmetry; upper inset ΔG oscillations for VBG in (−20, −13) V; lower inset sketch of n-p-n cavity. Basis of the n-p-n FP cavity.
- **Fig. 2b:** G(VBG, Vtip), tip at junction centre; dashed line = fitted effective CNP; parallelogram = region of Fig. 2d. Basis of the ~29% lever arm.
- **Fig. 2c:** ΔG after 2D polynomial background removal for −20 ≤ VBG ≤ −13.5 V; inclined stripes with crossings. Basis of "tip is not a global top gate".
- **Fig. 2d:** ΔG vs kF,eff and Vtip (kF,eff about −133 to −78 µm⁻¹).
- **Fig. 2e,f:** line cuts at Vtip = 10, 0, −10 V and their Fourier spectra (peak near Lc ≈ 500 nm). Basis of Lc = 460 ± 25 nm independent of Vtip.
- **Fig. 2g:** ΔG vs Vtip at kF,eff = −114.87, −125.08, −133.11 µm⁻¹, experiment (dashed) vs model Eq. 2 (solid), arbitrary units, η = 0.1 V⁻¹, Lc = 530 nm, W = 3 µm, R = 430 nm. Basis of "excellent agreement" and of the lensing identification.
- **Fig. 3a:** G(Vtip, xtip) at ytip = 0, VBG = −20 V.
- **Fig. 3b:** line cut of 3a at Vtip = 10 V vs line cut of 3f at ytip = 0, with five guide lines.
- **Fig. 3c–f:** lock-in SGM G maps at Vtip = −10, −5, 7.5, 10 V (4 × 3.6 µm²).
- **Fig. 3g,h:** zooms of 3e,f over the junction; **Fig. 3i,j:** tight-binding simulations of 3g,h (coarse pixels). Basis of "simulations effectively reproduce the fringe pattern".
- **Fig. S1:** Isw map at Vtip = −10 V, a 6 × 1.2 µm strip, with a horizontal artefact line near ytip ≈ 0.55 µm.
- **Fig. S2a–f:** GDC map, interpolated GDC, GLI map, Pearson correlation vs shift (colour scale 0–0.5, labelled "e²/h"), shifted GDC, line cuts at ytip = 2 µm.
- **Fig. S3a,b:** G(VBG, Vtip) zoom and fitted polynomial background.
- **Fig. S4:** model ΔG(Vtip) for R = 100, 250, 430 nm at kF = 125.08 µm⁻¹, with experiment.
- **Fig. S5a,b:** simulation geometry and µ(y) profile.
- **Table S1:** simulation parameters (a = 14 nm, t = 67.5 meV, W = 3 µm, L = 600 nm, l = 440 nm, m = 80 nm, µleads = 64 meV, α = 27 meV V^−1/2, β = 21.6 meV V^−1/2, R = 436 nm, Vdis = 1.35 meV, ξ = 60 nm, f = 10%).
- **Eq. (1):** Vtip(x, y) ≃ ⟨Vtip⟩ + vtip(x, y).
- **Eq. (2)/(S9):** conductance as kx- and x-integral of [1 + Feff sin²(kF,eff Lc + δθ(x − xtip))]⁻¹.
- **Eq. (3)/(S10):** δθ(x − xtip) = 2(ηVtip) kF,eff R²/√(R² + (x − xtip)²) · arctan(L / (2√(R² + (x − xtip)²))).
- **p. 6 (unnumbered):** r = 1 − exp(−2kx²/kF,eff²).
- **Eqs. (S4)–(S8):** Dirac equation per x, path-sum amplitude, WKB phase, conductance.
- **Eq. (S11):** Lorentzian tip potential; µp(Vbg) = α sgn(Vbg)√|Vbg|, µ0,tip(Vtip) = β sgn(Vtip)√|Vtip|; Landauer G = (e²/h) Tr tt†.

## 5. Methods summary

- **Sample:** one device, a graphene Josephson junction, L = 600 nm, W = 3 µm; CVD graphene encapsulated in two 30 nm hBN flakes on Si/SiO2 back gate (SiO2 thickness not stated); Nb sputtered edge contacts, 60 nm. Fabrication refers to Refs. [43, 50, 53]. Raman/AFM pre-screening for flat areas. No mobility, mean free path or Nb gap value is given for this device.
- **Instrument:** Janis cryostat with Attocube AFM head at T = 300 mK; cryogenic filters; SGM in "flying mode", constant tip-to-graphene distance 100 nm (70 nm to the hBN surface). Tip material and shape not stated.
- **Isw maps:** V–Ibias sweep 0 → 400 nA at every pixel; Isw by a voltage threshold (threshold value not stated); number of sweeps per pixel not stated; no switching-statistics information. G from linear fit to 300–400 nA branch; uncertainty ±0.1 e²/h quoted (fit error).
- **Lock-in G:** 100 nA AC on 2 µA DC bias. AC frequency not stated. Caption of Fig. 2b says the bias is "large enough to suppress any contribution from the excess current".
- **Back-gate lever arm:** n = 8.2 × 10¹¹ cm⁻² at VBG = −20 V (implies α ≈ 6 × 10¹⁰ cm⁻² V⁻¹ with ΔVBG = −13.7 V from Fig. S1 caption); method of determination not stated.
- **Data processing:** 2D polynomial background subtraction (order not stated) for ΔG in Fig. 2c,d,g; kF,eff = √(πα(VBG − VCNP,eff)), with VCNP,eff a linear fit to conductance minima; Lc from FFT of ΔG(kF,eff) (how uncertainty ±25 nm is obtained not stated); line cuts averaged over three lines; GDC–GLI alignment by maximizing a Pearson coefficient over shifts, optimum (−500, −180) nm; maps re-centred and cropped.
- **Analytical model:** Shytov-type FP sum extended to a position-dependent phase; fitted/chosen parameters η = 0.1 V⁻¹, Lc = 530 nm, R = 430 nm; normalization "the same for all curves" in arbitrary units; how parameters were chosen not stated; no goodness-of-fit measure.
- **Numerical model:** Kwant, coarse-grained armchair-edge graphene, smooth µ(y) for contact doping, Gaussian disorder puddles (one realization or average not stated), Lorentzian tip with R = 436 nm; how α, β, R, µleads and disorder were chosen not stated. Normal-state Landauer conductance only; no superconducting simulation.
- **Statistics:** no repeated devices; uncertainties given only for G fits and Lc.

## 6. Supplementary material

The Supporting Information is included in the PDF (pp. 10–15): fabrication, Fig. S1–S5, Table S1, derivations. Every SI item referred to in the main text is present. No ancillary files on arXiv. No separate data or code files.

## 7. Data and code availability

No data- or code-availability statement in the paper. Simulations use Kwant [65]; the analysis uses scipy.stats.pearsonr.

## 8. Headline claims

1. H1 (Abstract 3; p. 3–4, Figs. 1c,e): maps of Isw and normal-state G show circular interference fringes produced by the tip. Tier 2.
2. H2 (Abstract 2; p. 4, Fig. 2a): the junction hosts an n-p-n FP cavity formed by Nb-induced Fermi-level pinning. Tier 1.
3. H3 (Abstract 4; p. 4–5, Fig. 2b): a global shift of the Fermi wave vector by the tip (~29% lever arm) modulates the FP resonances. Tier 2.
4. H4 (Abstract 4; p. 6, Figs. 2c–f): a local perturbation produces additional oscillations that persist at fixed kF,eff as Vtip varies, and Lc does not change. Tier 2.
5. H5 (Abstract 5; p. 6–7, Eqs. 1–3, Fig. 2g): an analytical model identifies the local response as coherent electron lensing; "excellent agreement" with data. Tier 2.
6. H6 (p. 7–8, Fig. 3): circular fringe shape from equipotentials of ⟨Vtip⟩ and tight-binding simulations reproduce the fringes. Tier 2.
7. H7 (Abstract 6; p. 8–9, Fig. 1c,f): the lensing mechanism determines the Isw fringe pattern, consistent with tip-induced shifts of Andreev bound-state resonance. Tier 2.
8. H8 (Abstract 7; p. 9): SGM established as a tunable local lens / active control of the quantum phase in superconducting ballistic graphene devices. Tier 2.
9. H9 (p. 2): novelty: the tip controls an existing n-p-n cavity, unlike earlier SGM work where the tip created the cavity. Tier 2.

## 9. Open questions

- Q-1: Isw·R changes between the two points of Fig. 1d (225 nA × 1/110.2 vs 193 nA × 1/106.5, about 12%), and Fig. 1f shows ~25% Isw variation against ~7% G variation. Is the statement that the IswRn link "is also observed here" meant quantitatively, and what does the stronger relative modulation of Isw imply?
- Q-2: The text says "a positive correlation exists between normal-state resistance Rn and switching current Isw" while the cited relation (constant IswRn) implies an inverse relation with Rn. Is this a wording slip?
- Q-3: With G ≈ 80 e²/h and a 2 µA DC bias, the DC voltage is roughly 0.65 mV. What is the Nb gap of this device, and is the lock-in bias above 2Δ/e as the Fig. 2b caption's "suppress any contribution from the excess current" implies?
- Q-4: Three different cavity lengths appear: 427 ± 30 nm (back-gate sweep), 460 ± 25 nm (FFT vs kF,eff), 530 nm (model Fig. 2g), plus l = 440 nm in the simulation. How was 530 nm chosen and does the fit depend on it?
- Q-5: How were η, R and Lc of Fig. 2g chosen (fit, by eye)? What normalization was applied? Is there any quantitative measure of the "excellent agreement"?
- Q-6: η = 0.1 V⁻¹ gives ηVtip up to 0.7 in Fig. 2g (and 1 at 10 V), described as a fraction of the Fermi energy. Is the perturbative expansion in Eq. S7–S8 valid at these values?
- Q-7: The interface reflection r = 1 − exp(−2kx²/kF,eff²) has no interface-width parameter; the simulation uses an 80 nm interface. Where does the factor 2 come from?
- Q-8: Eq. (3) uses L and the sine argument uses Lc; the SI says "Lc represents an effective length over which electrons start to feel the effect of the tip". Which length enters where?
- Q-9: What is the Pearson coefficient at the optimal shift in Fig. S2d, and how much of it comes from the smooth background dome rather than the fringes?
- Q-10: The simulated maps (Fig. 3i,j) are coarse and cover only the junction area; is there a quantitative comparison with Fig. 3g,h? Is the disorder a single realization?
- Q-11: "This allows us to exclude other non-tip-induced effects": which non-tip-induced effects are meant, given that the fringes move with the tip?
- Q-12: No model or simulation of Isw is given. What evidence beyond the Isw–G co-location supports Andreev-bound-state resonance shifts specifically?
- Q-13: Fig. S1 is a narrow 6 × 1.2 µm strip with an artefact line; are circular fringes resolvable in it?
- Q-14: Isw from a voltage threshold on single sweeps: what is the switching-current spread at a fixed pixel, compared with the 32 nA fringe contrast?
- Q-15: The effective CNP at Vtip = 0 in Fig. 2b (≈ −7.8 V by reading the dashed line) differs from the tip-free −6.3 V of Fig. 2a. Is there a tip work-function offset?
- Q-16: Fig. S4: main text says "the main harmonic increases systematically as the Lorentzian radius decreases"; SI says the period increases. Is this a model property being presented as evidence?
- Q-17: SI p. 12 refers to "Fig. S2, Fig. S5" for scattering modes; Fig. S2 is the lock-in alignment figure. Wrong reference?
- Q-18: Herbschleb et al. [33] imaged coherent transport in graphene p-n-p junctions by SGM. How does that relate to the novelty statement that earlier SGM graphene work created the cavity with the tip?
- Q-19: Only one device and one back-gate value (VBG = −20 V) are used for the maps; are the fringes seen at other densities and in other devices?
- No text addressed to reviewers or AI systems was found.

## 10. Summary

The authors place a biased SGM tip 100 nm above a 600 nm long, 3 µm wide graphene Josephson junction with Nb contacts. Contact doping makes the junction an n-p-n cavity in the hole regime, and the conductance shows Fabry-Pérot oscillations. Maps of switching current and conductance versus tip position show a broad background plus circular fringes. With the tip parked at the centre, the tip acts partly as a global gate (29% lever arm), but oscillations remain at fixed effective Fermi wave vector, and the cavity length is unchanged. An analytical model in which the local part of the tip potential adds a position-dependent phase ("coherent lensing") reproduces the Vtip dependence; tight-binding simulations reproduce the map fringes. Because switching-current and conductance fringes coincide, the authors conclude that lensing also acts on Andreev bound states, and that SGM is a tunable local lens.
