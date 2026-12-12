# Phase 1: Checklist and reference triage

Run in a single agent (no sub-agent tool was available in this session); Part A and Part B were both written by the main agent.

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards whose "Applies when" matches:

- `physics/condensed-matter/crystal-growth.md` (T-CRYSTAL-GROWTH): crystals grown by a solid-state/flux reaction; claims on sample quality.
- `physics/condensed-matter/xrd.md` (T-XRD): powder and single-crystal XRD, Rietveld refinement.
- `physics/condensed-matter/specific-heat.md` (T-SPECIFIC-HEAT): Cp, phonon subtraction, entropy.
- `physics/condensed-matter/magnetometry.md` (T-MAGNETOMETRY): χ(T), M(H), Curie–Weiss.
- `physics/condensed-matter/nmr-musr.md` (T-NMR-MUSR): wTF and ZF µSR, volume fraction.
- `physics/condensed-matter/neutron-scattering.md` (T-NEUTRON-SCATTERING): single-crystal and powder neutron diffraction, magnetic structure, ordered moment.
- `physics/condensed-matter/phase-transitions.md` (CL-PHASE-TRANSITIONS): TN and a separate correlation scale.
- `physics/condensed-matter/exotic-ground-states.md` (CL-EXOTIC-GROUND-STATES): claim of an unusual 2D ordered state.
- `physics/methods/model-fitting.md` (T-MODEL-FITTING): Debye, Curie–Weiss, µSR, Gaussian and line-shape fits; model preference.
- `physics/methods/large-facilities.md` (T-LARGE-FACILITIES): ILL, CSNS, PSI data.
- `physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): claims rest on a few crystals and one powder.
- `physics/methods/cryogenics-thermometry.md` (T-CRYOGENICS-THERMOMETRY): measurements to 1.5–1.8 K and comparison of transition temperatures across instruments.

Techniques used in the paper with no card: X-ray Laue orientation (minor; covered by T-XRD/T-CRYSTAL-GROWTH items); symmetry (irreducible-representation) analysis is covered by T-NEUTRON-SCATTERING item 2; the analytical powder line shape for uncorrelated layers (Warren-type line shape) has no card. Because that line shape carries the headline, ad hoc items are added (P-45 to P-47).

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability (p. 8) |
| P-2 | Is the analysis described in enough detail to redo (code or full description)? | C-AVAILABILITY 2 | Eq. 4, SM Note 4; µSR fits |
| P-3 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | TN, Th,1, lattice parameters, moments |
| P-4 | Can derived numbers be recomputed from the values given? | C-CONSISTENCY 2 | f, % expansion, Q positions, entropy |
| P-5 | Does each figure show what the text says? | C-CONSISTENCY 3 | Figs. 2–5, S2 |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Fig. 3 Samples A/B; Fig. 4 spectra |
| P-7 | Is there a comparison where the effect should be absent, and is it absent there? | C-CONTROLS 1 | 20 K backgrounds; paramagnetic µSR |
| P-8 | Were steps taken against expectation bias? | C-CONTROLS 2 | Model choice for NPD |
| P-9 | Is every ordinary alternative to the headline interpretation tested by measurement? | C-CONTROLS 3 | Short-range interlayer order; other 2D arrangements; disorder |
| P-10 | Is tier-3 evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Title claim |
| P-11 | Does more than one independent kind of measurement support each headline? | C-EVIDENCE 2 | 2D order: SC and powder neutron; temperature scales: Cp, χ, µSR |
| P-12 | Does each conclusion match a specific result, not stated more strongly? | C-EVIDENCE 3 | "vanishing", "establish", K2Ni(SeO3)2 contrast |
| P-13 | Does any value lie beyond established limits, and is that addressed? | C-EVIDENCE 4 | Ordered moment vs gS and quantum reduction; 2D order at finite T |
| P-14 | Is each processing step described well enough to repeat? | C-PROCESSING 1 | Background subtraction, phonon subtraction, normalisation |
| P-15 | Is unprocessed data shown for the headline results? | C-PROCESSING 2 | Fig. 5 insets |
| P-16 | Do the features survive reasonable changes to processing parameters? | C-PROCESSING 3 | Phonon fit range; Gaussian width fixed in NPD |
| P-17 | Is the number of independent samples stated? | C-STATISTICS 1 | Crystals, batches |
| P-18 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Vmag, BTF changes above TN |
| P-19 | Are analysis choices disclosed? | C-STATISTICS 3 | Fit ranges, representative spectra |
| P-20 | Is the scatter consistent with the stated uncertainties? | C-STATISTICS 4 | Fig. 5(a,b) error bars |
| P-21 | Does each quantity carry an uncertainty and its origin? | C-UNCERTAINTY 1 | TN, Th,1, fitted parameters |
| P-22 | Are uncertainties carried through to derived quantities? | C-UNCERTAINTY 2 | f, entropy, moment |
| P-23 | Is calibration described? | C-UNCERTAINTY 3 | Thermometry, neutron normalisation |
| P-24 | Growth route and conditions reported? | T-CRYSTAL-GROWTH 1 | Methods p. 7–8 |
| P-25 | Composition measured, not assumed? | T-CRYSTAL-GROWTH 5 | No composition analysis reported |
| P-26 | Homogeneity within and between crystals; which sample for each measurement? | T-CRYSTAL-GROWTH 6, 8 | Samples A, B; Cp crystal; powder |
| P-27 | Phase identification and purity limits (XRD)? | T-XRD 1, 2 | Fig. 1(c,e) |
| P-28 | Refinement fit shown and plausible? | T-XRD 6 | Fig. 1, Tables S1–S2 |
| P-29 | Addenda, sample mass and sample share of Cp? | T-SPECIFIC-HEAT 1, 2 | Fig. 2 |
| P-30 | Lattice background: method, fit range and sensitivity of magnetic terms to it? | T-SPECIFIC-HEAT 7 | Fig. 2(b,c) |
| P-31 | Size of anomaly and entropy balance against expectation? | T-SPECIFIC-HEAT 8 | 97.6% R ln 3; λ peak |
| P-32 | Definitions, fit range and protocol for µeff and ΘCW? | T-MAGNETOMETRY 7 | Fig. 3(a,b) |
| P-33 | Normalisation and units (mass, holder background)? | T-MAGNETOMETRY 2, 5 | Fig. 3 |
| P-34 | Nuclear vs electronic relaxation separated; LF to show static fields? | T-NMR-MUSR 5 | Fig. 4(c–e) |
| P-35 | How was Vmag obtained; background muons measured and subtracted? | T-NMR-MUSR 6 | Fig. 4(b), Eq. 1 |
| P-36 | Muon site needed for conversion of fields? | T-NMR-MUSR 8 | B1, B2 (not converted to a moment; noted) |
| P-37 | Magnetic origin of scattering shown (T dependence, form factor)? | T-NEUTRON-SCATTERING 1 | Fig. 5 |
| P-38 | Symmetry analysis and alternative models refined against the same data? | T-NEUTRON-SCATTERING 2 | SM Note 3, Fig. S2, Fig. 5(c) |
| P-39 | Ordered moment: normalisation, form factor, corrections? | T-NEUTRON-SCATTERING 3 | M = 2.2(3) µB |
| P-40 | Spurious scattering and background excluded? | T-NEUTRON-SCATTERING 5 | 20 K subtraction, Al holder, Ti–Zr can |
| P-41 | Order static, long-range, bulk, not short-range or freezing? | CL-EXOTIC-GROUND-STATES 1 | In-plane order; µSR |
| P-42 | Disorder (site mixing, stacking faults) quantified and tested as the cause? | CL-EXOTIC-GROUND-STATES 4 | p. 7 "without requiring ... site mixing ... or stacking faults" |
| P-43 | Order parameter coupled measurement; transition vs crossover; bulk signature and volume fraction; width? | CL-PHASE-TRANSITIONS 1, 2, 3, 7 | TN, Th,1 |
| P-44 | Fitted model: number of components justified; fixed parameters; residuals; model comparison criterion; resolution convolution? | T-MODEL-FITTING 1, 4, 5, 6, 8 | Debye fit; Eq. 2; NPD fits; Gaussian FWHM |
| P-45 | Is the line shape of the 2D (uncorrelated-layer) model compared with intermediate models with a finite interlayer correlation length, so that "vanishing" rather than "short" coherence is shown? | ad hoc; benchmark: Warren, Phys. Rev. 59, 693 (1941) [C-005] | Fig. 5(c), Eq. 4 |
| P-46 | Is the in-plane peak width compared with instrumental resolution, so that a correlation length or a lower bound can be stated? | ad hoc (same as T-LARGE-FACILITIES 3) | Fig. 5(a) |
| P-47 | How is long-range in-plane order at finite temperature reconciled with vanishing interlayer coupling for near-isotropic spins? | ad hoc; benchmark: Mermin and Wagner, Phys. Rev. Lett. 17, 1133 (1966) [C-006] | Title claim; Q-12 |
| P-48 | Instrument resolution stated and compared with widths and absent features? | T-LARGE-FACILITIES 3 | Fig. 5(a,b,c) |
| P-49 | Background and normalisation of facility data? | T-LARGE-FACILITIES 4, 5 | Fig. 5 scans; NPD |
| P-50 | Instrument configuration reported? | T-LARGE-FACILITIES 7 | Methods |
| P-51 | Number of samples; independent preparations? | T-REPRODUCIBILITY-ACROSS-SAMPLES 1, 2 | All |
| P-52 | Comparison with other laboratories' results on the same or related compound? | T-REPRODUCIBILITY-ACROSS-SAMPLES 6 | K2Ni(SeO3)2 [33, 34]; concurrent Rb2Ni(SeO3)2 [46] |
| P-53 | Thermometry: which thermometer, calibration, sensor vs sample temperature, across instruments? | T-CRYOGENICS-THERMOMETRY 1, 2 | TN (Cp) vs Ts (µSR) vs χ |

Dropped as plainly not applicable: T-CRYSTAL-GROWTH 2, 3, 4, 7 merged into P-24–P-26 where relevant (4: flux residue — crystals were washed, kept under P-24); T-XRD 3, 4, 5, 7, 8; T-SPECIFIC-HEAT 3–6; T-MAGNETOMETRY 1, 3, 4, 6 (no claim depends on absolute moment size at the level these address); T-NMR-MUSR 1–4, 7; T-NEUTRON-SCATTERING 4, 6, 7, 8 (no inelastic data, no SANS, no strong absorbers); CL-EXOTIC-GROUND-STATES 2, 3, 5–8; CL-PHASE-TRANSITIONS 4–6; T-MODEL-FITTING 2, 3, 7 merged into P-44 and P-21; T-LARGE-FACILITIES 1, 2, 6; T-REPRODUCIBILITY 3–5, 7; T-CRYOGENICS 3–7.

## Part B: Reference triage

The record of every reference with an identifier was checked with `scripts/verify_citations.py` (48 references; DOIs were found through Crossref and OpenAlex because the reference list gives none). Result: 48 matches. Reference [31] could not be found in Crossref or OpenAlex (record not found; not checked further). Reference [41] is the supplementary note, not an outside source.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [33] Li et al., Cryst. Growth Des. 23, 5137 (2023), K2Ni(SeO3)2 | Comparison: TN ≈ 7 K, single λ anomaly, lattice parameters; basis of the K/Rb contrast | pp. 1, 2, 3; Conclusion | matches | none found | high |
| [34] Kim et al., Phys. Rev. Lett. 137, 096701 (2026), K2Ni(SeO3)2 spin dynamics | Comparison and motivation: quasi-2D correlations, in-plane 120° structure; basis of the Conclusion's contrast | pp. 1, 6 | matches | none found | high |
| [46] Gui et al., arXiv:2610.21154 (2026), concurrent Rb2Ni(SeO3)2 study | Concurrent work on the same compound; independent check of TN, anisotropy | Note added | matches | none found | medium (read for P-52) |
| [28] Ghannadzadeh et al., Nat. Commun. 8, 15001 (2017), PdCrO2 | Background on interlayer coherence; closest precedent for the headline | p. 1 | matches | none found | medium |
| [35] Tokiwa et al., PRB 73, 134414 (2006); [36] Takatsu et al., PRB 79, 104424 (2009) | One of several supports: broad Cp anomalies from short-range correlations in other TLAFs | p. 3 | matches | none found | medium |
| [37] Su et al., PRB 108, 054416 (2023); [38] Peng et al., PRMater. 10, 014407 (2026) | Basis of a method: two-Debye phonon model | p. 3 | matches | none found | medium |
| [42]–[45] TmMgGaO4, NiGa2S4 | Comparison: 2D behaviour from site mixing or stacking faults elsewhere | p. 7 | matches | none found | medium |
| [39], [40] Bieri et al.; Zhu et al. | Theoretical basis cited for "in-plane 120° configuration is well established" | p. 6 | matches | none found | low |
| [47]–[50] FullProf, GPS, musrfit, GPPD | Methods/instruments | Methods | matches | none found | low |

Background, low priority, record checked: [1]–[27], [29], [30], [32]. Notes: [1] is cited as "Annu. Rev. Mater. Res." but the 1994 record is in Annual Review of Materials Science (journal renamed later; cosmetic). [9], [25] and [26] carry published errata or corrections on their records (no claim of this paper leans on them). [31] record not found.

### Incomplete or placeholder citations

None. Reference [41] is a pointer to the supplementary sections, which are present.

### Relevant work not cited

- Warren, B. E., "X-Ray Diffraction in Random Layer Lattices", Phys. Rev. 59, 693 (1941), doi:10.1103/PhysRev.59.693 [C-005]: the classical derivation of the asymmetric powder line shape from uncorrelated layers, which Eq. 4 reproduces for magnetic scattering; a reader would expect it to be cited.
- Mermin, N. D. & Wagner, H., "Absence of Ferromagnetism or Antiferromagnetism in One- or Two-Dimensional Isotropic Heisenberg Models", Phys. Rev. Lett. 17, 1133 (1966), doi:10.1103/PhysRevLett.17.1133 [C-006]: relevant to whether truly decoupled near-Heisenberg layers can order at finite temperature (P-47).
