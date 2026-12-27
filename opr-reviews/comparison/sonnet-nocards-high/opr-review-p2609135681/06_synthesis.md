# Review of "Disorder-driven transport in ZrN thin films grown by ion-beam-assisted sputtering"

| | |
|---|---|
| Paper | arXiv:2609.13568, version v1 (11 September 2026) |
| Notices on the paper | none found (arXiv abstract page opened; no correction, withdrawal or retraction notice) |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da), modified: all technique and claim checklist cards removed for an ablation test, seven core cards only |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The preprint grows 200 nm ZrN films by ion-beam-assisted sputtering and reports that nitrogen flow and substrate temperature tune them from superconducting (Tc up to about 3.8 K) to resistance-rising behaviour, that the low-temperature resistance follows 3D Mott variable-range hopping with a characteristic temperature T0 that rises with sheet resistance, that Tc is unrelated to T0 (a "decoupling" explained by a 7 nm coherence length against 25 nm columns), and that Hc2(T) follows a free-exponent law extrapolating to 6.4 T. The tuning of the films and the rise of the fitted T0 with sheet resistance are shown. The hopping identification, the disorder-driven interpretation and the decoupling are not: ln R changes by only about 15 % across the fit window, the fitted T0 (6e-5 to 0.65 K) is far below the 15-50 K window where the model requires T0 to be much larger than T, and the Tc-T0 plot uses a selected subset of films with Tc of 2 K and above. Of 50 claims, 10 are Supported, 19 Partially Supported, 19 Unsupported and 2 Contradicted (both cosmetic or minor internal inconsistencies).

**In plain language.** The authors made zirconium nitride films with different amounts of nitrogen and found that more nitrogen makes the films more resistive and less superconducting, which is credible and clearly shown. They then argue that the way resistance changes with temperature shows electrons hopping between localized sites, and that the superconductivity is unaffected by this localization. The hopping analysis they use does not hold together on their own numbers, and the superconductivity comparison leaves out the films whose superconductivity was most suppressed, so these two conclusions are not established.

## 2. What the paper establishes

- Growth conditions tune the films across a broad range (A-04, A-05): with rising N2 flow, Tc falls from about 2.9 K to below 0.2 K and the resistance rises on cooling (Fig. 1), with substrate temperature and power also changing behaviour (Figs. 6, 7). One film per condition is shown.
- Microstructure: the (111) reflection dominates the XRD patterns (A-13) and the column width falls from about 34 to 21 nm as sheet resistance rises (A-10, Fig. 3d); the fitted T0 rises with sheet resistance across 25 films (C-08). The latter is a fact about a fit parameter, not evidence of hopping.
- Upper critical field: Hc2 is about 5 T at 2 K, a type-II behaviour (B-09); the three fits are open about their limitation, and the paper states that the zero-temperature extrapolations are not anchored and differ (6.4, 10.9, 13.0 T) (B-05). The coherence length arithmetic is correct (B-06 numbers recompute) and the 7 nm figure agrees with the one in the cited abstract (B-07, C-001).
- The statement that IBAS raised Tc of NbN and TiN is borne out by the two cited papers (E-04, C-002, C-003).
- Methods done well: the apparatus and fixed growth parameters are described precisely (Table I, Sec. II); three fit forms are shown side by side in Fig. 4b; the paper itself labels the free-exponent law as empirical and notes the limitation of the 1.8 K data floor.

## 3. Main problems

### 3.1 Critical

**C-03: "well described by 3D Mott variable-range hopping" (headline, Unsupported).** Fig. 5 spans about 5-75 K (the caption says 15-50 K) and ln R changes by 0.14, that is R by 15 %. All three linearizations are nearly straight on that scale; the discrimination is by eye. The slope of ln R against T^-1/4 (about 0.42) gives T0 of about 0.03 K, and Fig. 7 shows T0 from 6e-5 to 0.65 K. The hopping length a = 0.4 xi (T0/T)^(1/4) (C-009) is then about 0.06-0.08 xi at 15-50 K, while Mott hopping requires T0/T far above 1. The fit therefore parameterizes a weak resistance rise, not hopping. Weak localization, electron-electron interaction or granular tunnelling give the same size of change and are not considered. The films have 15-1300 ohm/sq at 200 nm, far from an insulator. Evidence: paper Figs. 5, 7 and C-009 (opened full text). Resolution: log-derivative analysis over a wider range, with T0 compared with T and the implied localization length with the film thickness.

**D-02: "a decoupling between localization physics and the superconducting energy scale" (headline, Unsupported).** It rests on Fig. 8, which contains about 16 films with Tc of 2 K and above, a set that cannot be matched to the 25 films of Fig. 7 and omits the films whose Tc is most suppressed (Fig. 1: 4 sccm at about 0.15 K, 6 sccm not superconducting). The paper's own premise (Tc suppressed as nitrogen flow and T0 rise) implies an anticorrelation over the full set. T0 is not a valid hopping parameter (C-03). The explanation offered (D-03, D-04) also states that the transition marks "the onset of phase coherence across the columnar array", which makes Tc depend on the boundaries that set the normal-state resistance. Resolution: Tc and sheet resistance for every film, with Tc defined, and an independent localization measure.

**D-05: "the monotonic scaling of ... T0 with sheet resistance confirms disorder-driven localization" (headline, Unsupported).** Both quantities are taken from the same R(T) data; no independent measure of disorder (mean free path, Hall density, composition) is given; the XRD paragraph says crystallinity is unchanged; nitrogen flow also changes stoichiometry, and the paper's own references indicate that nitrogen-rich ZrNx forms mixed or amorphous phases (C-004) and that Zr3N4 is an insulator with a lattice constant about 0.75 % larger than ZrN (C-006), which is also the direction of the XRD shift the paper reports. Resolution: composition, Hall data and mean free path for each film.

### 3.2 Major

- **D-01 (headline, Partially Supported).** "No systematic dependence of Tc on T0" holds only within the selected films of Fig. 8 (Tc 2.1-3.8 K, T0 2e-3 to 0.13 K), which cluster by power density, and not for the nitrogen series of Fig. 1. Tc definition and selection rule are not given.
- **B-02 (headline, Partially Supported).** Fits are compared only by R-squared (0.968, 0.983, 0.999) over 2.0-3.05 K; the "BCS" curve is the parabolic Gorter-Casimir form; WHH is the orbital-only form although the cited paper is the spin-orbit one, and the weak-coupling Pauli limit is 1.84 Tc = 5.6 T (C-008), below the orbital extrapolations (10.9, 13.0 T) and below 6.4 T.
- **B-04 and B-06 (headline, Partially Supported).** Hc2(0) of 6.4 T is one of 6.4/10.9/13.0 T from the authors' own fits, carries no uncertainty and is reported in the abstract without that range; xi of 7 nm is 5-7 nm by model and refers to one unidentified film. Hc2(2 K) of about 5 T is measured.
- **E-01 (headline, Partially Supported).** Tunability is shown, but no ZrN film was grown without the ion beam, the highest Tc here (about 3.8 K) is below the 7.32 K that the cited ref 8 abstract reports for conventionally sputtered ZrN (C-001), and the localization part is not established.
- **C-04, C-09, C-10, B-08, D-03.** Visual discrimination between linearizations; implied localization lengths of 35-600 nm (reviewer estimate with an assumed N(EF)), comparable to or larger than grains and film; disorder named the primary control without independent measurement; xi less than column width shown but confinement of pairing untested; the explanation of the lack of correlation untested.

## 4. Minor and cosmetic points

- A-02 (power density in text, Table I and legends differ; Contradicted, Cosmetic) and A-03 (Table I deposition temperature 300-500 C excludes the room-temperature and 250 C films; Contradicted, Minor).
- A-05: the 4 sccm and 6 sccm traces in Fig. 1 coincide from about 1.2 to 5 K; the 4 sccm downturn begins near the temperature at which Al contact pads become superconducting (reviewer knowledge, not a checked source).
- A-06 to A-09, A-11, A-12: XRD claim is stronger in the abstract than in the text; peak shift unquantified; "inverse" relationship with column width is a linear fall (1.6 times) against a 25-fold change of R; zone assignments unsupported; a narrow feature near 56.2 degrees is not discussed.
- A-07: "almost three orders of magnitude in sheet resistance" against about 15-1300 ohm/sq (1.9 orders) in the figures.
- B-01, B-03, B-10, B-11: curvature "expected for a dirty-limit" conflicts with the WHH conclusion; n has no uncertainty; the type-I argument is a non sequitur; the 9.8 T repeat is asserted only.
- C-01, C-02, C-05, C-06, C-07, C-11: the 50-250 K behaviour is described without data; the fit window is given three ways; Fig. 6 panels are unlabelled and one film was smoothed; a trend with substrate temperature rests on one film each; Fig. 7 does not mark which films are superconducting.
- D-04, E-02, E-03, E-05 to E-09: generic broadening cited as support; "without chemical substitution" while N content varies; background citations (refs 15-17 not opened; ref 19 is structural, 21 is TiN; refs 19/20 and 1/22 duplicated; refs 30-36 listed but not cited); textual typos in three places.

## 5. Concerns raised at intake

None: this is a standard review (the request stated it and that nobody would answer questions).

## 6. References

Opened and supporting what they are cited for: refs 4 and 18 (full text; E-04), ref 8 (abstract; 7 nm, B-07). Supporting in part: ref 19 (structure, not transport), refs 28 (MBE ZrN versus temperature), 14 (Zr3N4 theory, not ZrN films), 21 (TiN). Not opened beyond the record (unverified): refs 15, 16, 17 (E-03), ref 23 (Anders; an erratum exists, content not read), ref 29 (Chen et al.), ref 1/22 (Pilloud et al.). Two papers outside the reference list were opened as benchmarks (C-008, C-009). Every record matched the printed citation.

## 7. Methods

Sound: the growth apparatus and fixed parameters; four-probe transport; the openness about the Hc2 extrapolation; correct xi arithmetic. Gaps: no composition and no non-IBAS control (Topic 1); contacts, Tc definition and R definition (Topic 2); structural methods and peak analysis (Topic 3); VRH analysis (Topic 4); Hc2 fitting and spin terms (Topic 5); film selection for the Tc-T0 argument (Topic 6); uncertainties and smoothing (Topic 7); inconsistent quantities and an apparent coincidence of two Fig. 1 traces (Topic 8); no data availability statement (Topic 9).

## 8. What would settle the open questions

The smallest set that would resolve the Critical findings: (1) Tc, sheet resistance and T0 (with its window) for every film grown, with the Tc definition; (2) a self-consistent localization analysis: log-derivative of R(T) over a wider range, T0 compared with T, and the localization length compared with the film thickness, with Hall carrier density; (3) composition (N/Zr, O/Zr) and mean free path for each film.

Further: Hc2(T) down to T/Tc of 0.1-0.3 or WHH fits with spin-orbit and spin-paramagnetic terms; a non-IBAS ZrN control under identical conditions; confirmation that the Fig. 1 4 sccm and 6 sccm traces are independent and a non-superconducting-contact measurement of the 4 sccm film; XRD peak parameters; the 9.8 T data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: Variation of growth conditions enables controlled tuning... | established |
| C-03: ...well described by 3D Mott variable-range hopping (VRH) | not established |
| C-08: T0 increasing monotonically with sheet resistance... | established (as a fit-parameter trend) |
| D-01: Tc exhibits no systematic dependence on T0 | established in part |
| D-02: ...a decoupling between localization physics and the superconducting energy scale | not established |
| D-05: ...confirms disorder-driven localization as the governing mechanism | not established |
| B-02: ...not well described by the standard BCS model nor... WHH | established in part |
| B-04: extrapolates to mu0 Hc2(0) of about 6.4 T | established in part |
| B-06: The films have an extracted coherence length of 7 nm | established in part |
| E-01: ...established as a broadly tunable platform... | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | All films had a thickness of 200 nm, verified ex-situ with a... | 1 | Supported | none | Medium |
| A-02 | Depositions were carried out at power densities ranging from 3.18 W cm−2... | 1 | Contradicted | Cosmetic | High |
| A-03 | Deposition temperature 300 C to 500 C | 1 | Contradicted | Minor | High |
| A-04 | Variation of growth conditions enables controlled tuning from disordered metallic and superconducting... | 2 | Supported | none | Medium |
| A-05 | Increasing nitrogen flow drives an increase in sheet resistance, suppression of superconducting... | 1 | Supported | none | Medium |
| A-06 | XRD shows no measurable change in long range crystallinity or order. | 2 | Partially Supported | Minor | Medium |
| A-07 | spanning almost three orders of magnitude in sheet resistance | 1 | Unsupported | Minor | Medium |
| A-08 | As R□ increases, the (111) reflection shifts toward lower diffraction angles, while... | 1 | Partially Supported | Minor | Medium |
| A-09 | The shift to lower angle corresponds to an increase in lattice spacing,... | 2 | Unsupported | Minor | Medium |
| A-10 | Samples with smaller R□ have larger grains while samples with larger R□... | 1 | Supported | none | Medium |
| A-11 | showing an inverse relationship consistent with grain-boundary-limited scattering. | 2 | Unsupported | Minor | Medium |
| A-12 | which we best describe as being in zone T | 1 | Partially Supported | Minor | Low |
| A-13 | Superconducting films exhibit strong ZrN(111) texture | 1 | Supported | none | Medium |
| A-14 | as a function of nitrogen partial pressure, sputtering power and deposition temperature | 1 | Partially Supported | Minor | High |
| B-01 | Fig. 4a shows the systematic suppression of the superconducting transition with increasing... | 1 | Partially Supported | Minor | Medium |
| B-02 | Magnetotransport measurements are not well described by the standard BCS model nor... | 2 | Partially Supported | Major | Medium |
| B-03 | the free-exponent form gives the closest description of the data (R2 =... | 1 | Partially Supported | Minor | Medium |
| B-04 | extrapolates to µ0 Hc2 (0) ≈ 6.4 T | 2 | Partially Supported | Major | High |
| B-05 | Because all three fits are constrained only by data above 1.8 K,... | 1 | Supported | none | High |
| B-06 | The films have an extracted coherence length of 7 nm. | 2 | Partially Supported | Major | High |
| B-07 | We quote ξ (0) ≈ 7 nm from the best-fitting form, in... | 1 | Supported | none | Medium |
| B-08 | indicating that superconductivity develops within individual columns rather than averaging across them | 2 | Partially Supported | Major | Medium |
| B-09 | type-II behavior, though the measured field dependence departs from the WHH dirty-limit... | 1 | Supported | none | Medium |
| B-10 | this failure indicates that the films do not follow type-I scaling | 1 | Unsupported | Minor | High |
| B-11 | Measurements repeated in fields up to 9.8 T gave similar results and... | 1 | Unsupported | Minor | High |
| C-01 | At higher temperatures, approximately 150–250 K, the resistance exhibits weak temperature dependence... | 1 | Unsupported | Minor | High |
| C-02 | Between approximately 150 K 50 K, the films undergo a smooth crossover... | 1 | Unsupported | Minor | High |
| C-03 | In the insulating regime, low-temperature transport is well described by 3D Mott... | 2 | Unsupported | Critical | Medium |
| C-04 | The most extended linear regime is obtained for ln R versus T... | 2 | Partially Supported | Major | Medium |
| C-05 | extracted from low-temperature fits (15–50 K) | 1 | Unsupported | Minor | High |
| C-06 | As shown in Fig. 6, room–temperature deposited films exhibit good agreement with... | 1 | Partially Supported | Minor | Low |
| C-07 | This change indicates a reduction in disorder with increasing deposition temperature, consistent... | 2 | Partially Supported | Minor | Low |
| C-08 | with the characteristic temperature T0 increasing monotonically with sheet resistance over four... | 2 | Supported | none | Medium |
| C-09 | Within the Mott VRH framework, larger values of T0 correspond to reduced... | 2 | Unsupported | Major | Medium |
| C-10 | In both cases, disorder emerges as the primary control parameter governing the... | 2 | Unsupported | Major | Medium |
| C-11 | Superconducting samples fall on the same trend as non-superconducting films, indicating that... | 2 | Unsupported | Minor | High |
| D-01 | Tc exhibits no systematic dependence on T0 | 3 | Partially Supported | Major | Medium |
| D-02 | indicating a decoupling between localization physics and the superconducting energy scale | 3 | Unsupported | Critical | Medium |
| D-03 | The lack of correlation between T0 and Tc can be explained by... | 3 | Unsupported | Major | Medium |
| D-04 | This picture is further consistent with the field-induced broadening evident in Fig.... | 2 | Unsupported | Minor | Medium |
| D-05 | the monotonic scaling of the characteristic hopping temperature T0 with sheet resistance... | 2 | Unsupported | Critical | Medium |
| E-01 | These results establish IBAS-grown ZrN as a broadly tunable platform for investigating... | 2 | Partially Supported | Major | Medium |
| E-02 | in which disorder can be engineered without chemical substitution or post-growth processing | 2 | Unsupported | Minor | Medium |
| E-03 | Ion-beam assisted sputtering (IBAS) has been shown to enhance film densification and... | 1 | Partially Supported | Minor | Low |
| E-04 | IBAS has been reported to increase the superconducting transition temperature (Tc )... | 1 | Supported | none | High |
| E-05 | Prior reports show that elevated nitrogen partial pressure produces nitrogen-rich ZrNx films... | 1 | Partially Supported | Minor | Medium |
| E-06 | consistent with established reports of disorder-driven transport evolution in | 1 | Partially Supported | Minor | Low |
| E-07 | ZrN exhibits its highest Tc with a well defined (111) phase in... | 2 | Unsupported | Minor | Medium |
| E-08 | Evidently, ZrN provides a tunable platform for investigating electronic transport across conductive,... | 1 | Partially Supported | Minor | Low |
| E-09 | enhancing surface mobility and reaction kinetics, thereby promoting improved microstructure and, therefore,... | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | R. Potjan et al., 300 mm CMOS-compatible superconducting HfN and ZrN thin films for quantum applications, Applied Physics Letters 123, 172602 (2023) | abstract | confirmed |
| C-002 | T. Draher et al., Ion-beam Assisted Sputtering of Titanium Nitride Thin Films, arXiv:2210.15065 (2022); published as Scientific Reports 13, 6315 (2023) | full_text | confirmed |
| C-003 | T. Polakovic et al., Room temperature deposition of superconducting niobium nitride films by ion beam assisted sputtering, APL Materials 6, 076107 (2018); arXiv:1803.02417 (2018) | full_text | confirmed |
| C-004 | D. Liang and W. Dai, Effect of nitrogen partial pressure on structure, mechanical property, and corrosion behavior of ZrNx films prepared by reactive dc magnetron sputtering, Scanning 2023, 3604077 (2023) | abstract | confirmed |
| C-005 | B. J. May et al., Molecular beam epitaxy of superconducting zirconium nitride on GaN substrates, AIP Advances 14, 125327 (2024) | abstract | confirmed |
| C-006 | W. Y. Ching, Y.-N. Xu, L. Ouyang, Electronic and dielectric properties of insulating Zr3N4, Physical Review B 66, 235106 (2002) | abstract | confirmed |
| C-007 | F. Chen et al., Emergence of superconducting dome in ZrNx films via variation of nitrogen concentration, Science Bulletin 68, 674-678 (2023) | metadata | unverified |
| C-008 | M. Kano et al., Anisotropy of the upper critical field in a Co-doped BaFe2As2 single crystal, arXiv:0904.1418 (2009) | full_text | confirmed |
| C-009 | Y. Feng et al., Insulating phase at low temperature in ultrathin La0.8Sr0.2MnO3 films, arXiv:1607.00613 (2016) | full_text | confirmed |
| C-010 | A. Anders, A structure zone diagram including plasma-based deposition and ion etching, Thin Solid Films 518, 4087-4090 (2010) | metadata | unverified |
| C-011 | P. Patsalas and S. Logothetidis, Optical, electronic, and transport properties of nanocrystalline titanium nitride thin films, Journal of Applied Physics 90, 4725-4734 (2001) | abstract | confirmed |
| C-012 | D. Dobrev, Ion-beam-induced texture formation in vacuum-condensed thin metal films, Thin Solid Films 92, 41-53 (1982) | metadata | unverified |
| C-013 | M. Hibbs et al., Effects of substrate temperature and substrate material on the structure of reactively sputtered TiN films, Thin Solid Films 122, 115-129 (1984) | metadata | unverified |
| C-014 | E. Hirsch and I. Varga, Thin film annealing by ion bombardment, Thin Solid Films 69, 99-105 (1980) | metadata | unverified |
| C-015 | D. Pilloud et al., Reactively sputtered zirconium nitride coatings: structural, mechanical, optical and electrical characteristics, Surface and Coatings Technology 174-175, 338-344 (2003) | metadata | unverified |

## Appendix C: Limits of this review

- Not opened beyond the bibliographic record: refs 15, 16, 17, 23 (and the erratum to it), 29 and 1/22 (C-012, C-013, C-014, C-010, C-007, C-015); the verdicts of E-03, E-05, E-06 and C-07 are therefore held at Low or Medium confidence and no Contradicted verdict or Critical severity rests on them.
- Refs 8, 19, 28, 14 and 21 were read at abstract level only (full text not obtainable); ref 8's critical-field figure and coherence length are from its abstract.
- Quantities read from figures (axis ticks of Fig. 7, the slope in Fig. 5, counts of points in Fig. 8, XRD peak positions) are the reviewer's estimates from the rendered PDF pages, not measured values; they are marked as such in the claim blocks.
- The Al contact pad remark and the N(EF) of 1e22 per eV per cm3 used to scale the localization length are the reviewer's own assumptions, not checked sources.
- The paper gives no supplementary material or data; no raw data were available, so no fit could be redone.
- The whole method was run by a single agent with no sub-agents; Phase 7 was not done in a fresh context (see 07_verification.md).
- This is an AI-assisted draft for a qualified person to check.
