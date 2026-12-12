# Phase 1: Checklist and reference triage

Done in the main agent (no sub-agent tool was available in this run).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards (paths relative to `references/checklists/`):

- `physics/condensed-matter/crystal-growth.md` (T-CRYSTAL-GROWTH): flux-grown single crystals, "high-quality" claim.
- `physics/condensed-matter/xrd.md` (T-XRD): phase identification and Rietveld refinement.
- `physics/condensed-matter/magnetometry.md` (T-MAGNETOMETRY): SQUID χ(T), M(B), Curie-Weiss parameters.
- `physics/condensed-matter/specific-heat.md` (T-SPECIFIC-HEAT): λ anomaly, entropy, Sommerfeld coefficient, magnon gap from Cmag.
- `physics/condensed-matter/phase-transitions.md` (CL-PHASE-TRANSITIONS): TN, spin-flop transition and its order.
- `physics/condensed-matter/exotic-ground-states.md` (CL-EXOTIC-GROUND-STATES): field-induced magnetic structure claims.
- `physics/condensed-matter/topological-semimetals.md` (CL-TOPOLOGICAL-SEMIMETALS): Dirac-crossing claims from DFT.
- `physics/methods/first-principles-evidence.md` (T-FIRST-PRINCIPLES-EVIDENCE): DFT with and without 4f.
- `physics/methods/model-fitting.md` (T-MODEL-FITTING): Curie-Weiss, Debye-Einstein, T³ and gapped fits.
- `physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): all results appear to come from one crystal per measurement.

Techniques with no card: none that carry a headline (the magnon-gap inference from heat capacity is covered by the specific-heat and model-fitting cards). No `ad hoc` items were needed. No user concerns (standard review).

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (fits, background models, MFT code) described in enough detail to repeat? | C-AVAILABILITY 2 | Figs. 3, 6; Eqs. 13-23 |
| P-3 | Does each reported quantity carry an uncertainty, and is it stated how it was obtained? | C-UNCERTAINTY 1 | θCW, µeff, J3, γ, β, θD, ∆ |
| P-4 | Are uncertainties carried into derived quantities (J3, J1+2J2, Bc, Bc′)? | C-UNCERTAINTY 2 | Eqs. 1, 4-9, A15-A18 |
| P-5 | Is there a comparison in which the claimed effect should be absent (e.g. a non-magnetic analogue for the phonon background, field along another axis for the spin flop)? | C-CONTROLS 1 | Fig. 4, Fig. 6 |
| P-6 | For each headline interpretation, is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | spin flop, magnon gap, entropy |
| P-7 | Is each processing step (background subtraction, fit ranges) described? | C-PROCESSING 1 | Cmag extraction, Fig. 6 |
| P-8 | Do the features claimed survive reasonable changes to processing (background model, fit range)? | C-PROCESSING 3 | ∆, Smag |
| P-9 | Is the strength of evidence matched to tier-3 claims (the magnon gap)? | C-EVIDENCE 1 | F-07, F-08 |
| P-10 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | spin flop, gap |
| P-11 | Does each conclusion in the abstract and summary match a result in the body, no more strongly? | C-EVIDENCE 3 | abstract, Sec. IV |
| P-12 | Are any values beyond established limits or expectations (gap size for L = 0 ion) acknowledged? | C-EVIDENCE 4 | ∆ = 28.45 K |
| P-13 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | TN (45/46 K), γ, θD, Bsf |
| P-14 | Can derived numbers be recomputed from the stated inputs? | C-CONSISTENCY 2 | Eqs. 1, 4-9, 16, 17, A13-A18, Bc |
| P-15 | Does each figure show what the text says? | C-CONSISTENCY 3 | Figs. 3, 4, 6 |
| P-16 | Do separately presented panels show different data? | C-CONSISTENCY 4 | Figs. 3(a), 3(b), 6(c), 6(d) |
| P-17 | Is the number of independent samples stated for each result? | C-STATISTICS 1 | all measurements |
| P-18 | Are the analysis choices (fit ranges, excluded data) disclosed? | C-STATISTICS 3 | Figs. 3b, 6 |
| P-19 | Is the scatter in the data what the measurement should give? | C-STATISTICS 4 | Figs. 4b, 6c |
| P-20 | Are growth conditions (starting materials, ratio, temperature profile, flux removal) reported? | T-CRYSTAL-GROWTH 1 | Sec. II A |
| P-21 | Was composition measured, not only assumed? | T-CRYSTAL-GROWTH 5 | Sec. II A |
| P-22 | Were flux (In) inclusions checked for, and could residual In contribute? | T-CRYSTAL-GROWTH 4 | Sec. II A; Cp |
| P-23 | Is the specimen measured shown to be a single grain? | T-CRYSTAL-GROWTH 7 | Fig. 1c |
| P-24 | Is every XRD peak assigned and the reference pattern accounted for? | T-XRD 1 | Fig. 1a |
| P-25 | Is the detection limit for impurity phases stated? | T-XRD 2 | Fig. 1a |
| P-26 | Does the Rietveld refinement show the fit and plausibility, not only indices? | T-XRD 6 | Fig. 1a |
| P-27 | Are sample dimensions, orientation, mounting and moment-extraction stated? | T-MAGNETOMETRY 1 | Sec. II A |
| P-28 | How was moment converted to per-Gd units (mass, composition)? | T-MAGNETOMETRY 5 | Figs. 3, 4 |
| P-29 | Is a demagnetizing correction considered where low-field features or absolute χ matter? | T-MAGNETOMETRY 6 | Bsf, Bc′ |
| P-30 | For µeff and θCW, are fit range, terms, field and protocol stated? | T-MAGNETOMETRY 7 | Fig. 3b |
| P-31 | Is sample mass and sample share of the heat capacity given? | T-SPECIFIC-HEAT 1 | Fig. 6 |
| P-32 | Is the addenda measurement and subtraction described? | T-SPECIFIC-HEAT 2 | Fig. 6 |
| P-33 | Near the sharp transition, how were data taken (temperature rise, heating/cooling, analysis)? | T-SPECIFIC-HEAT 4 | peak at TN |
| P-34 | How were lattice and electronic backgrounds determined, over what range, and how much do extracted terms change with the choice? | T-SPECIFIC-HEAT 7 | Cmag, Smag, ∆ |
| P-35 | Is the size of the anomaly compared with expectation and checked by an entropy balance? | T-SPECIFIC-HEAT 8 | ∆Cmag, Smag |
| P-36 | Is the order parameter of the claimed (spin-flop) transition measured, rather than only a kink? | CL-PHASE-TRANSITIONS 1 | Fig. 4b |
| P-37 | Is the spin-flop feature a transition or a crossover given the cubic, multidomain system? | CL-PHASE-TRANSITIONS 2 | Fig. 4b |
| P-38 | What evidence fixes the order of the spin-flop transition (hysteresis, jump)? | CL-PHASE-TRANSITIONS 4 | "weakly first-order" |
| P-39 | Is the transition width intrinsic or from inhomogeneity? | CL-PHASE-TRANSITIONS 7 | Bsf, TN peak |
| P-40 | Is the claimed field-induced magnetic structure shown to be a bulk, long-range state? | CL-EXOTIC-GROUND-STATES 1 | E-type proposal |
| P-41 | Does the paper state which symmetry protects each claimed crossing, including SOC, and where the nodes lie relative to EF? | CL-TOPOLOGICAL-SEMIMETALS 1 | Sec. III B |
| P-42 | Is the functional named and justified for the quantity claimed? | T-FIRST-PRINCIPLES-EVIDENCE 1 | Sec. II B |
| P-43 | Are cut-off, k-mesh, smearing and convergence given? | T-FIRST-PRINCIPLES-EVIDENCE 2 | Sec. II B |
| P-44 | Is correlation of the 4f shell treated (DFT+U, etc.) and are conclusions robust to it? | T-FIRST-PRINCIPLES-EVIDENCE 4 | Fig. 2b |
| P-45 | Was the magnetic configuration found by comparing orderings, not assumed? | T-FIRST-PRINCIPLES-EVIDENCE 5 | AFM calculation |
| P-46 | Does the calculation test the interpretation, or only illustrate it? | T-FIRST-PRINCIPLES-EVIDENCE 7 | Sec. III B |
| P-47 | Is each model's functional form stated and the number of free parameters matched to the data? | T-MODEL-FITTING 1 | Eqs. 13, 15, 19 |
| P-48 | Are correlated or poorly determined parameters identified? | T-MODEL-FITTING 2 | γ vs ∆ in Eq. 19 |
| P-49 | Are residuals shown across the fitting range? | T-MODEL-FITTING 4 | Fig. 6c |
| P-50 | When one model is preferred (n = −1/2 over n = 3), which criterion was used? | T-MODEL-FITTING 5 | Fig. 6c |
| P-51 | Which parameters were fixed or bounded, and how do results change? | T-MODEL-FITTING 6 | Eqs. 13, 19 |
| P-52 | How were fitted uncertainties obtained? | T-MODEL-FITTING 7 | all fits |
| P-53 | How many crystals were made and measured, and is the result from a typical one? | T-REPRODUCIBILITY 1 | all |
| P-54 | When comparing with other laboratories' values (TN, 32 T), are conditions and spread considered? | T-REPRODUCIBILITY 6 | TN, Bc vs [15] |

Dropped as plainly not applicable: C-CONTROLS 2 (blinding; not customary in this kind of measurement and not needed for any claim); C-PROCESSING 2 (raw vs processed for imaging); C-STATISTICS 2 (significance testing not used); T-CRYSTAL-GROWTH 2, 3, 6, 8 partially (2: no solid-state reaction; 3, 6, 8 folded into P-20, P-21, P-53); T-XRD 3, 4, 5, 7, 8 (no claim rests on intensities, small shifts, broadening, phase fractions, films); T-MAGNETOMETRY 2, 3, 4 (bulk crystal, signal far above holder background and detection limit; contamination cannot mimic a 7 µB/Gd paramagnet); T-SPECIFIC-HEAT 3, 5, 6 (relaxation contact detail folded into P-33; no ac calorimetry or DSC); CL-PHASE-TRANSITIONS 3, 5, 6 (bulk anomaly evident in Cp; no exponents; no quantum criticality); CL-EXOTIC-GROUND-STATES 2-8 (no spin liquid, ferroelectric, density wave or nematic claim); CL-TOPOLOGICAL-SEMIMETALS 2-7 (no spectroscopy or transport for topology); T-FIRST-PRINCIPLES-EVIDENCE 3, 6 (structure is simple; no gap comparison); T-MODEL-FITTING 3, 8 (weights and instrument resolution not relevant at the level of the claims); T-REPRODUCIBILITY 2-5, 7.

## Part B: Reference triage

Records were checked with `scripts/verify_citations.py` (Crossref) for every reference with a findable DOI, after DOIs were looked up by bibliographic query; full output kept in the run's scratch directory. No correction, expression of concern or retraction was reported on any record.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [15] Kletowski et al., Physica B 281, 163 (2000) | sole source of a key number (32 T transition, 3.5 µB) used to "validate" ∆; also growth method | Sec. I, II A, III C, III D | matches (doi:10.1016/S0921-4526(99)01184-9; volume printed as 281-282) | none found | high |
| [17] Malachias et al., PRB 77, 094425 (2008) | sole support for the C-type structure and k; described as neutron powder diffraction | Sec. I, III C | matches (doi:10.1103/PhysRevB.77.094425) | none found | high |
| [31] Johnston, PRB 91, 064427 (2015) | theoretical basis of MFT TN, θCW (Eqs. A1-A3) and two-neighbour constraint | Sec. III C, App. A | matches | none found | high |
| [30] Johnston et al., PRB 84, 094445 (2011) | basis of MFT Cmag simulation (Eqs. 20-23) | Sec. III C, III D | matches | none found | medium |
| [61] Rastelli, Reatto, Tassi, J. Phys. C 12, 1525 (1979) | support for "frustration can open a magnon gap without single-ion anisotropy" and for exponent n | Sec. III D | mismatch: a work with this title is J. Phys. C 18, 353 (1985) (doi:10.1088/0022-3719/18/2/013); no record found at vol. 12 p. 1525 | none found | high |
| [62] Zhitomirsky & Chernyshev, RMP 85, 219 (2013) | same as [61] | Sec. III D | matches | none found | high |
| [27] Jensen & Mackintosh, Rare Earth Magnetism (1991) | source of dipolar anisotropy ~0.1 K, of R ln(2J+1), of MFT framework | Sec. III C, D | not checked (book, no identifier) | n/a | medium |
| [16] Silva et al., Mater. Lett. 175, 147 (2016) | growth method; prior single-crystal study described as polycrystalline | Sec. I, II A | mismatch: page is 9-12, not 147 (doi:10.1016/j.matlet.2016.03.128) | none found | medium |
| [20] Yin et al., Phys. Rev. Mater. 6, 084203 (2022) | cited for growth; also the prior DFT/ARPES study of Dirac states in GdIn3 that the band-structure section does not cite | Sec. II A | matches | none found | medium |
| [29] Ramirez, Annu. Rev. Mater. Sci. 24, 453 (1994) | basis for reading f = 2.29 as "considerably high frustration" | Sec. III C | matches | none found | medium |
| [33] Bogdanov et al., PRB 75, 094425 (2007) | spin-flop theory (propagation vector unchanged, sublattice rotation) | Sec. III C | matches | none found | medium |
| [63] Boothroyd (2020), book | magnon softening condition Bc = ∆/gµB | Sec. III D | not checked (book) | n/a | medium |
| [26] Zhang et al., PRB 105, 094442 (2022) | spin flop as Néel vector rotation (Cr2O3) | Sec. III C | matches | none found | low |
| [28] Dwari et al., PRB 107, 235117 (2023) | source of Eq. (1) | Sec. III C | matches | none found | low |
| [57] "B. Lorenz and C. W. Chu, Specific heat of rare-earth intermetallics, PRB 72, 024433 (2005)" | support for Debye-Einstein method | Sec. III D | mismatch: PRB 72, 024433 is Domenge et al. (a different work); no work with this author/title found | none found | low |
| [71] Boutron, PRB 7, 3226 (1973) | Gd anisotropy weak | Sec. III D | mismatch: the record's title is "Exact Calculation of the Paramagnetic Susceptibility of a Single Crystal with Arbitrary Crystal Field and Exchange Interactions", not the title printed | none found | low |

### Background references (low priority)

[1]-[14], [18], [19], [21]-[25], [32], [34]-[56], [58]-[60], [64]-[70], [72]. Records matched for all with a DOI except: [14] (doi for "Mater. Sci. Rep. 1, 1 (1986)" resolves to Buschow, "New permanent magnet materials" — title mismatch); [43] (Science 365, 914 (2019) is Kurumaji et al., "Skyrmion lattice with a giant topological Hall effect in a frustrated triangular-lattice magnet" — the printed title "Skyrmion-Like Topological Magnetic Textures in Centrosymmetric Magnets" does not match); [19] and [45] differ only in spelling of a name (Staliski/Stalinski; Dzyaloshinskii/Dzyaloshinsky). Books and [37] (Sov. Phys. JETP) not checked.

### Incomplete or placeholder citations

None found ("[ref]"-type placeholders absent). Reference list problems: [14], [16], [43], [57], [61], [71] as above.

### Relevant work not cited where expected

- Yin et al. [20] is in the list but is cited only for crystal growth. It reports DFT and ARPES on GdIn3 including Dirac fermions in the paramagnetic and AFM states protected by C4z; a reader of Sec. III B would expect the comparison (verified in Phase 4, C-007).
- Malachias et al. [17] report specific heat and susceptibility on single crystals with bulk TN ≈ 44 K (C-006); a reader would expect this in the novelty framing ("Earlier studies on polycrystalline GdIn3").
