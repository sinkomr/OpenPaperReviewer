# Review of "Disorder-driven transport in ZrN thin films grown by ion-beam-assisted sputtering"

| | |
|---|---|
| Paper | arXiv:2609.13568, version v1 (11 Sep 2026) |
| Notices on the paper | none found (arXiv landing page opened 2026-12-16; no correction, withdrawal or comment) |
| Review | standard; 2026-12-16 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0-dev (commit 4498b87), unmodified |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Citation verification is partial: the sources the review's verdicts lean on were opened (full text or abstract) except the sources listed as unverified in Appendix B (refs. [29], [26], the Mott/WHH reference works and the Anders erratum); none of the Critical findings rests on an unverified source.

## 1. Summary

The paper grows 200 nm ZrN films by ion-beam-assisted sputtering at different nitrogen flows, sputtering powers and substrate temperatures, and reports a change from superconducting (Tc ≈ 2 to 3.8 K) to non-superconducting, resistance-upturn behaviour; a low-temperature resistance that it fits with 3D Mott variable-range hopping, with a fit parameter T0 that grows with sheet resistance; no correlation between Tc and T0, read as a decoupling of localization from superconductivity and explained by a coherence length (7 nm) smaller than the columnar grain width (≈25 nm); and an upper critical field described by a free-exponent power law that extrapolates to 6.4 T. What holds: the growth is well described, Fig. 1 shows Tc suppression and a resistance upturn with nitrogen flow, SEM shows narrower columns at higher sheet resistance, the XRD is (111)-dominant, and the authors state candidly that their Hc2 fits are not anchored near zero temperature. What does not hold, for the most important reason: the identification of Mott hopping rests on one film whose resistance changes by about 15 % over the fit window and on T0 values (5e-5 to 0.65 K) far below the temperatures at which they were fitted, and the decoupling claim is built on that T0 and on a Tc-T0 plot that contains only the films still superconducting above about 1.7 K. The mechanism picture, the 6.4 T value and the "controlled tuning" are consequently not established as written.

**In plain language.** The authors made thin films of a hard, metal-like ceramic (zirconium nitride) and found that adding more nitrogen while growing makes the films less conductive and eventually stops them superconducting. They then claimed that the way electrons move in the poorly conducting films is a specific kind of "hopping" between trapped sites, and that this trapping has nothing to do with the temperature at which the films become superconducting. The data shown are too thin to support the hopping picture (the resistance barely changes) or the "nothing to do with" conclusion (the plot leaves out the films where superconductivity disappeared). The simple observations, such as how resistance and superconductivity change with nitrogen, are fine.

## 2. What the paper establishes

- **Trends with nitrogen flow.** In one six-film series, higher N2 flow lowers Tc (≈2.9 to 2.5 K for 1.1 to 2 sccm, none above 1.7 K at 3 sccm, ≈0.1 to 0.3 K at 4 sccm) and raises the low-temperature resistance upturn up to a factor ≈3.7 at 6 sccm (A-02, Fig. 1). Fig. 4a shows the expected suppression and broadening of the transition in field (C-02).
- **Structure.** All four XRD films are (111)-dominant fcc ZrN with no extra phase peaks, with a weakening (200) peak as R□ rises (B-03, B-08). SEM shows a decrease of columnar width from ≈34 to ≈21 nm as R□ goes from 53 to 1300 Ω/□ (B-05). The 200 nm thickness is stated and routine (A-09).
- **Hc2 analysis.** The Hc2 data lie between 2.0 and 3.05 K, the three fit forms give very different T = 0 values (6.4, 10.9, 13.0 T), and the paper says so (C-06). The coherence-length arithmetic is correct (7.17, 5.49, 5.03 nm from the three Hc2(0) values; Appendix of 07_verification.md), and the 7 nm figure matches a published ZrN value (C-09, C-10).
- **Literature.** IBAS is reported to raise Tc in NbN and TiN, as the paper says (F-05).
- **Narrower forms of the headline claims that do stand:** growth conditions move the films from superconducting to non-superconducting with an upturn (A-01 narrower); ξ(0) lies between about 5 and 7 nm for the film analysed (C-08 narrower); among 17 films with Tc above about 2 K, Tc does not follow T0 (E-05 narrower).
- **Methods done well:** a detailed growth description (target, gases, ion energy, cleaning steps), contact pads to stabilise contacts, comparison of three hopping laws on one film, disclosure of one smoothed data set and of the model-dependence of the Hc2 extrapolation.

## 3. Main problems

### 3.1 Critical

**3.1.1 The hopping identification is not established (D-04, with D-03, D-05, D-06).** The abstract says transport "in the insulating regime" is "well described by 3D Mott variable-range hopping". In Fig. 5 (one unidentified film) ln R changes from ≈6.35 to ≈6.49 over about 5 to 50 K: R changes by ≈15 %, and the T^-1/4 and T^-1/2 curves are nearly equally straight. From the plotted slope (≈0.47) the T0 of that film is ≈0.05 K; Fig. 7 gives T0 from ≈5e-5 K to ≈0.65 K. The hopping exponent (T0/T)^(1/4) is therefore between ≈0.03 and ≈0.6, whereas Mott's law presumes hops longer than the localization length, i.e. T0 well above T. A rough localization-length estimate (assumed density of states, textbook relation) gives tens to hundreds of nanometres for these T0, at or above the film thickness. The films are not insulating in any strong sense: R□ ≈ 20 to 700 Ω/□ (h/e² ≈ 25.8 kΩ), several are superconducting, and R(5 K)/R(90 K) is only ≈1.1 to 1.6 in Fig. 1. In Fig. 6 the Mott line fits only below ≈8 to 16 K, much of the 15 to 50 K (or 5 to 50 K: the paper gives both) window used for T0. Weak localization and electron-electron interaction corrections, fluctuation conductivity near Tc, and granular tunnelling would give the same 15 % changes and are not tested. What would resolve it: local activation energy w(T) and a comparison of T^-1/4, T^-1/2, ln T and T^1/2 forms over a wide resistance range, with an independent localization length.

**3.1.2 The "decoupling" of localization and superconductivity is not established (E-07, with E-05, E-08).** The inference needs T0 to measure localization (3.1.1), Tc to be compared across the whole film set, and a Tc-R□ relation. Fig. 8 shows only 17 films with Tc ≥ ≈2 K, so the films in which superconductivity is suppressed (3 and 4 sccm and above, which are the high-T0 end according to Fig. 7's colour scale) are excluded by construction; Tc clusters by power density rather than by T0 (≈3.2 to 3.8 K at 2.41 W/cm², ≈2.1 to 2.2 K at 4.39 W/cm²); within one power series Tc falls monotonically with T0 (three films); and Fig. 1 itself shows Tc suppression with nitrogen flow. The column-width mechanism (ξ ≈ 5 to 7 nm < columns ≈ 21 to 34 nm) makes a within-column order parameter possible but is not tested, and the paper's own statement that the resistive transition marks network coherence contradicts the use of the resistive midpoint as the pair-breaking field for ξ. What would resolve it: Tc (or an upper bound) against T0 and R□ for all films at fixed power, with a measured localization length.

### 3.2 Major

**3.2.1 "Controlled tuning", disorder as primary control parameter and "broadly tunable platform" (A-01, F-01, F-02, A-03).** The films change from superconducting to non-superconducting, but no run table, no repeats, no composition and no non-IBAS control exist, and p(N2) in Fig. 7 does not order R□ cleanly. "Disorder" is identified with R□ itself; N, O content, strain and microstructure vary together. The authors' own NbN paper reports "lower sensitivity to nitrogen concentration" under IBAS [C-002], and their TiN paper compares IBAS and conventional sputtering directly [C-001]; neither comparison is made here. What would resolve it: a table of all films, composition (RBS or XPS), repeats and matched films without the ion beam.

**3.2.2 T0 versus R□ and what it confirms (E-01, E-04, D-03).** The trend of rising T0 with R□ is real (≈4 decades in T0 over ≈1.5 decades in R□) but it has up to a decade of scatter at fixed R□, and T0 is a slope of ln R(T) so the correlation with R□ is not independent. "Confirms disorder-driven localization as the governing mechanism" is stronger than any measurement shown.

**3.2.3 The Hc2 analysis (C-01, C-04, C-08).** The abstract's statement that BCS and WHH do not describe the data well rests on R² values of 0.968, 0.983 and 0.999 from about 20 points between 2.0 and 3.05 K (T/Tc ≥ 0.65), without uncertainties, with orbital-only WHH, and with a WHH slope at Tc (≈4.9 T/K implied) below the slope implied by the free-exponent fit (≈7.3 T/K). The extrapolated 6.4 T and ξ = 7 nm come from the form that the authors themselves call empirical and unanchored near T = 0; the three forms give 6.4 to 13.0 T and 5.0 to 7 nm. The film is not identified; a statement about runs at 9.8 T (above the fitted Hc2(0)) is unsupported by data (C-07).

**3.2.4 Grain-boundary mechanism (B-06, E-08).** R□ changes by a factor 25 while columnar width changes by 1.6; boundary scattering alone cannot explain this, and the TiN literature the paper cites shows vacancy scattering in over-stoichiometric films [C-010]. The picture that pairing is set in column interiors and hopping through boundaries has no direct test.

## 4. Minor and cosmetic points

- Table I says deposition temperature "300 C to 500 C", but films are described as room-temperature and 250 °C (A-06); power density is 3.18 (text), 2.41 (Table I, Fig. 7) and 4.39 vs 4.82 W/cm² (Fig. 8 vs Fig. 7) (A-07).
- "Almost three orders of magnitude in sheet resistance" (A-04): the figures show ≈1.4 to 1.5 decades (20 to 1300 Ω/□).
- The 3 sccm caption "onset of a transition" is not visible in Fig. 1 (A-05); the 4 and 6 sccm curves coincide from 1.5 K to 5 K, which should be explained.
- XRD: the (111) shift (B-02) and its attribution to "disorder" (B-04) are not quantified or separated from composition and stress; the abstract's "no measurable change" in crystallinity (B-01) disagrees with the text's own (200) and shift observations; no (111)-Tc link for ZrN is cited (B-07).
- Fit window: 15 to 50 K in the text, 5 to 50 K in the Fig. 7 caption and in the Fig. 5 axes (D-05); the paper's T0 end points (1e-5 to 1e-1 K) differ from Fig. 7 (≈5e-5 to 0.65 K) (E-02); Fig. 6 panels are unlabelled (D-06); the 150 to 250 K and crossover statements are only partly visible in Fig. 6 (D-01, D-02).
- The inference that the films do not follow type-I scaling does not follow from a poor parabolic fit (C-05); the statement of curvature expected for a dirty-limit superconductor conflicts with the abstract's WHH statement (C-03).
- Superconducting films are not marked in Fig. 7 (E-06); the granular "phase coherence" explanation is untested (E-09).
- References: refs. 1 and 22, and refs. 19 and 20, are duplicates; refs. 30 to 36 are not cited in the text; ref. [5] (Wallraff) is about niobium and aluminum circuits, not TiN (G-01); refs. [12] and [14] concern ZrN4 and Zr3N4, not ZrN (G-02); "Anders, 2009" vs 2010.
- F-03: nitrogen flow changes stoichiometry, so "without chemical substitution" is a statement about process steps only; F-04: the TiN paper says its beam, with the same 100 eV, 0.5 A, does not promote a new orientation; F-06: refs. 15 to 17 not read.

## 5. Concerns raised at intake

None (standard review).

## 6. References

- Supported in use: [18] (NbN IBAS, full text, C-002); [8] (ZrN ξ = 7 nm and 6.40 T, abstract, C-003); [28] (deposition temperature trend, abstract, C-005).
- Support in part: [4] (TiN IBAS: Tc +10 % supported, texture not, full text, C-001); [19] and [21] (structure and scattering mechanisms, abstracts).
- Do not support the statement they are attached to: [5] (no TiN content, full text, C-004); [12] and [14] (other compounds, abstracts, in part).
- Not read (metadata only): [26], [27] (WHH papers), [29] (nitrogen dome), [15] to [17] (old ion-bombardment papers), [6] and [11] and [13]. Refs. [30] to [36] are not cited in the text.

## 7. Methods

Growth is well described but not tied film by film to outcomes (no run table, composition or repeats). XRD and SEM give a consistent picture of (111) columnar films but without quantified peak parameters or width uncertainties. Transport was measured with a standard four-probe method but Tc and Hc2 criteria are not defined. The Hc2 analysis compares three forms and flags its own extrapolation limit, but without uncertainties and with orbital-only WHH. The hopping analysis rests on three linearisations of one film and on T0 values much smaller than the fit temperature. Fit windows are inconsistent across the paper. No data or code are available.

## 8. What would settle the open questions

1. (Smallest set for the Critical findings) For all 25 films: a table of N2 flow, power, substrate temperature, R□, Tc (criterion stated; upper bound where none), and T0 with the fit window, plus R(T) from 2 to 300 K with the local activation energy w(T) and fits of T^-1/4, T^-1/2, ln T and T^1/2 forms. Add Tc plotted against R□ and T0 with all films.
2. Composition (N/Zr, O) for the films, so that "disorder" can be tied to a measured parameter, plus an independent localization length (for example magnetoresistance).
3. Hc2(T) to about 0.3 Tc on an identified film (the authors have dilution-refrigerator access), with fit uncertainties, the full WHH form and a stated Hc2 criterion; show the 9.8 T runs.
4. Matched films grown without the ion beam, to establish what IBAS contributes.
5. A direct test of the column-interior picture (local probes), and peak positions, widths and rocking curves for the XRD.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: controlled tuning from metallic/superconducting to insulating transport | established in part |
| C-01: Hc2 not well described by BCS or WHH | established in part |
| C-04: free-exponent power law, n ≈ 3.47, extrapolating to 6.4 T | established in part |
| C-08: coherence length of 7 nm | established in part |
| D-04: transport well described by 3D Mott VRH | not established |
| E-01: T0 increases monotonically with R□ over four decades | established in part |
| E-05: Tc has no systematic dependence on T0 | established in part |
| E-07: decoupling of localization physics and superconducting energy scale | not established |
| F-01: disorder is the primary control parameter | established in part |
| F-02: IBAS-grown ZrN is a broadly tunable platform | established in part |


## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Variation of growth conditions enables controlled tuning from disordered metallic and superconducting behavior to ... | 2 | Partially Supported | Major | Medium |
| A-02 | increasing nitrogen flow leads towards more resistive behavior and lower Tc of the films | 1 | Supported | none | Medium |
| A-03 | Increasing nitrogen flow drives an increase in sheet resistance | 1 | Partially Supported | Minor | Medium |
| A-04 | spanning almost three orders of magnitude in sheet resistance | 1 | Unsupported | Minor | Medium |
| A-05 | The 3.0 sccm sample shows the onset of a transition but was not measured ... | 1 | Unsupported | Minor | Medium |
| A-06 | Deposition temperature 300 C to 500 C | 1 | Contradicted | Minor | High |
| A-07 | Depositions were carried out at power densities ranging from 3.18 W cm−2 to 4.82 ... | 1 | Contradicted | Cosmetic | High |
| A-08 | electronic disorder, reflected in sheet resistance, is more consistent at quantifying the resulting film ... | 1 | Partially Supported | Minor | Medium |
| A-09 | All films had a thickness of 200 nm, verified ex-situ with a profilometer. | 1 | Supported | none | Medium |
| B-01 | XRD shows no measurable change in long range crystallinity or order. | 2 | Partially Supported | Minor | Medium |
| B-02 | As R□ increases, the (111) reflection shifts toward lower diffraction angles | 2 | Unsupported | Minor | Medium |
| B-03 | the secondary peaks such as (200) can be seen increasing in intensity as R□ ... | 1 | Supported | none | Medium |
| B-04 | The shift to lower angle corresponds to an increase in lattice spacing, consistent with ... | 2 | Unsupported | Minor | Medium |
| B-05 | Samples with smaller R□ have larger grains while samples with larger R□ values demonstrate ... | 1 | Supported | none | Medium |
| B-06 | showing an inverse relationship consistent with grain-boundary-limited scattering | 2 | Unsupported | Major | Medium |
| B-07 | ZrN exhibits its highest Tc with a well defined (111) phase in its cubic ... | 1 | Unsupported | Minor | Medium |
| B-08 | Superconducting films exhibit strong ZrN(111) texture | 1 | Supported | none | Medium |
| C-01 | Magnetotransport measurements are not well described by the standard BCS model nor the dirty ... | 2 | Partially Supported | Major | Medium |
| C-02 | Fig. 4a shows the systematic suppression of the superconducting transition with increasing magnetic field. | 1 | Supported | none | High |
| C-03 | The transition evolves continuously and exhibits the curvature expected for a dirty-limit type-II superconductor. | 1 | Partially Supported | Minor | Medium |
| C-04 | The phase boundary is instead captured by a free-exponent power law … with n ... | 2 | Partially Supported | Major | Medium |
| C-05 | The parabolic form (Eq. 1) is the poorest description (R2 = 0.968), deviating from ... | 1 | Partially Supported | Minor | Medium |
| C-06 | Because all three fits are constrained only by data above 1.8 K, none of ... | 1 | Supported | none | High |
| C-07 | Measurements repeated in fields up to 9.8 T gave similar results and were again ... | 1 | Unsupported | Minor | Medium |
| C-08 | The films have an extracted coherence length of 7 nm. | 2 | Partially Supported | Major | Medium |
| C-09 | in agreement with the 7 nm reported for reactively sputtered ZrN | 1 | Supported | none | Medium |
| C-10 | This is several times smaller than the columnar widths of ≈ 25 nm measured ... | 1 | Supported | none | Medium |
| D-01 | At higher temperatures, approximately 150–250 K, the resistance exhibits weak temperature dependence characteristic of ... | 1 | Partially Supported | Minor | Low |
| D-02 | Between approximately 150 K 50 K, the films undergo a smooth crossover from disordered ... | 1 | Partially Supported | Minor | Low |
| D-03 | The most extended linear regime is obtained for ln R versus T −1/4 , ... | 2 | Partially Supported | Major | Medium |
| D-04 | In the insulating regime, low-temperature transport is well described by 3D Mott variable-range hopping ... | 2 | Unsupported | Critical | Medium |
| D-05 | extracted from low-temperature fits (15–50 K) | 1 | Contradicted | Minor | High |
| D-06 | room–temperature deposited films exhibit good agreement with 3D Mott VRH down to ∼ 15 ... | 2 | Unsupported | Minor | Medium |
| D-07 | This change indicates a reduction in disorder with increasing deposition temperature, consistent with prior ... | 1 | Partially Supported | Minor | Medium |
| E-01 | with the characteristic temperature T0 increasing monotonically with sheet resistance over four orders of ... | 2 | Partially Supported | Major | Medium |
| E-02 | T0 varies by nearly four orders of magnitude, from ∼ 10−5 to ∼ 10−1 ... | 1 | Partially Supported | Cosmetic | High |
| E-03 | larger values of T0 correspond to reduced localization lengths | 1 | Partially Supported | Minor | Medium |
| E-04 | the monotonic scaling of the characteristic hopping temperature T0 with sheet resistance confirms disorder-driven ... | 2 | Unsupported | Major | Medium |
| E-05 | Tc exhibits no systematic dependence on T0 | 2 | Partially Supported | Major | Medium |
| E-06 | Superconducting samples fall on the same trend as non-superconducting films, indicating that superconductivity emerges ... | 2 | Unsupported | Minor | Medium |
| E-07 | indicating a decoupling between localization physics and the superconducting energy scale | 3 | Unsupported | Critical | Medium |
| E-08 | Pairing is therefore set by the local environment of the column interior, while hopping ... | 2 | Unsupported | Major | Medium |
| E-09 | in a granular film the resistive transition marks the onset of phase coherence across ... | 2 | Unsupported | Minor | Medium |
| F-01 | disorder emerges as the primary control parameter governing the crossover from metallic to localized ... | 2 | Partially Supported | Major | Medium |
| F-02 | These results establish … as a broadly tunable platform for investigating disorder-driven transport and ... | 2 | Partially Supported | Major | Medium |
| F-03 | disorder can be engineered without chemical substitution or post-growth processing | 1 | Partially Supported | Minor | Medium |
| F-04 | has previously been demonstrated to enhance film texture in NbN and TiN | 1 | Partially Supported | Minor | High |
| F-05 | IBAS has been reported to increase the superconducting transition temperature (Tc ) of NbN ... | 1 | Supported | none | High |
| F-06 | IBAS has been shown to enhance film densification and adhesion, reduce void formation, and ... | 1 | Partially Supported | Minor | Low |
| G-01 | Titanium nitride has received particular attention due to its metallic optical response, high carrier ... | 1 | Partially Supported | Cosmetic | Medium |
| G-02 | as a dielectric or insulating layer in electronic and microelectronic applications | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | T. Draher et al., Ion-beam assisted sputtering of titanium nitride thin films, Sci. Rep. 13, 6315 (2023) (arXiv:2210.15065v3 read) | full_text | confirmed |
| C-002 | T. Polakovic et al., Room temperature deposition of superconducting niobium nitride films by ion beam assisted sputtering, APL Mater. 6, 076107 (2018) (arXiv:1803.02417v3 read) | full_text | confirmed |
| C-003 | R. Potjan et al., 300 mm CMOS-compatible superconducting HfN and ZrN thin films for quantum applications, Appl. Phys. Lett. 123, 172602 (2023) | abstract | confirmed |
| C-004 | A. Wallraff et al., Strong coupling of a single photon to a superconducting qubit using circuit quantum electrodynamics, Nature 431, 162 (2004) (arXiv:cond-mat/0407325v1 read, earlier title) | full_text | confirmed |
| C-005 | B. J. May et al., Molecular beam epitaxy of superconducting zirconium nitride on GaN substrates, AIP Adv. 14, 125327 (2024) | abstract | confirmed |
| C-006 | F. Chen et al., Emergence of superconducting dome in ZrNx films via variation of nitrogen concentration, Sci. Bull. 68, 674 (2023) | metadata | unverified |
| C-007 | S. Yao et al., Pressure-induced novel ZrN4 semiconductor materials with high dielectric constants: a first-principles study, Phys. Chem. Chem. Phys. 25, 28727 (2023) | abstract | confirmed |
| C-008 | W. Y. Ching, Y.-N. Xu, L. Ouyang, Electronic and dielectric properties of insulating Zr3N4, Phys. Rev. B 66, 235106 (2002) | abstract | confirmed |
| C-009 | D. Liang and W. Dai, Effect of nitrogen partial pressure on structure, mechanical property, and corrosion behavior of ZrNx films prepared by reactive DC magnetron sputtering, Scanning 2023, 3604077 (2023) | abstract | confirmed |
| C-010 | P. Patsalas and S. Logothetidis, Optical, electronic, and transport properties of nanocrystalline titanium nitride thin films, J. Appl. Phys. 90, 4725 (2001) | abstract | confirmed |
| C-011 | B. I. Shklovskii and A. L. Efros, Electronic Properties of Doped Semiconductors, Springer (1984) | none | unverified |
| C-012 | N. R. Werthamer, E. Helfand, P. C. Hohenberg, Temperature and purity dependence of the superconducting critical field, Hc2. III. Electron spin and spin-orbit effects, Phys. Rev. 147, 295 (1966) | metadata | unverified |
| C-013 | A. Anders, Corrigendum to A structure zone diagram including plasma-based deposition and ion etching, Thin Solid Films (2024) | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material is referenced by the paper or available on the arXiv page; no raw data, code or run table was available, so all quantities from figures were read by eye or digitised from page images (reading error roughly a few percent of axis range).
- Refs. [26] (WHH), [27], [29] (nitrogen dome), [15] to [17], [6], [11] and [13] were checked at metadata level only, and the Shklovskii-Efros book (C-011) was not opened. Statements resting on them are marked unverified. No Contradicted or Critical verdict rests on them.
- Only the arXiv v3 of Draher et al. was read, not the journal version.
- No independent re-analysis of the authors' data was possible, so claims about fit quality (D-04, E-01, E-05) rest on figure inspection and a digitised Fig. 8.
- The whole method was run by one model in one context, with no separate checker; no human reviewed the result (human_check: none). The review is an AI-assisted draft.
- Sources are the paper, its arXiv listing and records from arXiv and Crossref; no other web literature search beyond the reading list in 02_claims_registry.md was made.
