# Phase 1: Checklist and reference triage

No sub-agent tool was available in this run; card selection was done by the main agent (see `07_verification.md`).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/evidence.md`, `core/controls.md`, `core/statistics.md`, `core/uncertainty.md`, `core/processing.md`, `core/consistency.md`, `core/availability.md`.

Technique and claim cards whose `applies_when` matches:

| Card | Path | Why |
|---|---|---|
| CL-SUPERCONDUCTIVITY | `references/checklists/physics/condensed-matter/superconductivity.md` | Headline claim of bulk superconductivity from resistance, shielding, specific heat, Hc2 |
| T-MAGNETOMETRY | `references/checklists/physics/condensed-matter/magnetometry.md` | ZFC/FC shielding fractions, M(H), susceptibility |
| T-SPECIFIC-HEAT | `references/checklists/physics/condensed-matter/specific-heat.md` | Bulk nature and fSC from Cp |
| T-TRANSPORT | `references/checklists/physics/condensed-matter/transport.md` | R(T), contacts, Hc2 |
| T-CRYSTAL-GROWTH | `references/checklists/physics/condensed-matter/crystal-growth.md` | HPHT growth, phase purity, homogeneity |
| T-XRD | `references/checklists/physics/condensed-matter/xrd.md` | Phase identification, Rietveld, single-crystal refinement |
| T-COMPOSITION-ANALYSIS | `references/checklists/physics/condensed-matter/composition-analysis.md` | Oxygen content from TGA, EDX |
| T-ANALYTICAL-EM | `references/checklists/physics/condensed-matter/analytical-electron-microscopy.md` | EDX in SEM, BSE |
| CL-EXOTIC-GROUND-STATES | `references/checklists/physics/condensed-matter/exotic-ground-states.md` | Density-wave / charge-order interpretation of the 90 K anomaly |
| T-MODEL-FITTING | `references/checklists/physics/methods/model-fitting.md` | Phonon model, α-models, WHH/GL, power-law fits |
| T-REPRODUCIBILITY-ACROSS-SAMPLES | `references/checklists/physics/methods/reproducibility-across-samples.md` | Best vs typical crystal, batches, ampoules |

Techniques with no card: multi-anvil HPHT synthesis (T-CRYSTAL-GROWTH covers growth generally; T-HIGH-PRESSURE is about measurements in pressure cells and does not apply); topotactic CaH2 reduction (one ad hoc item below).

### Items

| # | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? (No tier-3 claim was identified; item kept to confirm tiers.) | C-EVIDENCE 1 | all headline claims |
| P-2 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | H4-H9 |
| P-3 | Does each conclusion in the abstract and conclusion correspond to a body result, stated no more strongly? | C-EVIDENCE 3 | abstract, Discussion |
| P-4 | Does any value lie beyond an established limit (e.g. Hc2 above Pauli limit), and is it accounted for? | C-EVIDENCE 4 | Hc2∥(0) ≈ 63 T |
| P-5 | Is there a control comparison where the effect should be absent (unreduced crystal, over-reduced crystal)? | C-CONTROLS 1 | Fig. 3c, 3e, SM8c, SM10e |
| P-6 | Is each ordinary alternative to the headline interpretations tested by a measurement? | C-CONTROLS 3 | SC phase identity, 90 K anomaly, 3D SC |
| P-7 | Is the number of independent samples stated, with the unit of replication? | C-STATISTICS 1 | shielding, transport, Cp |
| P-8 | Are analysis choices (which crystals shown, which criterion) disclosed? | C-STATISTICS 3 | "optimal" crystals, Fig. 3b |
| P-9 | Does each quantity carry an uncertainty, and how obtained? | C-UNCERTAINTY 1 | Tc, shielding, O content, γ |
| P-10 | Are uncertainties propagated into derived quantities (volume fraction from mass and density; O content from TGA)? | C-UNCERTAINTY 2 | fSC, O9.605 |
| P-11 | Is each processing step described (background subtraction of Ni and holder, phonon subtraction, normalisation)? | C-PROCESSING 1 | Fig. 3, SM10 |
| P-12 | Do the features survive reasonable changes to processing parameters? | C-PROCESSING 3 | fSC vs fit range (SM10h); Hc2 criteria |
| P-13 | Does each quantity have the same value everywhere (Tc, anomaly temperature, space group, lattice parameters)? | C-CONSISTENCY 1 | abstract vs text; Table 1 vs Fig. 2c vs SM5 |
| P-14 | Can derived numbers be recomputed (TGA O content, a sinβ, ξ, mass from dimensions)? | C-CONSISTENCY 2 | p. 2, 4, SM |
| P-15 | Does each figure show what the text says? | C-CONSISTENCY 3 | Fig. 3a, 4b |
| P-16 | Are data and code available? | C-AVAILABILITY 1-2 | whole paper |
| P-17 | Does resistance fall to zero within a stated resolution, with residual given in ohms and as a fraction? | CL-SUPERCONDUCTIVITY 1 | Fig. 4a-c, p. 5 |
| P-18 | Is ZFC shielding given as a volume fraction with stated volume, demagnetising correction, known field, and FC data interpreted with pinning in mind? | CL-SUPERCONDUCTIVITY 2; T-MAGNETOMETRY 5, 6 | Fig. 3b,c, SM8 |
| P-19 | Is there a thermodynamic signature at the resistive Tc, consistent in size with the claimed volume fraction? | CL-SUPERCONDUCTIVITY 3; T-SPECIFIC-HEAT 8 | Fig. 3d-f |
| P-20 | Which criterion defines each Tc, and do probes agree on the same sample? | CL-SUPERCONDUCTIVITY 4 | 18.7 K, 18 K, 17.2 K, 18.5 K |
| P-21 | Does the transition shift with field in every probe; are criteria stated; is resistive Hc2 compared with a thermodynamic probe? | CL-SUPERCONDUCTIVITY 5 | Fig. 4b-d, SM9 |
| P-22 | Is it shown that the claimed phase, not an impurity, carries the superconductivity? | CL-SUPERCONDUCTIVITY 6 | Ni metal, NiO, partly reduced phases |
| P-23 | Sample dimensions, orientation, mounting, and conversion from signal to moment? | T-MAGNETOMETRY 1 | Fig. 3 |
| P-24 | Holder and ferromagnetic-Ni background: size and removal? | T-MAGNETOMETRY 2, 3 | p. 4 "isolated and subtracted" |
| P-25 | How was moment normalised (mass of ~0.01 mg crystals, density), and with what uncertainty? | T-MAGNETOMETRY 5 | SM8 masses |
| P-26 | Specific-heat sample mass and its share of the signal? | T-SPECIFIC-HEAT 1 | Fig. 3d-f |
| P-27 | Addenda measured and subtracted under the same conditions? | T-SPECIFIC-HEAT 2 | Methods |
| P-28 | Lattice and Schottky background: how determined, over what range, and sensitivity of electronic terms? | T-SPECIFIC-HEAT 7; T-MODEL-FITTING 6 | SM10 |
| P-29 | Contacts: which carried current and voltage; are they ohmic; excitation level? | T-TRANSPORT 1, 6 | Methods; Fig. 4 |
| P-30 | Conversion to resistivity and geometry factor? | T-TRANSPORT 2 | Fig. 1h,j (ρ), Fig. 4 (R only) |
| P-31 | Growth route and conditions fully reported? | T-CRYSTAL-GROWTH 1 | Methods |
| P-32 | Competing phases along the growth path checked for? | T-CRYSTAL-GROWTH 3 | SM5, La4Ni3O10 |
| P-33 | Measured composition (including oxygen) vs nominal, by a suitably accurate method? | T-CRYSTAL-GROWTH 5; T-COMPOSITION-ANALYSIS 1, 5 | EDX, TGA |
| P-34 | Homogeneity within a crystal and within a batch? | T-CRYSTAL-GROWTH 6 | BSE, EDX 20 points |
| P-35 | Single grain without twins or intergrowths, for anisotropy claims? | T-CRYSTAL-GROWTH 7 | Hc2 anisotropy; monoclinic to tetragonal |
| P-36 | Which specimen each measurement was made on, and whether checks were on that specimen? | T-CRYSTAL-GROWTH 8 | Fig. 3, 4; "most samples" XRD-checked |
| P-37 | How much secondary phase could be present undetected in PXRD? | T-XRD 2 | "phase-pure", "free of residual higher-oxygen impurities" |
| P-38 | Structure refinement: quality of fit and plausibility of model shown? | T-XRD 6 | Table 1 |
| P-39 | EDX quantification method, standards and uncertainty; light-element (O) capability? | T-ANALYTICAL-EM 3; T-COMPOSITION-ANALYSIS 5 | La5.0(3)Ni3.9(6)O9.5(17) |
| P-40 | For the claimed density-wave/charge order: static, long-range, bulk modulation shown, distinct from structural distortion? | CL-EXOTIC-GROUND-STATES 7 | ~90 K anomaly |
| P-41 | Does the order belong to the main phase and most of the sample? | CL-EXOTIC-GROUND-STATES 2 | ~90 K anomaly vs non-SC fraction |
| P-42 | Is the model and number of components justified; is the preferred model chosen by a stated criterion? | T-MODEL-FITTING 1, 5 | two-component vs two-gap Cp |
| P-43 | Are residuals shown and fit quality judged beyond one number? | T-MODEL-FITTING 4 | SM10c,g |
| P-44 | Yield; best vs typical specimen; how many measured and how many showed the effect? | T-REPRODUCIBILITY 1 | "above 60 %" from best crystals |
| P-45 | Independent preparations vs pieces of one? | T-REPRODUCIBILITY 2 | ampoules, growth batches |
| P-46 | Ageing, air exposure and sample history? | T-REPRODUCIBILITY 5 | "air sensitivity", "surface decomposition in air" |
| P-47 | When comparing Tc with thin films and other bulk reports, are differences in conditions and uncertainties considered? | T-REPRODUCIBILITY 6 | Fig. 4f, "raised Tc ... better crystallinity" |
| P-48 | Is incorporation of hydrogen during CaH2 reduction excluded or assessed, since topotactic hydride reduction of nickelates can incorporate H? | ad hoc; benchmark: Si, L. et al., Phys. Rev. Lett. 124, 166402 (2020), doi:10.1103/PhysRevLett.124.166402 (to be verified in Phase 7) | Reduction section; TGA |

Dropped card items that plainly do not apply: CL-SUPERCONDUCTIVITY none dropped; T-TRANSPORT 3-5 (no Hall data; 5 partly relevant but subsumed by P-29); T-CRYSTAL-GROWTH 2 and 4 (sol-gel precursor, no flux; Pt capsule reaction partly relevant but not claimed); T-SPECIFIC-HEAT 3-6 (no sharp first-order transition, no ac or DSC); T-XRD 3, 4, 5, 7, 8 (no claim rests on relative intensities, small shifts, broadening, quantitative fractions other than SM5, or films); T-COMPOSITION-ANALYSIS 2-4, 6-7 (no ICP/SIMS/EPMA); T-ANALYTICAL-EM 1, 2, 4-8 (SEM-EDX only, no maps, no EELS); CL-EXOTIC-GROUND-STATES 1, 3-6, 8; T-MODEL-FITTING 2, 3, 7, 8 (kept implicitly in P-42/43); T-MAGNETOMETRY 4, 7; T-REPRODUCIBILITY 3, 4, 7; C-CONTROLS 2; C-STATISTICS 2, 4; C-UNCERTAINTY 3; C-PROCESSING 2; C-CONSISTENCY 4.

## Part B: Reference triage

Record check: `scripts/verify_citations.py` was run on all 44 references (every one has a DOI or arXiv id). All 44 returned "matches" (first author, year, and title or by-hand title comparison where the record title carried markup). One notice: Ref. 39 (Liu et al., Nat. Mater. 24, 1221 (2025)) carries a correction, doi:10.1038/s41563-025-02394-5.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 15 Shi et al., arXiv:2610.20249 (bulk La6Ni5O12) | Comparison/benchmark; prior bulk n = 5 synthesis and ambient-pressure SC; bears on novelty claims and Fig. 4f | p. 2 (n = 5 obtained in bulk), p. 2 Synthesis, p. 4, p. 5-6, Fig. 4f, Discussion, Methods | matches | none | high |
| 17 Pan et al., Science 392, 1390 (2026) | Comparison; SC "signatures extending from n = 4 to n = 8" in films; thin-film dome in Fig. 4f; "raised Tc compared to thin films" | p. 1, p. 5, Fig. 4f | matches | none | high |
| 32 Ahn et al., arXiv:2609.19686 (bulk (La,Pr)4Ni3O8) | Comparison; bulk ambient-pressure SC in n = 3; bears on opening novelty sentence and platform claim | p. 5, Fig. 4f, Discussion | matches | none | high |
| 16 Pan et al., Nat. Mater. 21, 160 (2022) | Sole support for "superconductivity has been reported at n = 5" in films | p. 1 | matches | none | medium |
| 25 Poltavets et al., JACS 128, 9050 (2006) | Source of n = 2 c-axis values in Fig. 2c | Fig. 2c, p. 3 | matches | none | medium |
| 26 Poltavets et al., Inorg. Chem. 46, 10887 (2007) | Source of n = 3 c-axis values in Fig. 2c | Fig. 2c, p. 3 | matches | none | medium |
| 39 Liu et al., Nat. Mater. 24, 1221 (2025) | Comparison: thin-film anisotropy diverging at Tc | SM p. 14 | matches | correction doi:10.1038/s41563-025-02394-5 | medium |
| 40, 41 | Comparison: thin-film Hc2 anisotropy | SM p. 14 | matches | none | medium |
| 38 WHH | Basis of Hc2 fitting method | SM p. 11 | matches | none | medium |
| 34, 35 Clogston, Chandrasekhar | Basis of Pauli limit value | p. 5 | matches | none | low (textbook) |
| 42-44 Padamsee; Bouquet ×2 | Basis of α-model and two-gap analysis | SM p. 17 | matches | none | medium |
| 18, 29 | Thin-film IL dome for Fig. 4f | p. 1, Fig. 4f | matches | none | low |
| 30, 31 | DΓA theoretical domes in Fig. 4f | p. 5, Fig. 4f | matches | none | low |
| 20 Li et al., Commun. Mater. 1, 16 (2020) | Background: bulk Nd1-xSrxNiO2 not SC | p. 1 | matches | none | low |
| 21, 22, 23, 28 (authors' earlier crystal work) | Background on reduction of perovskite crystals and NiO/Ni impurities | p. 1, 3 | matches | none | low |
| 24 Xu et al. | Background: Sr-doped bilayer at 3 and 20 GPa | p. 2 | matches | none | low |
| 27 Reiss et al., arXiv:2606.27040 | Background on n = 1-3, ∞ transitions; stacking faults | p. 2-3 | matches | none | low |
| 33 Chen et al. | Background: stripe order in reduced trilayer | p. 5 | matches | none | low |

Background, low priority, records all match: Refs. 1-14, 19, 36, 37.

### Incomplete or placeholder citations

- None of the form "[ref]". The text cites "Supplementary Information" and "Supplemental Material" interchangeably; Supplementary figure numbering starts at SM5 (Q-21).
- Ref. 13 gives the DOI field as a full URL ("https://doi.org/10.1016/..."); cosmetic.
- Ref. 15 and others are arXiv preprints, not peer-reviewed.

### Relevant work not cited

- A demagnetisation reference for converting shielding to volume fraction in finite prisms, e.g. Prozorov, R. & Kogan, V. G., "Effective demagnetizing factors of diamagnetic samples of various shapes", Phys. Rev. Applied 10, 014030 (2018), doi:10.1103/PhysRevApplied.10.014030. A reader would expect it because the shielding fraction is quoted without a demagnetisation correction for crystals whose aspect ratio is near 1-2. To be verified in Phase 7.
- Hydrogen incorporation in CaH2-reduced nickelates: Si, L. et al., Phys. Rev. Lett. 124, 166402 (2020), doi:10.1103/PhysRevLett.124.166402 (benchmark for P-48). To be verified in Phase 7.
- For the dimensionality argument from Hc2(T) in layered bulk superconductors, the Lawrence-Doniach / Klemm-Luther-Beasley treatment: Klemm, R. A., Luther, A. & Beasley, M. R., "Theory of the upper critical field in layered superconductors", Phys. Rev. B 12, 877 (1975), doi:10.1103/PhysRevB.12.877. A reader would expect it because near Tc a layered bulk superconductor shows 3D (linear) Hc2∥ whatever its anisotropy, which bears on what the power-law exponent can show. To be verified in Phase 7.
