# Group B: Thermal stability and annealing

### B-01: AFM after vacuum anneals

**Check.** Fig. 3 shows the stated sequence: A (as grown) 0.08 nm, B (850 °C, 5 min) 0.12 nm with terraces, C (950 °C, 5 min) 0.26 nm with dark pits (arrows; colour range 0.9/−1.0 nm, consistent with pits ≈ 1 nm deep), D (1050 °C) 2.58 nm, E/F (1150 °C, 15 and 30 s) 21.6/23.1 nm islands. The images agree with the numbers. One scan per condition; the text does not say whether the samples of Fig. 3 are the superlattice of Fig. 4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The AFM images show smooth surface at 850 °C, pits at 950 °C and collapse above, matching the quoted RMS values.

### B-02: oxide decomposition model "validated"

**Claim (verbatim).** "This evolution path therefore validates the classical defect-mediated oxide-decomposition model (Tromp et al., 1985) [14]." (p. 4)

**Internal evidence.** The evidence is AFM only: dark pits at 950 °C, a coalesced network at 1050 °C, islands at 1150 °C. No measurement of the oxide (thickness, composition, removal), of its non-uniformity, of the "micro-pores or trace metal contamination" invoked as nucleation sites, or of SiO evolution is made; no cross-section shows the voids at the SiOx/Si interface. The text asserts the reaction Si + SiOx → 2SiO↑.

**Literature.** Reference [14] (Tromp et al.) was not opened (record only, C-006). From recollection (unverified), void formation by SiO desorption at the Si/SiO2 interface under vacuum is a known mechanism; pits in an annealed thin-oxide-capped surface are what that mechanism predicts.

**Alternatives.** Carbon contamination, particulates, or surface cleaning residues also nucleate pits during oxide desorption; thermal etching by residual oxygen; pit nucleation by the pre-existing roughness.

**Standard practice.** To "validate" a mechanism one varies a controlling parameter (oxide thickness, ambient) or measures the product (XPS, RGA mass 44 for SiO) (P-8).

**Strongest reading.** The AFM sequence is consistent with oxide-desorption-driven void formation followed by film agglomeration; it does not discriminate that model from other nucleation mechanisms.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.B p. 4, Fig. 3; C-006 (record only)
- **Would settle it:** anneals of samples with different native-oxide thickness (or with the oxide pre-removed) with the same AFM and an RGA/XPS signature of SiO.
- **Summary:** Pits at 950 °C are consistent with oxide-desorption voids, but no measurement discriminates the mechanism, so "validates" overstates.

### B-03: "injection of non-equilibrium vacancies"

**Claim (verbatim).** "we map the defect-mediated decomposition of the native oxide and the injection of non-equilibrium vacancies" (Abstract; Sec. II.B; Fig. 3 caption)

**Internal evidence.** No measurement in the paper is sensitive to vacancies (no positron annihilation, DLTS, EPR, PL, or oxygen/vacancy-cluster profile); chemical O is not measured. The only statement about vacancies is "The injected non-equilibrium vacancies may additionally be captured by interstitial oxygen to form stable vacancy–oxygen (Si-A) centres [15]" (hedged "may"). The Fig. 3c caption says the pits are "driven by vacancy aggregation", while the text (p. 3–4) says they are voids left by SiO desorption; these are different explanations of the same image. "Map" is not accurate for three temperatures of AFM.

**Literature.** [15] is a 1961 EPR study of the Si-A centre; it supports the existence of the centre, not injection in this experiment (record only checked).

**Alternatives.** Voids from SiO desorption need no vacancy injection into the bulk; surface pits are a surface-morphology observation.

**Standard practice.** Vacancy injection is shown through a vacancy-sensitive signature or through enhanced diffusion of a marker (P-8).

**Strongest reading.** The paper observes pitting consistent with oxide desorption; vacancy injection is an assumption.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Abstract; p. 4 ("may additionally"); Fig. 3 caption versus p. 3–4 text
- **Would settle it:** a vacancy-sensitive measurement (e.g. DLTS, positron annihilation or O-profile by SIMS plus EPR of Si-A) on annealed versus control samples.
- **Summary:** The abstract states a mapped vacancy injection that no measurement addresses and that the text itself only hedges.

### B-04: thermal-budget window "below 950 °C"

**Claim (verbatim).** "we identify a thermal-budget window below 950 °C within which the thin-layered structure of 28 Si remains intact" (Abstract; Sec. II.B; Fig. 3, 4; Discussion)

**Internal evidence.** The anneals are single points: as grown, 850, 950, 1050 °C for 5 min and 1150 °C for 15–30 s. There is nothing between 850 and 950 °C or below 850 °C, no time series at those temperatures, one sample each. At 850 °C the SIMS curves overlap the as-grown ones (Fig. 4) except in the top layer, where the 29Si minimum is ≈ 2.7× higher (≈ 2.0 × 10^-2 % against ≈ 7.3 × 10^-3 %; Phase 7 re-read), and AFM RMS is 0.12 nm: unchanged within the data at the scale of the other layers. At 950 °C 5 min the plots show change that the text calls "decay slightly": in Fig. 4b the 29Si minimum of the topmost 10 nm layer rises from ≈ 7.3 × 10^-3 % to ≈ 0.83 % (≈ 110×, read at ±0.05 decade; Phase 7 re-read of the figure image), and in Fig. 4a its 28Si maximum falls from ≈ 99.99 % to ≈ 98.7 % (± 0.3; the Phase 3 reading was 98.4 %); AFM shows pits (Fig. 3c). The abstract's "below 950 °C" and the text's "850–950 °C window … continuous and intact" differ at the boundary: the 950 °C sample is itself changed. The test is a vacuum anneal of a native-oxide-capped film; the device flow (thermal oxidation to 10 nm SiO2, P implant at 2 × 10^15 cm^-2 and its activation, ALD at 300 °C) is not stated to stay below 950 °C. For reference, the device flow of the Hall bars of C-001 includes an implant activation anneal at 1000 °C in N2.

**Literature.** Self-diffusion data [16,17] (records only, C-005) would let a reader compute interdiffusion lengths; the paper does not.

**Alternatives.** SIMS profile smearing from surface roughening and oxide removal rather than bulk mixing; the top layer sits next to the surface where oxide desorption acts.

**Standard practice.** A process "window" is given with time and temperature dependence and compared to the actual flow (P-21, P-27).

**Strongest reading.** The 10 nm/10 nm isotope superlattice, annealed 5 min in vacuum, is unchanged within SIMS resolution at 850 °C and shows measurable broadening and surface pitting by 950 °C; collapse follows at 1050–1150 °C. The boundary lies between 850 and 950 °C for a 5-minute anneal, and its meaning for the actual device flow is untested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, Fig. 4a,b (950 °C curves); Abstract versus p. 5 text; C-001
- **Would settle it:** SIMS/AFM at 800, 850, 900, 950 °C for several times, plus SIMS on the actual device wafer after the full process.
- **Summary:** Unchanged at 850 °C/5 min, but at 950 °C the top layer shows ≈ 110× more 29Si in its minimum and surface pits, so the window is narrower than stated and untested against the device flow.

### B-05: "long-range bulk diffusion" at 1050 °C

**Claim (verbatim).** "indicating that long-range bulk diffusion has driven vigorous intermixing between the ultra-thin 10-nm layers." (p. 5; Fig. 4)

**Internal evidence.** At 1050 °C the AFM RMS is 2.58 nm (Fig. 3d), a maze-like network with height range −6.8 to +6.6 nm, against 10 nm layers. A SIMS crater through a surface with ± 6 nm relief averages over depth by a comparable amount, so the flattened profile in Fig. 4 can arise from roughness alone; "long-range" is not defined, and no diffusion length is extracted or compared to data. The paper also states that at 1150 °C the homogenisation "cannot be attributed to conventional Fickian bulk diffusion alone".

**Literature.** [16,17] (records only, C-005) report self-diffusion; if their activation enthalpy is the ≈ 4.75 eV I recall from a search summary (unverified, source not opened), D rises by ≈ 30× from 950 to 1050 °C, so bulk diffusion could add several nm of smearing at 1050 °C; that cannot be separated here from roughness.

**Alternatives.** Roughening and void coalescence (Fig. 3d) with SIMS depth averaging; lateral surface transport; bulk interdiffusion.

**Standard practice.** Diffusion claims need roughness-independent depth resolution (cross-section or a capped sample) (P-26).

**Strongest reading.** At 1050 °C the 10 nm modulation is largely erased as measured by SIMS, with concurrent severe surface roughening.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d (RMS 2.58 nm, ±6–7 nm relief), Fig. 4; C-005 (record only)
- **Would settle it:** the same anneal on an oxide-capped sample (no roughening) with SIMS, or cross-section STEM.
- **Summary:** Profile flattening at 1050 °C coincides with 2.6 nm RMS roughness that alone can smear SIMS, so bulk diffusion is not shown.

### B-06: 1150 °C dewetting

**Claim (verbatim).** "Rather, the 1150 °C thermal budget triggers morphological disintegration through Rayleigh capillary instability [18], causing the continuous 10 nm films to rupture and dewet into isolated 3D hemispherical islands." (p. 5; Fig. 3e,f)

**Internal evidence.** The AFM at 15 and 30 s shows isolated islands (heights to ≈ 95–111 nm, RMS 21.6 and 23.1 nm); SIMS shows flat natural-abundance profiles at 30 s. Dewetting of a thin Si film to islands is shown. Two embellishments are unsupported: "liquid-like surface self-diffusivity" (1150 °C is below the Si melting point; the dewetting of crystalline films is solid-state surface diffusion) and "rapid bulk mixing within the decoherent 3D micro-regions". Once the film has dewet into islands with exposed substrate in between, a SIMS crater averages islands and natSi substrate and gives natural abundance without any mixing within the islands.

**Literature.** [18] (Thompson, a review of solid-state dewetting; record matches, not opened) treats solid-state dewetting by surface diffusion; "Rayleigh-like" instability is the standard analogy for rupture of wires and thin films, which the paper hedges in one place ("Rayleigh-like") and drops in another.

**Alternatives.** Substrate exposure plus SIMS averaging; thermal mixing.

**Standard practice.** Cross-section imaging of islands and substrate would settle which.

**Strongest reading.** The 10 nm film agglomerates into islands within 15 s at 1150 °C and the SIMS signal reaches natural abundance; the mixing mechanism is not determined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e,f; Fig. 4; p. 5
- **Would settle it:** cross-section TEM of the 1150 °C sample.
- **Summary:** Dewetting into islands is shown; "liquid-like" and bulk-mixing statements are not, and SIMS averaging over islands explains the flat profile.

### B-07: self-diffusion mechanisms near 950 °C

**Claim (verbatim).** "in a temperature window where the vacancy and self-interstitial mechanisms make comparable contributions to silicon self-diffusion [16,17]" (p. 5)

**Internal evidence.** Cited only. **Literature.** [16] and [17] were not opened in this run (records match, C-005 for [16]); the content could not be reached. **Alternatives, standard practice.** Not applicable beyond the citation.

**Strongest reading.** Cannot be stated from what was opened.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-005 (record only)
- **Would settle it:** reading the experimental results of refs. [16,17] on the crossover temperature of the vacancy and interstitial contributions.
- **Summary:** The cited papers could not be opened, so the statement is neither confirmed nor refuted.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-04 (E-01)
- Registry changes made in this phase: none
