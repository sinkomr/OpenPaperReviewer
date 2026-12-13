# Phase 0: Intake and extraction

## Intake

Mode: standard. Intake: stated_in_request ("This is an automated run: do a standard review, do not wait for answers."). The intake question was not asked. No user concerns.

## 1. Bibliographic header

- **Title:** Infinite-Temperature Spin Transport in a Strongly-Interacting Two-Dimensional Ensemble of Color Centers in Hexagonal Boron Nitride
- **Authors (as printed):** Wonjae Lee, Zhelun Zhang, Jonathan N. Hallén, Sangha Kim, Vincent S. Liu, Ruotian Gong, Thomas Poirier, Bingtian Ye, Chong Zu, James H. Edgar, Chris R. Laumann, Norman Y. Yao (first three marked equal contribution).
- **Affiliations (as printed):** Department of Physics, Harvard University; Department of Physics, Boston University; Department of Physics, Washington University, St. Louis; Department of Physics, University of California, Berkeley; Tim Taylor Department of Chemical Engineering, Kansas State University; School of Physics, Peking University.
- **Venue:** arXiv preprint, cond-mat.mes-hall. Format is a Letter (main text cites "In this Letter").
- **Identifier:** arXiv:2612.02567, version v1 (submitted 1 Dec 2026; PDF dated December 3, 2026). arXiv DOI 10.48550/arXiv.2612.02567 (pending registration per the landing page).
- **Version reviewed:** v1, 35-page PDF: main text (pp. 1-8, 4 numbered pages of text, 3 figures, 1 table, 77 references) followed by the Supplemental Material (pp. 9-35, own numbering, 17 figures, 3 tables, 32 references).
- **Public:** yes (arXiv).
- **Notices:** The arXiv landing page (https://arxiv.org/abs/2612.02567, opened 2026-12-12) shows only v1, no comments field, no journal reference, no ancillary files, and no correction, withdrawal or other notice.

## 2. Abstract (verbatim)

"Strongly interacting color-center ensembles are typically three-dimensional. While such systems have been used as both quantum sensors and simulators of many-body dynamics, accessing lower dimensional interacting spin physics remains an outstanding challenge. Realizing this goal requires more than just a two-dimensional host material: interactions must dominate the spin dynamics. Here, we demonstrate dipolar-interaction dominated two-dimensional spin dynamics in ensembles of negatively charged boron vacancy (V_B^−) defects in few-layer hexagonal boron nitride (hBN), where the flake thickness is smaller than the average inter-defect spacing. We use many-body noise spectroscopy to characterize the effective dimensionality of the interacting ensemble. We further investigate infinite temperature spin transport in both two- and three-dimensional V_B^− ensembles. Our measurements of the local autocorrelations distinguish transport of the conserved component of the spin magnetization from the decay of the transverse components. The transport is substantially slower in two-dimensional flakes than in three-dimensional ensembles."

## 3. Structure

| Section | Location | Content |
|---|---|---|
| Introduction | main p. 1-2 | Motivation: 2D color-centre ensembles need thin layer and dominant dipolar interactions; states two main results. |
| Experimental system | main p. 2 | h10B15N crystals, neutron irradiation at three fluences, exfoliation onto Si; V_B^− spin-1, Bz ≈ 37 mT, 532 nm readout. |
| Characterizing the interacting regime | main p. 2 | Conventional diagnostics (T2 saturation vs XY-8 spacing; DROID extension); L2/L3 saturate at ~850 ns with no DROID gain. |
| Coherence saturation from hyperfine-mediated nuclear dynamics | main p. 2-3 | Electron-mediated nuclear flip-flops produce fluctuating detuning; analytic and ED estimates of T2XY8 ~ 1 µs. |
| Approaching 2D strongly-interacting ensembles | main p. 3-4 | Eq. (1) stretch exponent β = D/3; H3 β = 1.01, H2 β = 0.69; DTWA density estimates 27 and 68 ppm; M2 nuclear-limited. |
| Spin transport in 2D V_B^− ensembles | main p. 4-5 | XXZ Hamiltonian Eq. (2); disorder-winding protocol; C^XX vs C^ZZ in H3; C^ZZ in H2 vs H3; DTWA diffusive tails only at t ≳ 100 µs. |
| Outlook | main p. 5 | Pulse engineering, sensing, many-body physics. |
| SM I | SM p. 2 | Crystal growth, irradiation (1, 10, 60 h at ~1e12 n cm^-2 s^-1), exfoliation, AFM; SM Table I thicknesses; confocal setup. |
| SM II | SM p. 3-5 | T2XY8 vs τ0 (SM Fig. 1); XY-8 vs DROID-12 (SM Fig. 2). |
| SM III | SM p. 5-15 | Partial driving (driven fraction 0.34); cluster DTWA (A = 6.5e3 ns·ppm, Eq. 11); nuclear-spin decoherence analytic (τg ≈ 0.5 µs) and ED (T1/e ≈ 0.6-0.9 µs); comparison of density methods (SM Table III), ODMR E-splitting Monte Carlo with correlated charges (SM Fig. 7), NV cross-relaxation, Raman. |
| SM IV | SM p. 15-16 | Thickness dependence; SM Fig. 8 includes 10 nm flake and DTWA predictions for H2 and M2. |
| SM V | SM p. 16-18 | Derivation of disorder-winding C^XY and C^XZ signals. |
| SM VI | SM p. 18-25 | Imperfections: winding-time choice (SM Fig. 9), dynamic disorder via spin-locking (SM Figs. 10, 11, 16), pulse-error coefficients Eqs. (65)-(68), L3 control (SM Figs. 12, 13), H3 and H2 (SM Figs. 14, 15). |
| SM VII | SM p. 25 | DTWA up to ~1000 spins: diffusive t^(-d/2) tails at late times (SM Fig. 17). |

## 4. Figures, tables, numbered equations

- **Fig. 1:** (a) schematic; (b) ODMR at 37 mT with four 15N hyperfine lines; (c) nuclear flip-flop schematic; (d) PL map; (e,f) AFM of the same flake, 3 nm step. Supports the "few-layer" thickness claim.
- **Table I (main):** samples L/M/H × 3D (>30 nm) / 2D (3 nm), fluences, densities [<1, 27, 68 ppm], XY-8 T2 and β. Core data table for dimensionality and density claims.
- **Fig. 2:** (a) XY-8 sequence; (b) DTWA-based T2XY8 vs density curve with nuclear baseline 850 ns, used to assign densities; (c-e) −log C(t) vs t for L, M, H pairs with fitted β. Panel (e) is the main evidence for 2D dynamics (H2 β = 0.69 ± 0.06 vs H3 1.01 ± 0.06).
- **Eq. (1):** C(t) ≈ exp[−c ρ_D (J0 t)^(D/3)], from Ref. [19]; basis of β = D/3.
- **Fig. 3:** (a) disorder-winding sequences; (b) echo revival at τ_unwind = τ_wind = 35 ns in H2; (c) C^XX and C^ZZ in H3 with DTWA predictions including pulse errors and dynamic disorder; (d) C^ZZ for H2 vs H3. Main evidence for the transport claims. No error bars are shown in (c,d).
- **Eq. (2):** dipolar XXZ Hamiltonian; total S^z conserved.
- **SM Fig. 1:** T2XY8 vs τ0 for L3, L2, M3, M2 (plateau ~850 ns for L/M2, ~300-370 ns for M3).
- **SM Fig. 2:** XY-8 vs DROID-12 for M3 (683(44) vs 388(28) ns), M2, L3, L2 (no gain). No H2/H3 DROID data.
- **SM Figs. 3-5:** ODMR spectra; pulse-error simulation; driven fraction 0.34.
- **SM Eq. (11):** T2XY8 = 1/(ρ̃/A + 1/850 ns), density calibration.
- **SM Table II:** DFT hyperfine tensors (from Ref. [17] of SM = main [53]).
- **SM Fig. 6:** ED of XY-8 decay with 9 nuclei, T1/e ≈ 0.6 µs (τ = 15 ns) and 0.9 µs (τ = 20 ns).
- **SM Table III / Fig. 7:** literature density comparison; ODMR E-splitting fits with correlated donors.
- **SM Fig. 8:** (a) 3, 10, 70 nm flakes at 68 ppm; (b) DTWA for H2: interaction-only T2 = 1.31 µs, β = 0.53; with nuclear decay T2 = 0.41 µs, β = 0.83; (c) M2: interaction-only β = 0.67, total β = 0.94.
- **SM Figs. 9-11, 16:** Ramsey/echo of H3 (T2* ~ 10 ns, echo ~ 70 ns, W ≈ 2π×25 MHz); spin-locking characterisation of dynamic disorder for L3 and H3 (H3 decays faster than L3).
- **SM Eqs. (65)-(68):** coefficients used to extract C^XX and C^ZZ from C^XZ and C^XY.
- **SM Figs. 12-13:** L3 (dilute) control: C^XX decays to ~0 by ~0.5 µs, C^ZZ plateaus at ~0.15; model C1·C2 without interactions.
- **SM Figs. 14-15:** H3 and H2 measured signals and extracted correlators with simulations (no error bars on H3/H2 extracted points).
- **SM Fig. 17:** DTWA long-time C_zz with t^(-3/2) (H3) and t^(-1) (H2) tails beyond ~10-100 µs.

## 5. Methods summary

- **Samples:** isotopically enriched h10B15N bulk crystals (Ni-Cr flux growth), neutron irradiated at the Ohio State reactor for 1, 10, 60 h (fluence 1.4e16, 1.4e17, 8.4e17 cm^-2), exfoliated onto SiO2/Si. Thicknesses by AFM: L3 50 nm, M3 30 nm, H3 70 nm, L2/M2/H2 3 nm; an additional 10 nm flake (H23) at the highest fluence. The number of flakes measured per condition, and whether results were repeated on more than one flake, is not stated.
- **Setup:** home-built confocal, 532 nm, ~1 µm spot, ~10 mW/µm²; SPCM detection; Bz ≈ 37 mT along c; MW via IQ-modulated AWG, Ω ≈ 2π×60-80 MHz (π pulse 6-8 ns); Ω-shaped waveguide. Temperature not stated explicitly (room temperature implied by optics and the Monte Carlo at 300 K).
- **Coherence measurements:** XY-8 with fixed τ0 (8-16 ns optimal) and varying number of pulses; differential readout with (π/2)±y; first N = 2 points excluded from fits; stretched-exponential fit C(t) = exp[−(t/T2)^β]. How fit uncertainties were obtained, the number of repetitions/averages, and the exact fit window are not stated.
- **Density estimation:** cluster DTWA of the dipolar XXZ model (J0 = 2π×52 MHz nm³, ~100 spins, 100 disorder × 100 trajectories, periodic images in x, y, z), giving T2 = A/ρ̃ with A = 6.5e3 ns·ppm, combined with a nuclear baseline of 850 ns (SM Eq. 11) and a driven fraction 0.34. Whether the periodic image sum in z is applied for the 3 nm geometry is not stated.
- **Nuclear-spin model:** second-order effective nuclear Hamiltonian, moment expansion with DFT hyperfine tensors (τg ≈ 0.5 µs); ED of one V_B^− plus 9 nuclei with phenomenological Lorentzian offsets (Γout = 12 MHz).
- **Transport:** disorder winding (τ_wind = 35 ns) bracketing XY-8; C^XY and C^XZ measured; C^XX and C^ZZ extracted with pulse-error coefficients assuming C^XX = C^YY; extrinsic decays modelled as C1 (pulse errors) × C2 (dynamic disorder from spin-locking, characterised on L3 and H3) × C3 (DTWA). Whether C2 was measured for H2 is not stated.
- **Statistics:** error bars appear on Fig. 2 and some SM figures; none on Fig. 3(c,d) or SM Figs. 14b/15b. No statement of how uncertainties are derived.

## 6. Supplementary material

The Supplemental Material is included in the PDF (pp. 9-35). The main text's Ref. [42] reads "See Supplemental Material at [URL]" (placeholder). The arXiv page lists no ancillary files. No raw data or code were supplied. The SM text refers to equations (55), (56), (58) whose numbers are not legible in the extracted text but appear in the PDF; nothing the main text cites from the SM is missing.

## 7. Data and code availability

No data- or code-availability statement appears in the main text or SM.

## 8. Headline claims

| # | Claim (verbatim) | Location | Tier |
|---|---|---|---|
| HC-1 | "Here, we demonstrate dipolar-interaction dominated two-dimensional spin dynamics in ensembles of negatively charged boron vacancy (V_B^−) defects in few-layer hexagonal boron nitride (hBN), where the flake thickness is smaller than the average inter-defect spacing." | Abstract | 2 |
| HC-2 | "We show that strong hyperfine coupling in V_B^− ensembles invalidates this diagnostic: electron-spin-mediated nuclear dynamics can also limit coherence" | Main p. 2, intro | 2 |
| HC-3 | "Both approaches predict a hyperfine-induced limit of T2XY8 ∼ 1 µs [42], consistent with the experimentally observed saturation at approximately 850 ns." | Main p. 3 | 2 |
| HC-4 | "a stretch exponent β = 0.69 ± 0.06, consistent with the spin dynamics being effectively two-dimensional. This provides direct evidence that the dynamics are governed by inter-defect dipolar interactions and identifies sample H2 as a strongly-interacting, two-dimensional ensemble." | Main p. 4 | 2 |
| HC-5 | "For the highest-density samples, we obtain ρ ≈ 68 ppm, corresponding to an average inter-defect spacing of ∼ 5 nm [57]." | Main p. 4 | 2 |
| HC-6 | "Our measurements of the local autocorrelations distinguish transport of the conserved component of the spin magnetization from the decay of the transverse components." | Abstract | 2 |
| HC-7 | "The conserved S^z density relaxes more slowly than the transverse S^x spin components, consistent with spin diffusion" | Main p. 2 | 2 |
| HC-8 | "The transport is substantially slower in two-dimensional flakes than in three-dimensional ensembles." | Abstract | 2 |
| HC-9 | "our results establish V_B^− ensembles as a new platform for exploring the rich many-body physics which arises through the combination of disorder, long-ranged interactions, and reduced dimensionality" | Main p. 5, Outlook | 2 |

## 9. Open questions

- Q-1: SM Fig. 8(b) gives the paper's own DTWA-plus-nuclear prediction for H2 as β = 0.83 (and interaction-only β = 0.53). How is the measured β = 0.69 ± 0.06 "consistent with" 2/3 rather than with the paper's own model value?
- Q-2: How were the uncertainties on T2 and β obtained (fit standard errors, repeated runs, multiple spots)? What fit window was used beyond excluding the first two points?
- Q-3: How many flakes and spots were measured for each condition? Is H2's β reproduced on a second 3 nm flake?
- Q-4: In the DTWA for 3 nm flakes, is the periodic image sum in z (n_z ∈ {−1, 0, 1}) switched off? If not, the "2D" simulation would describe a periodically stacked slab.
- Q-5: Was the dynamic-disorder envelope C2 (spin-locking) measured for H2, or was H3's or L3's used?
- Q-6: The dilute L3 control (SM Fig. 13) already shows C^ZZ decaying more slowly than C^XX without interactions. Which part of the H3 and H2 C^ZZ decay is attributable to interaction-driven transport?
- Q-7: Fig. 3(c,d) and SM Figs. 14(b), 15(b) show no error bars. How large are the uncertainties on C^ZZ, especially for H2 at late times?
- Q-8: Numbers that differ between sections: intermediate density "ρ ≈ 28 ppm" (main p. 4) vs 27 ppm (Table I, SM); driven fraction "approximately 3/8 ... effective density of 26 ppm" (Ref. [57]) vs 0.34 (SM III.A); SM Fig. 7 caption "donor-to-vacancy ratios of 20 and 30" vs SM text "N_D/N_VB ∼ 0.04 (corresponding N_VB/N_D ∼ 25)".
- Q-9: DROID-12 comparisons are shown for L3, L2, M3, M2 but not for H2 or H3. Was the interaction-limited character of H2/H3 checked by DROID?
- Q-10: Placeholders and duplicates: Ref. [42] "[URL]"; main-text Refs. [8] and [63] are the same work.
- Q-11: Does T1 relaxation of V_B^− contribute to the C^ZZ decay over 3 µs, and is it included in C1·C2·C3?
- Q-12: Only about one third of the spins are driven. In what sense is the measured ensemble at infinite temperature, given that undriven spins remain optically polarised?
- Q-13: Is the slower C^ZZ decay in H2 a dimensional effect on transport, or simply the weaker typical coupling in a thinner layer at the same volumetric density (H2 XY-8 T2 470 ns vs H3 210 ns)?
- Q-14: No text addressed to reviewers or AI systems was found.

## 10. Summary

The paper studies dense ensembles of boron-vacancy spin defects in neutron-irradiated, isotopically pure hBN, in thick (30-70 nm) and thin (3 nm) flakes at three defect densities. It argues that the usual sign of interaction-limited coherence, saturation under dynamical decoupling, is in this system mimicked by nuclear-spin dynamics with a limit near 850 ns. In the densest flakes the coherence is shorter; the 3 nm flake decays with stretch exponent 0.69 instead of ~1, which the authors read as two-dimensional dipolar dynamics. Densities (27 and 68 ppm) are inferred from simulations. Using a disorder-winding protocol they extract local spin autocorrelations: the conserved z-component decays more slowly than the transverse one, and more slowly in the thin flake than in the thick one, which they describe as slower spin transport in 2D.
