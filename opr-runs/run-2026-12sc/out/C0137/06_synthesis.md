# Review of "Continuous tuning of quantum critical behavior in hybrid Josephson junction arrays"

| | |
|---|---|
| Paper | arXiv:2610.40104, v1 |
| Notices on the paper | none found on the arXiv listing (read 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports critical resistivity ρ_C and temperature-scaling exponent α for gate-driven transitions in a dual-gated InAs/Al Josephson array, on one main device and a second one in the supplement. The measurements show that both quantities can be moved over a wide range by the gates, most clearly on the top-gate family, where they fall steadily toward the metallic side in both devices. The stronger reading, that at the point where the regimes meet the array approaches the self-dual resistance h/4e² and the quantum-percolation exponent, is established only in part. The main reason is that both quantities pass monotonically through those values, at different gate voltages, along one gate direction; along the other direction ρ_C is still 5.6 h/4e² at the closest point measured. The link to other systems and to scattering is also not shown. Smaller points concern the excitation controls, the short temperature window of the power laws, and the second device not confirming the frame-gate rise of α. No finding is rated Critical.

**In plain language.** The authors built a chip of tiny superconducting squares whose links can be adjusted with two voltages, and watched it change between superconducting, insulating and metallic behavior. The adjustability and the overall trends are shown. The claim that the material hits two special theoretical values at one special spot is much less clear, because the measured numbers simply sweep past them.

## 2. What the paper establishes

- Two gates with distinct actions give superconducting, insulating and metallic-like regions in one array (B-01, B-03; independence is only partial, A-01).
- Isotherm crossings exist on both gate families, from ρ_C ≈ 6 h/4e² to below h/4e² (B-04, B-05, B-06).
- The slopes at the crossings follow power laws over part of the temperature range, analysed with the standard scaling form (C-01, C-09).
- α and ρ_C vary gradually and both fall toward the metallic side, seen in two devices (C-10, D-01).
- The standard scaling analysis is correctly set up (C-01), the quoted errors are the fit errors, as stated (C-04), and α = 0.50 ± 0.04 follows the data at V_FG = −0.71 V (C-09).
- Toward negative V_FG, ρ_C rises and α moves toward the classical-percolation value in both devices (D-04).
- ρ_C below h/4e² on the metallic side is read, with suitable hedging, as normal-state transport (D-09).
- A crossover from weak localization to weak antilocalization in the depleted network (E-01), consistent with published work on spin-orbit splitting in such wells (E-05).
- Methods done well: an objective criterion for locating each crossing, raw ρ(T) and isotherms shown, an excitation series, a field-offset calibration, and a second device reported with its values.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The match to h/4e² and quantum percolation at the meeting point is a pass through, seen along one direction (C-07, C-08, D-02, D-03)

On the top-gate family (Fig. 3(c,d)), ρ_C falls from 2.25 to 0.38 h/4e² and α from 0.63 to 0.09. ρ_C ≈ 1.07 occurs at V_FG = −0.71 V, where α = 0.50 ± 0.04. α = 0.43 occurs at −0.69 and −0.65 V, where ρ_C = 0.68 and 0.56. A smooth sweep that starts above a value and ends below it must cross it. Approaching the meeting region with the frame gate (Fig. 3(b)), ρ_C is 5.6 at the last point, V_TG = −1.5 V, and the fall of α to 0.51 ± 0.07 there rests on one point. The second device's frame-gate data stop at −1.25 V and show no fall there.

The reference values also carry less weight than the wording suggests. The universality argument read in abstract does not fix h/4e² [C-002], and calculations for particular boson models give other critical values [C-003, C-004]. The exponent 0.43 comes from percolation models of quantum Hall type [C-006, C-007], with broken time-reversal symmetry, while the data are at zero field and z = 1 is assumed; a later estimate for non-interacting network models is ν = 2.593, α ≈ 0.39 [C-010]. The strongest reply is that the frame-gate data stop about 0.5 V short of the meeting point, where ρ_C has only begun to fall; that leaves the approach from that side unmeasured.

What stands: ρ_C crosses h/4e² near V_FG = −0.71 V, with α between about 0.4 and 0.5 nearby. To resolve it: show the same pair of values approached from a second direction, stable against the fit window.

#### I-2: The link to other systems and to scattering is not shown (F-03, F-04)

The classical-percolation exponent appears here together with ρ_C ≈ 6 h/4e². In the thin-film study that the paper cites, classical exponents belong to weakly disordered films with ρ_C below the universal value, and quantum exponents to ρ_C near it [C-005]; weakly disordered tantalum nitride films also show classical exponents [C-013]. Matching an exponent alone does not identify the same regime. A gated array of the same kind had already given zν ≈ 1.4 [C-014]. The attribution of the evolution to scattering and localization has no measurement at the crossing settings: mobility is at V_FG = 0 and 2.2 K, and magnetoresistance at V_TG = −4 V. To resolve it: mobility or mean free path at each crossing setting, set against ρ_C and α.

## 4. Minor and cosmetic points

- A-04: no excitation test on an SMT trajectory, although SMT data were taken at 500 mV. In the V_TG = 0 test (Fig. S1(c), values from the vector paths), at ρ ≈ 0.3 to 1.3 h/4e², 500 mV lies 14 to 52% above 100 mV and 0 to 35% above 50 mV. The metallic-side trends survive: ρ_C and α already fall between the insulating-type crossings from V_FG = −0.80 to −0.71 V (Fig. 3(c,d)).
- A-03: on the insulating side the 100 mV trace lies 8 to 28% below the 50 mV trace (Fig. S1(c)), so "no appreciable changes" is approximate.
- C-02: the slopes in Figs. S2(c) and S3(c) follow one power law over about 60 to 250 mK, not 30 to 300 mK; the Fig. 3(c) inset does better (35 mK to 0.5 K). Power laws should ideally cover several decades, and published ones often do not [C-009]. Per-point fit windows are not given (C-03: collapses use 60–220, 60–150 and 70–210 mK).
- B-02: in Fig. S3(a) the lowest traces level off below about 60 to 70 mK at small finite values; those in Fig. S2(a) mostly keep falling. An earlier paper on this platform reports an anomalous metal [C-001]; the text does not discuss saturation.
- C-06, F-01, F-02: the frame-gate trend is weak. In device 1 ρ_C is 6.1 to 6.3 down to V_TG = −0.8 V and 5.6 at −1.5 V, and α falls from 0.74 to 0.51. Device 2 follows for ρ_C (4.4 to 3.65), but its α is 0.66 ± 0.04 at 0 V and 0.74 ± 0.05 at −1.25 V (Fig. S4(a)), about 1.3 combined error bars the other way. The top-gate trends agree closely between devices.
- A-01: the gates are not fully independent (fringing fields, p. 8).
- A-02: two-terminal validation is at zero gate voltage only; the array geometry implies about 7.3 squares against 7.0 used.
- C-05: device 2 gives α = 0.66 ± 0.04 at V_TG = 0, not 0.74.
- C-11: loss of the crossing is asserted without data.
- D-05, D-08: single-subband and localization readings have no direct measurement.
- D-06: the main mobility maximum is near V_TG = −0.6 V; only a weak feature lies near −1.75 V.
- D-07: the cited work suggests from a 1D analysis that disorder might raise ρ_C [C-003].
- E-02, E-04: l_φ ≳ 1 µm exceeds the 0.65 µm period, so a single-wire formula is approximate [C-011]; the −0.2 V fit has about half the dip depth; ratios lack uncertainties.
- E-06: a WAL dip of about 2% measured away from the crossings does not show why crossings disappear.
- Two α values at V_FG = −0.5 V are unexplained. The inset y-labels in Fig. S4(c,d) appear interchanged.
- The −1.67 mT offset applied in the magnetoresistance fits is not reconciled with the offset calibration. No data availability statement.

## 6. References

All 49 references with identifiers match their records; no notices were reported. Of those read: [22] supports its use; [50] supports its use; [3], [4], [34], [45], [46] support in part; [49] could not be judged from its abstract. The remaining references were checked as records only.

## 7. Methods

The transport setup, sample recipe and fit procedure are described in useful detail. The main gaps are the few crossings around the meeting point and the absence of any scattering measurement at the crossing settings. Secondary ones are the excitation and thermometry controls, unstated per-point scaling windows with fit-only error bars, the few frame-gate points on the second device, the two-terminal geometry factor and the interference model.

## 8. What would settle the open questions

1. Denser crossings around the meeting point from both gate directions, on both devices, with α errors that include the fit window (I-1).
2. Mobility or mean free path at the crossing gate settings (I-2).
3. Excitation series on an SMT trajectory at base temperature.
4. Per-point fit windows and an electron-temperature check.
5. Deposited isotherms and code.

No finding is Critical; items 1 and 2 address the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: superconducting, insulating and metallic regimes | established |
| C-01: finite-temperature scaling analysis | established |
| D-01: ρ_C and α evolve continuously | established |
| C-10: both decrease toward the metal | established |
| D-02: ρ_C approaches h/4e² where regimes converge | established in part |
| D-03: α approaches quantum percolation there | established in part |
| C-08: both near theory values at the triple point | established in part |
| D-04: rise toward insulating behavior | established |
| F-03: connects previously reported scaling regimes | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Dual-gate tuning | 1 | Partially Supported | Minor | High |
| A-02 | Two-terminal validation | 1 | Partially Supported | Minor | High |
| A-03 | Excitation for SIT data | 1 | Partially Supported | Minor | Medium |
| A-04 | Excitation for SMT data | 1 | Unsupported | Minor | Medium |
| B-01 | Three regimes | 1 | Supported | none | High |
| B-02 | Superconducting regime | 1 | Partially Supported | Minor | Medium |
| B-03 | Metallic channels | 1 | Supported | none | High |
| B-04 | Frame-gate crossing | 2 | Supported | none | High |
| B-05 | Top-gate crossing at −0.71 V | 2 | Supported | none | High |
| B-06 | SMT crossing at −0.6 V | 2 | Supported | none | Medium |
| C-01 | Slope method | 1 | Supported | none | High |
| C-02 | Power-law range | 2 | Partially Supported | Minor | High |
| C-03 | Scaling collapse | 2 | Partially Supported | Minor | High |
| C-04 | Uncertainties as fit errors | 1 | Supported | none | High |
| C-05 | Classical-percolation regime | 2 | Partially Supported | Minor | High |
| C-06 | Decrease along the frame-gate family | 2 | Partially Supported | Minor | High |
| C-07 | Approach to quantum percolation by frame gate | 2 | Partially Supported | Major | Medium |
| C-08 | Both parameters near the triple point | 2 | Partially Supported | Major | High |
| C-09 | α = 0.50 ± 0.04 | 2 | Supported | none | Medium |
| C-10 | Decrease toward the metal | 2 | Supported | none | Medium |
| C-11 | Loss of the crossing | 1 | Unsupported | Minor | High |
| D-01 | Continuous evolution | 2 | Supported | none | Medium |
| D-02 | ρ_C approaches h/4e² at convergence | 2 | Partially Supported | Major | High |
| D-03 | α approaches quantum percolation at convergence | 2 | Partially Supported | Major | High |
| D-04 | Trend toward stronger insulating behaviour | 2 | Supported | none | Medium |
| D-05 | Single-subband regime | 2 | Unsupported | Minor | High |
| D-06 | Mobility maximum near −2 V | 1 | Partially Supported | Minor | High |
| D-07 | Disorder raises ρ_C | 2 | Partially Supported | Minor | Medium |
| D-08 | α and localization | 2 | Unsupported | Minor | High |
| D-09 | Normal transport below ρ_Q | 2 | Supported | none | Medium |
| E-01 | WL to WAL | 1 | Supported | none | High |
| E-02 | Quasi-1D model | 2 | Partially Supported | Minor | Medium |
| E-03 | Dirty limit | 1 | Supported | none | Medium |
| E-04 | l_SO/l_φ values | 2 | Partially Supported | Minor | High |
| E-05 | Spin-orbit splitting with density | 1 | Supported | none | High |
| E-06 | WAL explains lost crossings | 2 | Unsupported | Minor | High |
| F-01 | Two devices consistent | 1 | Partially Supported | Minor | High |
| F-02 | Same gate-dependent trends | 2 | Partially Supported | Minor | High |
| F-03 | Connection of scaling regimes | 2 | Partially Supported | Major | High |
| F-04 | Scattering and localization as cause | 2 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Sasmal et al., Voltage-Tuned Anomalous-Metal to Metal Transition in Hybrid Josephson Junction Arrays, Phys. Rev. Lett. 135, 156301 (2025) | full_text | confirmed |
| C-002 | M. P. A. Fisher, G. Grinstein, S. M. Girvin, Presence of quantum diffusion in two dimensions: Universal resistance at the superconductor-insulator transition, Phys. Rev. Lett. 64, 587 (1990) | abstract | confirmed |
| C-003 | M.-C. Cha et al., Universal conductivity of two-dimensional films at the superconductor-insulator transition, Phys. Rev. B 44, 6883 (1991) | abstract | confirmed |
| C-004 | M. Wallin, E. S. Sørensen, S. M. Girvin, A. P. Young, The superconductor-insulator transition in two-dimensional dirty boson systems, Phys. Rev. B 49, 12115 (1994) | abstract | confirmed |
| C-005 | M. A. Steiner, N. P. Breznay, A. Kapitulnik, The approach to a superconductor-to-Bose-insulator transition in disordered films, Phys. Rev. B 77, 212501 (2008) | full_text | confirmed |
| C-006 | D.-H. Lee, Z. Wang, S. Kivelson, Quantum percolation and plateau transitions in the quantum Hall effect, Phys. Rev. Lett. 70, 4130 (1993) | abstract | confirmed |
| C-007 | Y. Dubi, Y. Meir, Y. Avishai, Unifying model for several classes of two-dimensional phase transition, Phys. Rev. Lett. 94, 156406 (2005) | full_text | confirmed |
| C-008 | J. D. S. Witt et al., Spin-relaxation mechanisms in InAs quantum well heterostructures, Appl. Phys. Lett. 122, 083101 (2023) | full_text | confirmed |
| C-009 | S. L. Sondhi, S. M. Girvin, J. P. Carini, D. Shahar, Continuous quantum phase transitions, Rev. Mod. Phys. 69, 315 (1997) | full_text | confirmed |
| C-010 | K. Slevin, T. Ohtsuki, Critical exponent for the quantum Hall transition, Phys. Rev. B 80, 041304 (2009) | abstract | confirmed |
| C-011 | C. Texier, P. Delplace, G. Montambaux, Quantum oscillations and decoherence due to electron-electron interaction in metallic networks and hollow cylinders, arXiv:0907.3133 (2009) | full_text | confirmed |
| C-012 | A. E. Hansen et al., Spin relaxation in InAs nanowires studied by tunable weak antilocalization, Phys. Rev. B 71, 205328 (2005) | abstract | confirmed |
| C-013 | N. P. Breznay et al., Superconductor to weak-insulator transitions in disordered tantalum nitride films, Phys. Rev. B 96, 134522 (2017) | abstract | confirmed |
| C-014 | C. G. L. Bøttcher et al., Superconducting, insulating and anomalous metallic regimes in a gated two-dimensional semiconductor-superconductor array, Nat. Phys. 14, 1138 (2018) | full_text | confirmed |

## Appendix C: Limits of this review

- Raw data and code are not available. Values in Figs. 3, S1(c) and S4 were taken from the vector graphics of the figures; temperature windows in Figs. S2 and S3 were judged by eye.
- The excitation voltages of the curves in Fig. S1(c) are inferred from their colours against the colour bar.
- [C-002], [C-003], [C-004], [C-006], [C-010], [C-012], [C-013] were read as abstracts (or abstract and opening) only; [C-012] has no open copy found (OpenAlex and arXiv title search).
- Preprint versions were read for [C-001], [C-005], [C-007], [C-008], [C-009], [C-011], [C-014]; published versions were not opened. Long sources were read in the relevant passages.
- Most of the paper's background references were checked as bibliographic records only; no finding rests on their content.
