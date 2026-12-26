# Review of "From Processing to Functionality: Engineering Accessible Material States in Cu-Embedded SiO$_x$ Memristive Devices"

| | |
|---|---|
| Paper | arXiv:2609.30047, version v1 (24 Sep 2026) |
| Notices on the paper | none found (arXiv abstract page opened 2026-12-19; no correction, withdrawal or ancillary file listed) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: only arXiv and Crossref records could be reached from this session, so most cited works were read at abstract or record level (all re-opened in Phase 7), and some statements about them are marked unverified (Appendix B).

## 1. Summary

The paper analyses about 50,000 I–V curves of TiN/SiOx/Cu/SiOx/TiN devices from 50 wafers with a self-organizing map, sorts them into seven switching regimes, assigns each regime an "effective oxygen-vacancy density" and an "effective Cu density" from a one-dimensional device model, and sets the wafer-position dependence of this "defect landscape" beside a plasma simulation of the SiOx sputtering step and molecular dynamics of Ar⁺ bombardment. It concludes that device behaviour arises from "a probabilistic cascade" in a multiscale framework with the vacancy density as a latent descriptor coupled to Cu redistribution, and that large-area devices integrate over heterogeneous subdomains. What holds is the empirical map: the regime yields vary mostly with radial wafer position, less with power and deposition time, and mix several regimes at one condition (B-07, Fig. 5); the simulations give a radial composition gradient and an onset of Si–Si bonding near x ≈ 1.7 as simulation results. What does not hold is the chain that turns this into a framework. The single most important reason is that the oxygen-vacancy and Cu densities are not identified or measured: in the companion paper that supplies them they are parameters chosen for each regime, with at least eight others adjusted alongside, and the Cu plateau is an assumption, so the "latent descriptor" and its "coupling to Cu redistribution" restate the model's inputs (I-1).

**In plain language.** The authors measured many small devices that should be identical and found that they behave in several different ways, with the mix depending mainly on where on the wafer a device sits. They then used a device model with adjustable "defect" settings to give each behaviour a defect label, and a computer simulation of the sputtering plasma to suggest why the edge of the wafer differs from the centre. The map of behaviours across the wafer is solid. The defect labels were chosen to fit, not measured, and the plasma explanation was not tested against any measurement of the films, so the link from process to function is a plausible picture and not yet a demonstrated one.

## 2. What the paper establishes

- **The dataset and the map of regimes.** A large, wide-ranging set of devices (A-01), with I–V curves that can be sorted into seven classes of visibly different shape (A-04 in part; A-07, A-11 as description). The yields of the classes depend on process variables in the way Fig. 5 and Fig. 9 show: radial position is the largest of the eight recorded effects, about 2.5 times the effect of deposition time or power (B-07), the classes mix at fixed power, time and position (B-02, B-06), and resistive fractions fall with deposition time at the edge (B-04). The gas ratio and the device area have no marginal effect in this range (B-08, B-10). The radial centring procedure is reasonable (B-11).
- **The shape of the reconstructed landscape as a transformation of the map.** The radial and power dependence of ⟨n_VO⟩ is correctly read from Fig. 6b (C-09, C-10); it is derived from the yields and adds no information of its own (C-08).
- **Simulation outputs.** The plasma simulation shows a composition near x = 1.7 that falls to ≈ 1.25 at the edge, and a falling Ar⁺ flux and energy beyond 20 mm (D-01, D-05); the ion-to-Si flux ratio of about one is plausible at the centre (D-04, by my estimate from the companion paper's layer thickness).
- **The gap in the literature** is fairly stated (F-05).
- **Practices that serve the work.** Hyperparameter ranges and selected values for the SOM and the KDE are tabulated (Tables I, II); the KDE bandwidths are chosen against held-out data; the SI quantifies the sensitivity of the MD descriptors to the protocol (SI p. 47); and the paper states its limits that the plasma model underestimates the deposition rate, that the latent quantities are "effective" and that atomistic transport mechanisms "remain to be resolved".

## 3. Main problems

### 3.1 Critical

#### I-1: The "latent descriptor" is a chosen model parameter, and its coupling to Cu is an assumption (C-07; C-01, C-02, C-03, C-05, C-06, E-03)

The abstract says "inverse modeling identifies the reconstructed oxygen-vacancy density as an effective latent descriptor" that is "strongly coupled to both Cu redistribution and electrical response". Evidence: the numbers come from the companion paper (arXiv:2609.10799, read in full text, C-001). The Methods of the paper itself speak of "deriving physically plausible parameter sets that reproduce" the responses and say the model "intentionally represents the internal material state through effective defect-state coordinates only, without explicitly incorporating … atomistic network topology" (pp. 25–26). In the companion each regime has a parameter set that varies at least nine quantities together (vacancy density, Cu density, Cu layer thickness, distance to the electrode, two barrier heights, conductivity, permittivity, Poole–Frenkel prefactor); the vacancy densities "were chosen to represent capacitive-type devices in the 10²⁵ m⁻³ range, memristive behavior in the optimal 10²⁶ m⁻³ range, and more resistive-type switching at higher densities approaching 10²⁷ m⁻³", citing the present paper's wafer trend; and the Cu density is held at 5×10²⁶ m⁻³ for the four most conductive regimes by an explicit assumption. The present paper then fits a saturating exponential to those assigned pairs (Eq. 1, Fig. 6a) and reads it as a coupling (C-03, C-07) and a "self-limiting redistribution" (E-04). The two papers cite each other for the same numbers (the first version of the companion lists this paper as a manuscript in preparation). The comparison with experiment uses min–max normalized curves only (A-05). No Cu or vacancy quantity is measured in either paper, and the MD vacancy count is not mapped onto the assigned values (D-08, C-05). So the descriptor is a monotone ordering parameter of a model, and any of its co-varying parameters would order the regimes equally well. Rating, after the Phase 7 defence pass: the paper calls the quantities "effective latent descriptors … rather than direct physical concentrations", and in the companion's model the seven curve shapes are reproduced by sets ordered by this parameter, so a model-level ordering coordinate is established and the descriptor claim (C-05) is Partially Supported, Major; the coupling to electrical response (C-06) is the same kind of model-level statement and is also Major. The coupling to Cu (C-07) stays Critical: it relates two inputs, no model output depends on the relation, a plateau covers four of the seven points, and no Cu quantity is measured, so no narrower form with evidential content stands. The same holds for the premise that a defect state governs the regimes at all (C-01), the claim that the states were "retrieved" (C-02), and the link of the MD regimes to Cu behaviour (E-03). What would resolve it: an identifiability analysis, and a measurement of a vacancy-related quantity and of Cu on devices of known regime (Section 8).

### 3.2 Major

#### I-2: The attribution of the radial effect to plasma stoichiometry and ion flux is not tested (D-03, E-01, F-01, F-03)

Regime yields depend mostly on r_wafer (B-07), and a plasma simulation at one condition gives radial gradients in composition and ion flux beginning near the radius where the reconstructed landscape rises (Fig. 7; Fig. 6b). No composition, flux or thickness is measured on these wafers; the plasma model underestimates the deposition rate by about ten times, and the stoichiometry depends on the Si flux that is in error (D-03); the MD ion energy of 35 eV is not that of the plasma simulation (17–28 eV, D-06); the simulation is run at one power, O₂ fraction and time, while the power dependence is empirical (E-02). Fig. 9 and Table II show no effect of the O₂ fraction over 5–25 %, although the simulation at 5 % O₂ already gives x = 1.25–1.7, so a mechanism through x(r) would be expected to respond; and r_wafer also stands for the Cu step, TiN layers, lithography and etch (devices exist only in an octagon, Fig. S2). The MD vacancy density rises with falling x, while the simulated ion flux and energy fall towards the edge, so what the MD offers is a composition effect, which is the least certain input. A framework (F-01) and an "atomistic origin" (F-03) need a measured composition profile or a tested prediction at a second condition. What would resolve it: Section 8, items 2 and 3.

#### I-3: The "continuous functional state space" comes from the SOM and a hand-drawn partition (A-06)

A SOM orders similar curves on neighbouring neurons and smooths them (σ = 10 on a 34 × 34 grid), so a smooth U-matrix is expected whether the data are continuous or clustered. The paper tests neither continuity nor the number of regimes (A-04) and elsewhere describes "functionally distinct behavioral domains" and a "fundamentally distinct" capacitive regime (A-03, A-08). The largest distances in the map are at neurons whose normalized curves are noise (Fig. S1). What would resolve it: Section 8, item 5.

#### I-4: The "probabilistic cascade" is not demonstrated (F-02; B-03 and B-09 are Minor)

At fixed power, time and position devices fall into several classes, and adjacent devices on one wafer differ (Fig. S2 a, b, d, e), so the recorded variables do not determine the class and wafer-level settings such as Cu time cannot explain the speckle (B-03, Minor). What is not shown is that this spread is intrinsic randomness rather than local fabrication or protocol variability, nor that it arises through three stages (defect formation, defect-state evolution, regime emergence) in sequence: the stages are not tested as a chain (F-02). The yield curves (Fig. 5), the sensitivity ranking (Fig. 9) and the landscape (Fig. 6b) also carry no uncertainty, from a design in which most process variables are set per wafer (about 50 wafers) and smoothed over eight dimensions (B-09, Minor: the radial effect is estimated within each wafer and is 2.5 times the next variable, so only the small power and time effects depend on the wafer count). What would resolve it: Section 8, item 4.

#### I-5: Ensemble integration over subdomains as the explanation of variability is untested (E-06)

No spatially resolved measurement or area-scaling of the spread is shown; the one area result (Fig. 9, about 1 % change over a 25-fold range) is not what independent-subdomain averaging predicts, since class probabilities should concentrate with area, and it equally fits area-independent, localized conduction. The reply that every studied device already lies above the correlation scale does not explain the class mixture at fixed position, since devices that self-average over many independent subdomains would be nearly identical there. An abstract-level study of the same system (C-002) supports a parallel-ensemble picture for analog switching, which is a narrower statement. What would resolve it: Section 8, item 6.

#### I-6: "Controlling functional variability" is not demonstrated (F-04)

No process change guided by the framework is shown to shift the regime yields as predicted. What the data support is a statistical description of how yields depend on position, power and time.

## 4. Minor and cosmetic points

- A-02: The 1,156 SOM neurons follow a heuristic, not the hyperparameter search; "intrinsic organization" is imposed by the method.
- A-03: The darkest regions of the U-matrix coincide with noise-like prototypes (Fig. S1), not clean boundaries.
- A-04: The seven regimes are a hand-guided grouping with no stated criterion ("emergent" overstates it).
- A-05: The 16.5 % and 17.1 % deviations are undefined and have no baseline; the simulated capacitive trace in Fig. 4c is noise.
- A-08: The "capacitive" label rests on curve shape; the companion paper's identifying feature (current at V = 0) lies inside the removed |V| < 0.1 V window.
- A-09, A-10: The failure of other clustering methods and the convergence of the SOM are asserted without results; t = 10⁵ lies at the edge of the searched range.
- B-05 (Contradicted): At 200 W the capacitive share at the edge also rises with deposition time (7 → 13 → 21 %) and the memristive-family share does not rise (≈ 62 → 58 %); the stated "inversion" is not in Fig. 5.
- B-03 (Minor after the defence pass): adjacent devices on one wafer fall into different classes, which wafer-level settings cannot explain; the share of intrinsic randomness against local fabrication or protocol variability is not separated.
- B-09 (Minor after the defence pass): the KDE yields have no uncertainty or effective sample size; the cross-validated error is not reported.
- C-04: The printed Eq. (1) coefficients (n_VO^min = 0.02 nm⁻³ to one digit) do not reproduce the plotted curve at the lowest point (0.13–0.14 against 0.08 nm⁻³, using the companion's exact table values); the 2.53 % error cannot be recomputed (12 % mean deviation over the seven points).
- C-08: Fig. 6b is the yield-weighted mean of the seven assigned values; the plotted quantity matches a geometric mean, not the arithmetic "expected value" described (factor 2–7 in value).
- C-11: The cited [33] (HfO₂) and [34] (ZnO) are other oxides, read at abstract or record level only.
- D-02: The ten-fold deposition-rate discrepancy is given without numbers.
- D-06 (Contradicted): the MD uses 35 eV "based on the plasma simulations", which give 25–28 eV at the centre and 17 eV at the edge.
- D-07 (Cosmetic): DB, NBO and V_O densities differ by about 3–5× per step, not "one order of magnitude each".
- D-08: The "comparable range" of MD and assigned vacancy densities is not a discriminating test; the two highest assigned values exceed the MD maximum.
- D-09: The onset of Si–Si bonding near x ≈ 1.7 is resolved only to ±0.1 (Δx = 0.1 and σ_x ≈ 0.1) in one realization per composition; the Fig. 8 caption says x ∈ [0, 1] where the axes run 1.0–2.0.
- D-10: Simulated stress (−456 MPa) slightly exceeds the quoted range (−440 MPa), with up to 167 % protocol uncertainty.
- D-11: A single value for Ar uptake, with a 30 % spread, no dependence on dose.
- D-12: V_O changes by 19 % in the protocol test, unlike the other descriptors.
- D-13: Only the thermal effect of electrons is estimated.
- E-02: The power dependence is empirical, not predicted by the forward model.
- E-04, E-07, E-08: A "self-limiting" process follows from an assumed plateau; a flat area dependence does not show where the correlation scale lies; "best achieved by tuning the distribution of configurations" has no test.
- E-05: Devices are 2–4 decades larger than pancake or atomic scales; which correlation length matters is not given.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

- [32] (C-001, full text): supports that a one-dimensional model with assigned parameter sets reproduces the seven curve shapes; does not support that n_VO or n_Cu were identified; states the Cu plateau as an assumption and that vacancy densities were chosen with reference to this paper's trend.
- [31] (C-002, abstract only): supports the Cu pancake morphology and a parallel-ensemble picture for analog switching; nothing reached on the defect-correlation scale.
- [24] (C-003, abstract): supports that plasma parameters were linked to I–V in another oxide; the gap claim is fairly hedged.
- [33] (C-004, abstract) and [34] (C-005, record): other oxides; the abstract of [33] does not state a vacancy-density control.
- [45] (C-006, abstract): Cu energetics in amorphous SiO₂ depend on the structure; no saturation or link to vacancy density.
- [30] (C-007, abstract): the stack's response depends on Cu and oxide thickness.
- [41] (C-019, abstract): discusses the limits of the "oxygen vacancy" defect model in amorphous oxides (alumina); consistent with the paper's caution, a different oxide.
- [32], [31], [24], [33], [45], [30] and the benchmark works C-008, C-010, C-011, C-012 were re-opened in Phase 7 at the levels above; the title of [34] was corrected.
- Not opened (record only): [14], [38], [39], [43], [46]; and [34] at record level. Records match; statements that lean on them are unverified.

## 7. Methods

Eight topics (05_methods.md). Sound: tabulated hyperparameter ranges and selections; held-out selection of the KDE bandwidths; protocol-sensitivity test of the MD descriptors in the SI; open statement of the model limits. Gaps: missing process variables and thicknesses; preprocessing that turns noise-level curves into full-range traces and removes the zero-crossing region; an untested number and continuity of regimes; no uncertainty on yields; non-identified inverse step; a plasma model not compared with measurements and run at one condition; MD with one cell per composition, one ion energy different from the plasma model, and Ar⁺ only; data "upon reasonable request" and no code. Checklist: 29 items depart, 2 cannot be told for lack of detail, 2 comply (33 items; see the close-out table).

## 8. What would settle the open questions

Most decisive first. Items 1 and 2 are the smallest set that would resolve the Critical finding I-1 and the central Major finding I-2.

1. A measurement of Cu distribution (cross-sectional TEM/EDX) and of a vacancy-related quantity (for example EPR or an optical signature) on devices of known regime from the centre and the edge of one wafer; together with an identifiability analysis (profile likelihood) of the model's vacancy density with the other parameters free.
2. A measured radial profile of SiOx composition and thickness (XPS, RBS or ellipsometry) on a wafer that also has a yield map, and the plasma simulation at the experimental power, O₂ fraction and pressure with the Si flux matched to the measured growth rate.
3. A prediction from the forward chain for a new condition (another power or O₂ fraction), tested against yields and composition.
4. Wafer-level bootstrap bands on Figs. 5, 6b and 9; a variance decomposition (wafer, position, device) with Cu time, thicknesses and protocol held fixed or included.
5. Stability of the regime assignment across seeds, SOM sizes and σ; the aggregation rule and a criterion for the number of regimes; a continuity test not based on a topological map.
6. The variance of regime class and current at fixed position against device area (100–2500 µm²), or local conductive-AFM maps of a device.
7. The MD at the simulated ion energies (17–28 eV), with several cells per composition and V_O with varied definition, compared with the reconstructed ⟨n_VO⟩(r).
8. The raw I–V data and code in a repository, and the unnormalized current level of each regime.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: "a continuous stochastic functional landscape" | established in part |
| B-07: "wafer position emerges as the dominant source of systematic variability" | established |
| C-05: oxygen-vacancy density as "an effective latent descriptor" | established in part (as a model-level ordering coordinate) |
| C-06: descriptor "strongly coupled to … electrical response" | established in part |
| C-07: descriptor "strongly coupled to both Cu redistribution" | not established |
| E-01: plasma non-uniformity "defines the dominant axis of device variability" through stoichiometry and ion ratio | established in part |
| E-06: "ensemble integration across spatially heterogeneous subdomains" | established in part |
| F-01: "a multiscale framework connecting plasma-defined deposition conditions to macroscopic device functionality" | established in part |
| F-02: "a probabilistic cascade" | established in part |
| F-03: "Atomistic simulations … providing a physical origin for the reconstructed defect-state landscape" | established in part |
| F-04: "a physically grounded framework for understanding and controlling functional variability" | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | A statistically heterogeneous experimental device space comprising more than 50,000 devices designed… | 1 | Supported | none | Medium |
| A-02 | 50,000 individual I–V characteristics were analyzed using self-organizing maps (SOMs), yielding 1,156… | 2 | Partially Supported | Minor | Medium |
| A-03 | The resulting U-matrix (inter-neuron distance map; Figure 4 a) reveals a highly… | 2 | Partially Supported | Minor | Medium |
| A-04 | Hierarchical aggregation of this state space further condenses the observed variability into… | 2 | Partially Supported | Minor | Medium |
| A-05 | mean percentage deviations of 16.5 % (experiment-centroid) and 17.1 % (simulation-centroid), supporting… | 2 | Partially Supported | Minor | Medium |
| A-06 | device variability is governed not by strictly discrete categories, but by a… | 2 | Partially Supported | Major | Medium |
| A-07 | capacitive-like switching remains strongly segregated by pronounced topological boundaries (i.e., high mean… | 1 | Supported | none | Medium |
| A-08 | identifying it as a fundamentally distinct operational regime, with leakage behavior constituting… | 2 | Partially Supported | Minor | Medium |
| A-09 | Multiple clustering approaches were considered but failed to produce physically interpretable and… | 1 | Unsupported | Minor | Medium |
| A-10 | Lower training iterations (e.g., 5 × 10⁴) produced equivalent clustering results, indicating… | 1 | Unsupported | Minor | Medium |
| A-11 | This normalization ensured that clustering was primarily governed by functional curve shape… | 1 | Supported | none | High |
| B-01 | which identifies the three most influential variables governing device variability: radial device… | 2 | Supported | none | Medium |
| B-02 | substantial device variability persists both within and across wafers at identical nominal… | 1 | Supported | none | Medium |
| B-03 | The pronounced within-wafer variability indicates a substantial stochastic contribution to the switching… | 2 | Partially Supported | Minor | Medium |
| B-04 | Resistive device fractions decrease systematically with increasing deposition time across all conditions. | 1 | Supported | none | Medium |
| B-05 | increasing deposition time shifts device populations toward capacitive regimes at 125 W,… | 2 | Contradicted | Minor | Medium |
| B-06 | process conditions do not deterministically define individual switching states, but instead govern… | 2 | Supported | none | Medium |
| B-07 | wafer position emerges as the dominant source of systematic variability | 2 | Supported | none | Medium |
| B-08 | only weak sensitivity with respect to FAr/FO2 was observed within the investigated… | 1 | Supported | none | Medium |
| B-09 | To compensate for the resulting sampling bias and obtain statistically comparable cluster… | 2 | Partially Supported | Minor | Medium |
| B-10 | The weak dependence on device area within the investigated 100–2500 µm2 range | 1 | Supported | none | Medium |
| B-11 | the symmetry center was determined by minimizing their azimuthal variance, consistent with… | 2 | Supported | none | Medium |
| C-01 | The emergent switching regimes identified in Section II A suggest that the… | 2 | Unsupported | Major | Medium |
| C-02 | each switching regime is assigned a corresponding effective internal defect-state representation retrieved… | 3 | Partially Supported | Major | High |
| C-03 | Figure 6 a) reveals a correlation between Cu density nCu and oxygen… | 3 | Unsupported | Major | High |
| C-04 | With a relative error of 2.53 %, the coefficients were determined to… | 1 | Partially Supported | Minor | Medium |
| C-05 | inverse modeling identifies the reconstructed oxygen-vacancy density as an effective latent descriptor… | 3 | Partially Supported | Major | Medium |
| C-06 | This latent descriptor is strongly coupled to … electrical response, linking otherwise… | 2 | Partially Supported | Major | Medium |
| C-07 | This latent descriptor is strongly coupled to both Cu redistribution … | 3 | Unsupported | Critical | High |
| C-08 | The reconstructed ensemble averaged oxygen vacancy landscapes reveal wafer position as the… | 2 | Partially Supported | Minor | Medium |
| C-09 | At lower power, that is 125 W, the radial defect increase emerges… | 1 | Supported | none | Medium |
| C-10 | Increasing deposition time primarily acts as a secondary modulation mechanism, exerting limited… | 1 | Supported | none | Medium |
| C-11 | This radial defect-density trend is consistent with the observed distribution of switching… | 2 | Partially Supported | Minor | Low |
| D-01 | The central wafer region (up to 20 mm radius) exhibits approximately constant… | 2 | Supported | none | Medium |
| D-02 | the plasma simulations were found to underestimate the absolute SiOx deposition by… | 1 | Unsupported | Minor | Medium |
| D-03 | the simulated Ar+ ion flux and the SiOx stoichiometry represent more direct… | 2 | Unsupported | Major | Medium |
| D-04 | placing the experimentally relevant Ar+-to-Si flux ratio at approximately unity within the… | 2 | Supported | none | Low |
| D-05 | the Ar+ ion flux, which remains approximately constant near the wafer center… | 1 | Supported | none | Medium |
| D-06 | Ar ions were inserted at random lateral positions with an impact energy… | 2 | Contradicted | Minor | High |
| D-07 | silicon dangling bonds (DBs), non-bridging oxygen defects (NBOs), and oxygen vacancies VO… | 1 | Partially Supported | Cosmetic | Medium |
| D-08 | the comparable range of oxygen vacancy densities obtained from MD and effectively… | 2 | Partially Supported | Minor | Medium |
| D-09 | the Si-Si to Si-O bond ratio identifies a stoichiometry driven topological transition… | 2 | Partially Supported | Minor | Medium |
| D-10 | the simulated mass density (Figure 8 c) and residual stress (between −53.48… | 1 | Partially Supported | Minor | Low |
| D-11 | the average incorporated Ar concentration remains nearly constant at 1.23 ± 0.37… | 1 | Unsupported | Minor | Medium |
| D-12 | The resulting structural properties remained largely unaffected, whereas larger deviations were observed… | 1 | Partially Supported | Minor | High |
| D-13 | These electron processes are unlikely to constitute the primary origin of the… | 1 | Partially Supported | Minor | Medium |
| E-01 | wafer-scale plasma non-uniformity defines the dominant axis of device variability by spatially… | 3 | Partially Supported | Major | Medium |
| E-02 | power regulates where and how strongly the defect-state transition develops, with lower… | 2 | Partially Supported | Minor | Medium |
| E-03 | These growth-induced atomistic regimes subsequently define the effective defect-state landscape governing copper… | 3 | Unsupported | Major | High |
| E-04 | The observed saturated exponential coupling between this effective defect state and copper… | 2 | Unsupported | Minor | High |
| E-05 | the lateral dimensions of the investigated devices exceed plausible defect-correlation lengths by… | 2 | Partially Supported | Minor | Medium |
| E-06 | macroscopic switching behavior is argued to arise from ensemble integration across spatially… | 3 | Partially Supported | Major | Medium |
| E-07 | suggests that even the smallest studied geometries remain above characteristic defect-correlation scales… | 2 | Unsupported | Minor | Medium |
| E-08 | functional control in sputtered SiOx/Cu/SiOx-based systems is best achieved not by targeting… | 2 | Unsupported | Minor | Medium |
| F-01 | we establish a multiscale framework connecting plasma-defined deposition conditions to macroscopic device… | 3 | Partially Supported | Major | High |
| F-02 | device behavior does not emerge from deterministic process-to-performance mappings, but from a… | 2 | Partially Supported | Major | Medium |
| F-03 | Atomistic simulations reveal a stoichiometry-dependent transition between distinct material-response regimes, providing a… | 2 | Partially Supported | Major | Medium |
| F-04 | These findings shift the perspective from deterministic defect engineering toward probabilistic defect-state… | 2 | Partially Supported | Major | Medium |
| F-05 | the causal multiscale pathway linking plasma-defined growth conditions to atomistic defect formation… | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yarragolla et al., On the physical origins of switching diversity in Cu-embedded SiOx memristive devices, arXiv:2609.10799 (the paper's [32]; v1 and v2 opened) | full text | confirmed |
| C-002 | Lamprecht et al., Mimicking Silent Synapse Recruitment: A SiOx/Cu-Pancake Memristive Device For Analog Neuromorphic Computing, Adv. Funct. Mater. 36, e77024 (2026) ([31]) | abstract | confirmed |
| C-003 | Zahari et al., Correlation between sputter deposition parameters and I-V characteristics in double-barrier memristive devices, J. Vac. Sci. Technol. B 37, 061203 (2019) ([24]) | abstract | confirmed |
| C-004 | Wu et al., Reversible and Controllable Transition Between Filamentary and Interfacial Resistive Switching, Adv. Electron. Mater. 12, e00644 (2026) ([33]) | abstract | confirmed |
| C-005 | Gul and Efeoglu, ZnO and ZnO1−x based thin film memristors: The effects of oxygen deficiency and thickness in resistive switching behavior, Ceram. Int. 43, 10770 (2017) ([34]) | metadata | unverified |
| C-006 | Guzman, Onofrio, Strachan, J. Appl. Phys. 117, 195702 (2015) ([45]) | abstract | confirmed |
| C-007 | Lamprecht et al., Thickness-Related Analog Switching in SiOx/Cu/SiOx Memristive Devices for Neuromorphic Applications, Adv. Eng. Mater. 27, 2401824 (2025) ([30]) | abstract | confirmed |
| C-008 | von Luxburg, Clustering Stability: An Overview, Found. Trends Mach. Learn. 2, 235 (2010), arXiv:1007.1075 | abstract | confirmed |
| C-009 | Nadaraya, On Estimating Regression, Theory Probab. Appl. 9, 141 (1964) | abstract (one sentence) | unverified |
| C-010 | Raue et al., Structural and practical identifiability analysis of partially observed dynamical models by exploiting the profile likelihood, Bioinformatics 25, 1923 (2009) | abstract | confirmed |
| C-011 | Turner et al., Simulation benchmarks for low-pressure plasmas: Capacitive discharges, Phys. Plasmas 20, 013507 (2013) | abstract | confirmed |
| C-012 | Wilkinson et al., The FAIR Guiding Principles for scientific data management and stewardship, Sci. Data 3, 160018 (2016) | abstract | confirmed |
| C-013 | Scott, Multivariate Density Estimation: Theory, Practice, and Visualization, 2nd ed. (Wiley, 2015) | metadata | unverified |
| C-014 | Berg and Nyberg, Thin Solid Films 476, 215 (2005) ([14]) | metadata | unverified |
| C-015 | Šimurka et al., Chem. Pap. 72, 2143 (2018) ([38]) | metadata | unverified |
| C-016 | Bhatt and Chandra, J. Micromech. Microeng. 17, 1066 (2007) ([39]) | metadata | unverified |
| C-017 | Bell and Ley, Phys. Rev. B 37, 8383 (1988) ([43]) | metadata | unverified |
| C-018 | Celano et al., Nano Lett. 14, 2401 (2014) ([46]) | metadata | unverified |
| C-019 | Strand and Shluger, On the Structure of Oxygen Deficient Amorphous Oxide Films, Adv. Sci. 11, 2306243 (2024) ([41]) | abstract | confirmed |

## Appendix C: Limits of this review

- Publisher pages (Wiley, AIP, Elsevier, APS, Springer) were not reachable from this session. Only arXiv and the Crossref and arXiv record services were. Of the references, [32] was read in full text (both arXiv versions); [31], [24], [33], [30], [45], [41] and the benchmark works C-008, C-010, C-011 and C-012 at abstract level; the others at record level or not at all. Statements about [14], [34], [38], [39], [43], [46] and the benchmark sources C-009 (its one-sentence abstract does not state the point) and C-013 rest on the records and on the paper's description, and are unverified.
- Of [32], the introduction, the defect-landscape and cluster-resolved sections, and the supplementary parameter tables were read in detail; the sections on switching dynamics (its Sections 4–7) were searched by keyword and not read line by line.
- The values read off plots (Figs. 4–9) carry the reading uncertainties stated where they are used (about ±2 percentage points for the stacked yields, ±10 % on a log axis, a factor of about 1.5 for the colour reading of Fig. 8a). The comparison of ⟨n_VO⟩ with an arithmetic or geometric mean is my recomputation from such readings.
- The raw data, the cluster labels, the yields and the code were not available. No claim about the unprocessed curves, the noise floor or the current levels of the regimes could be checked.
- The review did not measure or re-simulate anything. Estimates (displacement current, Si flux for a flux ratio of one, stoichiometric deficit) use assumptions stated at the place of use.
- The Supplementary Information is bound into the PDF and was supplied; the companion papers [31] and [32] hold device and model details that this paper defers to them.
- Phase 7 was done by a separate agent; see 07_verification.md.
