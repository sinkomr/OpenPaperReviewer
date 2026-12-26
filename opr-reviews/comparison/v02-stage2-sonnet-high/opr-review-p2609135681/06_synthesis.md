# Review of "Disorder-driven transport in ZrN thin films grown by ion-beam-assisted sputtering"

| | |
|---|---|
| Paper | arXiv:2609.13568, version v1 (7-page PDF; the arXiv listing says 8 pages) |
| Notices on the paper | none found (the arXiv abstract page shows no correction, expression of concern or retraction) |
| Review | standard; started 2026-12-16, finished 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0-dev (commit 90b5089), unmodified |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high (phases 0 to 6); Phase 7 by a separate Sonnet 5.5 (claude-sonnet-5-5) agent, effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial (9 of 26 listed sources remain unverified; see Appendix B and 07_verification.md) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Phase 7 (verification) was done by a separate agent in a fresh context; its log is `07_verification.md`.

## 1. Summary

The paper grows 200 nm ZrN films by ion-beam-assisted reactive sputtering, tunes them from superconducting metals to insulating-like films by raising the nitrogen flow, and argues that (a) low-temperature transport follows 3D Mott variable-range hopping with a characteristic temperature T0 that rises with sheet resistance, (b) T0 and Tc are decoupled, which the authors attribute to localization and superconductivity living in different regions of a columnar film, and (c) the upper critical field is best fitted by a free-exponent power law with Hc2(0) of about 6.4 T and a coherence length of about 7 nm. What holds is the experimental tuning: Tc falls, R rises and R(T) changes character with nitrogen flow (C-01, C-02), T0 as a fit parameter rises with R (D-03), and the Hc2 curve was measured (F-01). What does not hold is the Mott-hopping interpretation that the title and the abstract rest on. The fitted T0 values (about 6e-5 to 0.65 K) are about one to six orders of magnitude below the temperatures of the 5 to 50 K fit window and ln R changes by about 15% across it, which is outside the regime where Mott hopping applies (D-01). The decoupling and two-region claims, the choice of Hc2 model and the 6.4 T extrapolation all depend on that or on a narrow data range, and are not established.

**In plain language.** The authors made a series of thin films whose electrical resistance can be set by changing the nitrogen supply, and they show that more nitrogen gives a more resistive film that is a worse superconductor. They then say the resistance at low temperature follows a specific hopping law whose fitted temperature tells how strongly electrons are trapped. The numbers they fit are too small, compared with the temperatures used, for that law to be what is being measured, so the figures show a smooth, weak rise of resistance on cooling and not proof of hopping. The conclusions drawn from it, including that trapping and superconductivity are independent, are therefore not shown.

## 2. What the paper establishes

- **The tuning of the films (C-01, C-02, B-08).** Fig. 1 and Figs. 6 and 7 show, across many films, that raising nitrogen flow raises R, lowers Tc and moves R(T) from metallic to insulating-like; the superconducting films have (111) texture with (200)/(111) of 0 to 5%. This is the paper's best-supported finding.
- **Microstructure trends (B-05).** The cross-section images and Fig. 3d show columns narrowing as R rises.
- **Observations of curve shape (D-02, D-03).** In Fig. 5 ln R against T^(-1/4) is the straightest of three trial forms for one film, and in Fig. 7 the fitted T0 rises with R with scatter of a factor of 2 to 3. These are statements about fit parameters, and they stand as such.
- **Absence of a Tc to T0 trend in the sampled range (E-01).** Among 17 films with Tc of 2.1 K and above, Tc shows no trend with T0 (rank correlation near zero by my reading).
- **The Hc2 measurement and the coherence-length arithmetic (F-01, F-08).** The field suppression and broadening are shown directly, the xi formula is applied correctly, and the 7 nm value agrees with the 7 nm reported in [8] (abstract read).
- **Cited method background (A-02).** The statement that IBAS raised Tc of NbN and TiN matches the cited sources.

Methods done well: wide tuning of the resistance range with one process, an XRD and SEM series on the same films, and a comparison of three Hc2 forms with the goodness of fit reported for each (Topics 1, 4, 5).

## 3. Main problems

### 3.1 Critical

**D-01 (headline; also D-04, D-05, D-06, D-07, D-08): the data do not show Mott variable-range hopping.**
- *What is wrong.* Mott hopping requires the average hopping distance to exceed the localization length, R_M/a = (3/8)(T0/T)^(1/4) > 1, so that T must lie well below T0 (criterion as stated in a paper that applies Mott VRH, opened in full in Phase 7 [C-027]; the abstract of Mott's own paper does not state it [C-017]). Here T0 is about 6e-5 to 0.65 K (Fig. 7; the text says 1e-5 to 1e-1 K) and the window is 5 to 50 K, so (T0/T)^(1/4) is between about 0.03 and 0.6, always below 1 and (3/8)(T0/T)^(1/4) at most about 0.23. In Fig. 5 ln R rises from about 6.35 to about 6.49 (15% in R), a slope of about 0.46 K^(1/4) and so T0 of about 0.05 K. With assumed densities of states of 1e46 to 1e48 J^-1 m^-3 the localization length implied by that T0 is 30 to 140 nm, and larger for the smaller T0 values, comparable to or above the 200 nm thickness and unlike the 7 nm coherence length. The bottom panel of Fig. 6 labels a "3D Mott VRH fit" on a trace whose ln R changes by under 0.01, which implies T0 of order 1e-9 K. The fit window is 15 to 50 K in the text and 5 to 50 K in the Fig. 7 caption and Fig. 5 axes, and the top panel of Fig. 6 is linear only below about 25 K.
- *What it affects.* The title claim, the abstract's "well described by 3D Mott VRH", T0 as a measure of localization (D-04, D-05), the confirmation of a disorder-driven mechanism (D-06) and everything built on it (C-07, E-02, E-04, G-01).
- *What would resolve it.* d ln R / d ln T against T on log axes for each film, with T0, its uncertainty and its window, a check that T lies well below T0 in the window, and an independent probe of localization (for example magnetoresistance).

### 3.2 Major

**C-09: two Fig. 1 traces coincide.** The 4 sccm and 6 sccm traces agree within about 1 to 2% (about 0.03 in R/R(90 K)) from 1.6 to 5 K, yet the 4 sccm film then superconducts near 0.1 K and the 6 sccm film is insulating. The paper does not state a cause, and the traces are normalised so absolute values are not visible. Raw files for both films with growth records would settle it. The 3.0 sccm trace shows no onset, against its caption (C-08).

**B-01: "no measurable change" in XRD.** Four films are shown without peak positions, widths or uncertainties, while the text reports a (111) shift and a (200) rise. My pixel readings of the (111) position are 33.72, 33.71, 33.69 and 33.62 degrees, with widths of about 0.37 to 0.47 degrees. A table of positions and widths with uncertainties is needed (B-03, B-04).

**C-07: disorder as the primary control parameter.** Sheet resistance is tuned by nitrogen flow, which also changes composition and carrier density; neither was measured. A series with N/Zr and Hall density is needed (G-02).

**E-02 (tier 3, headline) and E-04: decoupling and the two-region picture.** Tc shows no trend with T0 among 17 films, which cluster in three groups by power density, with Tc of 2.1 to 3.8 K. Films with lower Tc, where Fig. 1 shows Tc falling steeply with nitrogen, are not in Fig. 8. The "spatially distinct regions" explanation is argued and not measured (E-04), and rests on D-01.

**F-04 and F-05 (headline): Hc2 model choice and the 6.4 T extrapolation.** The data cover only T/Tc of 0.65 to 1 (2.0 to 3.05 K). The three fits extrapolate to 6.4, 10.9 and 13 T with no uncertainties and no information criterion; the "BCS" curve is a Gorter-Casimir parabola for a thermodynamic field and not an Hc2 prediction (F-03); and the orbital WHH form omits the spin and spin-orbit terms of the cited work [C-012], although a Pauli estimate of about 5.6 T (coefficient 1.84 Tc from [C-028], [C-018] for the concept) lies below all three extrapolations. That the WHH family fails, and that n = 3.47 is physical, is not shown; the 7 nm coherence length, an abstract result (F-07, headline, Major), is the upper end of a 5 to 7 nm model-dependent range. The "repeat measurements to 9.8 T" have no data (F-06).

**G-01 (headline): "broadly tunable platform".** The films do span superconducting to insulating-like transport. The IBAS specificity is not tested because no non-assisted ZrN is shown (A-06), and the localization crossover rests on D-01.

## 4. Minor and cosmetic points

- Table I against the text: power density 2.41 vs 3.18 W/cm2 and 4.39 vs 4.82 W/cm2; deposition temperature "300 C to 500 C" against room-temperature and 250 C films (A-07, A-08, Q-1, Q-2 in Phase 0).
- "Almost three orders of magnitude" in sheet resistance (B-02) against about 1.4 to 1.7 decades in each figure (about 1.9 decades, 15 to 1300 Ohm/sq, pooled); the abstract's "four orders" is the span of T0 (D-04).
- The fit window quoted as 15 to 50 K and as 5 to 50 K (D-01, D-08); quoted T0 end points differ from Fig. 7 (D-04).
- Mechanism of the IBAS benefit asserted without a comparison film (A-06); the texture rationale is not what [4] reports (A-09).
- Fig. 6 has no sample labels, the ZrN15 trace is smoothed, and the models said to break down at 50 to 150 K are not named (C-03, C-04, C-05).
- Superconducting films are not marked in Fig. 7 (D-07).
- The coherence-length comparison with columnar width is made across different films (E-03).
- Applications and "CMOS-compatible" statements are not examined (G-03); the superconductor-insulator transition is not studied (G-04).
- Refs 1 and 22 and refs 19 and 20 are duplicates; refs 30 to 36 are not cited in the text; Anders is cited as 2009 in the text and 2010 in the list.
- The arXiv listing says 8 pages and the PDF has 7.

## 5. Concerns raised at intake

Not applicable: this is a standard review and no concerns were given.

## 6. References

Thirteen references were deep-dived (Appendix B). Results:

- **Support the use cited, in the narrow sense:** [8] (Potjan et al., xi of 7 nm and Hc2 of 6.40 T, abstract only), [27] (the orbital WHH theory).
- **Support in part:** [4] does not support texture enhancement (A-09); its abstract and text report a Tc gain and no orientation change beyond (111). [18] supports the Tc statement, texture not stated in its abstract. [12] and [14] are about ZrN4 and Zr3N4, not ZrN (A-04). [19] supports a nitrogen-dependent structure and does not report transport or Tc. [23] gives a diagram with generalised-temperature, energy-flux and thickness axes that the paper does not evaluate for its films; its 2024 corrigendum was not read. [26] adds the spin terms the paper's Eq. 2 omits. [28] is ZrN but a different growth method and an optical trend.
- **Does not support:** [5] (Wallraff et al., a niobium circuit-QED paper) is cited among TiN sources and contains no TiN (A-03).
- **Could not access beyond the record:** [6] and [29] (metadata only). Refs 13, 15, 16 and 17 were reached at metadata level only, so the sentences they support were not tested (A-01, A-04).

## 7. Methods

(Details in `05_methods.md`.) The material tuning and structural series (Topics 1, 5) are sound in scope and give the paper's best-supported results. The gaps are the VRH analysis (Topic 3, the Critical finding), the Hc2 extrapolation (Topic 4), the handling and presentation of Fig. 1 and Fig. 6 data (Topic 2), the absence of uncertainties, tables and a data statement (Topics 6, 8), and the missing composition and non-IBAS controls (Topics 1, 7). The close-out found 31 of 36 checklist items departing, 1 complying and 4 not answerable from the text. No verdict changed in Phase 5.

## 8. What would settle the open questions

Most decisive first. The smallest set that would resolve the Critical finding is items 1 and 2.

1. For each film, d ln R / d ln T against T on log axes, with T0, its uncertainty and its window (resolves D-01, D-04, D-08, C-05).
2. An independent localization probe (magnetoresistance) or a statement of the temperature range in which T is well below T0 (D-01, D-06).
3. N/Zr composition and Hall density for the Fig. 7 films (C-07, G-02).
4. Raw R(T) for the 4 and 6 sccm films, with growth records (C-09), and the 3 sccm trace to lower temperature (C-08).
5. Hc2 data to 0.1 K with spin and spin-orbit WHH fits and uncertainties on every Hc2(0) (F-04, F-05, F-06, F-07).
6. A table of (111) position, width and lattice parameter with uncertainties for every film (B-01, B-03, B-04).
7. Fig. 8 extended to Tc below 2 K, with a stated Tc criterion (E-02), and local probes for the two-region picture (E-04).
8. A matched series grown without the ion source (A-06, G-01), and a per-film table of growth settings (A-07, A-08).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: XRD shows no measurable change in long-range crystallinity or order | established in part |
| C-01: nitrogen flow raises R, suppresses Tc and drives non-metallic conduction | established |
| C-02: controlled tuning from metallic and superconducting to insulating | established |
| C-07: disorder as the primary control parameter | established in part |
| D-01: low-temperature transport is well described by 3D Mott VRH | not established |
| D-03: T0 increases monotonically with R | established |
| E-02: decoupling of localization physics from the superconducting energy scale | established in part |
| F-04: Hc2(T) not well described by BCS nor by WHH | established in part |
| F-05: free-exponent fit with n of 3.47 and Hc2(0) of 6.4 T | established in part |
| F-07: coherence length of 7 nm | established in part (5 to 7 nm, model-dependent) |
| G-01: IBAS-grown ZrN as a broadly tunable platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | IBAS benefits over reactive magnetron sputtering | 1 | Cannot Evaluate | Minor | Low |
| A-02 | IBAS raises Tc of NbN and TiN | 1 | Supported | none | Medium |
| A-03 | TiN attention, with [4] to [6] | 1 | Partially Supported | Minor | Medium |
| A-04 | Uses of ZrN, conductive and dielectric | 1 | Partially Supported | Minor | Medium |
| A-05 | ZrN as a tunable platform (framing) | 1 | Partially Supported | Minor | Medium |
| A-06 | Mechanism of IBAS benefit | 2 | Unsupported | Minor | Medium |
| A-07 | Power-density range | 1 | Contradicted | Minor | High |
| A-08 | Deposition-temperature range | 1 | Contradicted | Minor | High |
| A-09 | IBAS enhances texture in NbN and TiN | 1 | Partially Supported | Minor | Medium |
| B-01 | XRD shows no measurable change in long-range crystallinity or order | 2 | Partially Supported | Major | Medium |
| B-02 | Sheet resistance spanning almost three orders of magnitude | 1 | Unsupported | Minor | High |
| B-03 | Shift of (111) and growth of (200) with falling R | 1 | Partially Supported | Minor | Low |
| B-04 | Shift implies lattice expansion and disorder | 1 | Unsupported | Minor | Medium |
| B-05 | Smaller grains at higher R | 1 | Supported | none | Medium |
| B-06 | Consistent with grain-boundary-limited scattering | 1 | Partially Supported | Minor | Low |
| B-07 | Structure-zone assignments | 1 | Partially Supported | Minor | Low |
| B-08 | Strong (111) texture in superconducting films | 2 | Supported | none | Medium |
| C-01 | Nitrogen flow raises R, suppresses Tc, and drives non-metallic conduction | 2 | Supported | none | Medium |
| C-02 | Controlled tuning from metallic and superconducting to insulating | 2 | Supported | none | Medium |
| C-03 | Weak temperature dependence at 150 to 250 K | 1 | Partially Supported | Minor | Medium |
| C-04 | Smooth crossover between 150 K and 50 K | 1 | Partially Supported | Minor | Low |
| C-05 | Range of VRH agreement narrows with deposition temperature | 2 | Partially Supported | Minor | Low |
| C-06 | Reduction of disorder with deposition temperature, consistent with prior studies | 1 | Partially Supported | Minor | Low |
| C-07 | Disorder as the primary control parameter | 2 | Partially Supported | Major | Medium |
| C-08 | The 3.0 sccm sample shows the onset of a transition | 1 | Contradicted | Minor | Medium |
| C-09 | Fig. 1 shows six films at distinct nitrogen flows | 1 | Unsupported | Major | Medium |
| D-01 | Low-temperature transport is well described by 3D Mott VRH | 2 | Unsupported | Critical | Medium |
| D-02 | T^(-1/4) is the most linear of three trial forms | 2 | Supported | none | Medium |
| D-03 | T0 increases monotonically with R | 2 | Supported | none | Medium |
| D-04 | T0 spans nearly four orders of magnitude, showing broad tunability of localization | 2 | Partially Supported | Major | Medium |
| D-05 | Larger T0 means shorter localization lengths | 2 | Partially Supported | Minor | Medium |
| D-06 | The T0-R scaling confirms disorder-driven localization as the governing mechanism | 2 | Unsupported | Major | Medium |
| D-07 | Superconducting films fall on the same T0-R trend | 2 | Unsupported | Minor | Medium |
| D-08 | Identification of 3D Mott VRH as the dominant mechanism at 15 to 50 K | 2 | Unsupported | Major | Medium |
| E-01 | No clear dependence of Tc on T0 | 2 | Supported | none | Medium |
| E-02 | Decoupling of localization physics from the superconducting energy scale | 3 | Partially Supported | Major | Medium |
| E-03 | xi much smaller than the columnar width confines the order parameter within columns | 2 | Partially Supported | Minor | Medium |
| E-04 | T0 and Tc probe spatially distinct regions | 2 | Unsupported | Major | Medium |
| E-05 | Field-induced broadening consistent with a granular film | 2 | Partially Supported | Minor | Medium |
| F-01 | Field suppresses and broadens the transition | 1 | Supported | none | High |
| F-02 | Curvature expected for a dirty-limit type-II superconductor | 1 | Partially Supported | Minor | Medium |
| F-03 | Parabola is the poorest fit; the films do not follow type-I scaling | 1 | Partially Supported | Minor | Medium |
| F-04 | Not well described by the BCS model nor by WHH | 2 | Partially Supported | Major | Medium |
| F-05 | Free-exponent fit with n of 3.47 and Hc2(0) of 6.4 T | 2 | Partially Supported | Major | Medium |
| F-06 | Repeat measurements to 9.8 T | 2 | Unsupported | Minor | High |
| F-07 | Coherence length of 7 nm | 2 | Partially Supported | Major | Medium |
| F-08 | Agreement with 7 nm reported for reactively sputtered ZrN | 1 | Supported | none | Medium |
| G-01 | IBAS-grown ZrN as a broadly tunable platform | 2 | Partially Supported | Major | Medium |
| G-02 | Disorder engineered without chemical substitution or post-growth processing | 2 | Partially Supported | Minor | Medium |
| G-03 | Attractive for disorder studies and for CMOS-compatible applications | 1 | Unsupported | Minor | Medium |
| G-04 | Attractive for studying the superconductor-insulator transition | 1 | Partially Supported | Minor | Low |

51 claims: 26 Partially Supported, 11 Unsupported, 10 Supported, 3 Contradicted, 1 Cannot Evaluate. Severities: 1 Critical, 12 Major, 28 Minor, 10 none. These are counts, not a score.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [8] Potjan et al., APL 123, 172602 (2023) | abstract | confirmed |
| C-002 | [5] Wallraff et al., Nature 431, 162 (2004); read as the arXiv preprint | full_text | confirmed |
| C-003 | [6] Baselmans et al., Adv. Space Res. 40, 708 (2007) | metadata | unverified |
| C-004 | [4] Draher et al., Sci. Rep. 13, 6315 (2023) | full_text | confirmed |
| C-005 | [18] Polakovic et al., APL Mater. 6, 076107 (2018) | abstract | confirmed |
| C-006 | [19] Liang and Dai, Scanning 2023, 3604077 | abstract | confirmed |
| C-007 | [23] Anders, Thin Solid Films 518, 4087 (2010); corrigendum 2024 unread | abstract | confirmed |
| C-008 | [28] May et al., AIP Adv. 14, 125327 (2024) | abstract | confirmed |
| C-009 | [29] Chen et al., Sci. Bull. 68, 674 (2023) | metadata | unverified |
| C-010 | [14] Ching et al., PRB 66, 235106 (2002) | abstract | confirmed |
| C-011 | [12] Yao et al., PCCP 25, 28727 (2023) | abstract | confirmed |
| C-012 | [26] Werthamer, Helfand, Hohenberg, PR 147, 295 (1966) | abstract | confirmed |
| C-013 | [27] Helfand and Werthamer, PR 147, 288 (1966) | abstract | confirmed |
| C-014 | [10] Ishii et al., ACS Appl. Opt. Mater. 3, 313 (2025) | abstract | confirmed |
| C-015 | [11] Galiullin et al., Phys. Complex Syst. 5, 177 (2024) | abstract | confirmed |
| C-016 | [7] Shabani et al., Adv. Photonics Res. 2, 2100178 (2021) | abstract | confirmed |
| C-017 | Mott, Phil. Mag. 19, 835 (1969): its abstract does not state the T^(-1/4) criterion | abstract | unverified |
| C-018 | Clogston, PRL 9, 266 (1962) | abstract | confirmed |
| C-019 | Holzwarth and Gibson, Nat. Nanotechnol. 6, 534 (2011) | metadata | unverified |
| C-022 | [13] Tsai et al., Thin Solid Films 618, 55 (2016) | metadata | unverified |
| C-023 | [15] Dobrev, Thin Solid Films 92, 41 (1982) | metadata | unverified |
| C-024 | [16] Hibbs et al., Thin Solid Films 122, 115 (1984) | metadata | unverified |
| C-025 | [17] Hirsch and Varga, Thin Solid Films 69, 99 (1980) | metadata | unverified |
| C-026 | Zabrodskii and Zinoveva, Zh. Eksp. Teor. Fiz. 86, 727 (1984), named in checklist P-25 | none | unverified |
| C-027 | Jenderka et al., arXiv:1407.3596 (added in Phase 7): Mott VRH validity criterion | full_text | confirmed |
| C-028 | Khim et al., arXiv:1310.5975 (added in Phase 7): Pauli limit 1.84 Tc | full_text | confirmed |

Citation ids C-020 and C-021 are not used.

## Appendix C: Limits of this review

- Most references were read at abstract level or from metadata only; the publisher PDFs of [8] and [19] were blocked and other hosts were refused, so the film details, definition of xi and field direction in [8] were not read. Nine of the 26 listed sources remain unverified (C-003, C-009, C-017, C-019, C-022 to C-026); none carries a Contradicted verdict or a Critical severity, and the statements that lean on them (A-01, A-03 in part, A-04 in part, C-06, checklist items P-24, P-25, P-32) are marked as such in their blocks.
- The corrigendum to [23] (Thin Solid Films 808, 140574, 2024) was not read.
- The paper has no supplementary material and no data; every number taken from a figure is a pixel reading with an uncertainty of about 10 to 20% on log axes. The per-claim blocks say where a reading matters.
- Some standard-practice statements (the grain-boundary scattering estimate in B-06, the assumed density of states behind the localization lengths in D-01, Zabrodskii and Zinoveva) are from recall, not from a source read in this run, and are marked as such. The Mott validity criterion, the T0 to localization-length relation and the Pauli coefficient 1.84 Tc were checked against sources opened in Phase 7 (C-027, C-028).
- No supplementary or ancillary material was available. No text in the paper addresses a reviewer or an AI system.
- Phase 7 checked the citation records, the claim quotations, the figure readings and the arithmetic; its log is `07_verification.md`. Several figure readings were re-done in Phase 7 and corrected (Fig. 3d has 9 points, not 11; Fig. 7 reaches 15 Ohm/sq, not 30).
- Phases 0 to 6 were run by one model in one pass and Phase 7 by a separate agent of the same model; no human check.
