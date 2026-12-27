# Review of "Disorder-driven transport in ZrN thin films grown by ion-beam-assisted sputtering"

| | |
|---|---|
| Paper | arXiv:2609.13568, version v1 (submitted 11 September 2026) |
| Notices on the paper | none found (arXiv abstract page checked on 2026-12-14; no ancillary files) |
| Review | standard; 2026-12-14 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da), modified: technique and claim checklist cards removed for an ablation test; only the seven core cards used |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial (8 outside sources opened and confirmed; 9 reached as bibliographic records only and marked unverified) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It is a draft for a qualified person to check.

## 1. Summary

The paper grows 200 nm ZrN films by dc reactive sputtering with a neutralized nitrogen ion beam and reports that nitrogen flow, sputtering power and substrate temperature tune the films from superconducting metals (Tc of about 2 to 4 K) to non-superconducting films with rising resistance. It fits the low-temperature resistance with 3D Mott variable-range hopping (VRH), reports that the fitted T0 rises with sheet resistance while Tc does not follow T0, explains this "decoupling" by a 7 nm coherence length being smaller than a 25 nm column width, and fits Hc2(T) with a free-exponent law to give Hc2(0) of about 6.4 T. The qualitative growth trends (A-03, B-03, C-01, C-08) and the observation that Tc does not follow the fitted T0 across 17 films (D-01) are supported. The main problem is that the interpretation built on T0 is not: the fitted T0 values (6e-5 to 0.6 K) are far below the 15 to 50 K fit window, over which the resistance changes by only about 6 %, so the data do not identify Mott VRH, do not confirm localization (C-04, C-10), and do not carry the decoupling conclusion (D-03). Secondary problems are an Hc2(0) and coherence length that depend on the functional form because the data stop at 1.8 K, no non-IBAS control, no composition data, and several numerical inconsistencies between text, table and figures.

**In plain language.** The authors make thin films of a ceramic metal (zirconium nitride) and show that changing how much nitrogen goes in changes how well the film conducts electricity and at what temperature it becomes a superconductor. That much looks sound. They then say that the way the resistance rises on cooling follows a particular "hopping" pattern and that this has nothing to do with the superconductivity. The numbers they extract for the hopping pattern are, by their own figures, too small for that pattern to apply, and the evidence for the "nothing to do with" is thin. Their estimate of the highest magnetic field the films can survive depends on the formula chosen, because they could not measure close to absolute zero.

## 2. What the paper establishes

- Growth trends (C-01, B-03, C-08): in the series of Fig. 1, more N2 flow goes with higher normalized resistance, lower Tc and a rising R(T) in the highest-flow film; column width in about 10 films falls with sheet resistance (Fig. 3d); the fitted T0 rises with sheet resistance across 25 films (Fig. 7), with scatter.
- Tc against T0 (D-01): among about 17 superconducting films with T0 of 1.8e-3 to 0.13 K, Tc (2.1 to 3.8 K) does not follow T0 in a single monotonic way; films group by power density.
- Hc2 and coherence length, in narrower form (E-03 to E-05): over 2.0 to 3.05 K the resistive-midpoint Hc2 of one film reaches about 5 T and is well fitted by an empirical power law; the conversion from Hc2(0) to coherence length is arithmetically correct (7.2, 5.5 and 5.0 nm for 6.4, 10.9 and 13.0 T), and the paper states the model dependence of the extrapolation in the text and in the caption of Fig. 4.
- Context (F-01): references 4 and 18, read in full, support that IBAS raised Tc in TiN and NbN at room temperature.
- Methods done well: a detailed account of the growth geometry and ion-source settings (Sec. II); a direct comparison of three hopping laws rather than assuming one (Fig. 5), which rules out simple activation for the film shown; a cross-section SEM series with a plotted width dataset (Fig. 3d); and frank statements that the fits are "constrained only by data above 1.8 K" and that the power law is "only empirical".

## 3. Main problems

### 3.1 Critical

**3.1.1 Mott VRH is not identified, and the T0 interpretation fails (C-04, C-10; blocks D-03).** Fig. 5 shows ln R changing by about 0.14 (about 15 %) over the whole plotted range and by about 0.06 (about 6 %) over the stated 15 to 50 K window; the plotted slope gives T0 of about 0.03 K, consistent with Fig. 7 (6e-5 to 0.6 K). With T0 between 1.4 and 5.4 orders of magnitude below the fit temperatures, the factor exp[(T0/T)^(1/4)] is a few per cent; the condition for variable-range hopping (T0/T of about 50 or more, from Mott's formulas, not verified against a source in this run) is missed by about four orders of magnitude for the film of Fig. 5 (T0/T of about 2e-3 at 15 K) and by about three for the highest-T0 film (T0/T of about 0.04). Linearity of ln R against T^-1/4 over a factor of three in temperature, for a variation this small, does not separate Mott hopping from other weak-upturn mechanisms (weak localization, electron-electron interaction, granular tunnelling), and T^-1/2 is not distinguished from T^-1/4 by any quantitative test (C-05). The T0 against R correlation (C-08) is a real empirical trend but "confirms disorder-driven localization as the governing mechanism" (C-10) is not established. Evidence: Fig. 5 axes, Figs. 7 and 8, Sec. III p. 4; Efros and Shklovskii (C-007, abstract) for the competing law. What would resolve it: the local-exponent plot of every film and T0 compared with T; normal-state magnetoresistance in the window.

**3.1.2 The Tc/T0 "decoupling" is not established (D-03, blocked by C-04).** The inference needs T0 to be a localization measure (see 3.1.1), a comparison free of selection and confounds, and a mechanism. The set in Fig. 8 can only contain films that have a measured Tc, so films in which Tc has fallen are absent; Tc separates by power density (2.41, 3.29 and 4.39 W/cm2), which is not disorder; and the paper's own Fig. 1 and abstract report Tc falling as nitrogen flow raises R□, the quantity T0 tracks. The proposed mechanism (D-04) does not follow from xi being smaller than a column: the paper's own next sentence says the transition marks phase coherence across the column array, and in the granular-superconductor literature global coherence is set by the intergranular coupling (C-006, full text). Evidence: Figs. 1, 7, 8; Sec. III p. 5; C-006. What would resolve it: Tc and normal-state R□ at fixed temperature for every film, including non-superconducting ones, with composition.

### 3.2 Major

- **Hc2(0) and xi (E-04, E-05, E-01, E-03).** The paper's three forms extrapolate to 6.4, 10.9 and 13.0 T from data at T/Tc of 0.65 and above; the abstract gives only 6.4 T. R^2 of 0.999 does not select among them (reviewer's synthetic check in 05_methods.md). The "BCS" curve is the thermodynamic Hc law, the WHH form used has no spin terms although the cited theory has them (C-008), and Hc2 near 5 T at 1.8 K is close to the Pauli paramagnetic scale for this Tc (about 5.7 T, reviewer's recollection, unverified), which is not considered. The value 6.4 T equals the Hc2 in reference 8 for a ZrN film with Tc of 7.32 K (C-003, abstract), a coincidence the paper presents as agreement (E-06). Narrower statement that stands: Hc2 is about 5 T at 1.8 K and xi is 5 to 7 nm for one film.
- **Type of controls and composition (C-11, F-06, F-07).** No film grown without the ion beam, no composition (N/Zr, oxygen) and no repeat growths; so neither the attribution of the platform to IBAS nor the identification of "disorder" as the control parameter is shown. The Tc values reported (2.1 to 3.8 K) are well below the 7.32 K in reference 8, and reference 18 emphasized reduced sensitivity to nitrogen under IBAS where this paper sees strong sensitivity (C-002 full text); neither is discussed.
- **Tuning to an insulator is shown in one film (C-02).** Only the 6 sccm film (Fig. 1) is clearly insulating and its R□ is not given; the films analysed as "the insulating regime" have R□ of about 15 to 800 Ohm/sq.
- **T^-1/4 against T^-1/2 not discriminated (C-05).**

## 4. Minor and cosmetic points

- Power-density and deposition-temperature values differ between the text, Table I and the legends (A-01, A-02); the lowest measurement temperature is stated as 3 K but the base is 1.68 K (A-04); p(N2) is plotted without definition (A-05).
- The abstract says XRD "shows no measurable change in crystallinity" while the text and Fig. 2 show shifts, intensity and width changes; none is quantified (B-01, B-02).
- "Almost three orders of magnitude in sheet resistance" against about two decades in Figs. 2, 3d and 7 (B-07).
- The grain-boundary-scattering reading of Fig. 3d does not match the magnitudes: R changes about 25-fold, column width about 1.6-fold (B-04).
- Zone and "recrystallization" assignments by eye (B-05); reference 23 has a 2024 corrigendum whose content was not opened.
- Dependence on data not shown: R(T) at 50 to 300 K (C-03), the 9.8 T repeat (E-07), the smoothing of one panel in Fig. 6 (C-06).
- The inference from the parabola's misfit to "not type-I" (E-02); "Evidently ... tunable platform" from ZrN4 and Zr3N4 references (F-03); a statement of highest Tc with (111) texture without ZrN data (F-05); the densification claim rests on three 1980 to 1984 references that could not be read (F-02).
- Reference list: 19 and 20 are the same paper, 22 repeats 1, references 30 to 36 are never cited in the text, "Anders, 2009" in text against 2010 in the list.
- Fig. 7 and Fig. 8 films cannot be matched (n = 5, 5, 15 against about 3, 11, 3 symbols; 4.82 against 4.39 W/cm2).
- Data and code: no availability statement.

## 5. Concerns raised at intake

Not applicable: a standard review; no concerns were given.

## 6. References

Opened in full text: refs 4 and 18 (support F-01; ref 18 reports lower nitrogen sensitivity under IBAS than seen here). Opened as abstract: ref 8 (7 nm and 6.40 T, but for a film of Tc up to 7.32 K; supports in part), ref 19 (structure change at high nitrogen, not transport; supports in part), ref 28 (decreasing Tc with colder deposition in MBE ZrN; supports the direction), ref 26 (the WHH theory includes spin terms the paper omits). Could not be read beyond the record: refs 29, 15, 16, 17 (F-02, C-07), 12, 14, 21, 1/22, 23. The review's own added source, Beloborodov et al. (RMP 2007), was read in full text.

## 7. Methods

Growth is well described but reported inconsistently; transport lacks a Tc and R□ definition and temperature; the VRH analysis uses T0 values far below the fit temperatures; the Hc2 analysis is transparent about extrapolation but cannot constrain Hc2(0); structural characterization is qualitative; there are no composition data or non-IBAS control; the data have no uncertainties, repeat growths or availability statement (05_methods.md, topics 1 to 8). The checklist close-out is in 05_methods.md.

## 8. What would settle the open questions

Smallest set resolving the Critical findings (marked *):
1. * Local logarithmic derivative d ln R / d ln T from 300 K to the base temperature for all films, with T0 compared with the measuring temperature, and normal-state magnetoresistance in the fit window.
2. * Tc and R□ at a fixed temperature for every film, non-superconducting films included as upper limits, with growth power, flow and substrate temperature, and composition (RBS or XPS).
3. Hc2 at 0.1 to 1 K for the Fig. 4 film, with the WHH fit including spin terms and parameter uncertainties.
4. Matched films grown with and without the ion beam.
5. A table of all films with the figures they appear in, a data statement, and peak positions and widths with uncertainties.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: Higher N2 flow raises R, lowers Tc, gives rising R(T) | established |
| C-02: Growth conditions give controlled tuning from superconducting metal to insulating transport | established in part |
| C-04: Low-temperature transport is well described by 3D Mott VRH | not established |
| C-10: T0 against R confirms disorder-driven localization | not established |
| D-01: Tc has no systematic dependence on T0 | established |
| D-03: Decoupling between localization physics and the superconducting energy scale | not established |
| E-01: Hc2(T) is not described by BCS or WHH | established in part |
| E-03: Free-exponent law with n = 3.47 captures the phase boundary | established in part |
| E-04: Hc2(0) extrapolates to 6.4 T | established in part |
| E-05: Coherence length of 7 nm | established in part |
| F-06: IBAS-grown ZrN is a broadly tunable platform | established in part |

No recommendation in a journal's terms was requested.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Depositions were carried out at power densities ranging from 3.18 W cm−2 to 4.82 ... | 1 | Contradicted | Minor | High |
| A-02 | Deposition temperature 300 C to 500 C | 1 | Contradicted | Minor | High |
| A-03 | All films had a thickness of 200 nm, verified ex-situ with a profilometer. | 1 | Supported | none | Medium |
| A-04 | Most films were measured from 300 K to 3 K, with some being measured ... | 1 | Partially Supported | Cosmetic | Medium |
| A-05 | color indicates nitrogen partial pressure p(N2) | 1 | Partially Supported | Cosmetic | Medium |
| B-01 | XRD shows no measurable change in long range crystallinity or order. | 2 | Contradicted | Minor | Medium |
| B-02 | As R□ increases, the (111) reflection shifts toward lower diffraction angles ... The shift ... | 2 | Unsupported | Minor | Medium |
| B-03 | A linear inverse relationship is identified as shown in Fig. 3(d). | 1 | Supported | none | Medium |
| B-04 | showing an inverse relationship consistent with grain-boundary-limited scattering | 2 | Unsupported | Minor | Medium |
| B-05 | 700Ω/□–800Ω/□ in 3(a), show individual and distinct columnar structures with some recrystallization, which we ... | 1 | Unsupported | Minor | Medium |
| B-06 | Superconducting films exhibit strong ZrN(111) texture and type-II behavior | 1 | Partially Supported | Minor | Medium |
| B-07 | spanning almost three orders of magnitude in sheet resistance | 1 | Contradicted | Minor | Medium |
| C-01 | Increasing nitrogen flow drives an increase in sheet resistance, suppression of superconducting transition temperature, ... | 1 | Supported | none | Medium |
| C-02 | Variation of growth conditions enables controlled tuning from disordered metallic and superconducting behavior to ... | 2 | Partially Supported | Major | Medium |
| C-03 | The data in this temperature range are best described by a monotonic, metallic–like conduction ... | 1 | Unsupported | Minor | Medium |
| C-04 | In the insulating regime, low-temperature transport is well described by 3D Mott variable-range hopping ... | 2 | Unsupported | Critical | Medium |
| C-05 | The most extended linear regime is obtained for ln R versus T −1/4, while ... | 2 | Partially Supported | Major | Medium |
| C-06 | As the deposition temperature is increased, the temperature range over which VRH provides a ... | 1 | Partially Supported | Minor | Low |
| C-07 | This change indicates a reduction in disorder with increasing deposition temperature | 1 | Partially Supported | Minor | Medium |
| C-08 | T0 increases monotonically with increasing R□. | 1 | Supported | none | Medium |
| C-09 | Across the dataset, T0 varies by nearly four orders of magnitude, from ∼ 10−5 ... | 1 | Partially Supported | Cosmetic | Medium |
| C-10 | the monotonic scaling of the characteristic hopping temperature T0 with sheet resistance confirms disorder-driven ... | 2 | Unsupported | Critical | Medium |
| C-11 | disorder emerges as the primary control parameter governing the crossover from metallic to localized ... | 2 | Unsupported | Major | Medium |
| D-01 | Tc exhibits no systematic dependence on T0 | 2 | Supported | none | Medium |
| D-02 | Superconducting samples fall on the same trend as non-superconducting films, indicating that superconductivity emerges ... | 2 | Unsupported | Minor | Medium |
| D-03 | indicating a decoupling between localization physics and the superconducting energy scale. | 3 | Unsupported | Critical | Medium |
| D-04 | Pairing is therefore set by the local environment of the column interior, while hopping ... | 3 | Unsupported | Major | Medium |
| E-01 | Magnetotransport measurements are not well described by the standard BCS model nor the dirty ... | 2 | Partially Supported | Major | Medium |
| E-02 | this failure indicates that the films do not follow type-I scaling. | 1 | Partially Supported | Cosmetic | High |
| E-03 | the free-exponent form gives the closest description of the data (R2 = 0.999) with ... | 2 | Partially Supported | Major | High |
| E-04 | the free-exponent fit yields µ0 Hc2 (0) ≈ 6.4 T | 2 | Partially Supported | Major | High |
| E-05 | The films have an extracted coherence length of 7 nm. | 2 | Partially Supported | Major | High |
| E-06 | in agreement with the 7 nm reported for reactively sputtered ZrN. | 1 | Partially Supported | Minor | Medium |
| E-07 | Measurements repeated in fields up to 9.8 T gave similar results and were again ... | 1 | Cannot Evaluate | Minor | Medium |
| F-01 | IBAS has been reported to increase the superconducting transition temperature ... of NbN and ... | 1 | Supported | none | High |
| F-02 | Ion-beam assisted sputtering (IBAS) has been shown to enhance film densification and adhesion, reduce ... | 1 | Cannot Evaluate | Minor | Low |
| F-03 | Evidently, ZrN provides a tunable platform for investigating electronic transport across conductive, resistive, and ... | 1 | Unsupported | Minor | Medium |
| F-04 | Prior reports show that elevated nitrogen partial pressure produces nitrogen-rich ZrNx films with enhanced ... | 1 | Partially Supported | Minor | Medium |
| F-05 | ZrN exhibits its highest Tc with a well defined (111) phase in its cubic ... | 2 | Unsupported | Minor | Medium |
| F-06 | These results establish IBAS-grown ZrN as a broadly tunable platform for investigating disorder-driven transport | 2 | Partially Supported | Major | Medium |
| F-07 | in which disorder can be engineered without chemical substitution or post-growth processing | 2 | Unsupported | Minor | Medium |

Totals: 6 Supported, 16 Partially Supported, 13 Unsupported, 4 Contradicted, 2 Cannot Evaluate (41 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | T. Draher et al., Ion-beam assisted sputtering of titanium nitride thin films, Scientific Reports 13, 6315 (20... | full_text | confirmed |
| C-002 | T. Polakovic et al., Room temperature deposition of superconducting niobium nitride films by ion beam assisted... | full_text | confirmed |
| C-003 | R. Potjan et al., 300 mm CMOS-compatible superconducting HfN and ZrN thin films for quantum applications, Appl... | abstract | confirmed |
| C-004 | D. Liang and W. Dai, Effect of nitrogen partial pressure on structure, mechanical property, and corrosion beha... | abstract | confirmed |
| C-005 | B. J. May et al., Molecular beam epitaxy of superconducting zirconium nitride on GaN substrates, AIP Advances ... | abstract | confirmed |
| C-006 | I. S. Beloborodov, A. V. Lopatin, V. M. Vinokur, K. B. Efetov, Granular electronic systems, Reviews of Modern ... | full_text | confirmed |
| C-007 | A. L. Efros and B. I. Shklovskii, Coulomb gap and low temperature conductivity of disordered systems, Journal ... | abstract | confirmed |
| C-008 | N. R. Werthamer, E. Helfand and P. C. Hohenberg, Temperature and purity dependence of the superconducting crit... | abstract | confirmed |
| C-009 | F. Chen et al., Emergence of superconducting dome in ZrNx films via variation of nitrogen concentration, Scien... | metadata | unverified |
| C-010 | D. Dobrev, Ion-beam-induced texture formation in vacuum-condensed thin metal films, Thin Solid Films 92, 41 (1... | metadata | unverified |
| C-011 | M. Hibbs, B. Johansson, J.-E. Sundgren, U. Helmersson, Effects of substrate temperature and substrate material... | metadata | unverified |
| C-012 | E. Hirsch and I. Varga, Thin film annealing by ion bombardment, Thin Solid Films 69, 99 (1980) | metadata | unverified |
| C-013 | S. Yao et al., Pressure-induced novel ZrN4 semiconductor materials with high dielectric constants: a first-pri... | metadata | unverified |
| C-014 | W. Y. Ching, Y.-N. Xu, L. Ouyang, Electronic and dielectric properties of insulating Zr3N4, Physical Review B ... | metadata | unverified |
| C-015 | A. Anders, A structure zone diagram including plasma-based deposition and ion etching, Thin Solid Films 518, 4... | metadata | unverified |
| C-016 | D. Pilloud, A. Dehlinger, J. Pierson, A. Roman, L. Pichon, Reactively sputtered zirconium nitride coatings: st... | metadata | unverified |
| C-017 | P. Patsalas and S. Logothetidis, Optical, electronic, and transport properties of nanocrystalline titanium nit... | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material exists or was supplied; the paper's data for R(T) above 50 K, the 9.8 T measurement, per-film conditions and uncertainties are not in the paper, so claims relying on them are Unsupported or Cannot Evaluate (C-03, E-07).
- References 15 to 17, 29, 12, 14, 1/22, 21 and 23 (and the corrigendum to 23) were reached as bibliographic records only; refs 8, 19, 26, 28 as abstracts. Statements resting on them are marked unverified or partial and no Contradicted verdict or Critical severity relies on them.
- The Pauli-limit scale (1.86 T/K times Tc) and the Mott VRH validity condition (T0/T of about 50 or more) are the reviewer's recollection of standard results and no source for either was opened in this run; the verdicts that mention them (C-04, E-01) rest also on the paper's own numbers (Figs. 5, 7, 8; Sec. III).
- Values read from plots (the Fig. 5 slope, Fig. 7 and 8 ranges, Fig. 2 peak widths) are estimates from page images at 100 to 300 dpi.
- The review was produced in a single agent: no fresh-context verification pass was possible (see 07_verification.md).
