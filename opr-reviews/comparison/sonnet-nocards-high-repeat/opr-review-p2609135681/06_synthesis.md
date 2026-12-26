# Review of "Disorder-driven transport in ZrN thin films grown by ion-beam-assisted sputtering"

| | |
|---|---|
| Paper | arXiv:2609.13568, v1 (11 Sep 2026) |
| Notices on the paper | none found (arXiv landing page opened 2026-12-15; no correction, withdrawal or retraction; no ancillary files) |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da), modified: technique and claim checklist cards removed for an ablation test; only the 7 core cards used |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: most outside sources were read at abstract level only (publisher full texts were paywalled), and seven sources (refs. 6, 13, 15, 16, 17, 23, 29 of the paper) and the Mott 1969 theory paper could be confirmed only as bibliographic records, so no statement rests on them for a negative verdict. The paper's PDF and the arXiv listing were the only sources read in full apart from one arXiv paper (C-011).

## 1. Summary

The paper grows 200 nm ZrN films by ion-beam-assisted sputtering and reports that more nitrogen flow raises sheet resistance, lowers Tc and eventually removes superconductivity; it fits the normal-state resistance with 3D Mott variable-range hopping, finds that the fitted T0 rises with sheet resistance but that Tc does not follow T0, explains this by a coherence length of about 7 nm being smaller than the 25 nm columns, and fits Hc2(T) with a free-exponent power law (n = 3.47, Hc2(0) of 6.4 T). What holds is the basic trend with nitrogen flow (Fig. 1) and a plain description of the films' tunability. What does not hold is most of the interpretation: the hopping fits give T0 of about 0.06 K and below at fit temperatures of 5-50 K, so the stated hopping law is not self-consistent; the paper cannot separate disorder from composition because nitrogen content is both the control and unmeasured; the Hc2(0) and coherence-length values are extrapolations from data above 2 K and depend on the fit form (6.4-13 T by the paper's own three forms); and the columnar-confinement explanation of the Tc-T0 "decoupling" is untested and contradicted by the paper's own next sentence. The single most important reason is that "disorder-driven localization" and "decoupling" both rest on a hopping analysis and a disorder proxy (sheet resistance) that the paper's own numbers undercut.

**In plain language.** The authors make zirconium nitride films with different amounts of nitrogen and find that more nitrogen makes them resistive and kills superconductivity. They then say the way the resistance changes with temperature shows electrons hopping between localised sites, and that the superconducting temperature does not follow this hopping, which they put down to the tiny superconducting length being much shorter than the grain size. The measured trend with nitrogen is believable, but the hopping and "decoupling" stories are not shown by the data, and the upper critical field value of 6.4 T is an extrapolation that depends heavily on the chosen formula.

## 2. What the paper establishes

- The basic tuning (B-06, B-01, E-01): increasing nitrogen flow increases resistance and lowers or removes Tc in the films of Fig. 1, with a clear sequence from Tc near 2.9 K down to a non-superconducting, resistive film; the 200 nm thickness is routine. Caveat: one film per flow and an unexplained coincidence of two traces (see 4).
- Structure (C-05, C-03): (111)-oriented growth in all four films of Fig. 2 (the (200) peak is a few percent of (111) in the scans), and a clear negative correlation of columnar width with sheet resistance across about ten films (r about -0.95 read from Fig. 3d).
- Magnetotransport (E-01, E-09, E-11, E-12): suppression of the transition in field, type-II behaviour, and the correct arithmetic of the Ginzburg-Landau length (E-10 arithmetic: 7.2, 5.5, 5.0 nm for 6.4, 10.9, 13.0 T). The paper states openly that its fits are not anchored near T = 0 and that the three extrapolations differ (E-09), and it reports the 7 nm for ZrN in ref. 8 correctly (E-11, ref. 8's abstract reports 7 nm for ZrN).
- Several citations are used correctly: the IBAS Tc enhancement for NbN and TiN (A-01) and the conductive uses of ZrN (A-03).
- A small number of narrower statements survive (D-11: the fitted T0 spans about four decades; B-01).

Methods done well: the growth system, geometry, cleaning steps and ion energy are described in useful detail; the limitation of the Hc2 fits is stated rather than hidden; the paper compares several linearisations rather than one.

## 3. Main problems

### 3.1 Critical

**F-04 (columnar-confinement explanation of the Tc-T0 decoupling): Unsupported, Critical.** The paper argues that pairing sets Tc inside the columns (xi of about 7 nm, columns 21-34 nm) while hopping at the column boundaries sets T0, so the two "probe spatially distinct regions". Nothing measures where pairing or hopping occurs; Tc is not related to column width; the coherence length comes from one unidentified film and is itself model dependent (5.0-7.2 nm). The paper's next sentence says the resistive transition in a granular film "marks the onset of phase coherence across the columnar array", which makes Tc depend on inter-column (boundary) properties, the same region said to set T0. Evidence: paper Sec. III p. 5; Figs. 3d, 4, 8. Would resolve it: Tc against measured column width at fixed composition, with T0 from the same films, and a thickness or lateral-geometry test.

### 3.2 Major

**D-03, D-04, D-09, D-12 (hopping and "disorder-driven localization"): Partially Supported (D-03, D-09, D-12) and Unsupported (D-04), Major.** Fig. 5's film changes resistance by only about 16 % between 50 K and 5 K, giving T0 of about 0.06 K; Fig. 7 values run from 6e-5 to 0.7 K. With T0 far below the fit temperatures, the hopping length computed from Mott's expression is a few percent of the localization length (0.07-0.12; the expression is textbook but unverified here), so the variable-range picture is not self-consistent. Weak localization and interaction corrections, which also give a resistance rise of tens of percent, are not tested; the Mott, Efros-Shklovskii and Arrhenius forms are separated only by eye on a 0.14 change in ln R; the fit window differs between text, captions and axes (D-07). The T0-R scaling comes from the same R(T) curves, so a correlation is expected anyway, and "confirms disorder-driven localization" is not shown. Evidence: Figs. 5-7, Sec. III. Would resolve it: local-activation-energy analysis over a wide window for several films, with competing mechanisms fitted, plus magnetoresistance and Hall data.

**B-05, B-08, G-01, G-02 (disorder versus composition, and the platform claim): Partially Supported, Major.** Sheet resistance is the only disorder measure, quoted at an unstated temperature, while nitrogen flow changes the composition; nitrogen-rich ZrN, oxynitrides and Zr3N4 (a dielectric: C-007, C-004) are known alternatives. No composition, oxygen, Hall or mobility data are given, no control without the ion source is shown, and tunability is not shown to be specific to IBAS (and Tc of 2.1-3.8 K is below 7.32 K for sputtered ZrN in ref. 8, C-001). Would resolve it: composition and phase analysis by nitrogen flow, Hall data, and a no-ion-assist series.

**E-05, E-06, E-07, E-10, E-03 (upper critical field and coherence length): Partially Supported, Major.** Hc2 data cover 2.0-3.05 K (T/Tc above 0.65). Over that range all three curves overlie the markers; they separate only below 2 K, so the statements that BCS and WHH are "not well described" and that the free-exponent form "captures" the boundary rest on R2 differences without parameter counts or uncertainties. The curve plotted as "BCS" matches (1-t^2)/(1+t^2), not the printed Eq. 1 (digitization, Medium confidence). Only orbital WHH was tried, though the cited WHH paper includes spin and spin-orbit terms (C-012); the reviewer's rough refit of digitized points with a Pauli term gives a comparable fit and Hc2(0) near 6.6 T, and a parabola with free Tc fits comparably too, illustrating that the data do not choose among forms. The extrapolated 6.4 T lies above the weak-coupling paramagnetic bound (about 5.6 T for Tc of 3.05 K; coefficient recalled, C-014 confirms only the existence of the limit), a point the paper does not address. The text calls WHH "consistent with dirty-limit orbital pair breaking" while the abstract says the data are not well described by it (E-02 against E-05). Would resolve it: Hc2 data to lower temperature (the Methods mention measurements to 100 mK on some films), a fit including spin terms, and uncertainties.

**F-01, F-02 (Tc versus T0): Partially Supported, Major.** Fig. 8 has 17 films with Tc between 2.1 and 3.8 K and T0 between 1.8e-3 and 0.125 K; no monotonic trend is visible, but Tc groups by sputtering power; films with lower Tc (the 4 sccm film at about 0.1 K) and with lower T0 are not plotted, and Fig. 8's T0 values for the 4.39 W/cm2 films are not matched in Fig. 7. The paper's own Fig. 1 shows Tc falling with nitrogen flow, that is, with the same disorder variable, which the abstract states and which the "decoupling" statement does not reconcile. Would resolve it: Tc against R and T0 for all films.

**C-01 (XRD "no measurable change"): Contradicted, Major.** The paper's own text reports a (111) shift to lower angle and growth of the (200) peak with falling R, and Fig. 2 shows the (200) peak present in three scans and absent in the 1300 ohm/sq scan, with the (111) peak at about 33.6 degrees against 33.75. The XRD measurement is not described in the Methods and no peak widths are given. Would resolve it: peak positions, widths and intensities with uncertainties. Related work reports phase changes with nitrogen supply (C-008).

## 4. Minor and cosmetic points

- B-02, B-03: power density 3.18-4.82 (text) against 2.41-4.82 (Table I) against 4.82 or 4.39 (Fig. 7, Fig. 8 legends); deposition temperature 300-500 C (Table I) against room temperature and 250 C films (Sec. III, captions). Contradicted internally (Minor).
- D-07: T0 fit window 15-50 K (text) against 5-50 K (Fig. 7 caption); Fig. 5 data reach about 5 K (Contradicted, Minor). D-06: the 250 C step (VRH down to 8 K against 15 K for room temperature) does not show narrowing.
- D-08: "almost three orders of magnitude" in sheet resistance is not shown (the plots cover about 25-1300 ohm/sq).
- B-07: the Fig. 1 caption says the 3 sccm film "shows the onset of a transition"; the plotted trace shows none above 1.68 K.
- Fig. 1: the 4 and 6 sccm traces coincide to within line width between about 1.3 K and 5 K, including fine wiggles, which independent films would not usually do; the paper does not say (P-19). It does not change the 1.1-3 sccm trend.
- B-04: 0.5 A at 100 eV is 50 W; 70 mW/cm2 needs about 710 cm2 of beam footprint, not given (Cannot Evaluate).
- A-04, A-05: the cited "dielectric" works concern Zr3N4, ZrN4 and oxynitrides, not ZrN (C-004, C-005, C-006, C-007). A-07: ref. 5 concerns a niobium resonator, not TiN (C-011) (Cosmetic). A-02: refs. 15-17 could not be read (Cannot Evaluate).
- D-01, D-02: the 150-250 K and 50-150 K regimes are described without data. E-04: a poor parabola fit does not show "no type-I scaling". E-08: the 9.8 T repeat is not shown. F-03: Fig. 7 does not mark which films are superconducting. C-06, G-03, G-04: unsupported background and prospect statements.
- The reference list duplicates refs. 19 and 20 and refs. 1 and 22, lists refs. 30-36 without citing them in the text, and gives "Anders, 2009" in the text for a 2010 paper (whose record carries a 2024 corrigendum, not opened). No data or code availability statement.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

Read at abstract level: refs. 4, 8, 10, 11, 12, 14, 18, 19, 21, 26, 27, 28 (and Shabani, ref. 7); read in full: ref. 5. Findings: refs. 4, 18, 8, 28, 27 support their use (ref. 8 supports the 7 nm comparison, with a different Tc; ref. 28 supports in part); refs. 12 and 14 do not support "ZrN as a dielectric" (they concern ZrN4 and Zr3N4); ref. 11 supports in part (oxynitride); ref. 10 supports the conductor use and shows that the dielectric Zr-N phase is Zr3N4; ref. 5 does not support the TiN statement; ref. 26 supports in part (the paper uses only the orbital limit of a theory that includes spin terms); ref. 19 supports in part. Refs. 6, 13, 15, 16, 17, 23 and 29 could not be read; no verdict rests on them. Records of all 34 distinct DOI-bearing references match the cited authors, year and title.

## 7. Methods

Growth: well described but parameter tables conflict and no ion-assist control exists (Topic 1). Composition: not measured, the largest gap (Topic 2). R(square) is measured conventionally but used as the sole disorder measure (Topic 3). Hopping analysis: not self-consistent by the paper's own T0 (Topic 4). Hc2: limits stated openly but model choice and extrapolation under-determined (Topic 5). XRD and SEM: qualitative, undocumented in the Methods (Topic 6). Uncertainties and sample counts are missing throughout (Topic 7); no data statement, inconsistent values, and two Fig. 1 traces that coincide (Topic 8). Sound: the apparatus and procedures that are described, and the candid statement of the Hc2 fit limitation.

## 8. What would settle the open questions

Smallest set that would resolve the Critical finding and the main Major ones, most decisive first:

1. Composition and phase (RBS or XPS including oxygen; rocking curves) for every film, with a film table of N2 flow, power, substrate temperature, R at a stated temperature, T0 and Tc (settles B-05, B-08, G-02, D-12).
2. Tc against measured column width at fixed composition, with T0 for the same films, and the Tc-T0 plot including all films (settles F-01, F-02, F-04).
3. A local-activation-energy analysis of several films over a wide temperature window, with weak-localization and interaction fits as competitors, plus magnetoresistance and Hall data (settles D-03, D-04, D-09, D-12).
4. Hc2(T) to well below 0.65 Tc (the Methods mention measurements to 100 mK), fitted with WHH including the Maki and spin-orbit terms, with uncertainties (settles E-05 to E-07, E-10).
5. XRD peak table and instrument description; a no-ion-assist ZrN control series (settle C-01, G-01, G-03).
6. Clarification of Fig. 1 (4 and 6 sccm traces; the 3 sccm onset), Figs. 7 and 8 (which films), and the parameter conflicts (B-02, B-03, D-07).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: nitrogen flow raises R, lowers Tc, gives non-metallic conduction | established |
| B-08: controlled tuning from superconducting metal to insulating | established in part |
| D-03: low-temperature transport well described by 3D Mott VRH | established in part |
| D-09: T0 increases monotonically with R over four orders of magnitude | established in part |
| D-12: T0 scaling confirms disorder-driven localization | established in part |
| E-05: not well described by BCS or WHH | established in part |
| E-06: free-exponent power law with n of 3.47 captures the boundary | established in part |
| E-07: extrapolates to Hc2(0) of 6.4 T | established in part |
| E-10: coherence length of 7 nm | established in part |
| F-02: decoupling of Tc and localization physics | established in part |
| F-04: Tc and T0 probe spatially distinct regions | not established |
| G-01: IBAS-grown ZrN is a broadly tunable platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | IBAS raises Tc of NbN and TiN | 1 | Supported | none | Medium |
| A-02 | IBAS densification, adhesion, voids, texture | 1 | Cannot Evaluate | Minor | Low |
| A-03 | ZrN as conductor in photonic, plasmonic, CMOS devices | 1 | Supported | none | Medium |
| A-04 | ZrN as dielectric or insulating layer | 1 | Unsupported | Minor | Medium |
| A-05 | ZrN as a tunable platform across conductive, resistive, dielectric regimes | 2 | Unsupported | Minor | Medium |
| A-06 | Prior reports of nitrogen-rich, more disordered ZrNx at high nitrogen pressure | 1 | Partially Supported | Minor | Medium |
| A-07 | TiN attention for optical, CMOS and superconducting properties | 1 | Partially Supported | Cosmetic | Medium |
| A-08 | Prior growth studies: lower deposition temperature gives more insulating films | 1 | Partially Supported | Minor | Medium |
| B-01 | Film thickness | 1 | Supported | none | Medium |
| B-02 | Power density range | 1 | Contradicted | Minor | High |
| B-03 | Deposition temperature | 1 | Contradicted | Minor | Medium |
| B-04 | Ion current and ion power density | 1 | Cannot Evaluate | Minor | Medium |
| B-05 | Sheet resistance as the measure of disorder | 2 | Partially Supported | Major | Medium |
| B-06 | Nitrogen flow raises R and suppresses Tc | 1 | Supported | none | Medium |
| B-07 | The 3.0 sccm sample "shows the onset of a transition" | 1 | Unsupported | Minor | Medium |
| B-08 | Controlled tuning from metallic and superconducting to insulating | 2 | Partially Supported | Major | Medium |
| C-01 | No measurable change in long-range crystallinity or order | 2 | Contradicted | Major | High |
| C-02 | Lower-angle shift means larger spacing, consistent with disorder | 1 | Partially Supported | Minor | Medium |
| C-03 | Grain width falls linearly with sheet resistance | 1 | Partially Supported | Minor | Medium |
| C-04 | Structure-zone assignments (zone T, 2, 3) | 1 | Partially Supported | Minor | Low |
| C-05 | Strong ZrN(111) texture in superconducting films | 1 | Supported | none | Medium |
| C-06 | Highest Tc with a well-defined (111) phase | 1 | Unsupported | Minor | Medium |
| D-01 | 150-250 K weakly temperature-dependent disordered metal | 1 | Unsupported | Minor | High |
| D-02 | Smooth crossover from metallic to hopping between 150 K and 50 K | 1 | Unsupported | Minor | High |
| D-03 | Low-temperature transport well described by 3D Mott VRH | 2 | Partially Supported | Major | Medium |
| D-04 | 3D Mott VRH is the dominant mechanism between 15 K and 50 K | 2 | Unsupported | Major | Medium |
| D-05 | T^-1/4 gives the most extended linear regime | 1 | Partially Supported | Minor | Medium |
| D-06 | VRH range narrows as deposition temperature rises | 1 | Partially Supported | Minor | Medium |
| D-07 | T0 extraction window | 1 | Contradicted | Minor | High |
| D-08 | Sheet resistance spanning almost three orders of magnitude | 1 | Unsupported | Minor | Medium |
| D-09 | T0 increases monotonically with R□ over four orders of magnitude | 2 | Partially Supported | Major | Medium |
| D-10 | Larger T0 means shorter localization length, consistent with disorder-driven localization | 2 | Partially Supported | Minor | Medium |
| D-11 | T0 spans nearly four orders of magnitude, 1e-5 to 1e-1 K | 1 | Supported | none | Medium |
| D-12 | T0 scaling confirms disorder-driven localization as the governing mechanism | 2 | Partially Supported | Major | Medium |
| E-01 | Systematic suppression of the transition with field | 1 | Supported | none | High |
| E-02 | Curvature expected for a dirty-limit type-II superconductor | 1 | Partially Supported | Minor | Medium |
| E-03 | Ranking of the three fits by R2 | 2 | Partially Supported | Major | Medium |
| E-04 | Failure of the parabola shows no type-I scaling | 1 | Unsupported | Minor | High |
| E-05 | Not well described by the standard BCS model nor by WHH | 2 | Partially Supported | Major | Medium |
| E-06 | The free-exponent power law captures the phase boundary, n of about 3.47 | 2 | Partially Supported | Major | Medium |
| E-07 | Extrapolation to µ0Hc2(0) of about 6.4 T | 2 | Partially Supported | Major | Medium |
| E-08 | Repeat in fields up to 9.8 T | 1 | Unsupported | Minor | High |
| E-09 | Fits are not anchored near T = 0 and extrapolate differently | 1 | Supported | none | High |
| E-10 | Coherence length of 7 nm | 2 | Partially Supported | Major | High |
| E-11 | Agreement with the 7 nm reported for reactively sputtered ZrN | 1 | Supported | none | Medium |
| E-12 | Type-II behaviour | 1 | Supported | none | Medium |
| F-01 | No clear dependence of Tc on T0 across nearly two orders of magnitude | 2 | Partially Supported | Major | Medium |
| F-02 | Decoupling of localization from the superconducting energy scale | 3 | Partially Supported | Major | Medium |
| F-03 | Superconducting films fall on the same T0-R□ trend as non-superconducting ones | 2 | Unsupported | Minor | High |
| F-04 | Pairing in the column interior, hopping at boundaries, so T0 and Tc probe different regions | 3 | Unsupported | Critical | Medium |
| F-05 | xi much smaller than column width implies superconductivity within columns | 2 | Partially Supported | Major | Medium |
| G-01 | IBAS-grown ZrN established as a broadly tunable platform for disorder-driven transport | 2 | Partially Supported | Major | Medium |
| G-02 | Disorder engineered without chemical substitution or post-growth processing | 2 | Partially Supported | Major | Medium |
| G-03 | Ion bombardment improves microstructure and superconducting properties | 2 | Unsupported | Minor | Medium |
| G-04 | ZrN attractive for studying disorder-mediated phase evolution and for CMOS-compatible applications | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Potjan et al., Appl. Phys. Lett. 123, 172602 (2023) (ref. 8) | abstract | confirmed |
| C-002 | Draher et al., Sci. Rep. 13, 6315 (2023) (ref. 4) | abstract | confirmed |
| C-003 | Polakovic et al., APL Mater. 6, 076107 (2018) (ref. 18) | abstract | confirmed |
| C-004 | Ching et al., Phys. Rev. B 66, 235106 (2002) (ref. 14) | abstract | confirmed |
| C-005 | Yao et al., Phys. Chem. Chem. Phys. 25, 28727 (2023) (ref. 12) | abstract | confirmed |
| C-006 | Galiullin et al., Phys. Complex Syst. 5, 177 (2024) (ref. 11) | abstract | confirmed |
| C-007 | Ishii et al., ACS Appl. Opt. Mater. 3, 313 (2025) (ref. 10) | abstract | confirmed |
| C-008 | Liang and Dai, Scanning 2023, 3604077 (ref. 19) | abstract | confirmed |
| C-009 | Patsalas and Logothetidis, J. Appl. Phys. 90, 4725 (2001) (ref. 21) | abstract | confirmed |
| C-010 | May et al., AIP Adv. 14, 125327 (2024) (ref. 28) | abstract | confirmed |
| C-011 | Wallraff et al., Nature 431, 162 (2004) (ref. 5) | full text | confirmed |
| C-012 | Werthamer, Helfand, Hohenberg, Phys. Rev. 147, 295 (1966) (ref. 26) | abstract | confirmed |
| C-013 | Helfand and Werthamer, Phys. Rev. 147, 288 (1966) (ref. 27) | abstract | confirmed |
| C-014 | Clogston, Phys. Rev. Lett. 9, 266 (1962) | abstract | confirmed (existence of a paramagnetic limit only; the 1.84 coefficient is recalled) |
| C-015 | Mott, Phil. Mag. 19, 835 (1969) | metadata | unverified |
| C-016 | Hibbs et al., Thin Solid Films 122, 115 (1984) (ref. 16) | metadata | unverified |
| C-017 | Chen et al., Sci. Bull. 68, 674 (2023) (ref. 29) | metadata | unverified |
| C-018 | Baselmans et al., Adv. Space Res. 40, 708 (2007) (ref. 6) | metadata | unverified |
| C-019 | Efros and Shklovskii, J. Phys. C 8, L49 (1975) | abstract | confirmed (existence of the Coulomb-gap T^-1/2 law) |
| C-020 | Dobrev, Thin Solid Films 92, 41 (1982) (ref. 15) | metadata | unverified |
| C-021 | Hirsch and Varga, Thin Solid Films 69, 99 (1980) (ref. 17) | metadata | unverified |
| C-022 | Anders, Thin Solid Films 518, 4087 (2010) (ref. 23) | metadata | unverified |
| C-023 | Tsai et al., Thin Solid Films 618, 55 (2016) (ref. 13) | metadata | unverified |
| C-024 | Shabani et al., Adv. Photonics Res. 2, 2100178 (2021) (ref. 7) | abstract | confirmed |

## Appendix C: Limits of this review

- The paper has no supplementary material and no data; all film-level values (T0, Tc, R, widths) were read from the figures and are approximate. The Hc2 refits and the digitized curves of Fig. 4b are the reviewer's own rough re-analysis, not results.
- Publisher full texts of refs. 4 (open access, not opened), 8, 10-14, 18, 19, 21, 26-28 were not read; those sources were read at abstract level only. Refs. 6, 13, 15, 16, 17, 23 and 29 and Mott (1969) could be confirmed only as records.
- The Mott hopping-length expression, the 1.84 T/K weak-coupling paramagnetic coefficient and the powder (200)/(111) intensity ratio of ZrN are recalled, not opened; no negative verdict rests on them alone (the hopping verdicts rest on the paper's own T0 values and Fig. 5).
- The Anders 2010 corrigendum was not opened; the content of its correction is unknown.
- Phase 7 was run by the same agent, not a fresh one (no sub-agent tool was available).
