# Phase 1: Checklist and reference triage

Run note: this run had no tool for spawning sub-agents, so Part A was written by the main agent (see 07_verification.md).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): every headline number is a fitted parameter (alpha, alpha_R, R0, w_i).
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): four crystals, one measured three times; comparisons across samples, batches and laboratories.
- `references/checklists/physics/quantum-information/circuit-qed.md` (T-CIRCUIT-QED): the measurement is a 3D microwave resonator; quality factors, input power and TLS loss attribution are discussed (App. B.2).
- `references/checklists/physics/quantum-information/majorana-modes.md` (CL-MAJORANA-MODES): the paper interprets its data in terms of topological superconductivity and Majorana surface fluid.
- `references/checklists/physics/methods/vacuum-surfaces.md` (T-VACUUM-SURFACES): the title attributes the residual loss to surface states; surface preparation (air exposure, acetone, N-grease) bears on surface loss.

Cards considered and not selected: CL-SUPERCONDUCTIVITY (the paper does not claim superconductivity or a new Tc; Tc values are background), T-CRYSTAL-GROWTH (growth is by cited methods; no phase-purity claim), T-OPTICAL-SPECTROSCOPY (optical/THz; microwave cavity perturbation is not covered), CL-TOPOLOGICAL-SEMIMETALS (normal-state Weyl semimetals, not Weyl superconductors).

Technique without a card: microwave cavity-perturbation surface impedance and penetration-depth power-law analysis. Ad hoc items AH-1 to AH-3 below.

### Items

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where and in what form? | C-AVAILABILITY 1 | Sec. VI ("openly available", no location) |
| P-2 | Is the analysis code available or described well enough to rewrite (Eq. A1 fits, power-law fits, contouring)? | C-AVAILABILITY 2 | App. A.2, Sec. II |
| P-3 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | Table I vs text (alpha "near 2"); Fig. 3 caption "d-wave" vs text "line-nodal" |
| P-4 | Can derived numbers be recomputed from given values? | C-CONSISTENCY 2 | R0^line-nodal = 8.4 mOhm, 2.1 Ohm ps^2; sample-28 aggregate means |
| P-5 | Does each figure show what the text says, with readable axes and labels? | C-CONSISTENCY 3 | Figs. 2, 3 (arc, "no systematic dependence") |
| P-6 | Do separate measurements show different data? | C-CONSISTENCY 4 | Runs 28a, 28b, 28c |
| P-7 | Is there a comparison in which the claimed effect should be absent, and is it absent there? | C-CONTROLS 1 | Normal-state loss map (Fig. 5) as control for the arc; empty-cavity run (Fig. 7d) |
| P-8 | Were steps taken against expectation (pre-fixed analysis, blinding)? | C-CONTROLS 2 | Hand-drawn arc in Fig. 3 |
| P-9 | Is every ordinary alternative for each headline interpretation tested by measurement? | C-CONTROLS 3 | Isotropy (composite mixing, scattering, nonlocality); residual loss (extrinsic surface loss, run-to-run variation, TLS) |
| P-10 | Is tier-3 evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Title "surface state residual loss"; Weyl SC |
| P-11 | Does more than one independent kind of measurement support each headline? | C-EVIDENCE 2 | All headlines rest on one cavity technique |
| P-12 | Does each conclusion match a specific result, stated no more strongly? | C-EVIDENCE 3 | Title vs Discussion; "more consistent with topological Weyl" |
| P-13 | Does any value lie beyond established limits? | C-EVIDENCE 4 | R0 vs universal line-node value |
| P-14 | Is each processing step described well enough to repeat? | C-PROCESSING 1 | Background subtraction, G and X0, w_i fits, power-law fit ranges, contour interpolation |
| P-15 | Is unprocessed data shown for headline results? | C-PROCESSING 2 | Only Fig. 1 (one mode) and Fig. 7 raw S21 |
| P-16 | Do the features survive reasonable changes to processing (fit range, resistivity tensor choice)? | C-PROCESSING 3 | w_i depend on rho_c from another batch; fit range for alpha |
| P-17 | Is the number of independent samples stated, and the unit of replication? | C-STATISTICS 1 | Modes vs crystals vs runs; modes per run not given |
| P-18 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | "isotropic", "systematic anisotropy" asserted visually |
| P-19 | Are analysis choices disclosed (exclusions, representative data)? | C-STATISTICS 3 | Which modes fitted; outliers |
| P-20 | Is the scatter what the measurement should give? | C-STATISTICS 4 | Mode-to-mode scatter of alpha vs fit error bars |
| P-21 | Does each quantity carry an uncertainty and its method? | C-UNCERTAINTY 1 | R0 has no uncertainty; "3% degradation of fit quality" |
| P-22 | Are uncertainties propagated (including model assumptions such as w_i)? | C-UNCERTAINTY 2 | w_i uncertainty into alpha and R0 maps |
| P-23 | Is calibration described (G, X0, background)? | C-UNCERTAINTY 3 | App. A.2 |
| P-24 | Is the model form justified and are parameters resolvable (three-parameter power law over T < Tc/3)? | T-MODEL-FITTING 1 | Eq. 1, Eq. 2 |
| P-25 | Are correlated parameters (lambda0, eta, alpha; R0, eta_R, alpha_R) addressed? | T-MODEL-FITTING 2 | Eq. 1, 2 |
| P-26 | Are residuals shown? | T-MODEL-FITTING 4 | None shown |
| P-27 | Which parameters were fixed or bounded (R0 = 0.00 values)? | T-MODEL-FITTING 6 | Table I |
| P-28 | How were fitted uncertainties obtained? | T-MODEL-FITTING 7 | "3% degradation of the fit quality" |
| P-29 | How many samples showed the effect; best vs typical? | T-REPRODUCIBILITY 1 | Arc from how many modes/samples |
| P-30 | Are replicates independent preparations or re-measurements of one crystal? | T-REPRODUCIBILITY 2 | 28a/b/c are one crystal |
| P-31 | Is between-sample spread related to measured sample properties? | T-REPRODUCIBILITY 3 | 23B alpha_R 3.39; 28c R0 floor |
| P-32 | Are preparation and handling details reported (surface treatment, exposure)? | T-REPRODUCIBILITY 4 | App. A.1 |
| P-33 | Is ageing / thermal-cycling history reported? | T-REPRODUCIBILITY 5 | Three remountings of sample 28 |
| P-34 | Do comparisons with other laboratories account for differences in method? | T-REPRODUCIBILITY 6 | Table I vs Refs. [13], [14] |
| P-35 | Which Q is reported and how is the sample contribution separated from the resonator? | T-CIRCUIT-QED 1 | App. A.2, B.2 |
| P-36 | Is the response linear over the fitted range, and how was power chosen? | T-CIRCUIT-QED 3 | App. B.2 |
| P-37 | Sample temperature and thermal anchoring? | T-CIRCUIT-QED 4 | Hot-finger temperature; base T unstated |
| P-38 | Is a loss attributed to one mechanism supported by its dependence on power, temperature, geometry, with others bounded? | T-CIRCUIT-QED 5 | Residual loss attributed to surface states vs TLS, surface damage |
| P-39 | Is the electromagnetic model linking Q to Rs given (geometry factor, participation)? | T-CIRCUIT-QED 6 | G from Eq. A1 |
| P-40 | Which trivial origins of the topological signature are considered, and what measurement separates them? | CL-MAJORANA 1 (adapted) | Weyl SC interpretation |
| P-41 | Does the interpreted feature persist across parameter space, and what fraction of explored space shows it? | CL-MAJORANA 4 (adapted) | The arc in w-space |
| P-42 | Was the surface exposed to air, solvents etc., and was the effect of that exposure measured? | T-VACUUM-SURFACES 5 | Polishing in air, acetone scraping, N-grease |
| P-43 | Was surface cleanliness/condition checked? | T-VACUUM-SURFACES 4 | No surface characterisation |
| AH-1 | Is the temperature window of the power-law fit stated, low enough (well below Tc/3) and wide enough to distinguish exponents 1, 2, 3, 4, and is the effect of a free lambda0 on alpha considered? | ad hoc; benchmark: Prozorov & Giannetta, Supercond. Sci. Technol. 19, R41 (2006) | Eq. 1, Table I |
| AH-2 | Are the ordinary routes to an isotropic T^2 penetration depth in a nodal superconductor (impurity scattering in the unitary limit, nonlocal effects) excluded by measurement rather than argued? | ad hoc; benchmarks: Prozorov & Giannetta (2006); Hirschfeld & Goldenfeld, Phys. Rev. B 48, 4219 (1993) | Sec. III |
| AH-3 | For an anisotropic sample measured with mixed current directions, does the paper compute what exponent a given nodal state would give for each mode (the T^2 term from currents along point nodes dominates the T^4 term at low T), rather than comparing each composite mode with pure-direction predictions? | ad hoc; benchmark: Prozorov & Giannetta (2006), Table 1 (axial state n = 2 for l parallel to A, n = 4 for l perpendicular) | Sec. III, Fig. 2 |

Items dropped as not applicable: C-CONTROLS 2 kept but only as a note; T-MODEL-FITTING 3, 5, 8 (no weighting, model-comparison or instrument-resolution claim at issue); T-REPRODUCIBILITY 7 (no round-robin); T-CIRCUIT-QED 2, 7, 8 (no line-shape asymmetry claim, qubit, or coupling claim); CL-MAJORANA 2, 3, 5-8 (zero-bias peaks, quantized conductance, braiding: not in this paper); T-VACUUM-SURFACES 1-3, 6-8 (no vacuum measurement or gas dosing).

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on the 55 references with a DOI or arXiv identifier (identifiers found via Crossref; Ref. [32] is a 1967 book without an identifier, not checked). Result: 54 matches; the one reported mismatch (Ref. [25], first author) is an artefact of transliterating "Røising" in the query and is a match on inspection. No correction, expression of concern or retraction notices were reported. Fields the script does not compare were checked by hand from the Crossref records.

### Prioritised references

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [31] Carlton-Jones et al., PRB 112, 014519 (2025), doi:10.1103/t2w3-z3j3 | Basis of the method (w_i, composite impedance), source of the CVT data (B39, B40, 31 modes), earlier isotropy result | Sec. I, II, App. A | matches | none | high |
| [47] Klemm et al., Z. Phys. B 72, 139 (1988), doi:10.1007/bf01312129 | Theoretical basis for alpha = 2/4 (point nodes) and 3/1 (line nodes), alpha ~ 2 under unitary scattering | Sec. II.A, III, Fig. 2 | matches | none | high |
| [48] Hirschfeld, Putikka, Scalapino, PRL 71, 3705 (1993), doi:10.1103/physrevlett.71.3705 | Source of the universal line-node residual loss formula and benchmark number | Sec. II.B, III, App. B.1 | matches | none | high |
| [54] Wu, Pal, Foster, PRB 103, 104517 (2021), doi:10.1103/physrevb.103.104517 | Theoretical basis of the Weyl-superconductor interpretation (isotropic alpha = 2; anisotropic surface-to-bulk loss) | Sec. III, IV | matches | none | high |
| [55] Eo et al., PRB 106, L060505 (2022), doi:10.1103/physrevb.106.l060505 | Source of the CVT resistivity tensor used in w_i fits | App. A.2, Fig. 4 | matches | none | medium (data source for the earlier CVT runs, already used in [31]) |
| [14] Ishihara et al., Nat. Commun. 14, 2966 (2023), doi:10.1038/s41467-023-38688-y | Comparison values (Table I); proposed off-axis point nodes giving isotropic alpha ~ 2 | Table I, Sec. III | mismatch: article number 2966 missing in the reference | none | medium |
| [26] Christiansen et al., PRB 112, 054510 (2025), doi:10.1103/fdph-mt5v | Off-axis/non-symmetry-imposed nodes; Majorana-Dirac surface states | Sec. I, III | matches | none | medium |
| [13] Bae et al., Nat. Commun. 12, 2644 (2021) | Comparison values; exceptional sigma1 behaviour | Table I, App. B.1 | matches | none | medium |
| [56] Zhang et al., Nat. Commun. 16, 10308 (2025) | Comparison of MSF resistivity anisotropy | App. A.2 | matches | none | medium |
| [11] Gu et al., Science 388, 938 (2025) | TRS-preserving topological surface state alternative | Sec. III | matches | none | medium |
| [52] Zhuang & Coleman, PRB 110, 235148 (2024); [53] Choi, Lee, Yang, Commun. Phys. 7, 273 (2024) | Conjectures allowing TRS-breaking Weyl state | Sec. III | matches | none | medium |
| [9], [10] Ajeesh et al. PRX 13, 041019; Azari et al. PRL 131, 226504 | Absence of TRS breaking in later samples | Sec. I | matches | none | medium |
| [40] Ormeno et al., PRL 88, 047005 (2002) | Quadratic frequency dependence of residual Rs in CeCoIn5 (justifies R0/omega^2) | Sec. II.B | matches | none | medium |
| [41]-[45] | Xs peak as sign of long mean free path (used against unitary scattering) | Sec. II, III | matches | none | medium |
| [46] Gross et al., Z. Phys. B 64, 175 (1986) | Power-law form Eq. 1 | Sec. II | matches | none | medium |
| [49] Matsumoto & Sigrist, JPSJ 68, 994 (1999); [50] Bakurskiy et al., PRB 98, 134508 (2018) | Bound states contribute to residual loss in chiral p-wave | Sec. II.B | matches | none | medium |
| [51] Chia et al., PRL 91, 247003 (2003) | Multi-domain explanation of isotropic power laws in PrOs4Sb12 | Sec. III | matches | none | medium |

Background, low priority: [1]-[8], [12], [15]-[25], [27]-[30], [32]-[39]. Record issues among them and the medium list: **[29]** cited as Nature Communications 7, 223 (2024); the record is volume 15, article 223 (doi:10.1038/s41467-023-44110-4); **[14]** article number 2966 omitted; **[24]** cited title "Thermodynamic discovery of tetracriticality and emergent multicomponent superconductivity in UTe2" while the current arXiv record (2603.17905) is titled "Thermodynamic demonstration of tetracriticality and multicomponent superconductivity in UTe2" (possibly a title change between versions); **[2]** J. Vis. Exp. 173 lacks the article number (e62563); **[32]** book, not checked. No notices on any record.

### Incomplete or placeholder citations

None of the form "[ref]". Every bracketed number has an entry. The PDF date line "(Dated: February, 2025)" is inconsistent with citations to 2026 works (not a citation error as such).

### Relevant uncited work

- P. J. Hirschfeld and N. Goldenfeld, "Effect of strong scattering on the low-temperature penetration depth of a d-wave superconductor", Phys. Rev. B 48, 4219 (1993), doi:10.1103/PhysRevB.48.4219. A reader would expect it where the paper argues against unitary scattering as the origin of isotropic T^2 behaviour; it gives the crossover scale T* below which impurity scattering produces T^2.
- R. Prozorov and R. W. Giannetta, "Magnetic penetration depth in unconventional superconductors", Supercond. Sci. Technol. 19, R41 (2006), doi:10.1088/0953-2048/19/8/R01: standard review of the power-law analysis, including the axial-state directional exponents and the nonlocal route to T^2, which the paper does not discuss.
