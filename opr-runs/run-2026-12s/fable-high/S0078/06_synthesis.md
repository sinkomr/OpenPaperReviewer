# Review of "From Processing to Functionality: Engineering Accessible Material States in Cu-Embedded SiOx Memristive Devices"

| | |
|---|---|
| Paper | arXiv:2609.30047, version v1 (submitted 24 September 2026) |
| Notices on the paper | none found on the arXiv abstract page (checked 2026-12-20) |
| Review | standard; 2026-12-20 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Limits that a reader should know first: publisher websites could not be reached from the environment the review ran in. One reference, Ref. [32], was read in full (from arXiv); nine sources were read as abstracts from their Crossref records; eight could be confirmed only as bibliographic records or not at all and are marked unverified. No Critical finding and no Contradicted verdict rests on an unverified source.

## 1. Summary

The paper analyses about 50,000 current-voltage curves from Cu-embedded SiOx devices on 50 wafers, sorts them into seven response types, and shows how the mix of types depends on position on the wafer, sputter power and deposition time. It then assigns each type an "oxygen-vacancy density" from a device model, maps that quantity across the wafer, and offers a plasma simulation and molecular-dynamics simulations as the physical origin of the map. The statistical part holds: the curves form a continuum that can be divided into operational types (A-05), the recorded process conditions change the probabilities of the types without fixing the type of any device (B-06), and radial position is the most influential recorded variable (B-01). The physical chain built on top of it does not hold as written. The single most important reason is that the "reconstructed" vacancy density is not reconstructed: the seven values are hand-chosen inputs of the companion device model, chosen with reference to this paper's own trend, and the map of Fig. 6b is, by the construction the paper itself describes, the class yields of Fig. 5 re-encoded with those seven numbers (C-01, C-04, C-07). The relation between Cu density and vacancy density, which the abstract presents as a strong coupling, is stated in the source of the values to be an assumption. On the forward side, the simulated film composition is unvalidated, and the molecular-dynamics defect counts, followed along the simulated radial path, stay flat while the map rises three- to ninefold (E-03, F-04).

**In plain language.** The authors measured a very large number of small memory devices and found that devices made the same way can behave in several different ways, with the odds of each behaviour depending mainly on where on the wafer the device sat. That part is well supported and useful. They then argue that an internal property of the material, a density of oxygen defects, explains the pattern, and that computer simulations of the manufacturing plasma and of the atoms explain that property. On inspection, the defect density was not measured or deduced: one value was picked for each behaviour, so its map only repeats the behaviour statistics, and the simulations do not reproduce the pattern they are said to explain.

## 2. What the paper establishes

- **A large, consistently described data set** (A-01): of the order of 50,000 curves from 50 wafers, with eight process and measurement parameters recorded.
- **A continuum of curve shapes divided into seven operational types** (A-05, A-02; A-03 in part). The self-organizing map, the overlapping within-class spreads and the reported failure of discrete clustering methods agree with one another. The paper reports the clustering methods it tried and set aside, and states its preprocessing steps well enough to repeat.
- **Process conditions set probabilities, not states** (B-06, B-02). At every recorded condition several types coexist; two wafers at the same nominal setting differ strongly (Fig. S2). This is the paper's central empirical result and it stands.
- **Radial position is the most influential recorded variable, followed by deposition time and power** (B-01), and the type yields show essentially no dependence on the oxygen fraction of the process gas between 5 and 25 % (B-07).
- **The yield-ratio construction** used to correct for uneven sampling of the process space is a sound approach, with bandwidths chosen on held-out data (Topic 3).
- **Descriptions of simulation output that match the figures** (D-02, C-05), a flux ratio near one that is consistent with the few-nanometre film thickness reported for these devices (D-04), and an upper-bound estimate showing that electron heating is not the main cause of structural change in the model (E-09).
- **A robustness test of the molecular-dynamics protocol with numbers** (E-07), and the paper's open statement that its plasma simulation misses the deposition rate by a factor of ten.
- **Accurate use of two earlier works** for the Cu "pancake" particles and for the device-level simulations (A-08, A-09).

## 3. Main problems

### 3.1 Critical

#### I-1: The "latent descriptor" and its couplings are inputs of the device model, not results (C-04, C-01, C-02, C-07, C-09)

The abstract states that inverse modelling identifies a reconstructed oxygen-vacancy density, and that this descriptor is strongly coupled to Cu redistribution and to the electrical response. The paper itself gives one sentence on how the values were obtained (p. 9) and refers to Ref. [32] for the rest. Ref. [32] was read in full [C-001]. It lists the same seven values and says that each simulated curve is "one representative simulation obtained using a physically plausible parameter set"; that nine model quantities differ between the seven sets (background conductivity alone by three decades); that the Cu-related density "is then kept constant" for four classes as an "assumption"; and that the vacancy values "were chosen to represent" the classes, giving as the reason the radial vacancy trend reported by the paper under review, which it cites. The two manuscripts thus refer to each other for the same trend.

Three consequences follow, each checkable in the paper's own figures.

1. The Cu-vacancy relation of Fig. 6a and Eq. (1), read in the Discussion as "a defect-enabled but self-limiting redistribution process", is a curve through chosen inputs; four of its seven points are a plateau that was imposed (C-02, C-09). The paper contains no measurement of Cu in any device of the study. The headline claim of a coupling to Cu redistribution has no evidence behind it, and the coupling to the electrical response holds by definition, because one value was assigned to each response class (C-04).
2. The map of Fig. 6b is the class yields re-encoded. The paper says how the map is made: "By weighting the regime-specific defect states (densities) with the experimentally observed cluster yield distributions" (p. 9-10). Reading the seven values and the class yields off the figures confirms it: the yield-weighted mean of the logarithm of the seven values reproduces the map at all 32 points sampled, within one contour bin (for 125 W and 50 s: 0.12, 0.21, 0.47, 1.09 nm^-3 computed at r = 0, 20, 30, 50 mm against 0.11-0.14, 0.17-0.21, 0.40-0.48, 0.91-1.11 read). The map therefore carries no information beyond the yields. Its stated consistency with "the observed distribution of switching types" is true by construction, an identity and not independent evidence (C-07), yet the abstract and the Discussion go on to treat the map as a separate physical result. The kind of mean is not stated in the paper; the ordinary arithmetic expected value would give a centre-to-edge contrast of 1.7-3.2 where the plotted quantity gives 3-9 (C-05).
3. Because every class is ordered by how conducting it is, any model input that rises along that order would serve equally as the descriptor (C-01). What stands is narrower: vacancy density is one of nine co-varied inputs of a model that reproduces the normalized curve shapes, and can be used as an ordinal label for the classes.

The verdict on C-04 is Unsupported with Medium confidence: the facts are read directly from the paper and Ref. [32]; whether the absence of any inferred or measured coupling leaves a narrower form of the claim standing is a judgement. The claim may be true. Resolving it needs a documented fit with uncertainties and an identifiability test, and at least one independent measurement (Cu morphology or content, or a defect-sensitive probe) on devices of known class from the wafer centre and edge.

### 3.2 Major

#### I-2: The forward chain is unvalidated and does not reproduce the reconstructed landscape (D-01, D-03, E-03, F-04, F-01, F-02)

The plasma simulation predicts a film composition of 1.7 at the wafer centre falling to 1.25 at the edge (D-01). No film composition is measured. The same simulation misses the measured deposition rate tenfold; the paper argues that the composition is less affected, but its own surface model sets the composition by the balance of Si and O arrival, into which an error in the Si flux enters at full size (D-03). The paper also describes its experiments as a poisoned-mode window in which a fivefold change of oxygen fraction leaves the device types unchanged (B-07), which is hard to reconcile with a film whose composition is flux-limited and is supposed to govern the device type. The simulation domain ends at the wafer radius.

The paper compares forward and reverse results only by noting that two ranges of vacancy density overlap (E-03). It has what is needed for a real comparison. Following the simulated radial path through the molecular-dynamics map of Fig. 8a (composition 1.71 and flux ratio near 1 at the centre; composition 1.26 and a flux ratio between 0.07 and 1 at the edge) gives vacancy counts of 0.61-0.73 nm^-3 at the centre and 0.49-0.90 nm^-3 at the edge, with dangling bonds and non-bridging oxygen equally flat, while the map of Fig. 6b rises three- to ninefold. The fall in ion flux offsets the fall in oxygen content. The molecular dynamics also used an ion energy of 35 eV where the plasma simulation gives 16-28 eV (E-08). Only one plasma condition was simulated, so the forward models say nothing about the power and time dependence that the experimental analysis resolves (F-08). The statement that the atomistic results provide "a physical origin for the reconstructed defect-state landscape" is therefore unsupported (F-04).

For the headline claims this means: a framework "connecting plasma-defined deposition conditions to macroscopic device functionality" (F-01) is assembled from four real analyses whose links are chosen, untested or contradicted by a profile comparison; and the "probabilistic cascade spanning defect formation, defect-state evolution, and functional-regime emergence" (F-02) is shown only in its last stage, since randomness is observed at the level of device type and the plasma and atomistic models are run as deterministic maps of mean quantities. One closed test would resolve it: type yields against radius predicted through the whole chain for a wafer not used in setting any parameter, compared with that wafer's measurements, together with a measured composition at centre and edge.

#### I-3: Film thickness and Cu dose are not separated from composition and defects (C-08, F-03)

Deposition time was varied, in the paper's words, "to explore the influence of different SiOx thicknesses" (p. 20), and the paper reads the resulting shift in device types as suppression of "defect accumulation" (C-08). The companion model's own parametric study finds that oxide thickness changes the response type [C-001], and the abstract of an earlier paper on the same stack concludes that the "findings highlight the importance of SiOx and Cu thickness in determining switching behavior" [C-002] (that work used evaporated layers, so it supports the alternative in kind, not in magnitude). The device-model parameter sets were made for one thickness. The same applies to the radial trend, which the conclusion attributes to "plasma-induced gradients in SiOx stoichiometry and the ion-to-deposited-particle ratio" (F-03): radial non-uniformity of the SiOx thickness and of the Cu dose (deposited in 1.3-1.9 s) would produce a radius-dependent mix of types, and neither is measured or excluded. Radial position as the dominant recorded variable stands; its mechanism is open. Thickness and composition profiles on the measured wafers, and yields compared at equal thickness, would settle it.

#### I-4: Ensemble integration does not explain the variability as argued (F-05)

The abstract says switching behaviour "is argued to arise from ensemble integration across spatially heterogeneous subdomains, providing a physical explanation for the pronounced variability of large-area devices". This claim is not treated as headline, because the paper presents it as an argument and no result depends on it. No correlation length is estimated. Two simple forms of the argument can be checked against the paper. Averaging over N independent subdomains reduces device-to-device spread as 1/sqrt(N), so it would make large devices more alike, not more variable. If instead rare local regions dominate, the probability that a device contains one grows with area: an 8 % resistive fraction at 100 µm^2 would become 88 % at 2500 µm^2 (1 - exp(-25 x 0.083)), whereas Fig. 9 shows a maximum yield change with area of under one percentage point. The paper says the devices exceed "plausible defect-correlation lengths by several orders of magnitude" without naming a length. The one heterogeneity scale that could be found, the Cu-particle spacing of 1.8 µm implied by Ref. [32]'s particle density, is smaller than the device sides of 10-50 µm by a factor of 5-27 [C-001]. For nanometre-scale defect correlations the paper's statement would hold, but averaging over that many subdomains would leave almost no spread between devices. The spread of types and of current among neighbouring devices as a function of area would test the argument.

## 4. Minor and cosmetic points

- A-03: seven classes are shown, but the merging rule ("guided by feature engineering") and the reason for seven are not given; "emergent" is not demonstrated.
- A-04: the 16.5 % and 17.1 % deviations are undefined and compare normalized shapes only; the simulated "capacitive" curve is a noise-like trace.
- A-06: organization "around a finite set" of regimes would need a node-occupancy map.
- A-07: the capacitive class is separated on the map, but curves at the noise floor stretched by per-curve scaling would look the same; no absolute currents are shown.
- B-03: within-wafer variation is unexplained by recorded parameters; that it is stochastic is not tested by repeat measurements.
- B-04, B-05: the stated time trends hold at outer radii (B-04) or inside about 35 mm (B-05) only, and carry no uncertainty; the number of wafers per condition is not given.
- B-08: the two cited deposition studies could not be read (Cannot Evaluate).
- B-09: per-curve scaling removes the dependence of current on area, so the weak area dependence of the type labels has an untested alternative reading.
- C-03: with the printed coefficients Eq. (1) has a mean error of 12 % (74 % at the capacitive point), not 2.53 %; the plotted curve corresponds to n_VO^min ≈ 0.025 nm^-3, not 0.02. Three points constrain two parameters.
- C-06: the 125 W map ends about 1.7-1.9 times higher at the edge than the 200 W map; the quoted onset radii (20 and 35 mm) are not resolved.
- E-01: the Ar concentration is quoted without data or a definition of the average.
- E-02: the three defect types are ordered everywhere but separated by factors of about 3-5, not a decade each.
- E-04: defect counts change slope near x ≈ 1.7-1.8, but the bond ratio rises smoothly and 1.7 is its lowest contour level, where simple bond counting also puts a ratio of 0.1.
- E-05: density lies within the quoted range; the stress extreme slightly exceeds it and stress changes by up to 166 % with the relaxation protocol.
- E-06 (Contradicted): the simulated density rises as oxygen is removed (Fig. 8c; SI p. 5), opposite to the experimental reduction it is said to be consistent with.
- E-08 (Contradicted): the molecular-dynamics ion energy of 35 eV is described as based on the plasma simulation, which gives 16-28 eV.
- F-06: the expectation that smaller devices will be more deterministic is untested and rests on I-4.
- F-07: control of variability through the framework is not demonstrated by any designed or held-out run.
- F-08: the map differs between the two powers, but no model in the paper contains a power dependence.
- Cosmetic: the captions of Fig. 8 and Fig. S7 give "x ∈ [0, 1]" where the axes and text give 1.0-2.0; the feature space is called 203-dimensional although points were removed; Ref. [50] has a typesetting fault in an author name; the abrupt-switching vacancy value is 0.8 nm^-3 in Fig. 6a and 9e26 m^-3 in Table 2 of Ref. [32].

## 5. Concerns raised at intake

Not applicable: this is a standard review and no concerns were given.

## 6. References

Seven references were examined in Phase 4.

- **[32] (full text): supports in part.** It supports the statement that the model reproduces the seven response shapes, and it shows that the values the paper calls reconstructed were chosen, with the Cu plateau an explicit assumption [C-001].
- **[31] (abstract): supports in part.** Thermally formed pancake-like Cu particles are confirmed; whether it gives a defect-correlation scale could not be judged [C-003].
- **[30] (abstract): supports** its use (introduction of the stack), and its conclusion on SiOx and Cu thickness bears on I-3 [C-002].
- **[40] (abstract): supports in part.** More open volume at greater oxygen deficiency, for plasma-deposited films; density is not mentioned in the abstract [C-006].
- **[33] (abstract): could not access** at the level needed; the abstract describes voltage-driven transitions in HfO2 devices, not control by vacancy density [C-004].
- **[34] and [58] (records only): could not access** [C-005], [C-008]. Ref. [59] was not found by identifier [C-015].

All 24 references whose records were looked up match their citations, and none carries a correction or retraction notice.

## 7. Methods

- **Electrical measurement and curve preparation (Topic 1): gap.** Processing is described and repeatable; no curve is shown in absolute units, the noise floor is not given, and repeat sweeps are not reported.
- **Clustering (Topic 2): gap of limited consequence.** Discarded methods are disclosed and convergence was checked; the merging rule and map-quality measures are missing.
- **Yields, re-centring, replication (Topic 3): gap.** The density-ratio yield is sound. Power and time effects rest on at most 50 wafers with no uncertainties; the radial origin is fitted to the outcome; radii beyond about 40 mm rest on few devices; Cu deposition time and film thickness are not among the parameters.
- **Device model as inverse model (Topic 4): gap, central.** See I-1.
- **Plasma simulation (Topic 5): gap.** A kinetic model, openly reported as missing the deposition rate tenfold; no error estimates, no validation, one condition, domain ending at the wafer edge.
- **Molecular dynamics (Topic 6): gap.** A reported equilibration test and explicit cutoffs are sound; the ion energy does not match the plasma result, there are no independent realizations or error bars, and the Si-rich cells are not validated.
- **Consistency between techniques (Topic 7): gap.** See I-2 and I-3.
- **Availability (Topic 8): gap.** Data on request only; no code. The complete Supplementary Information is in the preprint.

## 8. What would settle the open questions

Most decisive first. Items 1 and 2 are the smallest set that would resolve the Critical finding.

1. **An independent measurement along the wafer radius** on devices of known type: Cu morphology or content, and a defect- or composition-sensitive probe (I-1, I-2).
2. **A documented inverse fit**: the device model fitted to curves in absolute units with a stated objective, intervals for each parameter, and a test of whether parameter sets with a different Cu assumption fit equally well (I-1).
3. **Film composition and thickness at centre and edge** for a 125 W and a 200 W wafer, and the Cu dose profile (I-2, I-3).
4. **The forward prediction overlaid on Fig. 6b**: molecular-dynamics defect densities evaluated along the simulated composition and flux-ratio profiles, at the simulated ion energies, for each power (I-2).
5. **A plasma run with the sputter yield rescaled to the measured rate**, and runs at the two powers (I-2).
6. **Device simulations at the measured thickness for each deposition time** with defect parameters held fixed (I-3).
7. **Wafer-level statistics**: wafers per setting, yields with wafer-bootstrap intervals, the radial analysis with geometric wafer centres, and a prediction for held-out wafers (B-01, B-04, B-05, C-06, F-07).
8. **Variability against device area**, and current against area in absolute units per type (I-4, B-09, A-07).
9. **The averaging rule behind Fig. 6b and the corrected coefficient of Eq. (1)** (C-03, C-05).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: a multiscale framework connecting deposition conditions to device function is established | established in part |
| F-02: behaviour arises from a probabilistic cascade, not a deterministic mapping | established in part |
| A-05: clustering reveals a continuous state space of operational switching types | established |
| C-01: inverse modelling identifies vacancy density as a latent descriptor | established in part |
| C-04: the descriptor is strongly coupled to Cu redistribution and electrical response | not established |
| F-03: wafer position dominates through stoichiometry and ion-ratio gradients | established in part |

Verdict counts over the 48 claims: 14 Supported, 23 Partially Supported, 8 Unsupported, 2 Contradicted, 1 Cannot Evaluate.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Size of the data set | 1 | Supported | none | Medium |
| A-02 | SOM with 1,156 nodes | 1 | Supported | none | High |
| A-03 | Seven "emergent" regimes | 2 | Partially Supported | Minor | High |
| A-04 | 16.5 % and 17.1 % deviations | 2 | Partially Supported | Minor | Medium |
| A-05 | Continuous state space of operational switching types | 2 | Supported | none | Medium |
| A-06 | "Manifold-like organization around a finite set of emergent regimes" | 2 | Partially Supported | Minor | Medium |
| A-07 | Capacitive-like regime as "fundamentally distinct" | 2 | Partially Supported | Minor | Medium |
| A-08 | Cu "pancake" particles in earlier work | 1 | Supported | none | Medium |
| A-09 | Earlier device-level simulations | 1 | Supported | none | High |
| B-01 | Three most influential variables | 2 | Supported | none | Medium |
| B-02 | Variability within and across wafers at identical settings | 1 | Supported | none | High |
| B-03 | Within-wafer variability as a stochastic contribution | 2 | Partially Supported | Minor | Medium |
| B-04 | Resistive fraction falls with deposition time | 1 | Partially Supported | Minor | Medium |
| B-05 | Power-induced inversion | 2 | Partially Supported | Minor | Medium |
| B-06 | Conditions set occupation probabilities, not states | 2 | Supported | none | High |
| B-07 | Weak sensitivity to gas ratio | 1 | Supported | none | High |
| B-08 | Stoichiometry tuning at 0-1.25 % O2 in earlier work | 1 | Cannot Evaluate | Minor | Low |
| B-09 | Weak area dependence and defect-correlation scales | 2 | Partially Supported | Minor | Medium |
| C-01 | Vacancy density identified by inverse modelling as a latent descriptor | 2 | Partially Supported | Major | High |
| C-02 | Cu and vacancy density on a shared trajectory | 2 | Unsupported | Major | High |
| C-03 | Saturated-exponential fit, Eq. (1) | 1 | Partially Supported | Minor | High |
| C-04 | Descriptor "strongly coupled" to Cu redistribution and electrical response | 2 | Unsupported | Critical | Medium |
| C-05 | Low central values and a nonlinear rise to the edge | 1 | Supported | none | High |
| C-06 | Earlier and stronger edge rise at 125 W than at 200 W | 2 | Partially Supported | Minor | Medium |
| C-07 | Radial trend "consistent with" the observed switching types | 2 | Partially Supported | Major | Medium |
| C-08 | Deposition time as suppressing edge defect accumulation | 2 | Unsupported | Major | Medium |
| C-09 | "Defect-enabled but self-limiting redistribution process" | 2 | Unsupported | Major | High |
| D-01 | Simulated stoichiometry 1.7 at the centre falling to 1.25 at the edge | 2 | Partially Supported | Major | Medium |
| D-02 | Simulated ion flux and energy profiles | 1 | Supported | none | Medium |
| D-03 | Simulated stoichiometry said to be insensitive to the rate error | 2 | Unsupported | Major | Medium |
| D-04 | Ion-to-Si flux ratio near unity | 1 | Supported | none | Medium |
| E-01 | Incorporated Ar concentration | 1 | Partially Supported | Minor | Low |
| E-02 | Three defect types separated by an order of magnitude each | 1 | Partially Supported | Minor | Medium |
| E-03 | "Comparable range" of vacancy densities as cross-scale consistency | 2 | Partially Supported | Major | Medium |
| E-04 | Topological transition near x ≈ 1.7 | 2 | Partially Supported | Minor | Medium |
| E-05 | Simulated density and stress within experimental ranges | 1 | Partially Supported | Minor | Medium |
| E-06 | Density trend "consistent with" experimental reductions | 1 | Contradicted | Minor | Medium |
| E-07 | Robustness to the short relaxation | 1 | Supported | none | Medium |
| E-08 | MD ion energy of 35 eV "based on the plasma simulations" | 1 | Contradicted | Minor | High |
| E-09 | Electron heating not the primary origin | 1 | Supported | none | Medium |
| F-01 | A multiscale framework connecting deposition conditions to device function | 2 | Partially Supported | Major | Medium |
| F-02 | Probabilistic cascade instead of a deterministic mapping | 2 | Partially Supported | Major | Medium |
| F-03 | Wafer position acts through stoichiometry and ion-ratio gradients | 2 | Partially Supported | Major | Medium |
| F-04 | MD transition as the physical origin of the reconstructed landscape | 2 | Unsupported | Major | Medium |
| F-05 | Ensemble integration as the explanation of variability | 2 | Unsupported | Major | Medium |
| F-06 | Smaller devices expected to be more deterministic | 2 | Unsupported | Minor | Medium |
| F-07 | A framework for understanding and controlling variability | 2 | Partially Supported | Minor | Medium |
| F-08 | Power regulates where the defect-state transition develops | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Yarragolla, R. Lamprecht, T. Gergs, O. Gronenberg, H. Kohlstedt, T. Mussenbrock, J. Trieschmann, On the physical origins of switching diversity in Cu-embedded SiOx memristive devices, arXiv:2609.10799 (2026) | full_text | confirmed |
| C-002 | R. Lamprecht, L. Vialetto, T. Gergs, F. Zahari, R. Marquardt, H. Kohlstedt, J. Trieschmann, Thickness-Related Analog Switching in SiOx/Cu/SiOx Memristive Devices for Neuromorphic Applications, Advanced Engineering Materials 27, 2401824 (2025) (doi:10.1002/adem.202401824) | abstract | confirmed |
| C-003 | R. Lamprecht, O. Gronenberg, S. Yarragolla, T. Gergs, R. Marquardt, V. Witte, J. Carstensen, G. Popkirov, J. Trieschmann, L. Kienle, H. Kohlstedt, Mimicking Silent Synapse Recruitment: A SiOx/Cu-Pancake Memristive Device For Analog Neuromorphic Computing, Advanced Functional Materials 36, e77024 (2026) (doi:10.1002/adfm.77024) | abstract | confirmed |
| C-004 | C. Wu, H. Shen, R. Schroedter, C. Peng, H. Hoffman, S. Slesazeck, R. Tetzlaff, T. Mikolajick, B. Max, Reversible and Controllable Transition Between Filamentary and Interfacial Resistive Switching in HfO2-Based Memristors, Advanced Electronic Materials 12, e00644 (2026) (doi:10.1002/aelm.202500644) | abstract | confirmed |
| C-005 | F. Gul, H. Efeoglu, ZnO and ZnO1-x based thin film memristors: The effects of oxygen deficiency and thickness in resistive switching behavior, Ceramics International 43, 10770 (2017) (doi:10.1016/j.ceramint.2017.05.090) | metadata | unverified |
| C-006 | R. S. Brusa, G. P. Karwasz, G. Mariotto, A. Zecca, R. Ferragut, P. Folegati, A. Dupasquier, G. Ottaviani, R. Tonini, Structural evolution in Ar+ implanted Si-rich silicon oxide, Journal of Applied Physics 94, 7483 (2003) (doi:10.1063/1.1627956) | abstract | confirmed |
| C-007 | J. Strand, A. L. Shluger, On the Structure of Oxygen Deficient Amorphous Oxide Films, Advanced Science 11, 2306243 (2024) (doi:10.1002/advs.202306243) | abstract | confirmed |
| C-008 | E. D. van Hattum, W. M. Arnoldbik, A. Palmero, F. H. P. M. Habraken, On-line characterisation of radiofrequency magnetron sputter deposition of SiOx using elastic recoil detection, Thin Solid Films 494, 13 (2006) (doi:10.1016/j.tsf.2005.07.153) | metadata | unverified |
| C-009 | L. Simurka, R. Ctvrtlik, J. Tomastik, G. Bektas, J. Svoboda, K. Bange, Mechanical and optical properties of SiO2 thin films deposited on glass, Chemical Papers 72, 2143 (2018) (doi:10.1007/s11696-018-0420-z) | metadata | unverified |
| C-010 | V. Bhatt, S. Chandra, Silicon dioxide films by RF sputtering for microelectronic and MEMS applications, Journal of Micromechanics and Microengineering 17, 1066 (2007) (doi:10.1088/0960-1317/17/5/029) | metadata | unverified |
| C-011 | F. G. Bell, L. Ley, Photoemission study of SiOx (0<=x<=2) alloys, Physical Review B 37, 8383 (1988) (doi:10.1103/PhysRevB.37.8383) | metadata | unverified |
| C-012 | M. Lanza, H.-S. P. Wong, E. Pop, D. Ielmini, D. Strukov, et al., Recommended Methods to Study Resistive Switching Devices, Advanced Electronic Materials 5, 1800143 (2019) (doi:10.1002/aelm.201800143) | abstract | confirmed |
| C-013 | M. M. Turner, A. Derzsi, Z. Donko, D. Eremin, S. J. Kelly, et al., Simulation benchmarks for low-pressure plasmas: Capacitive discharges, Physics of Plasmas 20, 013507 (2013) (doi:10.1063/1.4775084) | abstract | confirmed |
| C-014 | D. M. Guzman, N. Onofrio, A. Strachan, Stability and migration of small copper clusters in amorphous dielectrics, Journal of Applied Physics 117, 195702 (2015) (doi:10.1063/1.4921059) | abstract | confirmed |
| C-015 | N. Tomozeiu, J. J. van Hapert, E. E. van Faassen, W. Arnoldbik, A. M. Vredenberg, Journal of Optoelectronics and Advanced Materials 4, 513 (2002) | none | unverified |
| C-016 | S. Berg, T. Nyberg, Fundamental understanding and modeling of reactive sputtering processes, Thin Solid Films 476, 215 (2005) (doi:10.1016/j.tsf.2004.10.051) | metadata | unverified |
| C-017 | T. Kohonen, Essentials of the self-organizing map, Neural Networks 37, 52 (2013) (doi:10.1016/j.neunet.2012.09.018) | metadata | unverified |
| C-018 | J. C. Fogarty, H. M. Aktulga, A. Y. Grama, A. C. T. van Duin, S. A. Pandit, A reactive molecular dynamics simulation of the silica-water interface, Journal of Chemical Physics 132, 174704 (2010) (doi:10.1063/1.3407433) | abstract | confirmed |

## Appendix C: Limits of this review

- Publisher websites (Wiley, Elsevier, AIP, APS, Springer) could not be reached from the review environment. Only Ref. [32] was read in full. Refs. [30], [31], [33], [40], [41], [45] and three benchmark sources were read as abstracts from Crossref records; Refs. [34], [38], [39], [43], [58], [14] and one benchmark source were confirmed as records only; Ref. [59] was not found.
- Statements that rest on unverified sources: the checklist benchmarks for cluster validation and for reactive sputtering are unverified judgement (P-25, P-28); B-08 is Cannot Evaluate; the experimental ranges quoted in E-05 were not checked; the transition near x ≈ 1.5 attributed to Ref. [43] was not checked.
- The full text of Ref. [31] was not read, so it is unknown whether it contains a defect-correlation scale, measured film compositions or thickness profiles that would answer parts of I-2 to I-4.
- Values taken from figures are pixel readings of filled-contour and stacked-area plots, with the uncertainties stated in the claim blocks; the yield readings for r ≈ 37-48 mm were made through a label box and are less certain.
- The data and code are not public, so nothing was recomputed from raw data.
- The supplementary material was complete; no ancillary files exist.
