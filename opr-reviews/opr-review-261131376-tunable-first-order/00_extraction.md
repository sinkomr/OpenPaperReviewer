# Phase 0: Intake and extraction

Intake: standard review, stated in the request; the run is automated, so no intake question was asked.

Run note: the whole method was run in one agent. No sub-agent tool was available in this session.

## 1. Bibliographic header

- **Title:** Tunable first-order transitions and magnetic hysteresis in Bernal pentalayer graphene
- **Authors (as printed):** Wentian Zheng, Jiawei Hu, Yuxuan Yao, Fang Xie, Zihan Wang, Kenji Watanabe, Takashi Taniguchi, Qimiao Si, Yonglong Xie
- **Affiliations (as printed):** Department of Physics and Astronomy, Rice University; Smalley-Curl Institute, Rice University; Research Center for Electronic and Optical Materials, NIMS, Tsukuba; Research Center for Materials Nanoarchitectonics, NIMS, Tsukuba; Rice Advanced Material Institute, Rice University; Extreme Quantum Matter Alliance, Rice University
- **Venue:** arXiv preprint, cond-mat.mes-hall
- **Identifier:** arXiv:2611.31376
- **Version reviewed:** v1 (23 Nov 2026), 11 pages, 3 main figures and 3 supplementary figures (Figs. S1-S3) in the same PDF
- **Public:** yes
- **Notices:** the arXiv landing page (https://arxiv.org/abs/2611.31376v1, opened 2026-12-12) lists only v1, comments "11 pages, 3 main figures, 3 supplementary figures"; no withdrawal, correction or ancillary files.

## 2. Abstract (verbatim)

"In two-dimensional electron systems, strong Coulomb interactions can spontaneously lift flavor degeneracies such as spin and valley, producing first-order transitions with hysteretic switching of interest for memory devices. The subband degree of freedom in multiband systems may be viewed as a flavor that not only participates in such transitions but also enables control of the hysteretic behavior, as a displacement field can shift the energy difference between subbands. Here, we demonstrate this principle in Bernal-stacked pentalayer graphene, whose low-energy spectrum comprises a monolayer-like Dirac sub-band together with light and heavy bilayer-like sub-bands. Local compressibility measurements resolve a fully symmetry-broken Landau-level spectrum and a sequence of phase transitions that occur when Landau levels of different sub-bands cross, at which strong interactions redistribute the occupation among flavors. We show that these transitions exhibit hysteretic Hall responses in magnetic field, confirming their first-order character, and that the magnitude and sign of the hysteresis are tuned by the displacement field, as expected from the subband Landau-level ordering determined in compressibility measurements. Our work establishes the subband degree of freedom in multiband systems as a resource for engineering hysteretic switching, and highlights how local thermodynamic measurements can link microscopic insights to macroscopic responses in quantum materials."

## 3. Structure

| Section | Location | Content |
|---|---|---|
| Abstract | p. 1 | as above |
| Introduction | pp. 1-2 | flavour polarization and hysteresis in GaAs, moiré and graphene multilayers [1-17]; subbands as a flavour; Bernal multilayers [18-22]; summary of results; device overview |
| Many-body Landau level spectroscopy | pp. 2-3 | zero-field dµ/dn vs tight-binding and Hartree (Fig. 1b,c, S1); LL fan (Fig. 1d,e); reconstructed LL spectrum and subband labelling (Fig. 1f) |
| Evidence of first-order phase transitions | pp. 3-4 | negative-compressibility staircase near B = 5.5 T (Fig. 2a); mean-field model (Fig. 2b-e); spatial dependence (Fig. 2f,g); second device D2 (Fig. S2) |
| Tunable magnetic hysteresis | pp. 4-5 | Rxy up/down sweeps (Fig. 3a); ΔRxy maps at D = 0 and D/ε0 = −105 mV/nm (Fig. 3b,e); schematics and LL diagrams (Fig. 3c,d,f,g); orbital-magnetization interpretation |
| Discussion | p. 5 | summary; open question why only some crossings are first-order |
| References, acknowledgments, contributions, data availability | pp. 6-7 | 28 references; disclosure that GPT-5.6 Sol generated the Hartree simulation code and polished the manuscript; data and code "upon reasonable request" |
| Methods | pp. 7-8 | sample preparation; SET compressibility; transport; TB and self-consistent Hartree; LL spectrum reconstruction; mean-field model; D-dependent transport |
| Supplementary figures | pp. 9-11 | Fig. S1 (fermiology), S2 (device D2), S3 (Gxx maps vs D and finite-D LL schematics) |

## 4. Figures, tables and equations

| Item | What it shows | What relies on it |
|---|---|---|
| Fig. 1a | TB band structure of B5G at D = 0, M, b, B subbands | subband picture |
| Fig. 1b | measured zero-field dµ/dn vs n: three peaks (CNP, ~0.42, ~0.6 ×10^12 cm^-2) and three bumps | band-parameter constraint |
| Fig. 1c | computed dµ/dn: linear-potential TB (orange) vs self-consistent Hartree (purple) | "only the latter reproduces" |
| Fig. 1d | dµ/dn map vs n and B up to ~9 T | LL fan, crossings, negative compressibility near 5.5 T |
| Fig. 1e | Wannier diagram of resolved incompressible states, labels up to ±46 | symmetry-broken states to |ν| = 14 |
| Fig. 1f | reconstructed many-body LL spectrum, levels labelled (M/b/B, N) | identity of crossing levels |
| Fig. 2a | high-resolution dµ/dn vs νLL and B (4.4-8 T) | staircase of four negative-compressibility features |
| Fig. 2b | mean-field simulation of dµ/dn | model reproduces staircase |
| Fig. 2c | single-particle LL diagram used in simulation | (b,−1) valley-degenerate, (b,0) and (B,1) valley-split |
| Fig. 2d,e | simulated subband populations at 5.5 T and 7 T | redistribution between (b,−1) and (B,1) |
| Fig. 2f,g | dµ/dn vs position over 10 µm at 5.5 T; trajectories of QH states and transitions | spatial reproducibility |
| Fig. 3a | Rxy vs B, up (solid) and down (dashed) sweeps, n = 0.13-0.28 ×10^12 cm^-2, D = 0, traces offset | hysteresis exists; size |
| Fig. 3b,c,d | ΔRxy map at D = 0 (colour scale ±0.3 kΩ), schematic of signs, LL diagram | sign pattern and its interpretation |
| Fig. 3e,f,g | same at D/ε0 = −105 mV/nm (colour scale ±0.5 kΩ) | D-tuning of magnitude and sign |
| Fig. S1 | Hartree compressibility with marked densities, Fermi contours | peak assignment (gap, Lifshitz) |
| Fig. S2 | device D2 (hBN-aligned) dµ/dn maps and Wannier diagram | reproducibility in second device |
| Fig. S3 | Gxx maps at D/ε0 = 0, 61, −50, −78 mV/nm and LL schematics for D > 0 and D < 0 | basis of finite-D LL diagram |
| Eq. (Methods) | dµ/dn = (e²/Cb)(Ibg,ac/Vbg,ac)/(I2D,ac/V2D,ac) | compressibility measurement |
| Eq. (Methods) | n = (CtVt + CbVb)/e, D/ε0 = (CtVt − CbVb)/2 | transport gating |
| Eqs. (Methods) | G = Gk + GU, GU = U Σ νiνj − J Σ νi², dµ/dn = (h²/e²B²) ∂²G/∂ν² | mean-field model |

## 5. Methods summary

- **Samples:** three Bernal pentalayer graphene devices, double-encapsulated in hBN with graphite gates. D1 and D2 single-gated (back gate only) for SET compressibility; D2 has top hBN aligned (moiré). D3 dual-gated Hall bar for transport. Stacking order "determined using wide-field infrared imaging and further confirmed by Raman spectroscopy" (no images or spectra shown). Dry transfer with polypropylene carbonate; e-beam lithography, RIE, Cr/Au contacts.
- **Compressibility:** home-made ³He scanning SET microscope, base ~300 mK, tip ~100 nm above surface; sample and gate modulated at 107.177 and 97.177 Hz; lock-in detection; Cb from the Landau fan; dc feedback gives µ(n). In single-gated devices the back gate sets both n and D (stated).
- **Transport:** dilution refrigerator, ~10 mK base; lock-in, 100 nA ac at 7.777 Hz; Ct, Cb from Landau fan. Not stated: field sweep rate, number of sweeps, sweep range or start/end points for hysteresis loops, magnet type and remanence correction, whether Rxy was symmetrized or how contact misalignment was handled, temperature dependence of hysteresis, gate-sweep hysteresis, Hall-bar dimensions and contact configuration.
- **Calculations:** ten-band TB; self-consistent Hartree with layer potentials; parameters γ0 = 3.00, γ1 = 0.37, γ2 = −0.019, γ3 = 0.30, γ4 = 0.08, γ5 = 0.053 eV, δ1 = 0.044 eV, δ2 = 6.71 meV, broadening 25 µeV, d = 0.335 nm, εr = 4; stated as "adopting" values from [19] and then as values giving "good agreement". No fitting procedure or uncertainties stated.
- **LL spectrum reconstruction:** integrate dµ/dn over n at each B; traces with negative dµ/dn shifted upward by an unstated constant; dn/dµ set to zero where dµ/dn < 0; stated to remain "comparable" to dc µ measurements (comparison not shown).
- **Mean-field model:** three LL manifolds, Gaussian DOS of width W, on-site U and exchange J; free energy minimized by gradient descent; best agreement W = 0.3 meV, U/W = 3, J = 0, valley splittings 1 meV (b,0) and 3 meV (B,1), (b,−1) valley-degenerate. Agreement judged visually.
- **Finite-D LL diagram:** from Gxx maps at D/ε0 = 0, 61, −50, −78 mV/nm (Fig. S3); the hysteresis map is at −105 mV/nm.
- **Statistics:** no uncertainties on any quantity; one transport device; two compressibility devices.

## 6. Supplementary material

Figs. S1-S3 are included in the PDF. The arXiv page lists no ancillary files. The text refers to no other supplementary item. Nothing referred to is missing.

## 7. Data and code availability

"The data that supports the findings of this study are available from the corresponding authors upon reasonable request." Code: "available from the corresponding authors upon reasonable request." Acknowledgments disclose that GPT-5.6 Sol was used "to generate the code for the self-consistent Hartree simulation and to polish the manuscript".

## 8. Headline claims

| # | Claim (location) | Tier |
|---|---|---|
| H-1 | Local compressibility resolves a fully symmetry-broken LL spectrum (abstract; p. 3, Fig. 1d,e) | 2 |
| H-2 | A sequence of phase transitions occurs where LLs of different subbands cross, with interaction-driven redistribution among flavours (abstract; Fig. 2) | 2 |
| H-3 | The negative compressibility arises from redistribution between the (b,−1)/(b,0) zeroth-LL manifold and (B,1) (p. 4; Fig. 1f, 2) | 2 |
| H-4 | The subband degree of freedom, like spin and valley, plays a key role in the transitions (p. 4) | 2 |
| H-5 | These transitions show hysteretic Hall responses in field (abstract; Fig. 3a-c) | 2 |
| H-6 | The hysteresis confirms first-order character (abstract; p. 4) | 2 |
| H-7 | Magnitude and sign of hysteresis are tuned by D (abstract; Fig. 3e) | 2 |
| H-8 | The D-tuning is as expected from the subband LL ordering determined by compressibility (abstract; Fig. 3g, S3) | 2 |
| H-9 | The subband degree of freedom is established as a resource for engineering hysteretic switching (abstract; Discussion) | 2 |

## 9. Open questions

- Q-1. What was the magnetic-field sweep rate, and does the hysteresis depend on it? Were loops repeated, and do minor loops or the sweep range change them?
- Q-2. How does the hysteresis depend on temperature, and does it disappear at a scale consistent with the interaction energy (as tested in GaAs [2])?
- Q-3. Was the remanent field or lag of the magnet characterized? (The abrupt switching over ~1 T in Fig. 3a makes a pure field offset unlikely, but it is not stated.)
- Q-4. The compressibility (D1, single-gated, ~300 mK, D varying with n) and the hysteresis (D3, dual-gated, ~10 mK, D fixed) come from different devices and conditions. How was the correspondence between the n–B positions of negative compressibility and ΔRxy features established quantitatively?
- Q-5. The hysteresis map at finite D is at D/ε0 = −105 mV/nm, but the Gxx maps used to build the finite-D LL diagram are at 61, −50 and −78 mV/nm. How was the −105 mV/nm diagram obtained?
- Q-6. What relation between the sign of ΔRxy and the sign of the orbital-magnetization change is assumed, and why?
- Q-7. Only two displacement fields are shown for hysteresis. Is the D-dependence continuous, and is it symmetric in D?
- Q-8. The Methods say the TB parameters were "adopted" from [19] but then list values (e.g. γ4 = 0.08 eV) that differ from those in [19]; which were fitted, how, and with what uncertainty?
- Q-9. The mean-field formula dµ/dn = (h²/e²B²) ∂²G/∂ν², with G built from a dimensionless filling, appears dimensionally inconsistent unless G is per unit area; which normalization was used?
- Q-10. How large was the constant shift applied before integrating dµ/dn in the LL reconstruction, and where is the comparison with dc µ?
- Q-11. Ref. [2] (GaAs wide quantum well) involves Landau levels of two different subbands tuned by a gate; is it consistent to list [1-4] as cases where "the competing configurations descend from a single band"?
- Q-12. Ref. [21] reported hysteresis in the quantum Hall regime of Bernal trilayer graphene; how does this relate to "no such hysteresis has yet been reported"?
- Q-13. Wide-field IR and Raman data for stacking order are not shown.
- No text addressed to reviewers or AI systems was found in the paper.

## 10. Summary

The paper studies Bernal-stacked five-layer graphene, whose electrons occupy several subbands. Using a scanning single-electron transistor to measure local compressibility, the authors map the Landau levels in a magnetic field and find, near 5.5 T and low electron density, a staircase of negative-compressibility features where Landau levels from the two bilayer-like subbands cross; a three-level mean-field model reproduces it as interaction-driven transfer of electrons between subbands. In a separate dual-gated device, the Hall resistance differs between up and down field sweeps in the same region of density and field, which the authors take as proof that the transitions are first order. At a displacement field of −105 mV/nm the pattern of hysteresis changes in size and sign, which they interpret with a shifted Landau-level diagram. They conclude that subbands can be used to engineer hysteretic switching.
