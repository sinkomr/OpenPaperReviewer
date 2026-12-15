# Group A: Samples, preparation and microstructure

Re-read before this group: Sec II.I (pp.3–7), Table 1, Sec IV (p.33), Ref. [16] (C-001) text and Figs 4–7.

### A-01: compositions prepared

**Check.** A statement of what was made; the paper shows data for two compositions only (x = 10, 20) and the abstract and conclusion list x = 3, 5, 15, 20 (omitting 10). The preparation statement itself is ordinary and is accepted as written. Nb purity "≈9.99%" is a typo (Cosmetic, noted).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: cooling rate ≈ 2800 K/s

**Claim (verbatim).** "Overlapping equations 1 and 2 and with some workalgebraic we estimate the cooling rate (we will not reproduce the algebraic calculations here, we will show theresult) … ≈ 2800 K / s" (Sec II.I, Eq. 3)

**Internal evidence.** The derivation is explicitly omitted; Eq. 3 is written as ∂T/∂l = (ΔTF1 + ΔTF2)/(ΔlF1 + ΔlF2), a temperature gradient, but labelled a rate in K/s. The inputs are given with wrong units or names: Cu thermal conductivity "3.8 J/cm² °C" (a conductivity has units W/(cm·K)); σ called "the Wien constant (or constant of Stephan-Boltzmann)"; K called "thermal diffusivity". No sample size, emissivity or contact area is stated, so the number cannot be recomputed (P-2, P-17).

**Literature.** Ref. [16] (C-001) repeats the value without derivation. Roberge and Fihey (C-006) show that the microstructure of these alloys changes between < 700 °C/s and ≳ 1000 °C/s, so the rate matters, but they do not confirm this estimate.

**Alternatives.** Not applicable (estimate).

**Standard practice.** A cooling rate is normally measured (thermocouple, pyrometer) or derived in full. Not done.

**Strongest reading.** The samples were cooled quickly in a water-cooled Cu crucible; the rate is not established.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec II.I, Eqs 1–3
- **Would settle it:** the full calculation with its inputs, or a measured cooling curve.

### A-03: sample dimensions and masses

**Claim (verbatim).** "CuXwt%Nb - 10-01 | 0.50 × 0.15 × 0.016 cm3 | X = 10 | (0.0270±0.0001) … CuXwt%Nb - 11-02 | 0,40 × 0, 20 × 0, 01 cm3 | X = 20 | (0.0210±0.0001)" (Table 1)

**Internal evidence.** Recomputed densities: 0.0270 g / (0.50 × 0.15 × 0.016 = 0.0012 cm³) = 22.5 g/cm³; 0.0210 g / (0.40 × 0.20 × 0.01 = 0.0008 cm³) = 26.3 g/cm³. A Cu–20 wt% Nb alloy has a density of about 8.9 g/cm³ (from 8.96 and 8.57 g/cm³ by volume additivity). Both rows are 2.5–3× too dense, so either the masses or at least one dimension is wrong; for 11-02 the mass implies a thickness of about 0.03 cm, not 0.01 cm. Table 1 says "in this thesis". These dimensions are used for Jc (D-08), resistivity (D-05, D-06) and R = w/2 (Eq 50).

**Literature.** None needed (arithmetic, P-17).

**Alternatives.** A transcription error in mass or thickness; nothing in the paper says which.

**Standard practice.** Geometry used for current density should be measured and consistent with the mass.

**Strongest reading.** Two strip-shaped samples of order mm × mm × 0.1 mm were measured; their exact dimensions are not established.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1
- **Would settle it:** re-measured dimensions and mass of both strips.

### A-04: microstructure values (d_m, D_m, ρ)

**Claim (verbatim).** "Through our analysis we obtainedthe following microstructural results found in the graph of Ref. [16]: d m 1.2 μm, where d mis the distance between grains. D m >2.2 μm, where D m >¿is the mean diameter of Nb grains. ρ 1.785 grain/ μ m2, where is the mean grain density of Nb in matrix of Cu." (Sec II.I, p.6)

**Internal evidence.** No graph is shown; no uncertainty, number of grains or images analysed is given (P-3). Recomputed: a section with 1.785 grains/μm² of diameter 2.2 μm has areal coverage 1.785 × π × 2.2²/4 ≈ 6.8, i.e. 680% of the area; with D = 1.05 μm it is still 154%. For 20 wt% Nb (≈ 21 vol%), the expected areal fraction is ≈ 0.21, which at ρ = 1.785 μm⁻² needs D ≈ 0.38 μm. A density of 1.785 μm⁻² also implies a centre spacing of about 0.75 μm, smaller than the grain diameter claimed. The three numbers cannot all be right. The SEM captions say "smaller than 1 μm"; the conclusion says ⟨Dm⟩ ≈ 1.0475 μm (E-09) (P-16).

**Literature.** Ref. [16] (C-001), opened: its abstract has "Dm <2.2 μm" (not ">"), its histogram (Fig 7) gives ⟨D⟩ = 2.2 μm for 1–4 μm grains (about 105 counts), and the same ρ; the source has the same inconsistency.

**Alternatives.** ρ may be per a different unit area (e.g. per 10 μm²), or d_m may be an edge-to-edge gap; neither is stated.

**Standard practice.** Size and spacing distributions from stated image areas and counts, with uncertainties.

**Strongest reading.** For sample 11-02, Nb grains of order 1–4 μm with spacing of order 1 μm, from a histogram of about 100 grains in Ref. [16].

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec II.I p.6; C-001
- **Would settle it:** the SEM statistics re-done with stated image area, grain count and definitions, consistent with the Nb volume fraction.

### A-05: "nanometric" Nb grains

**Claim (verbatim).** "three-dimensional arrays of nanometric Nb Josephson junctions embedded in a normal Cu matrix" (Abstract; title "Nano-Nb…")

**Internal evidence.** The paper's own sizes are: "smaller than 1 μm" (SEM captions, unspecified sample), "D m >2.2 μm" (Sec II.I), ⟨Dm⟩ ≈ 1.0475 μm (Conclusion, actually the flux-derived value of Eq 62). No size below 100 nm is reported anywhere. The paper also says the samples "present as characteristics a grain ≫ λ ( T ), where a grainis the radius of the grain" (Sec III), i.e. grains much larger than ~50 nm.

**Literature.** Ref. [16] (C-001): Fig 4 caption for 10-01 "the size of the grains of Nb in the matrix is around 1 μm"; Fig 7 histogram for 11-02: 1–4 μm, mean 2.2 μm.

**Alternatives.** "Nano" may be used loosely for sub-micrometre grains; that reading fits 10-01 at best, not 11-02, which carries the Ic(H) results.

**Standard practice.** Size stated with its distribution and consistent terminology (P-16).

**Strongest reading.** Micrometre-scale Nb grains (sub-micrometre in 10-01, 1–4 μm in 11-02) dispersed in Cu. The narrower headline (micrometric grains in Cu) is what the evidence supports.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Title; Abstract; Sec II.I p.6; Sec IV; C-001
- **Would settle it:** a measured grain-size distribution for each measured strip.

### A-06: regular spacing, not found in the literature

**Claim (verbatim).** "the distribution of Nb grains in the copper matrix is quite adequate, as there is a very good regularity in the spacing between the grains of Nb in the Cu matrix, and again, we did not find results similar to these in the literature." (Sec II.I, p.6)

**Internal evidence.** No SEM image is reproduced in the paper; the captions cite Ref. [18] and the text Ref. [16]. No nearest-neighbour or spacing distribution is given (P-18).

**Literature.** Ref. [16] (C-001), Figs 5–6: a dense, apparently random dispersion of roughly round grains; regularity of spacing is not quantified there either. The novelty statement cites no search; Roberge and Fihey (C-006) and Fihey et al. [14] studied controlled Nb dispersions in Cu.

**Alternatives.** Visual impression of uniformity from a random dispersion.

**Standard practice.** A spacing histogram or pair-correlation function.

**Strongest reading.** Grains are dispersed fairly uniformly over the imaged area.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec II.I; C-001
- **Would settle it:** a nearest-neighbour distance distribution from the SEM images.

### A-07: annealing for 48 hours

**Claim (verbatim).** "placing the system in a resistive raise the system close to Cu melting temperature … and leave the system remain in this state for 48 hours until by difference of density and performance of viscous (and diffusion) forces, the grains of Nb to reach the ideal dispersion configuration" (Sec IV)

**Internal evidence.** Sec II.I p.6: "We let the system stay in this temperature for one to two hours." The two durations differ by a factor of 24–48 (P-16). Ref. [16] (C-001) has the same two statements. Atmosphere of annealing is not stated anywhere.

**Strongest reading.** Samples were annealed near 1100 °C; the duration is not established.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec II.I p.6; Sec IV p.33; C-001
- **Would settle it:** the actual annealing schedule and atmosphere from the lab record.

### A-08: "cocoon effect" determines the granular properties

**Claim (verbatim).** "Of course, the “cocoon effect” is determinant in the effective granular properties of the samples Cuxwt%Nb, because there is migration of large amounts of Nb to the outside the meltedCuxwt%Nb mass amount." (Sec II.II, p.9)

**Internal evidence.** No measurement of Nb content in the interior versus the periphery is shown here (EDS "will be showed elsewhere"); no comparison of properties of samples with and without the shell. The paper does not say whether the measured strips were cut from the interior or included the Nb-rich shell, which matters for every superconducting measurement (P-8).

**Literature.** Ref. [16] (C-001) describes the effect qualitatively with SEM/EDX of the periphery; it does not relate it to superconducting properties.

**Alternatives.** If part of a Nb shell remains on a strip, it gives a bulk-like Nb signal that would mimic an "intragranular" response.

**Strongest reading.** Nb migrates toward the periphery during RF melting, so the effective Nb fraction of the interior may differ from nominal.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec II.II p.9; C-001
- **Would settle it:** EDS of the measured strips, and properties of strips with the periphery removed.

### A-09: effective granularity below x = 10

**Claim (verbatim).** "Thus, we understand that for concentrations of Nb in wt % less than x=10, the effective granularity of the system is strongly affected and differs completely from the nominal concentration." (Sec II.II, p.9)

**Internal evidence.** No data for x = 3, 5 (or 15) are shown anywhere in the paper (P-22).

**Literature.** Roberge and Fihey (C-006) report that superconductivity in fast-cooled Cu–Nb appears only above a critical concentration of 10–12 wt% Nb, explained by percolation of continuous Nb chains; this is a different explanation of a change near 10 wt% that the paper does not discuss.

**Alternatives.** Percolation threshold of Nb connectivity (C-006); solubility; cocoon losses.

**Strongest reading.** None from the data shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec II.II p.9; C-006
- **Would settle it:** measured Nb content and superconducting fraction for x = 3, 5, 10, 15, 20.

### A-10: a "completely reproducible" route

**Claim (verbatim).** "We developed a simple, robust and completely reproducible route to prepare a set of very good granular superconducting properties of the system samples Cuxwt%Nb (x = 3, 5, 15, 20)" (Sec IV)

**Internal evidence.** Two samples are shown, each measured by different techniques (Cu10 by M(T), Cu20 by χac and transport); no repeated sample of the same composition, no batch-to-batch spread, and the paper calls the cocoon effect "a parameter of very difficult" control (p.9). The annealing duration itself is inconsistent (A-07). The list again omits x = 10 (P-20, P-22).

**Strongest reading.** Samples with dispersed Nb grains were obtained; reproducibility is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec II.II p.9; Sec IV; Table 1
- **Would settle it:** the same measurements on two or more independently made samples of the same composition.

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 5 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03 (D-08), A-04 (A-05, E-08, E-09)
- Registry changes made in this phase: none
