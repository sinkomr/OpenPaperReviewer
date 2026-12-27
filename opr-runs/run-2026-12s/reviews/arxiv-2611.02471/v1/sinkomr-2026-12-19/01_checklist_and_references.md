# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: dual-gated low-temperature magnetotransport (Rxx, Rxy in n-D and n-B maps); Brown-Zak (BZ) oscillation analysis for twist angle; k·p/SWMcC continuum modelling with an electrostatic model and 1/DoS, Hall and hybridization maps; twist-angle-disorder estimate from BZ peak positions; CVD growth with nano-ARPES; tear-and-stack and dry-transfer assembly. Ad hoc items were written for the first four, which carry the headline. The CVD growth and the ARPES (ED3a) carry no headline number and got no ad hoc items; C-CONTROLS and C-EVIDENCE cover them. Core items marked "dropped" do not apply.

### Core cards (all seven apply; C-PROCESSING applies because maps, fans and ED2d are processed)

| Item | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available and where? | C-AVAILABILITY 1 | p. 8 |
| P-2 | Is the analysis described precisely enough to repeat (θ extraction, theory inputs, guide-line placement)? | C-AVAILABILITY 2 | pp. 5-8, SI |
| P-3 | Does each headline quantity (θ, Δθ, γ̃, D of resonance, hybridization) carry an uncertainty and its origin? | C-UNCERTAINTY 1 | Figs. 1-4, Eq. 1 |
| P-4 | Are uncertainties carried into derived quantities (θ from B, γ̃ from SWMcC inputs)? | C-UNCERTAINTY 2 | Eq. 1, Figs. 1c,f, 4 |
| P-5 | Are calibrations described (D/ε0 scale, n from gate capacitance, gate dielectric thicknesses)? | C-UNCERTAINTY 3 | Figs. 1-3 |
| P-6 | Is there a control in which the claimed effect should be absent (e.g. decoupled or direct-contact stack; spacer-free pair)? | C-CONTROLS 1 | Figs. 1-3 |
| P-7 | Protection against expectation: selection of devices, how dashed guide lines were set, parameters fixed before comparison | C-CONTROLS 2 | Fig. 2, ED1 |
| P-8 | Is each ordinary alternative to each headline interpretation tested by a measurement? | C-CONTROLS 3 | all interpretation claims |
| P-9 | Is every processing step described (background subtraction, scaling, derivative maps, colour scales)? | C-PROCESSING 1 | ED2d,e, Fig. 3 |
| P-10 | Is unprocessed data shown beside the processed version for key results? | C-PROCESSING 2 | ED2d (300 K) |
| P-11 | Do the features survive reasonable processing changes? | C-PROCESSING 3 | ED2d,e |
| P-12 | Is the evidence for tier-3 claims stronger than for routine ones (relaxation, scalability)? | C-EVIDENCE 1 | H4, H7 |
| P-13 | Does each headline claim rest on more than one independent measurement? | C-EVIDENCE 2 | H1-H8 |
| P-14 | Is each statement in the abstract and conclusions traceable to a specific result at the same strength? | C-EVIDENCE 3 | Abstract, p. 8 |
| P-15 | Do any values lie beyond established limits? | C-EVIDENCE 4 | γ̃, Δθ, T-dependence |
| P-16 | Same samples and same values in abstract, text, captions, figures? | C-CONSISTENCY 1 | twist angles, D labels |
| P-17 | Can quoted numbers be recomputed (θ from B, moiré periods, 25×, 0.04°)? | C-CONSISTENCY 2 | pp. 1, 5, 8 |
| P-18 | Do figures show what the text says, with labelled axes and units? | C-CONSISTENCY 3 | Figs. 1-4 |
| P-19 | Are separate measurements really separate (same sample, different panels)? | C-CONSISTENCY 4 | Figs. 1c/ED1c, 2a/ED1d, 4 |
| P-20 | Number of independent samples per result and what a sample is | C-STATISTICS 1 | six Hall bars |
| P-21 | Effect sizes with uncertainties rather than thresholds | C-STATISTICS 2 | Figs. 3, 4 |
| P-22 | Analysis choices disclosed: which devices and regions shown, how | C-STATISTICS 3 | all |
| P-23 | Scatter consistent with the measurement; calculated curves marked | C-STATISTICS 4 | Fig. 4b,c; Fig. 2 |

### Ad hoc items

| Item | Question | Technique | Benchmark | Applies to |
|---|---|---|---|---|
| P-24 | Does the BZ-derived moiré cell area agree with an independent measurement of it (e.g. the density of the second-generation Dirac points, n0 = 4/S), and is heterostrain excluded as the origin of the cell size? | BZ analysis | C-001 (Krishna Kumar et al., Science 357, 181, 2017: S3 gives n0 = 4/S) | p. 2-3, Figs. 1, ED1-3 |
| P-25 | Is the twist-angle variation compared with other devices on a like-for-like measure (same statistic, same length scale, absolute and relative)? | Twist-angle disorder | C-002 (Uri et al.), C-003 (Kazmierczak et al.) | p. 7-8, Fig. 4 |
| P-26 | Is the effective interlayer coupling derived from tabulated SWMcC inputs that can be checked, with the sensitivity to the poorly known γ3, γ4, γ2, γ5? | k·p modelling | C-004 (Garcia-Ruiz et al.), C-006 (Bistritzer and MacDonald) | Eq. 1, p. 5 |
| P-27 | Is the model compared with the data by a quantitative measure with a stated number of fitted parameters (ridge positions, widths, D of resonance)? | Model comparison | none needed: logic; C-004 for the parameter set | Fig. 2, ED1, ED4 |
| P-28 | Is suppression of lattice relaxation tested by a structural probe or a calculation of the stacked trilayer, and not inferred from the absence of relaxation in the model? | Relaxation claim | C-005 (Al Ezzi et al.), C-003 | p. 7 |
| P-29 | Is the hybridization h that is "tuned" connected to any measured quantity other than the visibility of BZ oscillations? | Hybridization claim | none needed: logic | Figs. 2f, 3 |

Items from the user: none (standard review). No core item was dropped.

## Part B: Reference triage

Record check: the 50 references have no identifiers in the paper. A Crossref bibliographic query found a record for each; `verify_citations.py` compared first author, year and title with the reference as printed and reported 50 matches. Two differences of form: [4] is printed as 2010, the record carries 2009 (online) and 2010 (print volume 6, 109); [32] is printed as 2017, record 2016 online. No mismatch of consequence. Notice: [1] (Andrei and MacDonald) carries a correction notice (doi:10.1038/s41563-020-00917-w); the paper uses it as background only. No other notices.

### References that carry a claim

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [42] Garcia-Ruiz et al. | Theoretical basis of the model; source of SWMcC parametrization and of the twisted-interface Hamiltonian | p. 4-5 | matches | none | high |
| [5] Bistritzer, MacDonald | Basis of "25 times smaller" coupling and of the magic-angle scaling | p. 5 | matches | none | high |
| [43] Al Ezzi et al. | Sole outside support for "atomic relaxation is strongly suppressed at large twist angles" | p. 7 | matches | none | high |
| [10] Uri et al.; [45] Kazmierczak et al. | Comparison benchmark for twist-angle disorder in directly contacting TBG | p. 8 | matches | none | high |
| [39] Krishna Kumar et al. 2017 | Source of BZ oscillation method and of room-temperature persistence comparison | p. 2, 8 | matches | none | high |
| [40] Krishna Kumar et al. 2018 | BZ oscillations, visibility depends on flat magnetic Bloch bands | p. 6 | matches | none | medium |
| [35] Babich et al. 2025 | Behaviour of decoupled layers used as contrast and for Landau-level interpretation | p. 2-3, 4 | matches | none | medium |
| [44] Turkel et al. | MATTG atomic relaxation contrast | p. 7 | matches | none | medium |
| [30] Dresselhaus and Dresselhaus | Source of γ0 ... γ5 values and of next-layer hopping | p. 1, 5 | matches | none | medium |
| [25], [24] Mishchenko; Britnell | Momentum-conserving tunnelling comparison | p. 6 | matches | none | low |
| [36]-[38], [46]-[48] | CVD growth with 0° or 30° layer alignments; small-angle growth unstable | p. 2, 8 | all match | none | low |
| [41] Yao et al. | Umklapp anticrossing at -1.5 eV in 30° bilayers | p. 2 | matches | none | low |
| [26], [27] | Hybridized excitons in MoSe2 with a spacer | p. 1 | match | none | low |

Background, low priority, all records match, no notices: [1]-[4], [6]-[9], [11]-[23], [28], [29], [31]-[34], [49], [50]. Only [1] carries a correction notice (see above).

### Incomplete citations, uncited work

- No placeholder or unresolved citations in the text. Every citation number in the text has an entry in the list.
- Work a reader would expect and that the paper does not cite, opened in this run (access in Appendix B):
  - Wang et al., arXiv:2609.36703 (posted 2026-09-29): twisted graphene layers separated by 1-4 layers of hBN, with moiré-related side peaks persisting across a four-layer hBN spacer and a displacement-field-dependent coupling. It bears on the paper's statement that "there has been neither direct experimental evidence" of moiré effects with a spacer (p. 1). Its twist angles (about 1.3°-1.45°) and spacer (hBN) differ from this paper's.
  - Fuller et al., arXiv:2610.08505 (posted 2026-10-06): theory of small-angle graphene with monolayer spacers, with miniband, hybridization and Brown-Zak analysis; it bears on "nor a detailed theoretical analysis" (p. 1). Two authors of the paper under review are authors of it.
  - Lin et al., Nano Lett. 20, 7572 (2020), arXiv:2205.10988: high-temperature BZ oscillations in twisted bilayer and trilayer graphene (oscillations "still visible at high T (T > 100 K)" in its Fig. S3). It bears on "has not been reported in other moiré systems" (p. 8) for temperatures below room temperature.

## Reading list for Phase 4

[42] (C-004), [43] (C-005), [10] (C-002), [45] (C-003), [39] (C-001), [5] (C-006), plus the three uncited works above (C-007, C-008, C-009).
