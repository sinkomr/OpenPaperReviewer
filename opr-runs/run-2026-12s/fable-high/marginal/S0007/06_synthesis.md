# Review of "Superconducting Fluctuation Driven Quantum Transport in Bi2Sr2CaCu2O8+δ Thin Films"

| | |
|---|---|
| Paper | arXiv:2611.09510, version v1 (6 Nov 2026) |
| Notices on the paper | none found on the arXiv listing (checked 2026-12-21). The listing's comment says the central inferences and figures changed significantly from an earlier preprint, arXiv:2511.00803, which was not read. |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports resistance, current–voltage, magnetoconductance and Hall measurements on sputtered, polycrystalline Bi-2212 films and argues that superconducting fluctuations (SF) govern the low-field magnetoconductance near the transition, that a narrow window above the fluctuation regime shows a weak-antilocalization (WAL)-like cusp, that the transition is of Berezinskii–Kosterlitz–Thouless (BKT) type, and that the Hall resistance reverses sign at the onset of superconductivity. The measured magnitudes do show that a superconductivity-related contribution dominates the magnetoconductance near the transition, which is the paper's main thesis. The secondary thesis does not hold as written: the "WAL" window is defined by the absence of fluctuations, yet the paper's own normal-state fit puts 0.1–0.4 mS of fluctuation excess conductance in that window, more than a hundred times the cusp being fitted, and the HLN formula used there is the low-field form of the paper's own Maki–Thompson fluctuation term, so the fit cannot tell the two apart. The BKT and two-dimensionality conclusions rest on fits that a broadened transition would also satisfy, and the control was measured only at 2 K. Fitted values are given without uncertainties and many disagree between text, figures and tables.

**In plain language.** Near the temperature where these films become superconducting, a small magnetic field changes their electrical conductance a great deal, and the paper is right that superconductivity is behind this. The paper also says that slightly warmer there is a separate window where a different, non-superconducting quantum effect takes over. Its own data show that the superconducting contribution is still present in that window, and the curve used to identify the other effect has the same mathematical shape as the superconducting one, so the separate window is not demonstrated. Several other conclusions (the type of transition, the meaning of the Hall signal) are possible but not shown.

## 2. What the paper establishes

- **A large, superconductivity-related low-field magnetoconductance** (C-01, C-04, and the part of C-07, F-01 and F-02 that stands). Three superconducting films show a negative cusp in ΔG(B) that grows by about four orders of magnitude on cooling from 90–110 K into the transition and reaches about half the total conductance in 0.8 T at 68 K. A correction of order e²/h could not do this. A fluctuation expression with a free amplitude follows the curves at the temperatures shown.
- **A cusp with HLN-type field dependence at 82 and 90 K** (D-01), sub-quadratic in field (D-02), reproduced by a two-parameter curve to about 2%, with a residual plot provided.
- **Vanishing dissipation near 66–67 K in sample B18 by two analyses** (B-05, B-08, B-09 in their narrower forms): a Halperin–Nelson-type fit and a high-current I–V exponent point to the same temperature. These are, as the abstract says, signatures consistent with BKT.
- **A Hall sign reversal within the resistive transition of one film, vanishing with the resistance** (E-01, E-03), with a normal-state Hall resistance of sensible size.
- **Standard measurement practice where described** (A-04, A-05): four-terminal delta-mode measurement and antisymmetrized Hall signal. A second sample's full magnetoconductance set, a non-superconducting film, per-sample growth parameters and one residual plot are provided, which is more than many transport papers show.
- The films are predominantly Bi-2212 (A-01, in part).

## 3. Main problems

### 3.1 Critical

#### I-1: The WAL window is not established, and its premise is contradicted by the paper's data (D-03, D-04, D-05, D-07, D-11, C-02, F-02)

The abstract places a WAL-like cusp "in the narrow temperature window well above Tc where SF does not exist" (D-03), and the text concludes that at 80–90 K "quantum interference effects dominate the low-field transport" (D-04).

*The premise.* The paper defines the fluctuation contribution as conductance in excess of a linear normal state (Eqs. 1–2) and gives that normal state for sample B08D: R0 = 193.89 Ω, A = 0.7606 Ω/K (Fig. S3a). It predicts 256.3 Ω at 82 K and 262.3 Ω at 90 K; Fig. 2h shows 234 ± 3 Ω and 255 ± 3 Ω. The excess conductance is 0.37 mS and 0.11 mS, ten and three times e²/h, and about 140 and 130 times the cusp amplitudes fitted with HLN at those temperatures (2.65 and 0.82 µS at 0.8 T). For the other fitted film, B18, the paper itself assigns T/Tc up to 1.31 to fluctuations; the B08D "WAL" window is T/Tc = 1.23–1.35. Fluctuations are present in the window by the paper's own definition and its own second sample.

*The attribution.* For fields well below B_SF = 2k_B·T·ln(T/Tc)/(πeD), which exceeds 9 T here, the paper's Maki–Thompson expression (Eq. 14) reduces to the HLN expression (Eq. 9) with α′ equal in magnitude to the MT amplitude; the fits stop at 0.8 T. The paper's own references say so: "The MT term has the same form as weak anti-localization in the strong spin-orbit limit but differs by a pre-factor" [C-001]; MT and localization "have similar magnetic field dependence" [C-002]; "Separation of the various terms … is difficult" [C-006]. A good HLN fit therefore does not select WAL over fluctuations. The paper grants this in places (the introduction; "WAL-like", p. 5), but p. 6, the "WAL" band of Fig. 2h, the "WAL dominated regime" of SI p. 15 and Table S3 assert the mechanism. The fitted parameters point to fluctuations: α′ falls from 3.76 to 0.85 to 0.15 between 80, 82 and 90 K (D-05), where an interference prefactor would be constant; the fitted lφ rises with temperature (21.9, 27.5, 34.8 nm) and is at or below the 35 nm thickness, outside the paper's own condition for a 2D formula (C-02); ΔG is the conductance of a bar of unstated geometry, so "α′ below unity" is undefined; and Eq. (9) as printed gives the opposite sign of magnetoconductance for positive α′. Coexistence at 80 K (D-07) is inferred from one temperature without fitting the combined Eq. (8). In B18 the window rests on one noisy curve at 110 K, and the 105 K panel shows ΔG = −48 mS for a sample whose whole conductance is about 4.5 mS (D-11). The summary claim of a "narrow precursor regime" of interference (F-02) inherits this.

*What would resolve it.* Eq. (8) fitted at every temperature on sheet conductance, with the HLN coefficient and its uncertainty reported against temperature; the excess conductance plotted through the window. If the HLN coefficient is not needed once the MT term is included, the window is the tail of the fluctuation regime, which would extend the paper's main thesis.

### 3.2 Major

#### I-2: BKT transition and two-dimensionality are compatible with the data but not demonstrated (B-06, B-08, B-09, B-11, B-14)

The inference from fit quality to vortex unbinding (B-06) is not valid for a three-parameter form on the foot of one transition. The I–V exponent (B-08) is the local slope over 0.3 decade at the highest currents of curves that are bent on the log–log plot, where the current itself has raised V/I several-fold; the paper's own refs. [24] and [41] state that exponents from the high-power regime are unreliable or unrelated to BKT, and that such curves can arise from inhomogeneity [C-003], [C-004]. T_BKT/Tc is 0.88, 0.60 and 0.95 in three films, a spread the paper does not explain. By the estimate used in [C-003], the first two need sheet resistances of 3–10 kΩ per independent 2D sheet; the bars measure a few hundred ohms, which reaches that scale only if every CuO2 bilayer conducts as a separate sheet, so the estimate neither excludes nor supports the claimed values until the geometry and the layer coupling are stated. The 26 K wide "BKT regime" of B08D (B-14) rests on an extrapolation 15 K below its fit window and on no second probe. Two-dimensionality (B-11) is supported by a length taken from the 2D fit itself. A polycrystalline film with a spread of local Tc would give the same R(T) foot and I–V curves. Resolution: low-current pulsed I–V over two decades, a superfluid-stiffness measurement, sheet resistances, and field-angle dependence.

#### I-3: The control cannot carry the inference drawn from it (D-09, D-10)

One non-superconducting film is shown, at 2 K only, where it has a positive (weak-localization-type) magnetoconductance. It is 120 nm thick, insulating, and 10–10³ times more resistive than the others. Nothing is shown at 80–110 K. What the four films do show is that the negative cusp accompanies superconductivity, which favours a fluctuation origin of the cusp over WAL. The abstract's inference that WAL "emerges only in conjunction with superconducting fluctuations" also conflicts with its previous sentence, which places the window where fluctuations do not exist. Resolution: the control's ΔG(B) at 80–110 K, or a matched film with superconductivity suppressed.

#### I-4: Dominance of superconductivity is shown; the specific fluctuation mechanism and its range are not (C-07, F-01)

The fits use a coefficient C introduced "to improve the agreement", on a conductance of unknown geometry, at temperatures where the film's conductance is 1.25 to five times its normal value, so the perturbative AL and MT formulas are used outside the regime of small corrections. For the other film the SI itself attributes the cusp below Tc to vortices. Flux flow or a field-shifted broadened transition would give the same curves. Resolution: sheet-conductance fits with the AL amplitude fixed by theory, and a magnetization measurement above Tc as in [C-001].

#### I-5: The Hall sign reversal is the known vortex-state anomaly, and its link to the WAL-like window is not shown beyond proximity (E-05, E-06)

By Fig. 3b the reversal is at 78 K and the negative Hall resistance spans 55–78 K, inside the resistive transition; ref. [52] reports the same anomaly in bulk and thin Bi-2212 and analyses it with vortices and fluctuations [C-005], as the paper's own p. 6 partly acknowledges. It is not evidence of a change in "the dominant carrier response". Panels (a) and (b) of Fig. 3 place the reversal about 20 K apart. By Fig. 3b the Hall resistance is positive throughout the 80–90 K window but falls by about half across it on cooling and reverses 2 K below it: the WAL-like cusp and the Hall anomaly are adjacent in one film, as any two effects of the same transition would be, and nothing relates them further. Resolution: reconciled temperature labels, a second film, both quantities on one temperature axis, and a quantitative comparison with ref. [52].

#### I-6: Reproducibility across samples is qualitative only (F-03)

The same reduced temperatures (T/Tc = 1.23–1.31) are assigned to SF in B18 and to WAL in B08D; the cusp at T/Tc ≈ 1.24 differs more than thirty-fold in relative size; T_BKT/Tc ranges from 0.60 to 0.95; Table S3 disagrees with the text on Tc and T_BKT; B06C is marked as showing coexistence with no fit. Resolution: all fitted quantities of all films on a common T/Tc axis.

## 4. Minor and cosmetic points

- τ and τφ cannot be extracted separately from Eq. (6): they enter only through one additive constant (B-02, B-12). Two different pairs are attributed to the same analysis, and one value lies outside the stated constraint range.
- Fitted amplitudes said to agree with the literature are not reported (B-03).
- Tc and T_BKT are quoted to four digits without uncertainties and with conflicting values (B-01, B-05, B-13); the "0.8 K discrepancy" and its explanation have no basis without uncertainties (B-10).
- The range of D does not follow from the quoted Hc2 range through Eq. (13), and the fitted D drifts tenfold with temperature (C-03); lφ and τφ carry no uncertainties and lφ is not monotonic in temperature (C-05, C-06). The fitted τφ (10⁻¹¹–10⁻⁹ s at 68–110 K) is 10²–10⁴ times ħ/k_BT; this review did not verify a limit and flags the scale for an expert.
- "HLN fails below 80 K" has no fit shown below 80 K (D-06). The spin–orbit origin of WAL is a conjecture, and the control shows weak localization (D-08).
- I–V panel temperatures differ between caption and colour bars; V/I in the ohmic regime is less than half of R(T) at the same nominal temperature (B-07).
- Growth conditions in the text match no sample in Table S2 (A-03); thickness values conflict (A-02); phase purity is not shown (A-01).
- The Hall data are from one film (E-01); "hole-like to electron-like" misreads a vortex-state signal (E-02); the mechanism attributed to ref. [52] is worded differently from the source's (E-04, cosmetic).
- The novelty statement that fluctuations in BSCCO were studied only spectroscopically is contradicted by the paper's own Table S1 and reference list (F-04).
- Ref. [24] does not report a WAL/WL-to-SF crossover (F-05, cosmetic); refs. [6]/[7] and [8]/[43] are duplicates.
- Nanofabrication suitability is asserted without a patterned device (F-06); the implication for cuprates in general rests on three polycrystalline films (F-07).
- The residual of Fig. S6 is described as random; it is structured and exactly even in B, which shows the ΔG data were symmetrized without this being stated. The arXiv listing's abstract is truncated.

## 5. Concerns raised at intake

Not applicable: this is a standard review and no concerns were given.

## 6. References

Five references were read in full as arXiv preprints, plus a sixth for one point.

- Refs. [6]/[7] (Wang et al.) [C-001] and ref. [5] (Yadav et al.) [C-002]: support the sentences they are attached to (coexistence of localization and fluctuations has been reported; the formulas are theirs) — supports in part. Both state that the Maki–Thompson and localization terms share one field dependence and separate them by joint fits on sheet conductance, which the paper does not do.
- Ref. [24] (Weitzel et al.) [C-003]: does not support its use. It reports no WAL/WL-to-SF crossover, and it argues that I–V exponents alone, especially from the high-power regime, do not establish BKT.
- Ref. [41] (Venditti et al.) [C-004]: supports in part. I–V curves are informative, but its criteria point to inhomogeneity for rounded transitions with nonlinearity above the zero-resistance temperature.
- Ref. [52] (Zhao et al.) [C-005]: supports in part. The Hall sign reversal near Tc is a known vortex-state effect in this compound; the source analyses it through vortex-core charge and fluctuations, with weak pinning as one ingredient, and does not name the Lorentz force.
- Ref. [47] (Harris et al.) [C-006]: read for the statement that separating WAL from fluctuation magnetoresistance is difficult.

Record checks: 34 of 37 references looked up by DOI match as cited; refs. [34] and [49] were not checked (no identifier at hand); Crossref lists a correction on the record of ref. [25], which was not opened and is used only as background. Not opened: the theory originals [27]–[33], [39], [40], and the sources of the Hc2 and scattering-time ranges [34]–[36], [48], [49]; no verdict rests on them.

## 7. Methods

- Conversion to conductance (Topic 1): gap. The Hall-bar geometry and measurement currents are not given, so all fitted amplitudes carry an unknown factor; undisclosed symmetrization of ΔG. Four-terminal delta-mode measurement and a fixed fit window are sound.
- R(T) fluctuation fit (Topic 2): gap. Unidentifiable τ and τφ, free unreported amplitudes, no uncertainty on the Tc that sets ε in every later fit. Fixing the normal state from a separate fit is sound.
- Model selection (Topic 3): gap. Each temperature is given to one of two models that coincide in the fitted field range; the combined model is not fitted.
- Two-dimensional formulas (Topic 4): gap. The paper's own length criterion fails at 78–90 K; only perpendicular fields.
- BKT analysis (Topic 5): gap. Exponent from the wrong current regime; no stiffness; no sheet resistance.
- Controls and alternatives (Topic 6): gap. Unmatched control at 2 K; ordinary alternatives from the paper's own references untested.
- Internal consistency (Topic 7): gap. Fifteen disagreements between text, figures and tables are tabulated in `05_methods.md`.
- Uncertainty, replication, availability (Topic 8): gap. No uncertainties; no data statement. Showing three films and tabulating their growth is sound.

## 8. What would settle the open questions

Most decisive first; the first two are the smallest set that would resolve the Critical finding.

1. **Fit Eq. (8) (AL + MT + HLN together) on sheet conductance at every temperature**, giving the Hall-bar dimensions, and report the HLN coefficient with its uncertainty against temperature for both films. A constant, non-zero coefficient would support WAL; a coefficient consistent with zero would make the window the fluctuation tail.
2. **Plot the excess conductance 1/R − 1/(R0 + A·T) through 80–110 K** for B08D and B18, to show directly whether fluctuations are absent anywhere.
3. Measure the control film's ΔG(B) at 80–110 K, or de-oxygenate a superconducting film and repeat.
4. Low-current, pulsed I–V over at least two decades, with a superfluid-stiffness measurement on the same film, and the sheet resistance.
5. Magnetoconductance in tilted and parallel field, to test dimensionality and to separate orbital from other contributions.
6. Fits with the AL amplitude fixed by theory, and a magnetization measurement above Tc.
7. A single table of per-sample Tc, T_BKT, thickness and growth conditions with uncertainties; corrected labels for Fig. 1d,e, Fig. 3 and Fig. S2f.
8. All fitted quantities of the three films on a common T/Tc axis.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: SF is the dominant mechanism governing MC across the transition regime | established in part |
| F-02: fluctuation and vortex physics govern; interference confined to a narrow precursor regime | established in part |
| D-03: a window well above Tc where SF does not exist | contradicted |
| D-04: a WAL regime at 80–90 K where quantum interference dominates | not established |
| B-09: two analyses confirm a BKT transition | established in part |
| B-11: the film is a quasi-two-dimensional superconductor | established in part |
| D-09: non-superconducting control shows no WAL-like feature | established in part |
| D-10: WAL emerges only in conjunction with SF | established in part |
| E-05: Hall sign reversal marks a reorganization of transverse transport at the onset of superconductivity | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 2212 phase by XRD and TEM | 1 | Partially Supported | Minor | Medium |
| A-02 | Thickness range | 1 | Partially Supported | Minor | High |
| A-03 | Growth and annealing conditions | 1 | Contradicted | Minor | High |
| A-04 | Instrumentation | 1 | Supported | none | High |
| A-05 | Antisymmetrization of the Hall signal | 1 | Supported | none | High |
| B-01 | Mean-field Tc of B18 | 2 | Partially Supported | Minor | High |
| B-02 | τ and τφ from the R(T) fit | 2 | Unsupported | Minor | High |
| B-03 | Amplitudes consistent with earlier analyses | 1 | Unsupported | Minor | High |
| B-04 | Transport at 78–100 K governed by SF | 2 | Partially Supported | Minor | Medium |
| B-05 | T_BKT of B18 from the Halperin–Nelson fit | 2 | Partially Supported | Minor | High |
| B-06 | The fit implies vortex–antivortex unbinding | 2 | Unsupported | Major | High |
| B-07 | Ohmic I–V above 77 K | 1 | Partially Supported | Minor | Medium |
| B-08 | T_BKT from the I–V exponent | 2 | Partially Supported | Major | High |
| B-09 | Two analyses confirm a BKT transition (headline) | 2 | Partially Supported | Major | High |
| B-10 | Origin of the 0.8 K difference | 2 | Unsupported | Minor | High |
| B-11 | Quasi-two-dimensional superconductor (headline) | 2 | Partially Supported | Major | Medium |
| B-12 | τφ ≫ τ from the R(T) analysis | 2 | Unsupported | Minor | High |
| B-13 | T_BKT of B08D | 2 | Partially Supported | Minor | High |
| B-14 | A BKT regime from 39.9 K to 66.5 K | 2 | Unsupported | Major | Medium |
| C-01 | A low-field cusp over a broad temperature range | 1 | Supported | none | High |
| C-02 | Two-dimensional theories are appropriate | 2 | Partially Supported | Major | Medium |
| C-03 | Range of the diffusion constant | 1 | Partially Supported | Minor | High |
| C-04 | The SF model describes the MC at 68–78 K | 2 | Supported | none | High |
| C-05 | lφ grows on cooling and signals long-range coherence | 2 | Partially Supported | Minor | High |
| C-06 | Dephasing time from the MC fits | 2 | Partially Supported | Minor | Medium |
| C-07 | Fluctuation Cooper pairs dominate below about 80 K | 2 | Partially Supported | Major | Medium |
| D-01 | HLN describes ΔG(B) at 82–90 K | 2 | Supported | none | High |
| D-02 | HLN fits better than a quadratic | 1 | Supported | none | High |
| D-03 | SF does not exist in the WAL window (headline) | 2 | Contradicted | Critical | High |
| D-04 | A WAL regime where quantum interference dominates (headline) | 3 | Unsupported | Critical | High |
| D-05 | α′ below unity is consistent with WAL | 3 | Unsupported | Major | High |
| D-06 | HLN fails below 80 K | 1 | Partially Supported | Minor | High |
| D-07 | SF and WAL coexist near 80 K | 2 | Unsupported | Major | High |
| D-08 | Spin–orbit origin of the WAL | 2 | Unsupported | Minor | Medium |
| D-09 | The control shows no WAL-like feature (headline) | 1 | Partially Supported | Major | High |
| D-10 | WAL emerges only together with SF (headline) | 2 | Partially Supported | Major | High |
| D-11 | A WAL window at 100–110 K in B18 | 3 | Unsupported | Major | High |
| E-01 | A sign reversal of R_xy | 1 | Partially Supported | Minor | High |
| E-02 | Carriers change from hole-like to electron-like | 2 | Unsupported | Minor | High |
| E-03 | R_xy vanishes with the resistance | 1 | Supported | none | Medium |
| E-04 | Earlier reports of the sign reversal | 1 | Partially Supported | Cosmetic | Medium |
| E-05 | A reorganization of transverse transport at the onset of superconductivity (headline) | 2 | Partially Supported | Major | High |
| E-06 | Correlated appearance of WAL-like MC and Hall sign reversal | 2 | Partially Supported | Major | Medium |
| F-01 | SF is the dominant mechanism governing MC across the transition regime (headline) | 2 | Partially Supported | Major | Medium |
| F-02 | Fluctuation and vortex physics govern; interference is confined to a narrow precursor regime (headline) | 2 | Partially Supported | Major | High |
| F-03 | Reproducibility across samples | 2 | Partially Supported | Major | High |
| F-04 | SF in BSCCO previously seen only spectroscopically | 2 | Contradicted | Minor | High |
| F-05 | Crossovers reported in NbN, TiN and Sn1−xInxTe | 1 | Partially Supported | Cosmetic | High |
| F-06 | Suitability for nanofabrication and devices | 1 | Unsupported | Minor | High |
| F-07 | Implication for theory of cuprate transport | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Wang et al., Observation of coexisting weak localization and superconducting fluctuations in strained Sn1-xInxTe thin films, arXiv:2112.01569; Nano Lett. 22, 792 (2022). The paper's refs. [6], [7] | full_text | confirmed |
| C-002 | S. Yadav et al., Interplay between superconducting fluctuations and weak localization in disordered TiN thin films, arXiv:2410.05950; Nanoscale 16, 20319 (2024). The paper's ref. [5] | full_text | confirmed |
| C-003 | A. Weitzel et al., Sharpness of the Berezinskii-Kosterlitz-Thouless transition in ultrathin NbN films, arXiv:2303.10639; Phys. Rev. Lett. 131, 186002 (2023). The paper's ref. [24] | full_text | confirmed |
| C-004 | G. Venditti et al., Non-linear IV characteristics in two-dimensional superconductors: Berezinskii-Kosterlitz-Thouless physics vs inhomogeneity, arXiv:1905.01221; Phys. Rev. B 100, 064506 (2019). The paper's ref. [41] | full_text | confirmed |
| C-005 | S. Y. F. Zhao et al., Sign reversing Hall effect in atomically thin high temperature superconductors, arXiv:1809.06944; Phys. Rev. Lett. 122, 247001 (2019). The paper's ref. [52] | full_text | corrected |
| C-006 | D. T. Harris et al., Superconductivity-localization interplay and fluctuation magnetoresistance in epitaxial BaPb1-xBixO3 thin films, arXiv:1801.03864; Phys. Rev. Materials 2, 041801 (2018). The paper's ref. [47] | full_text | confirmed |

## Appendix C: Limits of this review

- All six sources were read as arXiv preprints, not as the published versions; for [C-005] the supplementary information was not available, and the Comment and Reply on it were not read.
- The earlier preprint that the arXiv comment refers to (arXiv:2511.00803) was not read.
- Values read from plots carry the stated reading uncertainties. The verification phase re-read the plot values behind the Critical and Major findings (Figs. 1d–f, 2b–h, 3b, S2, S3a, S5, S6); other plot readings were not re-checked. The temperature assignment of the curves in Fig. 3a was made by matching curve colour to the colour bar (± 3 K).
- The estimate of the T_BKT–Tc0 separation uses the formula that [C-003] applies to a disordered NbN film, an assumed aspect ratio of order one, and a bilayer spacing taken from recollection; it does not decide between a single sheet and independent bilayers, and no verdict rests on it.
- The scale of the fitted dephasing times against ħ/k_BT, and the Bi-2212 lattice constants used in one sanity check, are from recollection and were not verified; no verdict rests on them.
- No raw data were available, so no fit could be repeated.
- The theory originals and the sources of the quoted parameter ranges were not opened (listed in section 6).
- The paper's refs. [34] and [49] could not be record-checked.
