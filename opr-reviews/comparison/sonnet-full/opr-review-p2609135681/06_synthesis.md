# Review of "Disorder-driven transport in ZrN thin films grown by ion-beam-assisted sputtering"

| | |
|---|---|
| Paper | arXiv:2609.13568v1 (cond-mat.supr-con, submitted 11 Sep 2026) |
| Notices on the paper | none found on the arXiv landing page (opened in this run) |
| Review | standard; 2026-12-14 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial. Three sources used in the review (C-005, C-006, C-007) were reached only as bibliographic records and are marked unverified; no verdict of Contradicted or severity of Critical rests on them.

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows 200 nm ZrN films by ion-beam-assisted sputtering and reports that raising nitrogen flow raises sheet resistance, suppresses the superconducting transition and produces a weak resistance upturn. It then argues that transport between 15 and 50 K is 3D Mott variable-range hopping, that the fitted T0 scales with sheet resistance while Tc does not depend on T0 (a "decoupling" explained by a 7 nm coherence length inside 25 nm columns), and that the upper critical field follows a free-exponent power law with mu0 Hc2(0) of about 6.4 T. The nitrogen-flow trend and the sample series are real contributions, but the central interpretive claims are not established: the fitted T0 values (6e-5 to 0.7 K) are far below the fitting window, the films change in resistance by only a few per cent there, the Tc-T0 null rests on one scatter plot of superconducting films, and the 6.4 T and 7 nm values are extrapolations from data above 2 K that the paper's own alternative fits put at 10.9 and 13.0 T (5.5 and 5.0 nm). The most important single reason is the hopping analysis (B-04), on which the "disorder-driven localization" and "decoupling" conclusions depend.

**In plain language.** The authors made zirconium nitride films with different amounts of nitrogen and found the more nitrogen, the higher the electrical resistance and the lower the temperature at which they become superconducting. They say the resistance at low temperature shows electrons hopping between localised sites and that this is unrelated to the superconducting transition. The data do not show hopping convincingly, and the claim about the unrelated behaviour rests on a handful of points. The magnetic-field results are fitted with an unusual formula whose extrapolated numbers are uncertain by a factor of two.

## 2. What the paper establishes

- Growth parameters change the films' resistance and Tc in an orderly way: more N2 flow gives higher R and lower Tc, with a weakly insulating film at 6 sccm (B-01, Fig. 1; Supported). The same group's earlier IBAS results for TiN and NbN are reported correctly (A-04, C-002, C-004).
- The films are cubic ZrN with a dominant (111) peak (A-12 in its narrow form), their columnar width falls from about 34 to 21 nm as R rises (A-09), and the 200 nm thickness is checked (A-01).
- The resistive transition of one film moves smoothly to lower T with field, and over 2.0-3.05 K a three-parameter power law fits Hc2(T) most closely of the three forms tried (D-01, D-04 in its narrow form). The authors state, correctly and to their credit, that none of the fits is anchored near T = 0 and give the three extrapolations (6.4, 10.9, 13.0 T); the xi values quoted follow from them arithmetically (7.2, 5.5, 5.0 nm; D-07 recomputed in 07_verification.md).
- The 7 nm coherence length is numerically in line with the value in ref. 8's abstract (D-08, C-003), though that is the same match as in Hc2(0).
- The Arrhenius form is visibly disfavoured against T^-1/4 and T^-1/2 for one film (B-05, narrow form).

## 3. Main problems

### 3.1 Critical

**B-04 (and B-12): 3D Mott VRH is not shown, and T0-R scaling does not confirm localisation.** Fig. 5's film changes by about 0.14 in ln R over its plotted 5-53 K (about 0.06 over 15-50 K); its slope gives T0 of about 0.05 K, and Fig. 7 gives T0 from 6e-5 to 0.7 K, all below the fit temperatures, whereas Mott's law is a low-temperature law of strongly localised systems (C-001). The three trial laws are separated by eye over a factor of about 3 in temperature, with the fit window quoted as 15-50 K, 5-50 K and "below 50 K". The T0-R correlation (B-10) uses two outputs of the same R(T) curves. Alternatives (weak localisation and interaction corrections, grain-boundary tunnelling, Efros-Shklovskii) are not tested. Would resolve it: a logarithmic-derivative analysis over 2-100 K for all films, with localisation and hopping lengths derived from T0 and the T < T0 condition checked.

**C-03 (with C-01): the "decoupling" of Tc and T0 is not shown.** Fig. 8 has about 17 superconducting films only; films group by power density (at T0 of about 0.1 K, Tc is 3.2 K for the 2.41 W/cm2 series and 2.1 K for the 4.39 W/cm2 series); within the 2.41 W/cm2 series Tc falls from 3.8 to 3.2 K as T0 rises. The Tc criterion, uncertainties and any statistic are missing. Fig. 8's 4.39 W/cm2 films have T0 near 0.1 K whereas the highest triangle T0 in Fig. 7 is near 0.013 K, so the two figures cannot present the same fitted T0 values. Fig. 1 and Fig. 7 together (Tc falls and T0 rises with N2 flow and R) make a Tc-T0 dependence the expected outcome, and the interpretation depends on B-04. Would resolve it: a table of Tc (stated criterion), T0 with its fit window, power, N2 flow, R and thickness for every film, with non-superconducting films included as limits, and a rank correlation within and across series.

### 3.2 Major

- **B-02 / E-01: tunability and platform.** "Controlled tuning to insulating transport" is shown by one film in Fig. 1 whose resistance rises sixfold to 0.1 K; every film analysed for hopping has R of about 15-1300 Ohm/sq, well below h/4e^2 (about 6.45 kOhm). No repeat growths, no conventionally sputtered ZrN control (P-6), no thickness series. "Establish" is too strong.
- **B-08, B-10: disorder as the control parameter.** Disorder is measured only by R; nitrogen content, oxygen uptake and microstructure change together and are not measured. T0 rises with R with scatter of about a decade at fixed R, and R spans under two decades (abstract: "four orders of magnitude").
- **D-03, D-04, D-05, D-07: the critical-field story.** Fits constrained by data between 2.0 and 3.05 K; the paper's own WHH has R2 0.983; the orbital-only WHH omits the spin and spin-orbit terms of its own reference 26, and the Pauli limit (recalled estimate about 5.6 T for Tc of 3.05 K; unverified, C-006) is not compared. n has no uncertainty and Hc2(0) and xi are model-dependent by about a factor of two; the abstract states one value. Dilution-refrigerator data that exist (Sec. II) could constrain the low-temperature end. Fields to 9.8 T (D-06) cannot add Hc2 points above 1.8 K.
- **A-10, C-04, C-05, D-09: the granular explanation.** Column width changes by 1.6 while R changes by about 25, and N content varies with it, so grain-boundary scattering is not tested (A-10). The coherence length being a few times smaller than column width does not show column-local pairing; the films reach zero resistance across boundaries, and the paper says in the same paragraph that the resistive transition marks phase coherence across the columnar array, i.e. a boundary-dependent quantity (C-04).

## 4. Minor and cosmetic points

- Abstract says XRD shows "no measurable change" but the text reports a (111) shift and (200) intensity change with R (A-07, Contradicted, Minor).
- Power density is given four ways: 3.18-4.82 (text), 2.41-4.82 (Table I), 2.41/3.29/4.82 (Fig. 7), 2.41/3.29/4.39 W/cm2 (Fig. 8) (A-06). Deposition temperature is 300-500 C (Table I) or room temperature, 250 C and 500 C (text).
- "Almost three orders of magnitude in sheet resistance" is not shown (A-08); Fig. 7's T0 upper end is 0.4-0.7 K, not 0.1 K (B-09).
- Superconducting films are not marked in Fig. 7 (B-11); Fig. 6 panels are unlabelled, one trace smoothed (B-06); the 150-250 K regime is not shown (B-03); the 9.8 T repeat is not shown (D-06).
- "Fails type-I scaling" is a non sequitur for a type-II film (D-02, Cosmetic).
- Reference list: refs. 19 and 20 are the same paper, ref. 22 duplicates ref. 1, refs. 30-36 are not cited in the text, and "Anders, 2009" is 2010 in the list; the Anders paper has a 2024 corrigendum on its Crossref record whose content was not read (C-005, unverified).
- No data or code availability statement.

## 5. Concerns raised at intake

Not applicable: standard review; no concerns were given.

## 6. References

- Ref. 4 (Draher et al.): supports its use; reports a 10% Tc increase for IBAS TiN (full text read; C-002). Not about ZrN.
- Ref. 18 (Polakovic et al.): supports its use for NbN (abstract only; C-004).
- Ref. 8 (Potjan et al.): supports in part; its abstract gives 7 nm and 6.40 T for ZrN, but for films with Tc up to 7.32 K, and full text could not be opened (C-003).
- Ref. 26 (WHH III): could not be accessed beyond its record; its title includes the spin and spin-orbit effects that Eq. 2 omits (C-007, unverified).
- Refs. 15-17, 19-22, 28, 29: records exist or match; texts were not opened, so claims that rest on them (A-03, B-07, E-01) are marked accordingly.

## 7. Methods

Sound: standard four-probe PPMS transport with metal contact pads, a profilometer thickness check, a clear statement of fit forms, and open acknowledgement that Hc2 extrapolations differ. Gaps (05_methods.md): inconsistent growth parameters, no composition or oxygen measurement, no XRD quantification or SEM counts, no uncertainties on any fitted quantity, undefined Tc criterion, qualitative discrimination between hopping laws, no reproducibility information, and no data availability statement.

## 8. What would settle the open questions

Smallest set that would resolve the Critical findings (marked *):

1. * Logarithmic-derivative (w-plot) analysis of R(T) over 2-100 K for all films, with fit windows and T0 uncertainties and the T < T0 condition checked, plus alternative-mechanism fits (B-04, B-12).
2. * A table of every film (power, N2 flow, substrate temperature, thickness, R(300 K), Tc with stated criterion, T0 with window) and a correlation analysis of Tc against T0 and against independent disorder measures, including non-superconducting films (C-01, C-03, A-06).
3. Hc2(T) down to 0.1-0.3 K from the dilution-refrigerator runs, fits of the full WHH form with spin-orbit parameters and a Pauli-limit comparison (D-03 to D-07).
4. Composition (N/Zr and O) and Hall density for each film (B-08, E-02).
5. A conventionally sputtered ZrN series and repeat growths (E-01, B-02).
6. Quantified XRD (positions, widths, intensity ratios) and SEM column counts (A-07, A-09, A-10).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: Controlled tuning to insulating transport | established in part |
| B-04: 3D Mott VRH describes transport | not established |
| B-08: Disorder as primary control parameter | established in part |
| B-10: T0 rises monotonically with R | established in part |
| B-12: T0-R scaling confirms localization | not established |
| C-01: No systematic Tc-T0 dependence | established in part |
| C-03: Decoupling of localization and Tc | not established |
| D-03: BCS and WHH do not describe the data | established in part |
| D-04: Free-exponent fit, n = 3.47 | established in part |
| D-05: Hc2(0) of 6.4 T | established in part |
| D-07: Coherence length 7 nm | established in part |
| E-01: Tunable platform | established in part |

## Appendix A: Verdict for every claim

Counts: 4 Supported, 18 Partially Supported, 16 Unsupported, 2 Contradicted, 1 Cannot Evaluate (41 claims).

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Film thickness | 1 | Supported | none | Medium |
| A-02 | Ion energy rationale | 1 | Unsupported | Minor | Medium |
| A-03 | General IBAS benefits | 1 | Cannot Evaluate | Minor | Low |
| A-04 | IBAS raises Tc of NbN and TiN | 1 | Supported | none | Medium |
| A-05 | Neutralised atomic nitrogen | 1 | Unsupported | Minor | Low |
| A-06 | Power density range | 1 | Contradicted | Minor | High |
| A-07 | XRD shows no change | 2 | Contradicted | Minor | High |
| A-08 | Range of sheet resistance | 1 | Unsupported | Minor | Medium |
| A-09 | Column width against R | 1 | Partially Supported | Minor | Medium |
| A-10 | Grain-boundary scattering | 2 | Unsupported | Major | Medium |
| A-11 | Structure-zone labels | 1 | Unsupported | Minor | Low |
| A-12 | (111) texture | 1 | Partially Supported | Minor | Medium |
| A-13 | Highest Tc with (111) | 1 | Unsupported | Minor | Medium |
| B-01 | N2 flow trend | 1 | Supported | none | Medium |
| B-02 | Controlled tuning to insulating transport | 2 | Partially Supported | Major | Medium |
| B-03 | Metallic regime 150-250 K | 1 | Unsupported | Minor | Medium |
| B-04 | 3D Mott VRH describes transport | 2 | Unsupported | Critical | Medium |
| B-05 | Fig. 5 comparison of three laws | 1 | Partially Supported | Minor | Medium |
| B-06 | VRH window narrows with temperature | 1 | Partially Supported | Minor | Medium |
| B-07 | Reduced disorder at higher temperature | 1 | Partially Supported | Minor | Medium |
| B-08 | Disorder as primary control parameter | 2 | Partially Supported | Major | Medium |
| B-09 | Range of T0 | 1 | Partially Supported | Cosmetic | Medium |
| B-10 | T0 rises monotonically with R | 2 | Partially Supported | Major | Medium |
| B-11 | Superconducting films on the same trend | 2 | Unsupported | Minor | High |
| B-12 | T0-R scaling confirms localization | 2 | Unsupported | Critical | Medium |
| C-01 | No systematic Tc-T0 dependence | 2 | Partially Supported | Major | Medium |
| C-02 | Comparable Tc over two decades of T0 | 1 | Partially Supported | Minor | Medium |
| C-03 | Decoupling of localization and Tc | 3 | Unsupported | Critical | Medium |
| C-04 | T0 and Tc probe distinct regions | 2 | Unsupported | Major | Medium |
| C-05 | Phase coherence in a granular film | 2 | Unsupported | Minor | Medium |
| D-01 | Transition curvature | 1 | Partially Supported | Minor | Medium |
| D-02 | Type-I scaling inference | 1 | Unsupported | Cosmetic | High |
| D-03 | BCS and WHH do not describe the data | 2 | Partially Supported | Major | Medium |
| D-04 | Free-exponent fit, n = 3.47 | 2 | Partially Supported | Major | Medium |
| D-05 | Hc2(0) of 6.4 T | 2 | Partially Supported | Major | High |
| D-06 | 9.8 T repeat | 1 | Unsupported | Minor | Medium |
| D-07 | Coherence length 7 nm | 2 | Partially Supported | Major | High |
| D-08 | Agreement with ref. 8 | 1 | Supported | none | Medium |
| D-09 | Superconductivity within columns | 2 | Unsupported | Major | Medium |
| E-01 | Tunable platform | 2 | Partially Supported | Major | Medium |
| E-02 | Disorder without substitution | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. Faggionato, 1D Mott variable-range hopping with external field, arXiv:1803.05166v2 (2018) | full_text | confirmed |
| C-002 | T. Draher et al., Ion-beam assisted sputtering of titanium nitride thin films, Scientific Reports 13, 6315 (2023) | full_text | confirmed |
| C-003 | R. Potjan et al., 300 mm CMOS-compatible superconducting HfN and ZrN thin films for quantum applications, Applied Physics Letters 123, 172602 (2023) | abstract | confirmed |
| C-004 | T. Polakovic et al., Room temperature deposition of superconducting niobium nitride films by ion beam assisted sputtering, APL Materials 6, 076107 (2018) | abstract | confirmed |
| C-005 | A. Anders, Corrigendum to 'A structure zone diagram including plasma-based deposition and ion etching', Thin Solid Films 808, 140574 (2024) | metadata | unverified |
| C-006 | A. M. Clogston, Upper Limit for the Critical Field in Hard Superconductors, Physical Review Letters 9, 266 (1962) | metadata | unverified |
| C-007 | N. R. Werthamer, E. Helfand and P. C. Hohenberg, Temperature and purity dependence of the superconducting critical field Hc2. III. Electron spin and spin-orbit effects, Physical Review 147, 295 (1966) | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material exists or was supplied; no raw data were available, so all values in Figs. 1-8 were read from the plots (at 100-200 dpi; the Fig. 7 R axis has a single labelled tick, so the R values read from it are approximate).
- Full text was not reached for ref. 8 (abstract only), ref. 18 (abstract only), ref. 26, ref. 28, ref. 29, refs. 15-17, 19-22; the Anders corrigendum and Clogston were seen as records only. The Pauli-limit estimate is a recalled value.
- The review ran in a single agent; no sub-agent was available, so Phase 7 was done by the same agent that wrote the review, not in a fresh context.
- Figure values are reading estimates and carry an uncertainty of order 10% on a linear axis and larger on log axes.
