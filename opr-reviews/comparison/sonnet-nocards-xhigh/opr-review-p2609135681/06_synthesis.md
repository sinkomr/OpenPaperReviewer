# Review of "Disorder-driven transport in ZrN thin films grown by ion-beam-assisted sputtering"

| | |
|---|---|
| Paper | arXiv:2609.13568, version v1 (M. DiPreta, S. Jiang, S. Kruhlov, Y. Li, V. Novosad, T. Polakovic) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-15: no correction, withdrawal or retraction notice, no journal reference) |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (modified: all technique and claim checklist cards removed for an ablation test; see prompt.md) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: xhigh |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial. Eleven outside sources were opened (five at abstract level only, six in full text) and seven could be seen only as bibliographic records; the statements that rest on those seven are marked as unverified below.

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It is a draft for a qualified person to check, not a final judgement. The whole method was run by one agent in one context, with no sub-agent and no human check.

## 1. Summary

The paper grows 200 nm ZrN films by ion-beam-assisted sputtering, varies nitrogen flow, power and substrate temperature, and reports that sheet resistance rises and Tc falls with nitrogen flow; that the normal-state resistance is described by 3D Mott variable-range hopping (VRH) with a characteristic temperature T0 that rises with sheet resistance; that Tc does not depend on T0 ("decoupling" of localisation and superconductivity, explained by a coherence length much smaller than the columnar width); and that the upper critical field is better described by a free-exponent power law (Hc2(0) about 6.4 T, ξ about 7 nm) than by the BCS or WHH forms. The measured trends with nitrogen flow and the fact that R□ and T0 rise together stand. The central physical interpretation does not: by the paper's own fitted T0 (at most about 0.65 K, against fit temperatures of 5 to 50 K) the condition for Mott hopping is failed by a large factor, so the localisation interpretation, the "decoupling" conclusion and the column explanation have no sound basis (D-04, D-12, E-02, E-04).

**In plain language.** The authors make thin zirconium nitride films with different amounts of nitrogen and find that more nitrogen makes the films more resistive and, eventually, non-superconducting. They fit the way the resistance changes with temperature to a formula for electrons that hop between trapped positions, and they say the superconducting temperature is unrelated to that hopping. The numbers in their own figures show that the electrons in these films are not in the situation that formula describes, because the resistance changes by only about 15 percent over the fitted range. So the data show a tunable set of films, not yet a demonstration of how disorder and superconductivity are related.

## 2. What the paper establishes

Claims that stand (verdict Supported), and what they amount to:

- **Nitrogen trend (A-07, A-01).** Higher nitrogen flow gives a higher normalised resistance, a lower Tc and a non-metallic R(T) (Fig. 1, one trace per flow; the dependence of absolute R□ on flow is carried by Fig. 7 and is confounded with power density). The statement that IBAS raised Tc of NbN and TiN is supported by the two cited papers, both read in full (A-01).
- **Prior structure work and microstructure (B-05, B-06, B-09).** Ref. 19 (abstract) reports ZrNx moving from stoichiometric ZrN to mixed ZrN and glassy alpha-ZrNx with more nitrogen, which is what the paper cites it for. Columnar width falls as R□ rises across nine films (Fig. 3(d), R² about 0.89 by my reading), and the (111) reflection dominates the films shown, which is as stated for out-of-plane texture.
- **Magnetoresistance and Hc2 fits as numbers (C-01, C-02, C-05, C-08, C-11, C-13).** The transition shifts and broadens with field (Fig. 4(a)); the parabolic form fits the high-field points least well, and the free-exponent form fits the 2.0 to 3.05 K data best (R² 0.968, 0.983, 0.999); the paper states that no fit is anchored near T = 0 and that the extrapolations differ (6.4, 10.9, 13.0 T); the 7 nm value matches ref. 8's abstract; and films with Hc2 near 5 T at 2 K are type II (my estimate of the Ginzburg-Landau parameter is of order 50).
- **Normal-state observations (D-06, D-07, D-09).** The 500 C film is mostly metallic above 1.9 K; the resistance rise on cooling shrinks from room-temperature to 250 C to 500 C films, a reading of three R(T) curves that fits the usual picture of less resistive films at higher growth temperature; and the fitted T0 of 25 films rises with R□ across about four decades with a scatter of a factor 3 to 10 at fixed R□ (Fig. 7). That T0 spans four decades is partly an artefact of T0 being the fourth power of a fitted slope: four decades in T0 are one decade in slope.

Methods done well, as what the paper shows: the three Hc2 models are all shown on the same plot against the same data, so the reader can judge the curves; the model-dependence of the zero-field extrapolations is stated in the text; raw data are drawn under the smoothed line in Fig. 6; fit lines are marked as guides; and several derived numbers can be recomputed from what is given (the ξ(0) values from Hc2(0), the power densities from the stated powers and the 3 in target, and T0 = 0.05 K from the slope of Fig. 5, which matches Fig. 7).

## 3. Main problems

### 3.1 Critical

**D-04 (headline H-4), with D-12 (H-11), D-10 and the dependent claims: "3D Mott VRH" does not describe these films by the paper's own numbers.** Verdict Contradicted (D-04) and Unsupported (D-12). Mott hopping requires the typical hopping distance to exceed the localisation length, R_M/a = (3/8)(T0/T)^(1/4) > 1 (stated in Lu et al., read in full, and standard), which needs T0/T above about 51. The paper's T0 are at most about 0.65 K (Fig. 7) and the fits run over 5 to 50 K (text and caption say 15 to 50 K, the Fig. 5 abscissa and the Fig. 7 caption say 5 to 50 K), so T0/T is below 0.13 and R_M/a is between about 0.01 and 0.23 (0.07 to 0.12 for the Fig. 5 film, whose slope of 0.475 gives T0 = 0.051 K, matching Fig. 7). The hopping energy is only 4 to 8 percent of k_BT. To meet the condition at 5 K, T0 would have to be about 250 K, some 400 times the largest value in Fig. 7 (about 760 K at 15 K). The text itself says that below about 15 K "the intrinsic hopping behavior is obscured by resistance saturation or the onset of superconductivity", so it offers no lower-temperature range in which the condition could hold. This agrees with the data: in Fig. 5 ln R changes by 0.14 (R by 15 percent) over the window, and in the bottom panel of Fig. 6 by about 1 percent. A near-straight line of ln R in T^-1/4 over a 15 percent change is a parametrisation of a weakly temperature-dependent resistance, which weak localisation, interaction corrections or granular-metal conduction would also give, and none of these alternatives is tested (D-03: the exponents are compared by eye on one film, with deviations of about 0.01 in ln R, no residuals and no logarithmic-derivative analysis). Consequences: the localisation lengths implied by T0 and an assumed density of states of 10^47 J^-1 m^-3 range from 27 to 600 nm and exceed the 200 nm film thickness for about nine of the 25 films (D-10); the step from a T0 that rises with R□ to "confirms disorder-driven localization as the governing mechanism" (D-12) uses a fit parameter and the resistance of the same film as if they were independent measurements. In the abstract the VRH regime is called "insulating", yet the T0 of Fig. 8 come from films with Tc of 2.1 to 3.8 K, and no hopping analysis is shown for the strongly insulating Fig. 1 film. Evidence: Figs. 5 to 7 and Lu et al. (C-007). What would resolve it: a logarithmic-derivative (Zabrodskii) analysis of the lowest-temperature data of the most resistive films, with a measured N(EF) and R_M/a evaluated explicitly; failing that, the claim should be reduced to an empirical fit.

**E-02 (headline H-6): "Tc exhibits no systematic dependence on T0, indicating a decoupling between localization physics and the superconducting energy scale."** Verdict Unsupported. Four problems, none answered in the paper. (1) Fig. 8 holds 17 films with Tc of 2.1 to 3.8 K and T0 of 1.7×10^-3 to 0.125 K, while Fig. 7 has 25 films with T0 of 6×10^-5 to 0.65 K (nine with lower T0, two with higher are absent); films with Tc below about 2 K, which Fig. 1 shows exist, are not plotted, and symbol counts and T0 values do not match between the two figures. (2) The abstract itself reports that Tc falls with nitrogen flow, and R□ and T0 rise with nitrogen flow, so over the whole series Tc does depend on the disorder variable; the null result arises only in the selected subset. (3) The Spearman rank correlation I computed from the 17 points is -0.08 (p = 0.75), and 17 points need a correlation near 0.5 for significance; Tc in Fig. 8 is organised by power density, not by T0. (4) The "localisation physics" half of the conclusion rests on D-04. The literature read (Beloborodov et al., full text) treats superconducting and insulating behaviour of granular films as set by one boundary conductance, which makes independence of the two unusual, so this tier 3 claim needs the strong evidence listed under P-11 of the checklist and does not have it. What would resolve it: Tc (with upper limits) and R□ against T0 for every film grown, with the Tc criterion and uncertainties.

**E-04 (headline H-10), with E-03: "the lack of correlation between T0 and Tc can be explained by the ratio of the coherence length to the columnar width."** Verdict Unsupported; E-03 (pairing set inside columns, hopping at boundaries) Unsupported, Major. The explanation is one ratio from one ξ (3.9 to 7.2 nm depending on how it is obtained, C-10) and one column width of about 25 nm; a quantity that is not shown to vary between films cannot explain whether two film properties correlate, and the premises (the lack of correlation, E-02; the nature of T0, D-04; the separation of regions, E-03) are each in doubt. A coherence length several times smaller than the grain width is ordinary in polycrystalline superconducting films; the IBAS NbN films of ref. 18 (read in full) have ξ(0) = 3.2 nm and grain width 25 ± 5 nm, a similar ratio, and Tc up to 14.5 K. The paper's own next sentence (E-05) says the resistive transition marks "phase coherence across the columnar array", which makes the measured Tc depend on the boundaries too. What would resolve it: Tc and Hc2 against column width at fixed composition and R□, which is a test that could fail.

### 3.2 Major

- **A-08 (H-1): "controlled tuning from disordered metallic and superconducting behavior to insulating transport."** Partially Supported. Nitrogen flow, power and substrate temperature do move R□ (about 14 to 770 Ω/sq in Fig. 7; 52.8 to 1300 in Figs. 2 and 3(d)) and Tc (from about 3.8 K to below the base temperature). "Insulating" is not shown (the 6 sccm film of Fig. 1 saturates near 6 times R(90 K) instead of diverging, and no hopping analysis is applied to it), and "controlled" is not shown: no repeat films, no film table, and the 4 and 6 sccm traces coincide above 1.3 K but have different ground states.
- **B-02 (H-3): "XRD shows no measurable change in long range crystallinity or order."** Partially Supported. Four offset patterns (52.8 to 1300 Ω/sq), no XRD method, no widths, no lattice parameters; the text itself reports a (111) shift (about 0.15°, 0.4 percent in d by my calculation) and weaker (200) with rising R□, which is a measurable change; a narrow feature near 56° is near where Si (311) would fall for Cu Kα (my calculation; radiation not stated).
- **C-06 (H-7) and C-07 (H-8): magnetotransport "not well described" by the BCS or WHH models; Hc2(0) of about 6.4 T.** Partially Supported each. The R² ranking is correct, but the "BCS" curve is an empirical interpolation (Eq. 1) for the thermodynamic field and the WHH form tested is the orbital-only limit; the full WHH model with Maki and spin-orbit parameters (the content of ref. 26, a record only) is not tested. The data span 2.0 to 3.05 K (t of 0.66 to 1); the three curves overlap there and differ only below 2 K, where there are no data, so 6.4, 10.9 and 13.0 T are extrapolations (a range of about 5 to 15 T is allowed). The 6.4 T sits above the Pauli field 1.86·Tc = 5.7 T (Wang et al., full text) and equals the 6.40 T of ref. 8 (abstract) for films of more than twice the Tc, a coincidence the paper does not discuss. The abstract states 6.4 T without the model dependence stated in the text. The text, abstract and conclusion also disagree on whether WHH describes the data (C-04).
- **C-10 (H-9) and C-12: "extracted coherence length of 7 nm"; superconductivity develops within columns.** Partially Supported each. ξ(0) = 7.17, 5.49 and 5.03 nm follow from the three Hc2(0) values (recomputed), so 7 nm is one model's extrapolation, and the near-Tc slope (about 7.1 T/K, read from Fig. 4(b)) gives about 3.9 nm; the film is not identified. That ξ is smaller than the column width does not show confinement to columns (see E-04).
- **D-03: T^-1/4 is "the most extended linear regime."** Partially Supported. The comparison is by eye on one film over a 0.14 change in ln R; see D-04.
- **D-08 (title claim): disorder is "the primary control parameter."** Partially Supported. Nitrogen flow and temperature change R□ and R(T); that "disorder" is what they change, rather than composition, phase, density or oxygen, is not measured (no N/Zr or oxygen), and the column width changes by a factor 1.6 against 25 in R□.
- **D-10: larger T0 means shorter localisation length.** Unsupported, blocked by D-04; implied lengths exceed the film thickness for many films, as computed above.
- **E-01: no dependence of Tc on T0.** Partially Supported. True of the 17 plotted points, in a selected subset (see E-02).
- **E-03:** see 3.1.
- **F-01 (H-12): "These results establish IBAS-grown ZrN as a broadly tunable platform."** Partially Supported. The films can be grown over a range of R□ and Tc; the localised regime, the separation of disorder from composition, the Hc2 and ξ values and the decoupling result, which the platform claim relies on, are not established (D-04, D-08, C-07, E-02). Even the least resistive films (14 to 52.8 Ω/sq, about 280 to 1056 μΩ cm) are 2.5 to 12 times the 87 to 113 μΩ cm of the sputtered ZrN films of ref. 9 (Tc 4.9 to 7.3 K, full text) and more than 20 times the 12.0 μΩ cm of epitaxial ZrN (ref. 30, abstract), and the paper does not discuss why its Tc is only about 3 to 4 K.

## 4. Minor and cosmetic points

Minor:

- A-02: the paper says IBAS has been "demonstrated to enhance film texture" in NbN and TiN; ref. 4 (read in full) reports that at the same ion settings the beam does not promote any orientation beyond TiN (111) and the Tc gain came "without noticeable variation in the lattice structure"; ref. 18 shows no conventional film for comparison. Unsupported.
- A-03: R□ is taken to measure "electronic disorder" without composition data, and the temperature at which R□ is quoted is not given.
- A-09: refs. 19 and 21 (abstracts) do not report Tc or hopping trends in ZrN; refs. 1 and 22 were seen only as records.
- B-01: "almost three orders of magnitude in sheet resistance" is not shown; the figures cover 1.4 to 2.0 decades.
- B-03, B-04: the (111) shift and (200) change are described but not quantified; expansion of d is attributed to "disorder" without composition or stress measurement.
- B-07: columnar width varies by 1.6 while R□ varies by 25, so grain-boundary scattering alone cannot carry the resistance change.
- B-08: the zone assignments rest on three similar-looking SEM images; ref. 23 (with a corrigendum) could not be read.
- C-03: failure of the parabola does not show that the films "do not follow type-I scaling" (it is Hc2, not Hc).
- C-04: orbital-only WHH anchored to the measured near-Tc slope (about 7.1 T/K) would give 15.4 T at 0 K and 7.2 T at 2 K, against 5.0 T measured (my numerical solution), which points to spin-limited pair breaking, not to a better dirty-limit description.
- C-09: the statement that measurements in fields up to 9.8 T "gave similar results" has no data shown, and on the preferred fit Hc2 never exceeds 6.4 T, so no transition would be seen at 9.8 T.
- D-01, D-02: the 150 to 250 K and 50 to 150 K regimes are described in words only.
- D-05: the stated fit limits (about 15 K, about 8 K) do not match Fig. 6 (panels are unlabelled).
- D-11: Fig. 7 does not distinguish superconducting from non-superconducting films.
- E-05: field broadening of the transition is generic and does not discriminate a granular film.
- F-02, F-03: "without chemical substitution" and CMOS-compatibility are not tested (composition is not measured).

Cosmetic (Contradicted by the paper's own figures or tables, no effect on conclusions): A-04 (measurement range "300 K to 3 K" against 1.68 K in Fig. 1), A-05 (power range 3.18 to 4.82 W cm^-2 against 2.41 to 4.82 in Table I and 2.41, 3.29, 4.82 and 4.39 in the Fig. 7 and 8 legends), A-06 (Table I temperature "300 C to 500 C" against room-temperature and 250 C films).

## 5. Concerns raised at intake

None (standard review).

## 6. References

- **Support their use:** refs. 4 and 18 for the Tc statement (A-01; full text); ref. 19 for the nitrogen-dependent structure (B-05; abstract only); ref. 8 for the 7 nm number (C-11; abstract only: Tc up to 7.32 K, critical field 6.40 T, ξ 7 nm); ref. 28 for the direction of the temperature trend (abstract only; growth method and substrate differ).
- **Do not support their use:** ref. 4 does not support the statement that IBAS enhances texture (A-02; its ion settings are those used here and it reports no enhanced orientation). Refs. 19 and 21 (abstracts) do not report Tc or hopping trends, so the statement of agreement with "established reports" (A-09) is not documented by what could be read.
- **Could not be read:** refs. 1 and 22 (the same paper), 23 (and its corrigendum), 24 to 27 (BCS, Gorter-Casimir, WHH papers; standard textbook content), and 29 (Tc dome against nitrogen concentration in ZrNx; this one is relevant to A-07 because a non-monotonic Tc at lower nitrogen flow cannot be excluded). Statements resting on these are unverified.
- **List issues:** entries 19 and 20 are the same paper, as are 1 and 22; entries 30 to 36 are not cited in the text; "Anders, 2009" in the text against 2010 in the list.

## 7. Methods

Ten topics were examined (05_methods.md). In brief: the hopping analysis fails Mott's condition by its own T0 (gap); the Hc2 extraction is by midpoint, over t of 0.66 to 1, with three models of different parameter counts compared by R² and no uncertainties (gap); the structural characterisation lacks XRD method, widths and lattice parameters (gap); film composition is not measured although nitrogen is the control knob (gap); the sample set is not tabulated and Fig. 8 is a subset of Fig. 7 (gap); data processing is partly described and raw data are shown beside smoothed data (mixed, a point in its favour); quantities such as power, temperature and span are stated inconsistently (gap, cosmetic); transport measurement details are not enough to tell; no data statement or supplementary material exists while results are cited that are not shown (9.8 T, 100 mK, 150 to 250 K); benchmarks against the best ZrN films are missing. The close-out of the 30 checklist items (22 core, 8 ad hoc) is in 05_methods.md; the only item with which the paper complies is the recomputability of derived numbers (P-16).

## 8. What would settle the open questions

Most decisive first. The smallest set that would resolve the Critical findings is items 1 to 3.

1. A logarithmic-derivative (Zabrodskii) analysis of R(T) for the most resistive films down to the lowest temperature, with N(EF) from heat capacity or Hall data and R_M/a evaluated explicitly (D-04, D-10, D-12), together with T0 for two or three fit windows.
2. A table of all films grown (nitrogen flow, power, temperature, composition by XPS or RBS, R□ at a stated temperature, Tc with its criterion or an upper limit, lowest temperature measured, which figures each film appears in), and Tc against T0 and against R□ for every film (E-01, E-02, A-08, F-01).
3. Tc and Hc2 (hence ξ) against column width at fixed composition and R□, or a drop of the column explanation (E-03, E-04, C-12).
4. Hc2 data below 2 K for the film shown (the paper has dilution-refrigerator data and fields to 9.8 T), fitted with the full WHH form including Maki and spin-orbit parameters and compared with 1.86·Tc, with uncertainties (C-06, C-07, C-10).
5. XRD peak positions, widths and lattice parameters with a stated method and zero-offset check, and rocking curves for texture (B-02 to B-04, B-09).
6. Repeat films at fixed conditions, and R(T) of the 6 sccm film to its low-temperature behaviour with a current-dependence check (A-08).
7. Corrections to the text for power density, temperature range, sheet-resistance span and fit windows (A-04 to A-06, B-01, D-05).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-07 (H-2): increasing nitrogen flow raises R□, suppresses Tc and gives non-metallic conduction | established |
| A-08 (H-1): controlled tuning from superconducting metal to insulator | established in part |
| B-02 (H-3): XRD shows no measurable change in long-range crystallinity or order | established in part |
| D-04 (H-4): low-temperature transport is well described by 3D Mott VRH | contradicted |
| D-09 (H-5): T0 rises monotonically with R□ over four orders of magnitude | established |
| E-02 (H-6): Tc independent of T0, indicating decoupling of localisation and superconductivity | not established |
| C-06 (H-7): magnetotransport not described by BCS or WHH | established in part |
| C-07 (H-8): free-exponent fit gives Hc2(0) of about 6.4 T | established in part |
| C-10 (H-9): coherence length of 7 nm | established in part |
| E-04 (H-10): the lack of correlation is explained by ξ over column width | not established |
| D-12 (H-11): T0 scaling confirms disorder-driven localisation | not established |
| F-01 (H-12): IBAS ZrN is a broadly tunable platform | established in part |
| D-08 (title): disorder is the primary control parameter | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | IBAS raised Tc of NbN and TiN (refs. 4, 18) | 1 | Supported | none | High |
| A-02 | IBAS enhances film texture in NbN and TiN | 1 | Unsupported | Minor | High |
| A-03 | R□ reflects electronic disorder; used to organise films | 2 | Partially Supported | Minor | Medium |
| A-04 | Films measured from 300 K to 3 K | 1 | Contradicted | Cosmetic | High |
| A-05 | Power density 3.18 to 4.82 W cm-2 | 1 | Contradicted | Cosmetic | High |
| A-06 | Table I: deposition temperature 300 C to 500 C | 1 | Contradicted | Cosmetic | High |
| A-07 | More N2 flow: higher R□, lower Tc, non-metallic conduction (H-2) | 1 | Supported | none | Medium |
| A-08 | Controlled tuning from superconducting metal to insulator (H-1) | 2 | Partially Supported | Major | Medium |
| A-09 | Trend consistent with established reports on nitride films | 1 | Partially Supported | Minor | Low |
| B-01 | Sheet resistance spans almost three orders of magnitude | 1 | Unsupported | Minor | High |
| B-02 | XRD: no measurable change in crystallinity or order (H-3) | 2 | Partially Supported | Major | Medium |
| B-03 | (111) shifts to lower angle; (200) changes with R□ | 1 | Partially Supported | Minor | Medium |
| B-04 | Shift is an increased lattice spacing, structural disorder | 2 | Partially Supported | Minor | Medium |
| B-05 | Prior reports: high N2 gives nitrogen-rich, disordered ZrNx | 1 | Supported | none | Medium |
| B-06 | Columnar width falls as R□ rises (Fig. 3) | 1 | Supported | none | Medium |
| B-07 | Inverse width-R□ relation consistent with boundary scattering | 2 | Partially Supported | Minor | Medium |
| B-08 | Structure-zone assignment (T, 2, 3) | 1 | Partially Supported | Minor | Low |
| B-09 | Superconducting films have strong ZrN(111) texture | 1 | Supported | none | Medium |
| C-01 | Systematic suppression of the transition with field | 1 | Supported | none | High |
| C-02 | Parabolic form is the poorest description (R2 = 0.968) | 1 | Supported | none | Medium |
| C-03 | Parabola failure means films do not follow type-I scaling | 1 | Unsupported | Minor | High |
| C-04 | WHH better (R2 = 0.983), dirty-limit orbital pair breaking | 2 | Partially Supported | Minor | Medium |
| C-05 | Free-exponent form closest (R2 = 0.999, n = 3.47) | 2 | Supported | none | Medium |
| C-06 | Magnetotransport not described by BCS or WHH (H-7) | 2 | Partially Supported | Major | Medium |
| C-07 | Free-exponent fit gives Hc2(0) of about 6.4 T (H-8) | 2 | Partially Supported | Major | High |
| C-08 | Fits unanchored near T = 0; extrapolations differ | 1 | Supported | none | High |
| C-09 | Repeats to 9.8 T similar, best fitted by free exponent | 2 | Unsupported | Minor | High |
| C-10 | Extracted coherence length of 7 nm (H-9) | 1 | Partially Supported | Major | Medium |
| C-11 | Agrees with 7 nm reported for sputtered ZrN (ref. 8) | 1 | Supported | none | Medium |
| C-12 | ξ several times smaller than column width; pairing within columns | 2 | Partially Supported | Major | Medium |
| C-13 | Superconducting films show type-II behaviour | 1 | Supported | none | High |
| D-01 | 150 to 250 K: weak T dependence, disordered metal | 1 | Partially Supported | Minor | Medium |
| D-02 | Smooth crossover from metallic to hopping (150 to 50 K) | 2 | Unsupported | Minor | High |
| D-03 | ln R vs T^-1/4 is the most extended linear regime | 2 | Partially Supported | Major | Medium |
| D-04 | Low-T transport well described by 3D Mott VRH (H-4) | 2 | Contradicted | Critical | High |
| D-05 | Room-T films follow VRH to 15 K; 250 C films deviate below 8 K | 2 | Contradicted | Minor | Medium |
| D-06 | 500 C films: little VRH above 1.9 K, mostly metallic | 1 | Supported | none | Medium |
| D-07 | Change with deposition temperature means reduced disorder | 1 | Supported | none | Medium |
| D-08 | Disorder is the primary control parameter (title claim) | 2 | Partially Supported | Major | Medium |
| D-09 | T0 rises monotonically with R□ over four decades (H-5) | 2 | Supported | none | Medium |
| D-10 | Larger T0 means shorter localisation length | 2 | Unsupported | Major | High |
| D-11 | Superconducting films lie on the same T0-R□ trend | 2 | Unsupported | Minor | High |
| D-12 | T0 scaling confirms disorder-driven localisation (H-11) | 2 | Unsupported | Critical | High |
| E-01 | No clear dependence of Tc on T0 | 2 | Partially Supported | Major | Medium |
| E-02 | Decoupling of localisation and superconducting scale (H-6) | 3 | Unsupported | Critical | Medium |
| E-03 | Pairing in column interiors; hopping at boundaries | 2 | Unsupported | Major | Medium |
| E-04 | Lack of correlation explained by ξ over column width (H-10) | 3 | Unsupported | Critical | High |
| E-05 | Field broadening consistent with granular picture | 2 | Unsupported | Minor | Medium |
| F-01 | IBAS ZrN established as a broadly tunable platform (H-12) | 2 | Partially Supported | Major | Medium |
| F-02 | Disorder engineered without chemical substitution | 2 | Unsupported | Minor | Medium |
| F-03 | Attractive for disorder studies and CMOS-compatible uses | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | T. Draher et al., Ion-beam assisted sputtering of titanium nitride thin films, Sci. Rep. 13, 6315 (2023) (doi:10.1038/s41598-023-31549-0) | full_text | confirmed |
| C-002 | T. Polakovic et al., Room temperature deposition of superconducting niobium nitride films by ion beam assisted sputtering, APL Mater. 6, 076107 (2018) (arXiv:1803.02417) | full_text | confirmed |
| C-003 | D. Liang, W. Dai, Scanning 2023, 3604077 (ZrNx films against nitrogen partial pressure; entries 19 and 20 of the reference list) (doi:10.1155/2023/3604077) | abstract | confirmed |
| C-004 | R. Potjan et al., 300 mm CMOS-compatible superconducting HfN and ZrN thin films for quantum applications, Appl. Phys. Lett. 123, 172602 (2023) (doi:10.1063/5.0176060) | abstract | confirmed |
| C-005 | May et al., ZrN on GaN by molecular beam epitaxy, AIP Adv. 14, 125327 (2024) (doi:10.1063/5.0242982) | abstract | confirmed |
| C-006 | F. Chen et al., Emergence of superconducting dome in ZrNx films via variation of nitrogen concentration, Sci. Bull. 68, 674 (2023) (doi:10.1016/j.scib.2023.03.018) | metadata | unverified |
| C-007 | C. Lu et al., Crossover of conduction mechanism in Sr2IrO4 epitaxial thin films, Appl. Phys. Lett. 105, 082407 (2014) (arXiv:1408.6798) | full_text | confirmed |
| C-008 | B. Y. Wang et al., Isotropic Pauli-limited superconductivity in the infinite-layer nickelate Nd0.775Sr0.225NiO2, arXiv:2012.06560 (2020; published in Nature Physics 2021) (arXiv:2012.06560) | full_text | confirmed |
| C-009 | I. S. Beloborodov, A. V. Lopatin, V. M. Vinokur, K. B. Efetov, Granular electronic systems, arXiv:cond-mat/0603522 (2006); published as Rev. Mod. Phys. 79, 469 (2007) (arXiv:cond-mat/0603522) | full_text | confirmed |
| C-010 | O. Saritas et al., THz electrodynamics and superconducting energy scales of ZrN thin films, Appl. Phys. Lett. 127, 192601 (2025) (ref. 9 of the paper) (arXiv:2509.17272) | full_text | confirmed |
| C-011 | A. B. Mei et al., Physical properties of epitaxial ZrN/MgO(001) layers grown by reactive magnetron sputtering, J. Vac. Sci. Technol. A 31, 061516 (2013) (ref. 30 of the list, not cited in the text) (doi:10.1116/1.4825349) | abstract | confirmed |
| C-012 | N. R. Werthamer, E. Helfand, P. C. Hohenberg, Temperature and purity dependence of the superconducting critical field, Hc2. III. Electron spin and spin-orbit effects, Phys. Rev. 147, 295 (1966) (ref. 26) (doi:10.1103/physrev.147.295) | metadata | unverified |
| C-013 | A. Anders, A structure zone diagram including plasma-based deposition and ion etching, Thin Solid Films 518, 4087 (2010) (ref. 23; corrigendum doi:10.1016/j.tsf.2024.140574) (doi:10.1016/j.tsf.2009.10.145) | metadata | unverified |
| C-014 | D. Pilloud et al., Reactively sputtered zirconium nitride coatings: structural, mechanical, optical and electrical characteristics, Surf. Coat. Technol. 174-175, 338 (2003) (refs. 1 and 22) (doi:10.1016/s0257-8972(03)00613-3) | metadata | unverified |
| C-015 | P. Patsalas, S. Logothetidis, Optical, electronic, and transport properties of nanocrystalline titanium nitride thin films, J. Appl. Phys. 90, 4725 (2001) (ref. 21) (doi:10.1063/1.1403677) | abstract | confirmed |
| C-016 | E. Helfand, N. R. Werthamer, Temperature and purity dependence of the superconducting critical field, Hc2. II, Phys. Rev. 147, 288 (1966) (ref. 27) (doi:10.1103/physrev.147.288) | metadata | unverified |
| C-017 | J. Bardeen, L. N. Cooper, J. R. Schrieffer, Theory of superconductivity, Phys. Rev. 108, 1175 (1957) (ref. 24) (doi:10.1103/physrev.108.1175) | metadata | unverified |
| C-018 | C. J. Gorter, H. B. G. Casimir, On supraconductivity I, Physica 1, 306 (1934) (ref. 25) (doi:10.1016/s0031-8914(34)90037-9) | metadata | unverified |

## Appendix C: Limits of this review

- **Not read in full text:** ref. 8 (Potjan et al.), ref. 19 (Liang and Dai), ref. 28, ref. 21 and ref. 30 (Mei et al.) were reached at abstract level only, because the publisher sites returned bot-challenge pages or were blocked and no open copy was found. Statements about what those papers contain in their full texts (for example how ref. 8 derived 7 nm and 6.40 T, and for which films) could not be checked.
- **Records only:** refs. 1 and 22 (the same paper), 23 (and its corrigendum), 24 to 27 and 29 were seen only as bibliographic records, so what they say was not read; their uses in the paper (A-09, B-08, C-02 to C-04, A-07) are unverified.
- **No supplementary material or data:** none exists on the arXiv page, and the paper has no data statement. Values taken from the figures (R□, T0, Tc, Hc2 points, XRD angles, SEM widths) are readings of the embedded images and are approximate; the quantities that depend on them (rank correlations, localisation lengths, slopes) carry that reading uncertainty. The paper does not show the 9.8 T measurements, the dilution-refrigerator data to 100 mK, or the 150 to 250 K and 50 to 150 K regimes, so claims about them (C-09, D-01, D-02) could not be evaluated.
- **No independent human or fresh-context check.** The review was run by one agent in one context, with no sub-agent tool, so the verification phase was done by the same agent that wrote the earlier phases; defence findings are listed in 07_verification.md. No author was contacted.
- **Method modified.** All technique and claim checklist cards were removed for an ablation test, so no technique-specific card was applied; the techniques in the paper (VRH analysis, Hc2 fitting, XRD, SEM) were assessed from first principles and from the literature opened.
- **Unevaluated physics.** The full WHH fit with Maki and spin-orbit parameters, and the Zabrodskii analysis, were not run because the underlying data are not available; the review states what they would show only where the paper's own numbers decide the matter (for example Mott's condition with the paper's T0).
