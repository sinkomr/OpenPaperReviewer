# Review of "From Processing to Functionality: Engineering Accessible Material States in Cu-Embedded SiOx Memristive Devices"

| | |
|---|---|
| Paper | arXiv:2609.30047v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper sorts about 50,000 I-V curves of SiOx/Cu/SiOx devices into seven classes, maps class frequencies against process variables, translates classes into vacancy and Cu densities with a 1D device model, and runs plasma and molecular-dynamics simulations to explain the result. The empirical map stands reasonably well: radius on the wafer is the strongest recorded factor. The physical chain built on it does not. The Cu and vacancy densities are chosen simulation inputs, Cu being held constant by assumption for four classes. The "expected" density map is computed from the class yields and reproduces a geometric rather than arithmetic mean. The paper's own MD maps, read at the simulated wafer conditions, give almost no radial change in vacancy density where the reconstruction rises five to eight times (50 s); Si-Si bonding does rise, but is not linked to the reconstructed quantity. The ensemble-averaging explanation of variability is not tested and runs against how averaging normally acts.

**In plain language.** The authors have a large, useful record of how often each type of electrical behavior appears at different places on a wafer. Their explanation of why, in terms of atomic defects and copper, mostly reflects numbers put into the models. The atom-level simulation is not shown to account for the pattern it is said to explain.

## 2. What the paper establishes

- Classes of normalized I-V shape, partly separated on a self-organizing map, with one non-contiguous class (A-06); the dataset size as stated (A-01).
- Radius, deposition time and power are the three largest recorded factors, over the sampled ranges (B-01). Classes are mixed at identical settings (B-02). Resistive fractions fall with deposition time (B-03).
- In the constructed density map, the radial rise is earlier and larger at 125 W than at 200 W (C-07).
- For one condition (5 % O2), the plasma simulation gives x falling from 1.7 to 1.25 and ion flux and energy falling toward the edge (D-01, D-02).
- Method features done well as shown: hyperparameter searches are tabulated (Tables I, II); the tenfold deposition-rate shortfall is stated; MD equilibration deviations are reported in the supplement.

## 3. Main problems

### 3.1 Critical

#### I-1: The latent descriptor and its Cu coupling are model inputs (C-04, C-05, C-01, C-03)

Fig. 6a plots seven round-number parameter pairs from the companion preprint [32] (full text read, C-001). It states that n_Cu rises to 5×10^26 m^-3 at gradual switching "and is then kept constant", as an assumption about Cu particle formation. So the saturating exponential is no evidence of a shared trajectory (C-01), and the "self-limiting redistribution" (C-03) describes that assumption. No Cu redistribution is simulated (Cu is immobile in the model) or measured (C-05). The model omits topology and structure by its own description, and barriers, permittivity and prefactor change along with vacancy density (C-04). [32] also cites the present paper's radial trend when choosing its vacancy ranges. **Resolve with:** an identifiable inversion with uncertainties and an independent Cu or defect measurement.

#### I-2: The atomistic simulations are not shown to give the reconstructed landscape (E-03)

At the simulated conditions, x=1.7 (center) and 1.25 (edge), Fig. 8a gives V_O near 0.67 and at most 0.82 nm^-3 at flux ratio 1, and less at the edge if the flux ratio drops with the falling Ar+ flux (Fig. 7b). Fig. 6b at 50 s rises from about 0.13 to 1.0 nm^-3 (125 W) and 0.11 to 0.55 (200 W). The authors can reply that the coordinate is an effective descriptor, not a vacancy count (III, p. 17; V B), and Si-Si/Si-O rises about fivefold (Fig. 8b), so this is not a contradiction; but no relation between the two is given. **Resolve with:** MD densities along the radial path, including the Si-flux profile, overlaid on Fig. 6b.

#### I-3: Ensemble integration as the origin of variability (E-05, E-06)

No ensemble model or scaling test is presented. With lateral sizes orders of magnitude above the correlation length, as the text states, averaging should narrow the spread between devices; the area dependence found is below one point (Fig. 9). This is reasoning, with medium confidence: a few dominant local paths could give large spread; the paper mentions such paths (III, p. 17-18) but that is a different mechanism and neither is tested. The expectation that smaller devices behave more deterministically (E-06) rests on it. **Resolve with:** spread of a device property against area over several decades.

### 3.2 Major

#### I-4: The expected-value map is a geometric mean (C-06)

Using Fig. 5 yields and Fig. 6a densities, the arithmetic mean at 125 W, 50 s is about 0.8 (center) and 2.6 nm^-3 (edge); Fig. 6b shows about 0.13 and 1.0, matching the geometric mean (0.12, 1.1). All six conditions behave likewise. The radial rise and its power ordering remain under either mean, but are much smaller arithmetically (about 3 and 2 times at 50 s). **Resolve with:** the averaging formula.

#### I-5: The density window for memristive switching is circular (C-08)

The density map is built from the class yields, so its correlation with those yields cannot be evidence.

#### I-6: MD trends are offered as matching experiment or scale when they do not (D-09, D-06)

MD mass density rises as x falls (Fig. 8c), while the text calls this consistent with experimental density reductions and cites open volume rising with oxygen deficiency [40] (abstract, C-002) (D-09). Cross-scale agreement is only an overlap of broad ranges (D-06).

#### I-7: Transition at x≈1.7 (D-08)

The Si-Si/Si-O ratio in Fig. 8b rises smoothly, close to random-bond counting (2−x)/x; 1.7 is near the first contour level.

#### I-8: Power and time effects overstated (B-04, E-04)

At 200 W the capacitive fraction at the edge rises from 7 to 21 % with time, so the "inversion" holds only inside about 35 mm (B-04). The reconstructed map does differ with power, but power is never varied in the simulations (E-04).

#### I-9: Framework, mechanism and control claims exceed the evidence (E-01, E-02, E-08, B-05)

No forward output feeds the device model or predicts a yield (E-01). The radial trend is real in the yields, but the ion-to-particle profile is not shown, and data over 5-25 % O2 show no O2 effect while the single simulation is at 5 %; the paper's reply, that this window is poisoned-mode and insensitive to O2, rests on citations (E-02). No setting is predicted and verified (E-08). Mixed outcomes at fixed recorded settings show statistical spread, not a cascade through defect states (B-05).

#### I-10: Clustering interpretation (A-02, A-04)

Continuity is partly built into a SOM and was not tested (A-02). The 16.5 and 17.1 % deviations have no definition or baseline and compare tuned simulations (A-04).

## 4. Minor and cosmetic points

- A-03, A-05, A-07: aggregation rule, capacitive boundaries and rejected methods not shown or overstated.
- C-02: Eq. (1) needs n_min≈0.025 nm^-3; the printed 0.02 gives about 12 % error, not 2.53 %.
- D-03: growth rates behind the flux ratio are not given.
- D-04: MD uses 35 eV; simulated mean energies are 17-28.5 eV.
- D-05: thermalization order is reversed relative to Fig. S5 and Table S1.
- D-07, D-10: "one order of magnitude" is a factor 3-13; stress -456 MPa exceeds the quoted -440 MPa and is not converged.
- E-07: weak area dependence does not identify a correlation scale.
- Wording: captions of Figs. 8 and S7 give x in [0,1] for axes 1-2; "in shown in Figure 2"; "neutron (cluster)" in SI S1.1.

## 6. References

[32] supplies the parameter sets and supports them only as choices. [40] reports open volume rising with deficiency, which does not match the paper's densifying MD. [43] (abstract) supports a composition-driven electronic feature near 1.5, not a structural transition at 1.7. [44] and [45] support their uses. [31] supports in part. [38] could not be read; [37] does not settle the statement it is cited for at abstract level. [39] (abstract) studies stress in RF-sputtered SiO2; the quoted stress range is not visible in the abstract. [58] and [59] were not read.

## 7. Methods

Clustering and KDE steps are described with hyperparameters, but class aggregation, counts and uncertainties are missing, and wafer centres are fitted from the class maps. The device inversion has no identifiability test. The forward model covers one plasma condition and is not validated against film measurements. Data are on request; no code is offered.

## 8. What would settle the open questions

Smallest set for the Critical findings: (1) the inversion procedure with uncertainties, plus Cu and defect measurements across a wafer; (2) MD densities along the simulated radial path with the Si flux; (3) device spread against area. Then: state the averaging formula; simulate both powers and several O2 fractions; measure x, thickness and density against radius; release yields with counts; predict and test a new setting.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: continuous functional state space | established in part |
| B-05: probabilistic, not deterministic | established in part |
| C-04: vacancy density as latent descriptor | not established |
| C-05: coupling to Cu and electrical response | not established |
| E-01: multiscale framework | established in part |
| E-02: wafer position and plasma gradients | established in part |
| E-03: atomistic origin of landscape | not established |
| E-05: ensemble origin of variability | not established |
| E-08: framework for control | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | dataset size | 1 | Supported | none | Medium |
| A-02 | continuous functional state space | 2 | Partially Supported | Major | Medium |
| A-03 | seven regimes | 1 | Partially Supported | Minor | High |
| A-04 | deviations support robustness | 2 | Unsupported | Major | Medium |
| A-05 | capacitive segregation | 1 | Partially Supported | Minor | Medium |
| A-06 | one non-contiguous regime | 1 | Supported | none | High |
| A-07 | other clustering methods failed | 1 | Unsupported | Minor | High |
| B-01 | three dominant variables | 2 | Supported | none | Medium |
| B-02 | variability at identical settings | 1 | Supported | none | High |
| B-03 | resistive fraction falls with time | 1 | Supported | none | Medium |
| B-04 | power-induced inversion | 2 | Partially Supported | Major | High |
| B-05 | probabilistic, not deterministic | 2 | Partially Supported | Major | Medium |
| C-01 | Cu and vacancy densities correlate | 2 | Unsupported | Major | High |
| C-02 | exponential fit coefficients | 1 | Partially Supported | Minor | High |
| C-03 | self-limiting redistribution | 2 | Unsupported | Major | High |
| C-04 | vacancy density as latent descriptor | 2 | Unsupported | Critical | High |
| C-05 | coupling to Cu and electrical response | 2 | Unsupported | Critical | High |
| C-06 | expectation value landscape | 2 | Contradicted | Major | High |
| C-07 | radial increase, stronger at 125 W | 2 | Supported | none | Medium |
| C-08 | intermediate density window | 2 | Unsupported | Major | High |
| D-01 | simulated stoichiometry profile | 2 | Supported | none | Medium |
| D-02 | ion flux and energy profile | 1 | Supported | none | High |
| D-03 | flux ratio near unity | 2 | Cannot Evaluate | Minor | High |
| D-04 | MD ion energy from plasma | 1 | Contradicted | Minor | High |
| D-05 | electron thermalization times | 1 | Contradicted | Minor | High |
| D-06 | cross-scale vacancy consistency | 2 | Partially Supported | Major | High |
| D-07 | defect density hierarchy | 1 | Partially Supported | Minor | Medium |
| D-08 | topological transition at x 1.7 | 2 | Unsupported | Major | Medium |
| D-09 | density matches experiment | 2 | Contradicted | Major | High |
| D-10 | density and stress within reported ranges | 1 | Partially Supported | Minor | Medium |
| E-01 | multiscale framework | 2 | Partially Supported | Major | High |
| E-02 | wafer position and its mechanism | 2 | Partially Supported | Major | High |
| E-03 | physical origin of the landscape | 2 | Unsupported | Critical | Medium |
| E-04 | power shifts defect transition | 2 | Partially Supported | Major | High |
| E-05 | ensemble integration explains variability | 2 | Unsupported | Critical | Medium |
| E-06 | smaller devices more deterministic | 2 | Unsupported | Minor | Medium |
| E-07 | weak area dependence | 1 | Partially Supported | Minor | Medium |
| E-08 | framework for control | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yarragolla et al., arXiv:2609.10799 | full_text | confirmed |
| C-002 | Brusa et al. 2003 | abstract | confirmed |
| C-003 | Bell and Ley 1988 | abstract | confirmed |
| C-004 | Šimurka et al. 2018 | metadata | unverified |
| C-005 | Lefèvre et al. 2001 | abstract | confirmed |
| C-006 | Guzman et al. 2015 | full_text | confirmed |
| C-007 | Lamprecht et al. 2026 | abstract | confirmed |
| C-008 | Ugwumadu et al. 2023 | abstract | confirmed |
| C-009 | Strand and Shluger 2024 | abstract | confirmed |
| C-010 | Lamprecht et al. 2025 | abstract | confirmed |
| C-011 | Bhatt and Chandra 2007 | abstract | confirmed |
| C-012 | van Hattum et al. 2006 | metadata | unverified |
| C-013 | Tomozeiu et al. 2002 | none | unverified |
| C-014 | Banerjee et al. 2022 | metadata | unverified |
| C-015 | Mehonic et al. 2018 | metadata | unverified |

## Appendix C: Limits of this review

Values from figures were read from pixel colors (yields about ±2 points; densities within a color bin). The raw data, code and device-model inputs beyond [32] are not available. [58] and [59] were not read, [38] only as a record and [39] only as an abstract, so statements resting on their content are unchecked. Checklist benchmarks written for this review are judgement without a verified source. No person has checked this review.
