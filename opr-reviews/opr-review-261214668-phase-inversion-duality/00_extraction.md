# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Phase-inversion Duality in the Percolating Metal-Insulator Transition of a Correlated Oxide
- **Authors (as printed):** Rivu Parvez (1,*), Aniket Bajaj (1,*), Anudeep Tullibilli (2), Pavan Nukala (2), Bhavtosh Bansal (1,†). (*) equal contribution.
- **Affiliations:** (1) Indian Institute of Science Education and Research Kolkata, Mohanpur, Nadia, West Bengal 741246, India; (2) Centre for Nanoscience and Engineering, Indian Institute of Science, Bengaluru 560012, India.
- **Venue:** arXiv preprint, category cond-mat.str-el. Letter format with End Matter and Supplemental Material in the same file (16 pages).
- **Identifier:** arXiv:2612.14668, version v1 (submitted 7 Dec 2026; the PDF header is "Dated: December 10, 2026").
- **Public:** yes (arXiv).
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2612.14668), opened in this run, lists only v1 and no correction, expression of concern or withdrawal. Its comment field says "Supplementary material is also included in this file". No ancillary files.

## 2. Abstract (verbatim)

"Correlation-driven metal-insulator transitions in metal oxides have been studied for decades. Typically, the resistance across the hysteretic transition changes by orders of magnitude within a narrow temperature window. Here, the insulating and the metallic phases coexist, with the metallic fraction continuously increasing as the temperature is raised. We have studied percolation in thin film VO2 across this transition, monitoring both the sample resistance and the metallic phase fraction. The nucleation pathways are sensitive to the temperature sweep rate with hysteresis in the conductivity versus the phase fraction plots measured during heating and cooling. These plots show a clear manifestation of the duality of the two-dimensional conductivity on account of their high symmetry. The cooling (metal-insulator) and the heating (insulator-metal) transitions show Keller-Dykhne-Mendelson phase-inversion relationship, as if occurring on Sykes-Essam matching lattices. The Efros-Shklovskii-Straley scaling collapse of the data indicates a critical percolative transition, despite the hysteresis. The experiments are reproduced with simulations of a square lattice resistor network with correlated disorder. Our work highlights how the ill-understood spinodal nucleation can be connected to correlated percolation and is a step toward elucidating the percolative conduction in neuromorphic Mott switching devices."

## 3. Structure

| Section | Location | Content |
|---|---|---|
| Introduction | p. 1 | First-order MITs, phase coexistence, contested nature of percolation, neuromorphic motivation. |
| Data and GEM fits | pp. 1-2 | Simultaneous resistance and 521 nm reflectivity vs T at several rates; conversion to normalized conductivity vs metallic fraction p; McLachlan generalized-effective-medium (GEM) fits, Eq. 1. |
| Duality and phase-interchange symmetry | pp. 2-3 | 14 curves at 7 rates; 180-degree rotation symmetry about (0.5, sqrt h); Eq. 2; Keller-Dykhne-Mendelson duality; approach to self-duality. |
| Efros-Shklovskii-Straley scaling | p. 3 | Magnet analogy; sigma(pc) ~ sqrt h in 2D; thresholds pc1, pc2 (Fig. 2b); scaling collapse (Fig. 3) with t = s = 1.3. |
| Two-component resistance network | pp. 3-4 | Sykes-Essam matching condition pc_cool + pc_heat = 1; uncorrelated bond network vs data (Fig. 4a); trial-and-error correlated network matched to data (Fig. 4b); cluster counts (Fig. 4c). |
| Discussion and Conclusions | pp. 4-5 | First-order vs continuous percolation; length-scale separation; strain; conclusions. |
| Data availability | p. 5 | Zenodo DOI 10.5281/zenodo.24921672. |
| References | pp. 5-8 | 98 references. |
| End Matter: Experimental details | p. 8 | Lock-in setup (Fig. EM1), ~9 Hz, 521 nm LED, cryostat (+/-10 mK, up to 20 K/min). |
| End Matter: Correlated-percolation simulations | p. 9 | Circular-patch algorithm, 100 x 100 network, radii r = 0.625-2.0 (Fig. EM2). |
| SM I Sample details | pp. 10-11 | PLD growth on c-sapphire, ~40 nm, XRD (Fig. S1), rocking curve (Fig. S2), AFM (Fig. S3). |
| SM II Effective medium theory | p. 11 | Maxwell-Garnett, Bruggeman, GEM (Eq. S4); t = 2.25 global; Bernoulli network fits t = 1.08, pc = 0.5. |
| SM III Resistance network simulations | pp. 11-13 | Kirchhoff solver, four-corner van der Pauw-like geometry (Fig. S4), comparison with Kirkpatrick (Fig. S5), trial-and-error matching (Fig. S6), finite size (Fig. S7), cluster counts (Fig. S8). |
| SM IV Thicker film | pp. 13-14 | ~100 nm film, 2 K/min (Fig. S9); GEM fit t = 0.78, pc = 0.8875; no duality. |
| SM V Duality background | pp. 14-15 | Derivation of the Keller-Dykhne-Mendelson relation (Eqs. S1-S8). |
| SM VI Magnetic analogy and scaling | pp. 15-16 | Scaling form sigma = h^{t/(t+s)} Phi(eps/h^{1/(t+s)}); Table S1. |

## 4. Figures, tables and numbered equations

- **Fig. 1** (p. 2): (a) four-probe resistance vs T, (b) normalized reflectivity vs T, at 1, 7, 15 K/min on a ~40 nm film; (c)-(e) normalized conductivity vs p with GEM fits. Basis of every later claim.
- **Fig. 2** (p. 2): (a) 14 curves (7 rates, 1-15 K/min) of sigma~(p) on log scale, with the product sigma~heat(p) sigma~cool(1-p) shown as a near-flat line at ~h; (b) pc1, pc2 and pc1 + pc2 vs rate, from sigma~(pc) = sqrt h (stars) and from GEM fits (circles; GEM fits imposed pc2 = 1 - pc1). Basis of the duality and Sykes-Essam claims.
- **Fig. 3** (p. 3): scaling collapse sigma~ h^{-t/(t+s)} vs (p - pc) h^{-1/(t+s)}, t = s = 1.3 (fixed), pc from sigma~(pc) = sqrt h; inset over the full range. Basis of the critical-percolation claim.
- **Fig. 4** (p. 4): (a) 1 K/min data vs uncorrelated 40 x 40 bond network (10^4 runs); (b) trial-and-error correlated network matched to data, snapshots at p = 0.1, 0.4, 0.6, 0.9; (c) mean number of clusters vs p (> 100 simulations). Basis of "correlated clusters" and of the simulation-reproduces-experiment claim.
- **Fig. EM1** (p. 8): schematic of the four-lock-in measurement.
- **Fig. EM2** (p. 9): systematic circular-patch correlated networks, 100 x 100, showing hysteresis growing with r and phase-inversion symmetry (purple).
- **Figs. S1-S3** (p. 10): XRD, rocking curve FWHM ~0.08 deg, AFM rms ~4 nm.
- **Fig. S4-S5** (p. 12): simulation geometry; agreement with Kirkpatrick's 1971 results.
- **Fig. S6** (p. 13): trial-and-error matches at 1, 7, 15 K/min.
- **Fig. S7** (p. 13): finite-size check for Bernoulli networks N = 30-140; sigma~(0.5) approaching sqrt h.
- **Fig. S8** (p. 13): cluster counts at 7 and 15 K/min.
- **Fig. S9** (p. 14): ~100 nm film, 2 K/min; GEM fit t = 0.78, pc = 0.8875.
- **Table S1** (p. 16): magnet / conductivity analogy.
- **Eq. 1** (p. 2): normalized GEM equation. **Eq. 2** (p. 2): sigma~heat(p, h) sigma~cool(1 - p, h) ~ h. Main-text scaling relations are inline (sigma(pc) ~ sigma_M h^u, u = t/(t+s)). SM equations S1-S12 (numbering restarts per section).

## 5. Methods summary

- **Sample:** VO2 films by PLD on c-plane sapphire (10 x 10 x 0.5 mm), V2O5 target, 248 nm laser, 1.2 J/cm^2, 3 Hz, 20 ns, pO2 1e-2 mbar, 600 C, cooled at 3 C/min; thickness "about 40 nm" (method of thickness determination not stated). XRD (020) peak at 2theta ~39.9 deg; rocking curve FWHM ~0.08 deg; AFM rms ~4 nm over 3 x 3 um^2. A second, ~100 nm film is used in SM IV (growth details not stated separately).
- **Number of samples:** one ~40 nm film for all main-text data; one ~100 nm film for SM IV. No repeat on a second film of the same thickness is reported.
- **Transport:** four-probe van der Pauw configuration, two lock-ins at ~9 Hz; sample voltage via 100 MOhm-input preamplifier, current via drop across a 5.2 kOhm resistor. Excitation current amplitude not stated. Contact geometry and size of the contacted region not stated.
- **Optics:** 521 nm LED modulated at low frequency; reflected intensity (PD2) and source intensity (PD1) on two further lock-ins. Spot size, spot location relative to the contacts, and angle not stated.
- **Temperature:** LN2 cryostat, +/-10 mK control, linear ramps up to 20 K/min; rates used 1, 3, 5, 7, 10, 13, 15 K/min. Location of the thermometer relative to the sample, and any thermal-lag estimate, not stated. Order in which sweeps were taken not stated; footnote [71] says at low rates loops "do not return onto the same point due to a slow evolution of the sample."
- **Processing:** temperature eliminated between resistance and reflectivity; reflectivity scaled linearly to p = 0 and p = 1 at the two ends of the hysteresis loop ("where p is presumed to be 0 and 1"); conductivity normalized by sigma_M; h = sigma_I/sigma_M ~ 4.7e-4, "slightly dependent on the thermal scan rate", assumed temperature-independent over 330-374 K. Conversion of van der Pauw resistance to conductivity not detailed (SM says "inverse of the two dimensional resistance" for simulations).
- **Fits:** GEM Eq. 1 with global t = 2.25 and one pc per heating/cooling pair, pc2 = 1 - pc1 imposed. No fit uncertainties, residuals or goodness-of-fit given.
- **Thresholds and scaling:** pc from sigma~(pc) = sqrt h; collapse with t = s = 1.3 fixed (literature 2D values), not fitted.
- **Simulations:** square bond networks, MATLAB sparse solver, four-corner geometry averaged over two orientations; Bernoulli 40 x 40 (10^4 runs in Fig. 4a; 10^3 runs per size in Fig. S7); trial-and-error matching with circular patches of radius 1.5, accept within 3-5%, 40 x 40; cluster counts via MATLAB bwlabel; systematic correlated model 100 x 100 with r = 0.625-2.0. Number of runs for EM2 curves not stated. Simulation code availability not stated.
- **Statistics:** no uncertainties on any experimental quantity (h, pc, t, product in Eq. 2).

## 6. Supplementary material

Supplied: End Matter and Supplemental Material sections I-VI are inside the PDF (pp. 8-16). Items referred to and not supplied: none found. The main text cites "[Eq. S4]" for the GEM; in the SM the GEM is Eq. S4 of section II (equation numbering restarts in several SM sections, so "Eq. S4" is ambiguous).

## 7. Data and code availability

"The data that support the findings of this study are openly available at Zenodo (https://doi.org/10.5281/zenodo.24921672), Ref [98]." No statement on simulation code.

## 8. Headline claims

| ID | Claim (verbatim) | Location | Tier |
|---|---|---|---|
| H-1 | "Here, the insulating and the metallic phases coexist, with the metallic fraction continuously increasing as the temperature is raised." | Abstract | 1 |
| H-2 | "The nucleation pathways are sensitive to the temperature sweep rate with hysteresis in the conductivity versus the phase fraction plots measured during heating and cooling." | Abstract | 2 |
| H-3 | "These plots show a clear manifestation of the duality of the two-dimensional conductivity on account of their high symmetry." | Abstract | 3 |
| H-4 | "The cooling (metal-insulator) and the heating (insulator-metal) transitions show Keller-Dykhne-Mendelson phase-inversion relationship, as if occurring on Sykes-Essam matching lattices." | Abstract | 3 |
| H-5 | "The Efros-Shklovskii-Straley scaling collapse of the data indicates a critical percolative transition, despite the hysteresis." | Abstract | 3 |
| H-6 | "The experiments are reproduced with simulations of a square lattice resistor network with correlated disorder." | Abstract | 2 |
| H-7 | "Our work highlights how the ill-understood spinodal nucleation can be connected to correlated percolation" | Abstract | 2 |
| H-8 | "The fit is remarkable for being able to describe the data in the full range 0 ≤ p ≤ 1." | p. 2 | 2 |
| H-9 | "The observed scaling collapse seems to rule out first-order percolation" | Conclusions, p. 5 | 3 |
| H-10 | "We thus infer that the percolation physics manifests only at the mesoscale, which is also independently suggested by the fact that ∼ 40 nm film has an effective two-dimensional conductivity." | Conclusions, p. 5 | 2 |
| H-11 | "The random resistance network cannot explain any of the results [12, 32]. Even under deep supersaturation the phase nucleation and growth evidently proceeds via correlated clusters." | p. 3 | 2 |

## 9. Open questions

- Q-1. Optical spot size and position relative to the van der Pauw contacts are not given. Does the reflectivity sample the same film area that carries the current?
- Q-2. Is reflectivity at 521 nm linear in metallic area fraction for a ~40 nm film on sapphire, with sub-wavelength domains (thin-film interference, effective-medium optics)? The linear scaling to p = 0, 1 is "presumed".
- Q-3. The sigma~(p) loop opens with sweep rate. Was a thermal lag between the region seen by the optics and the region seen by transport (or between the sample and thermometer) estimated or excluded? A symmetric lag on heating and cooling would shift the two branches in opposite directions.
- Q-4. If the quasistatic curve is near self-dual and the two branches are shifted symmetrically in p, Eq. 2 and pc1 + pc2 = 1 follow automatically. What in the data distinguishes genuine phase-interchanged microstructures from this?
- Q-5. Fig. 2(b) EMT points: pc2 = 1 - pc1 was imposed in the GEM fits; in what sense are they a test of pc1 + pc2 = 1?
- Q-6. Given Eq. 2, does sigma~(pc) = sqrt h on one branch already imply the same on the other at 1 - pc? Then pc1 + pc2 = 1 is not independent of Eq. 2.
- Q-7. The scaling collapse uses one value of h (~4.7e-4) for all curves, fixed t = s = 1.3, and pc defined from sigma~(pc) = sqrt h, so every curve passes through (0, 1) by construction; the window |x| <= 1 corresponds to |p - pc| <~ 0.05. Does this test critical scaling?
- Q-8. GEM t = 2.25 vs t = s = 1.3 used for scaling vs t = 1.08 for the Bernoulli network: how are these reconciled?
- Q-9. Is the statement that Bruggeman "do[es] not have this symmetry" consistent with the 2D Bruggeman formula (SM Eq. S2 with d = 2)?
- Q-10. h is assumed temperature-independent over 330-374 K; the insulating-phase resistance of VO2 is thermally activated, and heating and cooling reach the same p at different temperatures. How large is the resulting error in Eq. 2?
- Q-11. Only one ~40 nm sample is reported. Is the duality reproducible on another film of similar thickness?
- Q-12. The trial-and-error simulation is constrained to reproduce the measured curves. Which simulation outputs (cluster counts, snapshots) are not fixed by that constraint?
- Q-13. Thicker film (SM IV): h there appears ~7e-3 (Fig. S9c) and only one rate was measured. Is the absence of duality due to thickness, or to different contrast or sample quality?
- Q-14. No uncertainties are given for h, pc, t or the product in Eq. 2. How flat is "nearly flat"?
- Q-15. References [37] and [39] are the same paper (Szabo et al., PRL 124, 137402). The PDF is dated December 10, 2026, after the arXiv submission date of 7 Dec 2026.
- Q-16. No text addressed to reviewers or AI systems was found.

## 10. Summary

The authors measure resistance and optical reflectivity simultaneously on a ~40 nm VO2 film while sweeping temperature through the metal-insulator transition at seven rates. Using reflectivity as the metallic fraction p, they plot normalized conductivity against p. Heating and cooling curves form a loop that widens with sweep rate. The loops are symmetric under a 180-degree rotation about (0.5, sqrt h), which the authors identify with the Keller-Dykhne-Mendelson duality relation for 2D two-phase media: heating and cooling proceed through phase-interchanged microstructures, with thresholds summing to one as for Sykes-Essam matching lattices. A scaling collapse with 2D exponents is taken to indicate continuous critical percolation. Uncorrelated resistor networks do not match the data; correlated, trial-and-error networks reproduce it. A ~100 nm film does not show the symmetry.
