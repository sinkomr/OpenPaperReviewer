# Phase 3: Group C, Microscopy, reflectivity and composition

### C-01: Microstructure before and after anneal

**Check.** Figs. 2a and 2d differ clearly and Fig. 2e shows a hexagonal lattice image. The atomic images of the two states are along different zone axes, which the paper states. Each is one lamella.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, S4, S5
- **Summary:** The images show a rougher, heterogeneous as-grown film and a flatter annealed film.

### C-02: Grain growth on annealing

**Check.** The correlation matrices support improved uniformity, and the paper says the classes are not individual grains. The classification algorithm and number of classes are not described (P-10); one lamella each.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2c, 2f, S7a, S8a
- **Summary:** Class-mean correlations rise from 0.41-0.82 to 0.96-0.98.

### C-03: Incommensurate superstructure

**Claim (verbatim).** "Additional reflections are observed in some regions of the annealed film (Supplementary Figure S10, [20]), which may be associated with the formation of an incommensurate superstructure at the lamella surface [22]." (Sec. III B)

**Internal evidence.** Fig. S10 shows weak, unevenly spaced spots. No thickness series, cleaning step or second lamella is reported.

**Literature.** [22] is a general reference on modulated structures and was not opened.

**Alternatives.** Redeposition or FIB damage; a second phase in the film; chemical ordering of excess Mn.

**Standard practice.** Compare after further thinning or low-energy milling.

**Strongest reading.** Some regions give extra reflections of unknown origin.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S10
- **Would settle it:** Low-kV re-milled lamella and indexing of the extra spots.
- **Summary:** The extra spots are shown; no test places them at the lamella surface or excludes a bulk ordering or second phase.

### C-04: XRR thickness and roughness

**Claim (verbatim).** "the fitted Mn3Ge root-mean-square roughness decreases from 1.41 ± 0.07 nm to 0.92 ± 0.05 nm post-annealing" (Sec. III B; Fig. S11)

**Internal evidence.** Table S2 gives Mn3Ge density 8.2 ± 0.1 g/cm3. Calculation: D019 with a = 5.36 Å, c = 4.31 Å has V = (√3/2)a²c = 107.2 Å³ with two Mn3Ge units; M = 2 × 237.44 g/mol = 474.9 g/mol; ρ = 474.9/(6.022e23 × 1.072e-22 cm3) = 7.35 g/cm3. Excess Mn on Ge sites lowers it. The fit is 12% above this X-ray density. Fitted thickness 31.5 nm differs from the 40 nm label and from about 43 nm in Fig. S4. The Ru and AlOx densities carry ±0.01 g/cm3.

**Literature.** Hong et al. fixed Mn3Ge at the bulk density [C-004].

**Alternatives.** Parameter correlation in the fit; XRR specimen different from the STEM film.

**Standard practice.** Physical bounds on density, and the model sensitivity (P-15).

**Strongest reading.** XRR and STEM both indicate a smoother surface after annealing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S2, Figs. S4, S11
- **Would settle it:** A refit with density bounded by the X-ray value; AFM on the same film.
- **Summary:** The fit gives a smaller roughness after annealing, but its Mn3Ge density and thickness conflict with other values.

### C-05: Exceptional quality demonstrated

**Claim (verbatim).** "We have demonstrated the hexagonal D019 phase of the films and their exceptional high quality (RMS roughness < 1 nm) through RHEED, XRR, XRD and (4D) STEM." (Sec. IV)

**Internal evidence.** The phase identification stands (A-04). The only number for quality is the 0.92 nm XRR roughness (C-04). No AFM, rocking curve or transport data are shown. RHEED, XRD and STEM establish phase and texture, not a ranking of quality.

**Literature.** Hong et al. report about 2.5 nm AFM roughness for a 100 nm film [C-004]; thicker films and a different method make the comparison indirect.

**Alternatives.** The roughness may reflect the Ru template rather than the recipe.

**Standard practice.** Metrics compared with prior work on like thickness (P-7).

**Strongest reading.** Flat (about 1 nm roughness), c-oriented D019 films are obtained.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table S2, Fig. S10; C-004
- **Would settle it:** AFM and rocking curves on the annealed film.
- **Summary:** The D019 phase is demonstrated; 'exceptional' quality is not, resting on one fitted roughness with an unphysical density.

### C-06: Mn:Ge ratio 3.4

**Claim (verbatim).** "From these curves, it is possible to estimate the Mn:Ge stochiometric ratio, which is found to be 3.4 ± 0.2." (Sec. III C; Fig. 3f)

**Internal evidence.** Calculation: 0.67/0.20 = 3.35, matching the label. The axis is 'Normalised Counts'; whether these are atomic fractions after Cliff-Lorimer or cross-section correction is not stated. Standardless EDX commonly carries several per cent systematic error.

**Literature.** Bulk D019 crystals are Mn-rich (Mn3.22Ge [C-001]); Hong's films were Mn3.23Ge by RBS [C-004].

**Alternatives.** Detector sensitivity differences would rescale the ratio.

**Standard practice.** Quantification method and an RBS or standard calibration (P-13).

**Strongest reading.** The film is Mn-rich relative to 3:1, with ratio near 3.4.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f; C-004, C-001
- **Would settle it:** RBS or ICP on the same film.
- **Summary:** The plotted ratio is about 3.4, but no quantification method (k-factors, standard) is given for 'normalised counts'.

### C-07: AlOx cap prevents oxidation

**Check.** Fig. 3f shows O near the baseline from depth 0 to about 45 nm, unlike the about 8 nm oxide of uncapped films. The trace does not extend through the cap, and depth 0 is not identified as the film surface.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f
- **Summary:** The O trace stays near background through the film.

### C-08: Interdiffusion below the Ru

**Check.** Fig. 3c and d show a faint band below Ru and Fig. 3f a small Mn and Ge bump near 47 nm. The as-grown film is not profiled, so 'post-annealing' origin is assumed; the observation itself stands.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c-f
- **Summary:** Maps and line cuts show Mn and Ge at the Ru/sapphire interface.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-06, C-08
- Registry changes made in this phase: none
