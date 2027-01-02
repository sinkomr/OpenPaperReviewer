# Review of "Electrical Degradation of Vertical β-Ga2O3 Schottky Barrier Diodes Under Au-Ion Irradiation to 1.3×10^7 cm^-2"

| | |
|---|---|
| Paper | arXiv:2611.31512v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper irradiates a vertical β-Ga2O3 Schottky diode with 15 MeV/u Au ions at −100 V in two exposures, records the current throughout, and compares J–V and C–V before and 24 h after. The record of the current and the large, persistent rise in reverse leakage stand. A roughly 10% rise in on-resistance is seen on one diode with no repeatability check. The reported 15.6% loss of charge is contradicted by the paper's own C–V curves, which integrate to the same value before and after over the stated 0 to −8 V, and the lower carrier concentration appears only near zero and forward bias. The initial current step cannot come from charge made by the ions themselves, so its origin is open. The two fitted time constants are not shown to be two processes, and their increase after the second exposure depends on the fit window. The charge-trapping model is a hypothesis. The most consequential single problem is the C–V analysis.

**In plain language.** A small electronic component was bombarded with heavy gold ions, and it leaked far more current afterwards; that result is convincing. The claim that it also lost charge carriers is not supported by the paper's own plot. The explanation offered for how the current behaves over time is a plausible idea that was not tested.

## 2. What the paper establishes

- B-03: reverse leakage at −100 V rose by more than two orders of magnitude, seen both in the voltage sweep 24 h later and in the continuous time record.
- D-01, D-03: during irradiation the current rose and showed spikes and steps; after the first exposure it returned close to its starting level in about 1200 s.
- A-02, A-03: the ions pass through the epilayer and arrive at about 10 per second on the anode.
- B-04: of the three conduction forms plotted, the trap-assisted tunneling curve follows the post-irradiation data best.
- B-02: the plotted ideality factor and barrier height change little.

Sound practice: in-situ logging with a measured pre-beam baseline, two successive exposures on one device, dual C–V and J–V sweeps, and a comparison of three conduction forms.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The C–V data do not show the reported loss of carriers (C-01, C-02, C-03)

The text reports 3.27×10¹¹ cm⁻² before and 2.76×10¹¹ cm⁻² after, integrating from 0 to −8 V (p. 5). Digitizing Fig. 2g, both curves integrate to 2.77×10¹¹ cm⁻² over that range. The quoted "before" value is what the before-curve gives if the integral runs on into forward bias, to about +0.55 V (the curves end near +0.6 V); over that same range the after-curve gives 3.17×10¹¹, about 3% lower. So the quoted pair is consistent with two different upper limits. In the profile inset, the after values are lower only at depths that correspond to near-zero and forward bias (for a permittivity of 10–12.4, assumed). In every reverse-bias interval the slope of 1/C² gives an equal or higher concentration after irradiation; at equal depth near 900 nm the after value is lower by under about 10%. A removal of a few percent is plausible from published heavy-ion rates [C-001] but is not shown here. Tabulated C–V data with the integration limits would settle it.

![Fig. 2g: capacitance against voltage before and after irradiation, curves crossing near −3 V, with the apparent concentration inset](figures/fig2g_cv.png)

*The after-curve (red) lies below the before-curve (blue) near 0 V and above it from about −3 to −8 V, so the areas from 0 to −8 V nearly cancel. From Fig. 2g of Li et al., arXiv:2611.31512v1; cropped from the figure and resized.*

#### I-2: One diode, no repeatability for a 10% change (B-01)

Forward current falls about 7% and on-resistance rises about 10% on a single diode, with one up-and-down sweep before and one after; these show hysteresis within a session, not reproducibility between sessions. The abstract says "devices". The die carries many diodes (Fig. 1), but none is shown as a control or replicate. The direction may well be right; its size and its link to the beam are untested. Heavy-ion on-resistance changes in the literature appear at higher fluence in more heavily doped layers [C-001], which does not exclude this one.

#### I-3: The beam-on current is larger than the ions can supply directly (D-02)

The plateau is about 1.2 nA. Ten ions a second, each depositing even its full 2.95 GeV as electron–hole pairs at 11.24 eV each [C-006], give at most 0.43 nA; with only the charge made within 12 µm, 0.07 nA. So collection of ion-generated pairs, which is all the paper names for the abrupt step, does not account for it. Something else supplies most of the current: internal gain (the paper invokes trapped holes for later increases; a fast gain at beam-on is not excluded), current collected outside the junction (for example from ionized air around the bond wires [C-007]), or surface conduction. The second exposure starts at about the same 1.0 nA, which hints at a part that does not depend on accumulated damage, but this is not a test. A dummy bonded pad in the same beam would decide it.

#### I-4: Two time constants and their increase are not established (E-01, E-02)

A refit of the digitized first decay gives 43 and 195 s, close to the paper's values, but a stretched exponential with one parameter fewer fits equally well. For the second decay the slow time depends on the window: on equal 500 s, 700 s and 900 s windows the pairs (first, second decay) are 226/226 s, 169/147 s and 182/301 s; on the full records 195/373 s with free times. What is clear is that recovery after the second exposure was incomplete. The refits carry digitizing error of perhaps 10–20%.

#### I-5: The trapping and barrier-thinning model is untested (F-01)

No trap, trapped charge or barrier change is measured. The abrupt, flat initial step is not what a charge building up over tens to hundreds of seconds would give. If both times were thermal emission with the same prefactor, the two levels would differ by only about 0.045 eV. Temperature dependence and capacitance transients would test the model.

## 4. Minor and cosmetic points

- A-01: the text gives LET ≈ 66.6 MeV cm²/mg but Fig. 2a shows 36–38; an estimate favours the text.
- B-05: an R² ranking at one temperature, with no fitted parameters, does not single out trap-assisted tunneling [C-003, C-009].
- D-04: leakage persisted for 24 h; permanence, and whether it came from fluence or from the excursion to the 100 nA limit, are not separated.
- F-02: "improved agreement" with trap-assisted tunneling has no earlier fit to compare with.
- F-03: the data record both degradation and transients but establish no relation between them.
- Epilayer doping: Fig. 1a says 1×10¹⁶ cm⁻³, C–V gives about 1.2×10¹⁵ cm⁻³, and the 7.5 µm depletion width in Fig. 2a matches neither.
- The 24 h sweep gives about 17 nA at −100 V, twice the value at the end of the time record, which was still falling; this is not discussed.
- Labels: "Au193" in Fig. 3 (stable gold is ¹⁹⁷Au); "Beam: Au193" over the second beam-off interval; "(a.b. unit)" for seconds in Fig. 4c.
- Citations: reference 16 concerns perovskite contacts under light and does not support damage or failure by irradiation [C-005]; reference 23 reports leakage falling, not rising, after protons [C-002].

## 6. References

| Ref | Finding |
|---|---|
| 24, 19 | Support their use (abstracts) [C-003, C-004]. |
| 25 | Supports; also shows little change at 5×10⁷ cm⁻² in a more heavily doped layer [C-001]. |
| 23 | Supports in part; its leakage change has the opposite sign [C-002]. |
| 27 | Supports in part [C-008]. |
| 26, 28, 29 | Could not be judged from the abstract [C-012, C-010, C-011]. |
| 16 | Does not support [C-005]. |

## 7. Methods

In-situ measurement: a good continuous record, no control for current from outside the junction. J–V: sound same-device comparison, no repeatability. C–V: repeatable dual sweeps, but the integral and profile reading do not hold. Decay fits: curves follow the data; windows, uncertainties and alternatives are missing. Leakage models: ranking reproducible, mechanism not identified. Replication and availability: one diode, data on request.

## 8. What would settle the open questions

Smallest set for the main problems (there are no Critical findings): items 1 to 3.

1. Tabulated C–V data, integration limits, frequency; reverse-bias profiles on several diodes.
2. A dummy bonded pad or disconnected diode in the same beam at the same bias.
3. Several irradiated and unirradiated diodes from the same die.
4. Decay fits with stated windows and uncertainties, equal windows, compared with a stretched exponential.
5. Temperature-dependent I–V and decay measurements, and capacitance transients.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: degraded forward conduction, higher on-resistance | established in part |
| B-03: enhanced reverse leakage | established |
| C-02: reduced apparent carrier concentration | established in part |
| D-01: current increases and spikes | established |
| E-01: fast and slow components | established in part |
| E-02: time constants increased | established in part |
| F-01: charge-trapping barrier model | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | LET about 66.6 | 1 | Partially Supported | Minor | High |
| A-02 | ions traverse drift layer | 1 | Supported | none | High |
| A-03 | about 10 ions per second | 1 | Supported | none | High |
| B-01 | degraded forward conduction | 2 | Partially Supported | Major | Medium |
| B-02 | n and barrier height | 1 | Supported | none | Medium |
| B-03 | enhanced leakage | 2 | Supported | none | High |
| B-04 | R² ranking | 1 | Supported | none | Medium |
| B-05 | TAT contribution | 2 | Partially Supported | Minor | Medium |
| C-01 | 15.6% charge reduction | 2 | Contradicted | Major | High |
| C-02 | reduced apparent concentration | 2 | Partially Supported | Major | High |
| C-03 | carrier removal or compensation | 2 | Unsupported | Major | High |
| D-01 | current increases and spikes | 1 | Supported | none | High |
| D-02 | step from collected pairs | 2 | Contradicted | Major | Medium |
| D-03 | recovery after first exposure | 1 | Supported | none | High |
| D-04 | permanent degradation | 2 | Partially Supported | Minor | Medium |
| E-01 | two components | 2 | Partially Supported | Major | Medium |
| E-02 | longer time constants | 2 | Partially Supported | Major | Medium |
| F-01 | trapping and barrier model | 3 | Partially Supported | Major | Medium |
| F-02 | consistency, improved agreement | 2 | Unsupported | Minor | High |
| F-03 | insight into relationship | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ai et al. 2021, Ta irradiation (ref 25) | full_text | confirmed |
| C-002 | McGlone et al. 2023, protons (ref 23) | full_text | confirmed |
| C-003 | Zhang et al. 2025, Kr (ref 24) | abstract | confirmed |
| C-004 | Gui et al. 2025, Kr (ref 19) | abstract | confirmed |
| C-005 | Chen et al. 2022, perovskite contacts (ref 16) | abstract | confirmed |
| C-006 | Nielsen and Fischetti 2026, pair-creation energy | full_text | confirmed |
| C-007 | Kanematsu, W values | full_text | confirmed |
| C-008 | Tak et al. 2020 (ref 27) | full_text | confirmed |
| C-009 | Bu et al. 2025 (ref 9) | abstract | confirmed |
| C-010 | Potì et al. 2004 (ref 28) | abstract | confirmed |
| C-011 | Tak et al. 2021 (ref 29) | abstract | confirmed |
| C-012 | Yadav et al. 2019 (ref 26) | abstract | confirmed |

## Appendix C: Limits of this review

- All re-analysis uses curves digitized from the figure images; the authors' data were not available.
- The permittivity, air-ionization inputs (air LET, collecting volume), mobility and attempt frequency are assumed where the paper gives none.
- Every source the review cites was opened, but references 16, 19, 24, 26, 28, 29 and 9 as abstracts only. Publisher pages were not all tried; the Texas A&M beam tables and the MDPI copy of ref 29 were refused by this session's network settings.
- Ref 25 was read as arXiv v1; ref 23 as the repository manuscript. Full texts were read in the passages that bear on this review.
- References 2–8, 10, 12–14, 17, 18 and 20 were not checked.
- No search for later work testing this paper's claims was needed or made; the paper is a recent preprint.
- The checklist items marked as unverified judgement (P-17 to P-19) have no verified benchmark.
