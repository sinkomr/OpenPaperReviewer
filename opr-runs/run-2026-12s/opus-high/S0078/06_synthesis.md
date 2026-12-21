# Review of "From Processing to Functionality: Engineering Accessible Material States in Cu-Embedded SiOx Memristive Devices"

| | |
|---|---|
| Paper | arXiv:2609.30047, version v1 (24 Sep 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-21) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification: partial. The four sources that verdicts rest on were opened (one in full text, three as abstracts only), and one checklist benchmark (C-006) was read as an abstract in Phase 7; two benchmark sources named in the checklist (C-005, C-007) could not be opened beyond their records and are marked unverified.

## 1. Summary

The paper combines regime clustering of more than 50,000 I–V curves from Cu-embedded SiOx devices, kernel-density yield maps over process parameters, a device-model "reconstruction" of each regime as an oxygen-vacancy density, and plasma and MD simulations of SiOx growth. It concludes that process conditions set the probabilities of switching regimes, that the reconstructed V_O density is a latent descriptor coupled to Cu redistribution, and that plasma-induced stoichiometry gradients are the origin of a dominant radial trend. What holds: regime yields depend strongly and systematically on wafer position, and less on deposition time and power (B-02, E-03); at fixed recorded settings outcomes are distributions, not single regimes (B-03); the simulations are directionally consistent with an O-deficient wafer edge (D-01, D-09 in narrow form). What does not hold as written is the inference layer. The per-regime V_O and Cu densities are hand-chosen inputs of a device model, and the cited source states that the Cu saturation in Eq. 1 is an assumption. The "coupling to Cu redistribution" is therefore not evidence (C-06, Critical), and the latent-descriptor and forward–reverse links survive only in much narrower form. The single most important reason is that the reconstruction step contains, by construction, the relationships the paper then reports as findings (I-1).

**In plain language.** The authors measured tens of thousands of tiny memory devices and sorted them into seven types. Which type you get depends strongly on where the device sits on the wafer, and somewhat on how the oxide layer was deposited. They then used a computer model to give each type a "defect density" and simulations of the deposition plasma to explain why the wafer edge differs from the centre. The sorting and the wafer-position trend are well supported. The defect densities were chosen by hand rather than measured or fitted, so the relationships drawn from them are mostly assumptions, and the plasma explanation is plausible but not tested against simpler causes such as layer-thickness differences across the wafer.

## 2. What the paper establishes

- **A large, systematically clustered device data set.** A 34 × 34 SOM over more than 50,000 curves, with preprocessing described step by step and alternative clustering methods named (A-01, A-02, A-07; Topic 2). This scale is unusual for memristive variability studies.
- **Strong radial and process dependence of regime yields.** Capacitive fraction falls from ≈ 51 % at the centre to ≈ 7 % at the edge at 200 W/50 s, with comparable changes in other regimes (B-02). Radial position leads the marginal sensitivities by ≈ 2.5× (E-03, B-01 within the recorded parameters). The gas ratio has negligible effect within 5–25 % O2 (B-09).
- **Non-deterministic outcomes at recorded settings.** Regimes are interleaved from device to device on single wafers, so no smooth or wafer-level process variable fixes an individual device's regime, and two wafers at the same nominal settings differ (B-03, B-04, B-07, Fig. S2).
- **Physically detailed forward simulations.** A self-consistent PIC-MCC discharge model with surface chemistry and target poisoning (D-01, D-02), a single-electron heating bound (D-04), and MD maps of defect populations with a reported equilibration check (Topic 6). The MD cell density recomputes correctly (2.24 g cm⁻³, D-08), and an onset of Si–Si bonding below x ≈ 1.7 is shown (D-07, narrow form).
- **Candid reporting of limitations in places:** the tenfold underestimate of the simulated deposition rate (p. 13), the large stress deviations on re-equilibration (SI p. 10), and the statement that the CIC variables are "effective latent descriptors … rather than direct physical concentrations" (p. 26).
- **Descriptive statements about the reconstructed maps** that hold as descriptions: Fig. 6a is monotone (C-02), the centre is low and similar across conditions (C-09), the 125 W edge rises more steeply and ≈ 2× higher than 200 W (C-11, narrow form), and the trend matches the yields (C-10, by construction).
- **Supporting citation:** Cu evolves thermally into pancake-like particles in this stack (E-10, from the abstract of [31]).

## 3. Main problems

### 3.1 Critical

#### I-1: The inverse "reconstruction" contains the relationships it is said to reveal (C-06, C-01, C-03, C-05, C-07)

The per-regime defect states in Fig. 6a are the CIC parameter sets of [32]. That source (full text, C-001) describes them as "representative, physically motivated parameter sets" and shows "one representative simulation obtained using a physically plausible parameter set" per regime. In them nine parameters co-vary across the regimes. It says n_Cu "is then kept constant for the subsequent abrupt switching and resistive regimes. This represents the assumption that…". It also says the V_O values were "chosen to represent capacitive-type devices in the 10²⁵ m⁻³ range, memristive behavior in the optimal 10²⁶ m⁻³ range…", with the present paper's radial finding cited as motivation. Hence:
- the n_Cu–n_VO correlation and its saturation (Fig. 6a, Eq. 1) are inputs, so "a shared underlying defect state trajectory" (C-03) and "strongly coupled to … Cu redistribution" (C-06) have no evidential basis in the paper (no Cu measurement is reported);
- "inverse modeling identifies" (C-05) describes a choice, not an inference: no objective, fit, uncertainty or identifiability test is given (C-01). The CIC model contains no structural disorder or topology (pp. 25–26), so it cannot identify them. What remains is that n_VO orders the chosen sets monotonically;
- the link to electrical response (C-07) holds inside the model by construction.

Resolution: fit the CIC model to each centroid (or to individual curves) with uncertainties and report the joint posterior of n_VO and n_Cu; measure Cu distribution (e.g., cross-sectional TEM/EDX) on centre and edge devices; or drop the inference language.

### 3.2 Major

#### I-2: The yield maps carry no uncertainty and do not control confounding, and the "probabilistic cascade" is not shown stage by stage (B-08, E-02)

The first half of the headline E-02, that device behaviour "does not emerge from deterministic process-to-performance mappings", holds: regimes interleave from device to device on single wafers (Fig. S2), which no smooth or wafer-level variable can produce (B-04, B-07, Minor after the Phase 7 defence pass). The second half, "a probabilistic cascade spanning defect formation, defect-state evolution, and functional-regime emergence", is not shown: the plasma and MD results are single deterministic maps without replicas, and the defect state is a fixed per-regime label (C-01). How far the recorded conditions, rather than unrecorded wafer-level variables, set the occupation is also open. Wafers S2a and S2c, at the same nominal settings, differ grossly; U_sweep was set "depending on device behavior" (p. 20); and the same group reports that "SiOx and Cu thickness" determine switching in this stack (C-003). The KDE yield ratio (B-08) removes the direct dependence on sampling density, as stated, but not confounding along a three-year optimization path or extrapolation into sparsely sampled regions. Device coverage ends near |x|, |y| ≈ 37 mm (Fig. S2), and the wafers per condition are not stated. No confidence band is given on any yield. Resolution: wafer-level bootstrap bands, wafer-grouped CV, Cu time and date as parameters, a spatial-autocorrelation analysis of regime labels, and repeat cycling of individual devices.

#### I-3: The forward mechanism is not validated or quantitatively connected, and ordinary alternatives are untested (D-03, D-09, E-04)

The plasma model is run at one condition (5 % O2, V_rf = 250 V) with no mapping to 125 or 200 W, so the power dependence has no forward counterpart. Its deposition rate is ≈ 10× too low (p. 13). On the paper's own flux-balance description (p. 12), that error should bias the stoichiometry, yet x is asserted to be insensitive (D-03) and no composition is measured. The centre value x ≈ 1.7 coincides with the MD threshold, so this matters. MD at the matched conditions changes n_VO by < 2× between x = 1.7 and 1.25, against ≈ 8× (geometric) or ≈ 3× (arithmetic) in the reconstruction (D-09). The MD energy (35 eV) is above the 15–28 eV the plasma model gives (D-10). Alternatives not examined: radial thickness and Cu-loading profiles (C-003), consistent with deposition time ranking second in Fig. 9; energetic O− bombardment, with O− populations "with energies corresponding to the target potential" in reactive sputtering (C-004), here ≈ 100 eV given the ≈ −110 V self-bias; and the near-zero effect of the O2 fraction, hard to square with stoichiometry as the driver (B-09). Resolution: measured thickness, Cu loading and composition versus radius; plasma runs at both powers with a calibrated sputter yield; MD at the simulated energies; the O− energy distribution at the substrate.

#### I-4: Continuity of the functional state space may be produced by the SOM (A-05)

Intermediate curve shapes between neighbouring regimes are shown, but a SOM's Gaussian neighbourhood (p. 22) interpolates between neighbouring prototypes by construction. No hit-count map, null test or stability analysis separates populated intermediate states from interpolated empty neurons. Resolution: hit map; the same pipeline applied to synthetic discrete classes with matched noise.

#### I-5: Ensemble integration is argued, and the area data point the other way (E-05)

No subdomain or correlation length is measured (E-06). If a device averages N independent subdomains, the device-to-device spread falls as 1/√N, so a 25× area range should cut it ≈ 5×. The paper instead reports weak area dependence (Fig. 9, p. 18). Within-device parallel conduction is consistent with [31] (C-002), but it does not explain device-to-device variability. Resolution: variance of regime features versus area at fixed conditions and radius.

#### I-6: Framework and significance claims outrun the linked evidence (E-01, E-09)

The reverse and forward halves meet only in a directional comparison; no out-of-sample prediction is tested, and "controlling" variability is not demonstrated. These claims stand in narrower form: an empirical, probabilistic yield description with a proposed physical interpretation. Resolution: one forward prediction (e.g., yields at an untested power) checked against fabricated wafers.

## 4. Minor and cosmetic points

- Seven regimes come from an unspecified, author-guided aggregation; no stability test of the class count (A-03).
- The 16.5 %/17.1 % "mean percentage deviations" are undefined and have no between-class baseline (A-04).
- Capacitive segregation may partly reflect noise amplified by per-curve min-max normalization of low currents (A-06).
- Within-wafer variability is device-scale and not set by smooth gradients, but its intrinsic origin is not separated from protocol or classification effects (B-04); process conditions do not fix individual regimes, while the share of unrecorded wafer-level variables in the occupation is unseparated (B-07).
- Sensitivity ranking is within the eight recorded parameters only (B-01); trends in B-05 and B-06 hold over part of the wafer only (the 200 W edge shifts toward capacitive with time).
- Eq. 1: the printed n_VO^min = 0.02 nm⁻³ gives 74 % error at the capacitive point; the curve drawn implies ≈ 0.024; the 2.53 % metric is undefined (C-04).
- Fig. 6b is a geometric (log-space) yield-weighted mean, not the arithmetic "expected value" described; contrast and magnitudes depend on this (C-08).
- The 200 W "onset at ≈ 35 mm" is not visible; the rise is gradual from 10–20 mm (C-11).
- DB, NBO and V_O are separated by factors of ≈ 3–4, not a decade each (D-05); MD and CIC V_O ranges overlap but differ ≈ 6× at the matched centre condition (D-06).
- The x ≈ 1.7 "transition" is an onset in one MD series without replicas (D-07).
- Stress values quoted to 0.01 MPa despite ≤ 167 % changes on re-equilibration; the 2/3 proxy factor is not applied (D-08).
- 35 eV MD energy is above the plasma model's 15–28 eV mean energies (D-10).
- No defect-correlation length is given (E-06); weak area dependence does not measure one (E-07); "more deterministic" small devices needs definition and would conflict with reduced averaging (E-08).
- Cosmetic: Fig. 8 caption gives x ∈ [0, 1] (axes 1–2); gas ratio written F_O2/F_total and F_Ar/F_O2; "50,000" vs "more than 50,000"; duplicated sentence about Fig. 2 (p. 4); p. 26 cites Sec. III for an argument not found there; [32] gives 9 × 10²⁶ (Table 2) and 8 × 10²⁶ m⁻³ (Table S3) for abrupt switching, and Fig. 6a uses 0.8 nm⁻³.
- Data "available … upon reasonable request"; no code (Topic 8).

## 6. References

- [32] (C-001, full text): supports in part. The model reproduces each regime with some parameter set, but the source states that the sets were chosen, that n_Cu saturation is an assumption, and that the V_O ranges were chosen with the present paper's result in view (`04_references/ref_32.md`).
- [31] (C-002, abstract only): supports Cu pancake formation and parallel conduction; the ≈ 100 nm size, the area-scaling result and any V_O link could not be checked (`ref_31.md`).
- [30] (C-003, abstract only): SiOx and Cu thickness determine switching in this stack, an alternative the paper does not exclude (`ref_30.md`).
- Mráz & Schneider 2006 (C-004, abstract only), brought in by this review: energetic O− at target-potential energies in reactive magnetron sputtering (`ref_x1.md`).
- Roberts et al. 2017 (C-006, abstract, read in Phase 7): random cross-validation on structured data underestimates predictive error; block cross-validation addresses it (checklist P-25).
- Not opened (unverified, not relied on for any negative verdict): [14], [38], [39], [43], [45], [33], [34], [58], [59], [60]; benchmarks C-005 and C-007 (records confirmed, texts not reachable).
- Reference records checked by DOI/arXiv lookup: 30 match; [59] could not be checked; no notices found.

## 7. Methods

- Topic 1, data set and sampling: large and valuable, but wafers per condition, edge coverage and unrecorded variables (Cu time, thickness, date) are not reported.
- Topic 2, clustering: preprocessing and rejected alternatives are well documented; CV objective, aggregation rule, hit map and null test are missing.
- Topic 3, KDE yields: a reasonable smoother; no uncertainties, CV grouping unstated, outcome-dependent U_sweep used as a covariate.
- Topic 4, inverse step: hand-chosen, non-unique parameter sets presented as reconstruction (I-1).
- Topic 5, plasma: physically rich, self-consistent model; one condition, unvalidated composition, O− not reported.
- Topic 6, MD: good robustness check and correct cell density; energy mismatch, no replicas, non-robust stress.
- Topic 7, cross-technique consistency: averaging undisclosed; V_O quantities differ in kind and in contrast.
- Topic 8, availability: data on request, no code.

## 8. What would settle the open questions

Most decisive first; items 1–2 are the smallest set that would resolve the Critical finding.

1. **(Critical)** Fit the CIC model to each regime centroid with a stated objective and report the joint uncertainty of n_VO and n_Cu (C-01, C-03, C-05).
2. **(Critical)** Measure Cu distribution and morphology (cross-sectional TEM/EDX) on centre and edge devices of known regime and compare with the reconstructed n_VO (C-06).
3. Measure SiOx thickness, Cu loading and composition (ellipsometry, XPS/RBS) versus radius on wafers at 125 and 200 W, and add them as covariates (E-04, B-04).
4. Wafer-level bootstrap bands on Figs. 5 and 6b, wafer-grouped CV, and a table of wafers per condition (B-08).
5. Spatial autocorrelation of regime labels and repeat cycling of individual devices, to separate stochastic from hidden-variable variation (B-04, E-02).
6. Plasma simulations at the experimental powers with a calibrated sputter yield, MD at the simulated energies with replicas, and the O− energy distribution at the substrate (D-03, D-09, D-10).
7. A SOM hit map and a synthetic-null run of the clustering pipeline (A-05).
8. Device-to-device variance versus area at fixed conditions (E-05, E-07).
9. Deposit data and code (Topic 8).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: a multiscale framework connecting deposition to functionality is established | established in part |
| E-02: behaviour arises from a probabilistic cascade, not deterministic mapping | established in part |
| A-05: clustering reveals a continuous functional state space | established in part |
| C-05: reconstructed V_O density is a latent descriptor of disorder and topology | established in part |
| C-06: the descriptor is strongly coupled to Cu redistribution | not established |
| C-07: the descriptor links hidden material properties to device characteristics | established in part |
| E-03: wafer position is the dominant source of systematic variability | established |
| E-04: through plasma-induced stoichiometry and ion-ratio gradients | established in part |
| D-09: atomistic regimes provide the basis of the reconstructed landscapes | established in part |
| E-05: ensemble integration explains variability of large-area devices | established in part |
| E-09: a shift toward probabilistic defect-state design and a framework for control | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 50,000 curves clustered into 1156 SOM neurons | 1 | Supported | none | High |
| A-02 | U-matrix is structured | 1 | Supported | none | High |
| A-03 | Seven emergent switching regimes | 2 | Partially Supported | Minor | High |
| A-04 | 16.5 % and 17.1 % deviations support robustness | 2 | Unsupported | Minor | Medium |
| A-05 | A continuous stochastic functional landscape | 2 | Partially Supported | Major | Medium |
| A-06 | Capacitive switching is fundamentally distinct | 2 | Partially Supported | Minor | Medium |
| A-07 | 1156 neurons agrees with the 5√n heuristic | 1 | Supported | none | High |
| B-01 | r, P and t are the three most influential variables | 2 | Partially Supported | Minor | High |
| B-02 | Yields depend strongly on position and conditions | 1 | Supported | none | High |
| B-03 | Variability within and across wafers at identical settings | 1 | Supported | none | High |
| B-04 | Within-wafer variability indicates a stochastic contribution | 2 | Partially Supported | Minor | Medium |
| B-05 | Resistive fractions fall with deposition time everywhere | 1 | Partially Supported | Minor | Medium |
| B-06 | Power-induced inversion of the deposition-time effect | 2 | Partially Supported | Minor | Medium |
| B-07 | Process conditions set statistical occupation, not individual states | 2 | Partially Supported | Minor | Medium |
| B-08 | KDE ratio makes yields independent of sampling density | 2 | Partially Supported | Major | High |
| B-09 | Weak sensitivity to the gas ratio | 1 | Supported | none | High |
| C-01 | Regime defect states retrieved by reconstructing I–V curves | 2 | Partially Supported | Major | High |
| C-02 | Fig. 6a shows a correlation between n_Cu and n_VO | 1 | Supported | none | High |
| C-03 | n_Cu and n_VO are not independent but follow a shared trajectory | 2 | Unsupported | Major | High |
| C-04 | Eq. (1) coefficients and 2.53 % error | 1 | Partially Supported | Minor | High |
| C-05 | Reconstructed V_O density is a latent descriptor of disorder and topology | 2 | Partially Supported | Major | High |
| C-06 | The latent descriptor is strongly coupled to Cu redistribution | 2 | Unsupported | Critical | High |
| C-07 | Linking hidden material properties to observable device characteristics | 2 | Partially Supported | Major | High |
| C-08 | Ensemble-averaged expectation value | 1 | Partially Supported | Minor | High |
| C-09 | Low-defect centre largely independent of conditions | 1 | Supported | none | High |
| C-10 | Radial defect trend consistent with the distribution of switching types | 1 | Supported | none | High |
| C-11 | At 125 W the radial increase starts earlier and rises higher | 2 | Partially Supported | Minor | Medium |
| D-01 | Simulated stoichiometry 1.7 at the centre, 1.25 at the edge | 2 | Supported | none | High |
| D-02 | Ar+ flux and energy profiles | 1 | Supported | none | High |
| D-03 | Stoichiometry is insensitive to the tenfold rate error | 2 | Unsupported | Major | Medium |
| D-04 | Electron heating is not the primary origin | 1 | Supported | none | Medium |
| D-05 | DB, NBO and V_O densities separated by an order of magnitude each | 1 | Partially Supported | Minor | Medium |
| D-06 | MD and device-derived V_O ranges are comparable | 2 | Partially Supported | Minor | Medium |
| D-07 | Topological transition near x ≈ 1.7 | 2 | Partially Supported | Minor | Medium |
| D-08 | Simulated density and stress within experimental ranges | 1 | Partially Supported | Minor | Medium |
| D-09 | The MD regimes are the atomistic basis of the reconstructed landscapes | 2 | Partially Supported | Major | Medium |
| D-10 | 35 eV ion energy based on the plasma simulations | 1 | Contradicted | Minor | Medium |
| E-01 | A multiscale framework is established | 2 | Partially Supported | Major | High |
| E-02 | Not deterministic, but a probabilistic cascade | 2 | Partially Supported | Major | Medium |
| E-03 | Wafer position is the dominant source of systematic variability | 2 | Supported | none | High |
| E-04 | Through plasma-induced gradients in stoichiometry and ion-to-particle ratio | 2 | Partially Supported | Major | Medium |
| E-05 | Ensemble integration across heterogeneous subdomains explains large-area variability | 2 | Partially Supported | Major | Medium |
| E-06 | Devices exceed defect-correlation lengths by several orders of magnitude | 1 | Unsupported | Minor | Medium |
| E-07 | Weak area dependence means devices are above the correlation scale | 2 | Unsupported | Minor | Medium |
| E-08 | Smaller devices should be more deterministic | 2 | Unsupported | Minor | Medium |
| E-09 | A shift toward probabilistic defect-state design | 2 | Partially Supported | Major | High |
| E-10 | Earlier work showed time- and temperature-dependent Cu clustering | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yarragolla et al., On the physical origins of switching diversity in Cu-embedded SiOx memristive devices, arXiv:2609.10799 (2026) [paper ref. 32] | full_text | corrected |
| C-002 | Lamprecht et al., Mimicking Silent Synapse Recruitment…, Adv. Funct. Mater. 36, e77024 (2026) [paper ref. 31] | abstract | confirmed |
| C-003 | Lamprecht et al., Thickness-Related Analog Switching in SiOx/Cu/SiOx Memristive Devices…, Adv. Eng. Mater. 27, 2401824 (2025) [paper ref. 30] | abstract | confirmed |
| C-004 | Mráz & Schneider, Influence of the negative oxygen ions on the structure evolution of transition metal oxide thin films, J. Appl. Phys. 100, 023503 (2006) | abstract | confirmed |
| C-005 | Kohonen, The self-organizing map, Proc. IEEE 78, 1464 (1990) | metadata | unverified |
| C-006 | Roberts et al., Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure, Ecography 40, 913 (2017) | abstract | confirmed |
| C-007 | Berg & Nyberg, Fundamental understanding and modeling of reactive sputtering processes, Thin Solid Films 476, 215 (2005) [paper ref. 14] | metadata | unverified |

Statuses are final after Phase 7.

## Appendix C: Limits of this review

- Publisher full texts of [30] and [31] could not be reached (host not allowed from this environment); only their Crossref abstracts were read. The ≈ 100 nm Cu-particle size and the area-scaling result of [31] are unchecked.
- References [14], [33], [34], [38], [39], [43], [45], [58], [59], [60] were not opened; no verdict rests on them.
- No raw data or code were available; all yield, density and defect values were read from figures (300-dpi crops, uncertainties stated in `00_extraction.md`), and the averaging recomputation in C-08 uses those readings.
- The CIC model of [32] was not rerun; statements about its parameter sets come from its text and tables.
- Benchmarks for ad hoc checklist items P-24 and P-27 (C-005, C-007) could not be opened beyond their records and are recorded as unverified judgement; the benchmark for P-25 (C-006) was read as an abstract in Phase 7.
