# Phase 1: Checklist and reference triage

Part A was written in the main agent (no sub-agent tool was available in this run; see `07_verification.md`).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards (paths relative to `references/checklists/`):

- `physics/condensed-matter/exotic-ground-states.md` (CL-EXOTIC-GROUND-STATES): claim of a new ferromagnet.
- `physics/condensed-matter/phase-transitions.md` (CL-PHASE-TRANSITIONS): Curie temperature assigned; resistivity drop attributed to a transition.
- `physics/condensed-matter/magnetometry.md` (T-MAGNETOMETRY): SQUID M(B), Curie-Weiss fit, moment per Eu.
- `physics/condensed-matter/transport.md` (T-TRANSPORT): ρxx(T), Hall, AHE, carrier density.
- `physics/condensed-matter/photoelectron-spectroscopy.md` (T-PHOTOELECTRON-SPECTROSCOPY): XPS valence and depth profiling.
- `physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): PLD films, thickness, stoichiometry, strain, substrate contributions.
- `physics/condensed-matter/xrd.md` (T-XRD): phase, lattice parameters, epitaxy, target Rietveld.
- `physics/condensed-matter/topological-semimetals.md` (CL-TOPOLOGICAL-SEMIMETALS): AHE regime assigned to intrinsic Berry curvature; "band-crossing-induced" THE.
- `physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one film per condition; different films for magnetisation and transport.
- `physics/methods/model-fitting.md` (T-MODEL-FITTING): Curie-Weiss fit; linear OHE subtraction; R_AHE-M fit.

Considered and not selected: `scanning-probe-microscopy.md` (AFM is used only for RMS roughness; covered by the thin-film card), `quantum-transport.md` (weak localisation is a passing attribution, no WL analysis), `composition-analysis.md` (no composition technique was used; the absence of a composition measurement is covered by thin-film-growth item 4), `crystal-growth.md` (the bulk target is only a source; covered by XRD items), `cryogenics-thermometry.md` (lowest temperature 2 K; no claim rests on thermometry below 4 K beyond the drop at 3.5 K, handled under transport/phase-transition items).

Techniques used with no card: RHEED oscillations (covered by thin-film-growth item 3). No ad hoc items were needed.

### Items

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | All figures; no data statement |
| P-2 | Is the analysis (OHE subtraction, Curie-Weiss fit, XPS processing) described well enough to repeat? | C-AVAILABILITY 2 | pp. 7-8, Fig. 3 |
| P-3 | Does each reported quantity (Tc, Ms, lattice constants, n, σAHE, FWHM) carry an uncertainty? | C-UNCERTAINTY 1-2 | Throughout |
| P-4 | Is thickness (which enters M per Eu, ρ, σAHE) calibrated and its uncertainty propagated? | C-UNCERTAINTY 3 | Fig. S7, Fig. 4(c) |
| P-5 | For each headline interpretation, is there a control in which the effect should be absent? | C-CONTROLS 1 | Insulating film (Fig. S6), STO conduction |
| P-6 | Are ordinary alternatives tested by measurement (substrate magnetism, sputter reduction, OHE subtraction artefacts)? | C-CONTROLS 3 | Fig. 2 inset, Fig. 3, Fig. 4(a,b) |
| P-7 | Are all processing steps described (background subtraction for SQUID, OHE subtraction, XPS referencing)? | C-PROCESSING 1 | Fig. 3, Fig. 4 |
| P-8 | Are raw Hall data shown alongside the processed R_AHE? | C-PROCESSING 2 | Fig. 4(a,b) |
| P-9 | Do the AHE features survive changes to the high-field fitting range? | C-PROCESSING 3 | Fig. 4(a,b), Fig. S8, Fig. S9 |
| P-10 | Does more than one independent kind of measurement support ferromagnetism and the valence claims? | C-EVIDENCE 2 | Abstract s2-s3 |
| P-11 | Does each concluding statement correspond to a result stated no more strongly? | C-EVIDENCE 3 | Abstract, summary |
| P-12 | Are any values beyond established limits (e.g. 7.9 μB/Eu > 7 μB) acknowledged and explained? | C-EVIDENCE 4 | p. 8 |
| P-13 | Does each quantity have the same value wherever it appears (thicknesses, phase names, sample identities)? | C-CONSISTENCY 1 | Text vs Figs. S1-S3, S7 |
| P-14 | Can derived numbers (mismatch, σxx, σAHE, n) be recomputed from the values given? | C-CONSISTENCY 2 | pp. 4, 8-9 |
| P-15 | Do figures show what the text says (RSM strain state, Fig. S8 linearity, Fig. 4f regime)? | C-CONSISTENCY 3 | Figs. 1(d), 4(f), S8 |
| P-16 | Are panels presented as separate measurements actually distinct? | C-CONSISTENCY 4 | Fig. 4(e) vs S9 (stated as identical) |
| P-17 | How many independent samples underlie each result? | C-STATISTICS 1; T-REPRODUCIBILITY 1-2 | Single films per condition |
| P-18 | Is the scatter consistent with the measurement? | C-STATISTICS 4 | Figs. S7, S8 |
| P-19 | Is the ferromagnetic order shown to be static and long-range (remanence, hysteresis, M(T) kink, thermodynamic anomaly), not only a positive Weiss temperature? | CL-EXOTIC-GROUND-STATES 1; CL-PHASE-TRANSITIONS 1, 3 | Fig. 4(c,d) |
| P-20 | Does the magnetic signal belong to the main phase (secondary phases such as EuO or Eu-rich phases excluded)? | CL-EXOTIC-GROUND-STATES 2 | Fig. S3 |
| P-21 | Is the resistivity drop a sharp transition belonging to the film, and is its width or absence in other films explained? | CL-PHASE-TRANSITIONS 2, 7 | Fig. 2 inset, Fig. S5 |
| P-22 | How was the moment converted to μB/Eu, and with what uncertainty? | T-MAGNETOMETRY 5 | p. 8, Fig. S7 |
| P-23 | How were substrate and holder backgrounds removed, and how large is the film signal relative to them? | T-MAGNETOMETRY 2, 4 | Fig. 4(c,d) |
| P-24 | For the Curie-Weiss fit: range, field, protocol, and is the extracted quantity a Weiss temperature or Tc? | T-MAGNETOMETRY 7; T-MODEL-FITTING 1, 4 | Fig. 4(d) |
| P-25 | Contact geometry and conversion to resistivity stated? | T-TRANSPORT 1-2 | Fig. 2 |
| P-26 | How was the Hall voltage separated from offsets (antisymmetrisation), and is raw Ryx shown? | T-TRANSPORT 3 | Fig. 4(a,b) |
| P-27 | Single-band model for carrier density justified? | T-TRANSPORT 4 | p. 9 (n values) |
| P-28 | XPS: charging, energy referencing, peak fitting with constrained doublets, assignment basis? | T-PHOTOELECTRON 1-4 | Fig. 3, Fig. S6(b) |
| P-29 | XPS depth profile: shown not to be an artefact of ion sputtering? | T-PHOTOELECTRON 6 | Fig. 3(b) |
| P-30 | Growth conditions complete enough to repeat? | T-THIN-FILM-GROWTH 1 | p. 3 |
| P-31 | Film thickness measured on the films whose properties are reported, and by which method? | T-THIN-FILM-GROWTH 2 | Fig. S7 |
| P-32 | Was film composition (Eu:Ta, O) measured, given a multiphase target? | T-THIN-FILM-GROWTH 4 | Fig. S1, whole paper |
| P-33 | Strain state: in-plane and out-of-plane parameters consistent with the RSMs? | T-THIN-FILM-GROWTH 5; T-XRD 4 | Fig. 1(d,e), p. 4 |
| P-34 | Substrate contributions to transport and magnetism excluded (reduced STO, magnetic GdScO3)? | T-THIN-FILM-GROWTH 7 | Fig. 2, Fig. 2 inset |
| P-35 | Every XRD peak assigned; detection limit for impurity phases stated? | T-XRD 1-2 | Fig. S3 |
| P-36 | Is the cubic structure supported by more than a symmetric scan and one asymmetric reflection (e.g. half-order peaks)? | T-XRD 8 | Abstract s1, Fig. 1 |
| P-37 | Target Rietveld: fit quality and phase fractions shown? | T-XRD 6-7 | Fig. S1 |
| P-38 | AHE mechanism: is intrinsic vs extrinsic distinguished by σAHE-σxx scaling with enough data, and compared to a calculated value? | CL-TOPOLOGICAL-SEMIMETALS 5 | Fig. 4(f) |
| P-39 | Are characterisation data taken on the samples that show the effect (XRD/AFM on 25 nm GSO, transport on 58 nm GSO, M on STO)? | T-REPRODUCIBILITY 3 | Figs. 1, 2, 4 |
| P-40 | Comparison with other labs' AHE values: conditions and uncertainties considered? | T-REPRODUCIBILITY 6 | Fig. 4(e,f) |
| P-41 | Is the R_AHE-M linear fit's intercept and functional form justified? | T-MODEL-FITTING 4-5 | Fig. S8 |

Dropped items: CL-EXOTIC-GROUND-STATES 3, 5-8 (no spin liquid, ferroelectric, density-wave or nematic claim); CL-PHASE-TRANSITIONS 4-6 (no claim about transition order, exponents or quantum criticality); T-PHOTOELECTRON 5, 8 (no quantification, no UPS); T-THIN-FILM-GROWTH 6, 8 (no interface-width claim, no ALD); T-XRD 3, 5 (no intensity-ratio or size-strain claim); CL-TOPOLOGICAL-SEMIMETALS 1-4, 6-7 (no band-structure, spectroscopy, negative MR, Berry phase or nonlinear Hall claim); T-TRANSPORT 5-6 and T-MODEL-FITTING 2-3, 6-8 folded into P-7/P-9 or not applicable; T-REPRODUCIBILITY 4-5, 7 (preparation details covered by P-30; no ageing claim; no round robin).

## Part B: Reference triage

Record checks: `scripts/verify_citations.py` run on all 19 references with DOIs found by Crossref bibliographic search (`work/…/cit/refs.json`, outside the repository). Result: 19 matches; one notice found: ref. [15] carries an erratum (doi:10.1038/nature04773).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [2] C. Liu et al., Science 371, 716 (2021), doi:10.1126/science.aba5511 | Sole support for the statement that "high-temperature superconductivity" was discovered in a Ta B-site perovskite | p. 2 para 1 | matches | none | medium (background statement, but a checkable citation claim; on reading list) |
| [11] K. S. Takahashi et al., Sci. Adv. 4, eaar7880 (2018), doi:10.1126/sciadv.aar7880 | Comparison/benchmark: EuTiO3 AHE, THE values in Fig. 4(e,f); band-crossing THE | pp. 2, 8-9, Fig. 4 | matches | none | medium |
| [12] H. Takatsu et al., J. Cryst. Growth 593, 126752 (2022), doi:10.1016/j.jcrysgro.2022.126752 | Sole support for PLD-induced oxygen deficiency and metallicity in EuVO3, used to explain Ta reduction | pp. 2, 7 | matches | none | medium |
| [13] T. Maruyama et al., APL 113, 032401 (2018), doi:10.1063/1.5034037 | Source of a number (EuNbO3 Tc = 6 K), precedent for PLD-stabilised Nb4+ and no hysteresis | pp. 2, 8 | matches | none | medium |
| [14] Y. Kozuka et al., Chem. Mater. 24, 3746 (2012), doi:10.1021/cm302231k | Source of numbers (EuMoO3 Tc = 5 K), precedent for ρ drop at Tc, no hysteresis, AHE comparison | pp. 2, 5, 8-9, Fig. 4 | matches | none | high (main outside support for interpreting the ρ drop at Tc, a headline claim) |
| [16] S. Mallik et al., Nat. Commun. 13, 4625 (2022), doi:10.1038/s41467-022-32242-y | Sole support for Ta2+ at Al/KTaO3 interfaces from oxygen-vacancy clusters, used to justify the Ta2+ assignment | p. 7 | matches | none | high (sole outside support for part of headline claim H4) |
| [17] N. Nagaosa et al., RMP 82, 1539 (2010), doi:10.1103/RevModPhys.82.1539 | Theoretical basis: R_AHE ∝ M; AHE scaling regimes and their σxx boundaries | pp. 8-9 | matches | none | high (theoretical basis of the AHE regime argument) |
| [18] T. C. Fujita et al., PRB 87, 205402 (2013), doi:10.1103/PhysRevB.87.205402 | Comparison: EuMoO3/SrTiO3 superlattice AHE | p. 9, Fig. 4(f), S9 | matches | none | low |
| [19] T. Yamasaki et al., APL 98, 082116 (2011), doi:10.1063/1.3557050 | Background: hump in EuO AHE | p. 9 | matches | none | low |
| [15] A. Ohtomo, H. Y. Hwang, Nature 427, 423 (2004), doi:10.1038/nature02308 | Comparison: STO-interface conduction similar to EuTaO3/STO | p. 4 | matches | erratum doi:10.1038/nature04773 (no claim of this paper leans on the corrected content; noted) | low |

Background, low priority, all records match: [1], [3], [4], [5], [6], [7], [8], [9], [10]. No mismatch, missing record or retraction among them. (Ref. [9] Takei et al. concerns Ba3−xRxTa5O15; it is cited for rare-earth localized spins in oxides.)

### Incomplete or placeholder citations

None in the main text. The supplementary captions cite [11], [14], [18] by the main-text numbering; no orphan citations. Note the text-vs-figure naming of the target secondary phase ("EuTa3O7" vs "Eu3TaO7"), recorded as Q-2 in `00_extraction.md`.

### Relevant work not cited

- J. R. Guarín et al., "High-Temperature Synthesis of Ferromagnetic Eu3Ta3(O,N)9 with a Triple Perovskite Structure", Inorg. Chem. 62, 17362 (2023), doi:10.1021/acs.inorgchem.3c02691. Reports Eu2+-containing Ta perovskite oxynitrides (cubic EuTaO2.37N0.63, a = 4.020 Å) that order ferromagnetically at about 7 K. A reader would expect it in a paper that says 5d Eu2+ counterparts "have rarely been realized" and that compares lattice constants. (Abstract read via OpenAlex in this run.)
- L. R. Thoutam et al., "Hysteretic Magnetoresistance in a Non-Magnetic SrSnO3 Film via Thermal Coupling to Dynamic Substrate Behavior", arXiv:2107.04965 (Nano Lett. 2021, doi:10.1021/acs.nanolett.1c03653). Shows that GdScO3 substrates, which order antiferromagnetically near 2.6 K and are magnetocaloric, can produce low-temperature transport anomalies in non-magnetic films. Relevant to the resistivity drop near 3 K seen only for the film on GdScO3. (Full text read in this run.)
- I. Perez et al., "Effect of Ion Bombardment on the Chemical Properties of Crystalline Tantalum Pentoxide Films", Vacuum 165, 274 (2019), arXiv:1804.02067. Shows that Ar+ bombardment of Ta2O5 alone produces Ta1+-Ta4+ suboxide components in Ta 4f XPS. Relevant to the Ta depth profile. (Full text read in this run.)
