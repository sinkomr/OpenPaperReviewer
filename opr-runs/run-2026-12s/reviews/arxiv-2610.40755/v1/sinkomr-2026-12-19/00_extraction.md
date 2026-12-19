# Phase 0: Extraction map

Page numbers are the printed page numbers of the arXiv PDF (17 pages: main text pp. 1-8, supplementary information pp. 9-17).

## 1. Bibliographic header

- **Title:** Kibble–Zurek dynamics beyond the thermodynamic limit
- **Authors as printed:** Max Haas, Guy C. Moore, Isaac M. Craig, Kristin A. Persson, Jiali He, Michael E. Hjelmstad, Dennis Meier, Sinéad M. Griffin, Jan Schultheiß (M. Haas and G. C. Moore contributed equally).
- **Venue / identifier:** arXiv preprint, arXiv:2610.40755, cond-mat.mtrl-sci (cross-list cond-mat.stat-mech). Version reviewed: v1, submitted 29 Oct 2026 (PDF dated 2 Nov 2026), 17 pages, 13,541 KB. Publicly available.
- **Landing page (https://arxiv.org/abs/2610.40755v1, opened in this run):** no comments field, no journal reference, no DOI other than the arXiv-issued one, no ancillary files, no correction, expression of concern or retraction notice. Only v1 exists.
- **Competing interests as stated (p. 6):** M.E.H. is an employee of Oxford Instruments, manufacturer of the SEM used for EBSD.

## 2. Abstract (verbatim)

> The Kibble–Zurek mechanism (KZM) predicts the universal scaling of topological defect densities generated during continuous phase transitions, a result derived in the thermodynamic limit of homogeneous systems. Yet real materials are intrinsically finite and heterogeneous, raising the question of how nonequilibrium universality survives outside this idealized limit. Here we establish an ensemble-finite-size extension of the KZM that describes critical dynamics in collections of independent finite subsystems with distributed sizes. We test this framework using a polycrystalline model system undergoing a symmetry-breaking transition. We find that the density of topological vortices follows an apparent power law with an exponent approximately half that observed in single crystals. This reduced exponent emerges quantitatively from averaging over the experimentally measured grain-size distribution, without fitting to the measured vortex densities. Our results demonstrate that finite-size effects do not simply suppress KZ scaling but reorganize it into an emergent statistical scaling regime governed by system-size heterogeneity. This establishes microstructure and geometry as control parameters of nonequilibrium critical dynamics and provides a general strategy to engineer scaling behaviour in complex materials.

The abstract on the arXiv listing is word-for-word the same as the one in the PDF.

## 3. Figures, tables and equations

**Eq. (1), p. 1.** n ∝ R^µ, µ = νd/(1+zν). With ν = 0.672, z = 2.0 (Suppl. S2, p. 11) and d = 2: µ = 1.344/2.344 = 0.573 (the paper prints 0.58).

**Eq. (2), p. 2.** ξ_Li(θ) ≈ min(ξ∞(θ), Li): sharp truncation of the correlation length at the subsystem size. ξ∞ = ξ0 θ^(−ν), θ = (Tc − T)/Tc.

**Eq. (3), p. 2.** ξ̃(θ) = ∫ ξ_L(θ) f(L) dL: ensemble-averaged correlation length. Valid "in the limit of an infinite number of subsystems". Suppl. Eq. S5-S7, p. 10.

**Eq. (4), p. 2.** Log-normal f(L).

**Eq. (5), p. 2.** Freeze-out: ξ̃(θf) = Lprop(θf) = (Tc/R) ∫0^θf dθ ξ̃(θ)/τ̃(θ), with τ̃ = ξ̃^z (assumed, "consistent with" Ref. [24]); n = α^d ξ̃(θf)^(−d). "Solved numerically" (Suppl. S2).

**Suppl. S9-S16, pp. 10-11.** Dimensionless form with x = L/L̄, ξ̄0 = ξ0/L̄, R̄ = (τ0/Tc) R. "In these normalized units, we set ξ̄0 = 1 and τ0/Tc = 1."

**Fig. 1, p. 3.** Schematic and model prediction. (c): predicted defect density n versus quench rate R (dimensionless, axis 10^-1 to 10^1), a curve that is flat at the slowest rates (n ≈ 1.0) and bends up to slope µbulk = 0.58 at the fastest; dashed slopes µ = 0.25 and 0.58; shaded horizontal bands for α = 4.0, 6.9, 12.0 labelled "hypothetical range". No physical units on either axis.

**Fig. 2, p. 4.** (a) EBSD orientation map (scale bar 200 µm), random colours, black = porosity. (b) Histogram of grain size L (1 µm bins, 0 to 35 µm) with a log-normal curve; mode ≈ 12-14 µm; the dashed fit lies above the bars for L > 22 µm and at the peak by about 5%. Text and caption: ⟨L⟩ = 14.9 ± 0.2 µm, σL = 7.0 ± 0.3 µm (p. 4). Suppl. S2 (p. 11): ⟨ln L⟩ = 2.60, σ_ln L = 0.44; 8894 grains detected (Methods B, p. 6); grains < 10 pixels and grains touching the map border were excluded.

**Fig. 3, p. 5.** (a-d) In-plane PFM images at 10^-2, 10^-1, 10^0, 10^1 K/min, grain boundaries drawn in white, scale bar 20 µm. (e) Vortex density n vs R (log-log), polycrystal (blue, "This work") against single-crystal data from Refs. [30, 31] (orange squares, legend "Meier et al., 2018" and "Chae et al., 2012"), with line segments labelled µbulk = 0.58 and µeff = 0.25. Values read from the panel cropped at 600 dpi (axis: 445 px per decade, reading uncertainty about ±5 px, i.e. ±3%):

| R (K/min) | n (µm^-2) | error bar low | error bar high |
|---|---|---|---|
| 10^-2 | 0.042 | 0.021 | 0.061 |
| 10^-1 | 0.071 | 0.037 | 0.105 |
| 10^0 | 0.128 | 0.056 | 0.20 |
| 10^1 | 0.102 | 0.062 | 0.142 |

The meaning of the error bars is not stated. Single-crystal squares at fixed R spread by a factor of up to 8 (R = 10^-2: 0.003 and 0.024; 10^-1: 0.028 and 0.105; 1: 0.18 and 0.25; about 5-10: 0.55, 1.0, 1.3). The blue model line is drawn as short straight segments of slope 0.25 (not a curve); at 10 K/min it lies at about 0.15-0.20, above the measured 0.10. Text (p. 4): "the experimentally determined vortex density increases by approximately 400% as R is raised from 10^-2 to 10^0 K min^-1" (the plot gives 0.042 → 0.128, a factor of 3.1, i.e. +210%); "µeff ≈ 0.25"; "The absolute density scale is set using the nonuniversal normalization parameter α = 12."

**Fig. S1, S2, pp. 12-13.** Mean-field (Ginzburg-Pitaevskii) integration constant C versus plate separation Ls, and ψ0(z) profiles; a kink at Ls = πl.

**Eq. S17, p. 11.** ΔTc = π² s_zQ Tc0/(ã Ls²) = π²(18.9 eV)(1429 K)/[(3.8 eV Å^-2)(30 × 10^4 Å)²] = 7.8 × 10^-7 K. Text: "ΔTc < 10^-6 K across all experimentally relevant grain sizes (Ls ≥ 1 µm)" (p. 11); "∆Tc < 10^-6 K" (p. 4).

**Fig. S3, p. 14.** Cooling profile: 5 K/min to ±20 K of Tc, rate R within ±20 K, 5 K/min after.

**Fig. S4, p. 14.** XRD patterns and SEM micrographs for the 10^-2 and 10^1 K/min samples only; "grain size, and the distribution of grain size is approximately independent of the cooling rate" (no numbers).

**Fig. S5, p. 15.** "Periodicity of stripe-like domains (µm^-1)" at 10^-2, 10^-1, 10^0 K/min: about 1.0, 1.45, 1.8 µm^-1, error bars about ±0.5 µm^-1 (reading uncertainty ±0.05); no 10^1 K/min point. 80 profiles per sample.

**Fig. S6, p. 15.** (b) n versus the Fig. S5 quantity for three cooling rates; fitted power "2.16 ± 0.34"; horizontal error bars about ±0.5 µm^-1 and vertical error bars as in Fig. 3e.

**Fig. S7, p. 16; Eq. S23-S25, pp. 16-17.** Newton-cooling lag model; estimate k ≈ 1000 min^-1 from κc ≈ 7 W m^-1 K^-1, Cp ≈ 155 J mol^-1 K^-1, Lc ≈ 1 mm, Aab ≈ 300 mm²; lag matters only for k ≲ 1 min^-1.

## 4. Methods (as stated)

- **Samples (p. 5, Suppl. S4A p. 14):** phase-pure polycrystalline ErMnO3 by solid-state reaction (details by reference to Ref. [25]); pellets 10 mm diameter, about 1 mm thick; sintered at 1750 K for 24 h (heating 5 K/min). Cooling at 5 K/min to Tc + 20 K, then rates of 10^-2, 10^-1, 10^0, 10^1 K/min within ±20 K of Tc ≈ 1430 K, then 5 K/min. Phase purity by XRD (Bruker D8 ADVANCE). Number of pellets per rate not stated; one sample per rate is implied ("samples quenched at different cooling rates"). Atmosphere not stated; sample temperature measurement not described.
- **EBSD (p. 6):** Oxford Symmetry S3 on Hitachi SU3900SE, 20 kV, about 10 nA; 57 fields of 253 × 190 µm² montaged, step 0.4 µm, cropped to 0.79 × 1.09 mm²; AZtecCrystal AutoClean; grain detection at 10° misorientation → 8894 grains; grains of < 10 pixels and border grains excluded.
- **PFM (p. 6):** NT-MDT Ntegra Prisma, Pt tip, two SR830 lock-ins, display of R cos θ; calibrated on periodically poled LiNbO3; analysis with Gwyddion 2.61 and ImageJ 1.53.
- **Vortex density (pp. 4, 6):** "Vortex cores were identified manually, normalized to the local grain area, and averaged over ∼20 grains per sample"; ρ = n/A_grain per grain. In-plane PFM images. No blinding, no second counter, no rule for stripe-only grains or for grains cut obliquely stated. Error bar definition not stated.
- **Stripe periodicity (p. 6):** 80 profiles per cooling rate, FFT.
- **Modelling (Suppl. S2, p. 11):** SciPy integration and root finding; Tc = 1430 K; ν = 0.672, z = 2.0; f(L) log-normal from EBSD; α = 4.0, 6.9, 12.0 shown, α = 12 chosen as "closest agreement with the measured density scale".
- **Samples named in each place:** abstract: "a polycrystalline model system"; text p. 3: "polycrystalline hexagonal ErMnO3"; Fig. 3: four polycrystalline samples at four rates; Fig. S4: two of them; Fig. S5 and S6b: three of them; EBSD: one map, sample not identified.

**Left unstated:** the mapping between the model's dimensionless R̄ and n̄ and the measured R (K/min) and n (µm^-2), beyond "α = 12" for n; the definition of the grain size L (equivalent circle diameter? mean linear intercept?) and whether the EBSD map is of a pellet that was PFM-imaged; the fit procedure and uncertainty for µeff = 0.25 (Fig. 3e); what the error bars in Fig. 3e, S5, S6b are; how the 20 grains per sample were chosen; atmosphere and thermocouple placement; number of pellets; whether n = 0 grains were included in the average; how many vortices in total were counted; the data of single-crystal points (Refs. [30, 31]) and why those preparations are comparable; the origin of "0.58" (theory value used as fitted exponent); the numerical values for the model curve plotted in Fig. 3e.

## 5. Supplementary material

Supplied: the supplementary information is part of the arXiv PDF (pp. 9-17: Sec. S1-S6, Figs. S1-S7). Referred to in the text but not supplied: raw PFM images, the EBSD data set, the vortex-count tables, the numerical code for Eq. (5) (not mentioned as available).

## 6. Data and code availability

None stated: the paper has no data-availability or code-availability statement.

## 7. Headline claims

| Id (provisional) | Claim | Location | Tier |
|---|---|---|---|
| H1 | "Here we establish an ensemble-finite-size extension of the KZM that describes critical dynamics in collections of independent finite subsystems with distributed sizes." | Abstract | 2 |
| H2 | "We find that the density of topological vortices follows an apparent power law with an exponent approximately half that observed in single crystals." | Abstract; p. 4; Fig. 3e | 2 |
| H3 | "This reduced exponent emerges quantitatively from averaging over the experimentally measured grain-size distribution, without fitting to the measured vortex densities." | Abstract; p. 4 | 2 |
| H4 | "Our results demonstrate that finite-size effects do not simply suppress KZ scaling but reorganize it into an emergent statistical scaling regime governed by system-size heterogeneity." | Abstract | 2 |

The final abstract sentence ("This establishes microstructure and geometry as control parameters ... in complex materials", abstract and p. 5, tier 3) is an extrapolation of the results; it is reviewed as a non-headline claim (F-02 in the registry).

## 8. Open questions

- Q-1 (p. 4, Fig. 3e). The text gives "approximately 400%" for the rise of n between 10^-2 and 10^0 K/min; the plotted points give a factor of 3.1 (+210%). Which is right?
- Q-2 (Fig. 3e, p. 5). What fit gives µeff = 0.25, to which points, and with what uncertainty? Is the 10 K/min point included? (A weighted fit of the four plotted points gives about 0.13; of the first three about 0.24.)
- Q-3 (p. 4). What maps the dimensionless R̄ in Fig. 1c and Eq. (5) to K/min? "ξ̄0 = 1, τ0/Tc = 1" puts the microscopic correlation length at the mean grain size. Is any mapping fixed before comparing with the data?
- Q-4 (p. 4, Suppl. S2). How is "α = 12" defined so that n_model = α^d ξ̄^-d becomes a density in µm^-2, given that ξ̃ ≤ ⟨L⟩ in the model?
- Q-5 (p. 5). The 10 K/min point is "most likely influenced by anti-KZ behavior", yet the single-crystal data used for comparison continue to rise up to 10 K/min. What distinguishes the two?
- Q-6 (pp. 4, 6). How were vortices counted in grains whose c-axis is tilted from the surface normal (randomly oriented grains, Fig. 2a), in stripe-only grains and in grains cut obliquely? Were zero-vortex grains averaged in? Was counting blinded to cooling rate?
- Q-7 (Suppl. S4B, p. 14). Fig. S4 shows two rates only; is grain size measured (not just "approximately independent") for all four? Were the four samples sintered separately, and how much does the grain size vary between pellets?
- Q-8 (Suppl. S5, p. 16). The text of p. 4 says stripe "periodicity increases on average by a factor of two" while the same paragraph says finer structures have "reduced periodicity"; Fig. S5 plots µm^-1. Which quantity is plotted?
- Q-9 (Suppl. S5, Fig. S6b). Can an exponent of 2.16 ± 0.34 follow from three points whose horizontal error bars are about ±50%?
- Q-10 (p. 4, Suppl. S2, S17). ΔTc = 7.8 × 10^-7 K is computed for Ls = 30 µm; the text says "ΔTc < 10^-6 K for Ls ≥ 1 µm", but the formula scales as 1/Ls².
- Q-11 (Suppl. S6, p. 17). The thermalization estimate uses a pellet area of 300 mm² for a pellet stated as 10 mm in diameter (about 79 mm²), thermal conductivity extrapolated from below 300 K to 1430-1750 K, and internal conduction only; is the furnace-to-sample coupling addressed?
- Q-12 (Fig. 3e, legend). The legend reads "Meier et al., 2018"; Ref. [31] is a 2017 Physical Review X paper.
- Q-13 (p. 3). The EFS model is introduced as an ensemble of subsystems "independent KZ dynamics", but Eq. (3) and (5) average ξ before solving a single freeze-out condition. Does the density average differ?
- Q-14 (p. 5, Suppl. S5, p. 16). "(Fig. 3d)" is cited for µ = 0.25 in Suppl. S5; the data are in Fig. 3e.

No text addressed to a reviewer or to an AI system was found in the paper.
