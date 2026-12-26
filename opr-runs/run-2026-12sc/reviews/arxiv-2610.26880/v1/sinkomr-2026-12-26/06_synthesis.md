# Review of "High-Field and Light-Dependent Magnetization Provides Evidence for Coexisting Granular Superconductivity and Superparamagnetism in Nitrogen-Doped Diamond"

| | |
|---|---|
| Paper | arXiv:2610.26880v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetometry on nitrogen-doped diamond in the dark and under weak laser light, plus 14 T data on a second crystal, and reads them as granular superconductivity (Tc about 26 K) coexisting with superparamagnetism. The measured phenomena are clear: unusual hysteresis and slow relaxation below about 25 K, both strongly reduced by light. The interpretation is not established. No shielding fraction, transport or thermodynamic signature of superconductivity is shown; the subtracted 14 T data do not go to zero above the quoted Hc2; the printed grain-radius expression evaluates to about 99 µm, not 99 nm; and a benchmark value is taken from the wrong column of the cited table. The single most important reason is that superconductivity rests on a model decomposition and analogies, with no measurement that separates it from slow, light-sensitive magnetism of defects.

**In plain language.** A nitrogen-containing yellow diamond behaves magnetically in an odd way when very cold, and faint laser light largely removes the oddity. That observation looks real. The paper's explanation, that tiny superconducting regions exist inside the diamond, has not been shown. Some of the numbers used to support it are wrong.

## 2. What the paper establishes

- Unusual low-temperature hysteresis (B-01), strongly reduced under 403, 633 and 840 nm light (B-03).
- A thermal-history splitting of m(T) below about 25 K (C-01) and slow relaxation at 0.5 T (C-04) that 633 nm light suppresses by more than 90% (C-05). The flat 50 K curve is a useful null.
- The hysteresis vanishes by 35 K in a second crystal (E-01), and the crystal is strained (A-06).
- The light effect is not caused by large global heating (D-02), shown by the temperature dependence of the moment itself.

## 3. Main problems

### 3.1 Critical

#### I-1: The quoted Hc2 is not established (E-04)

In Fig. 5(b) the branches of the subtracted moment merge near 11–12 T and then stay at about −0.25e-3 emu (+0.25e-3 at negative field), a residual comparable to the hysteresis analysed. The 10.6 T value is the crossing of two straight lines. The strongest reply is that the loop closes near 11 T whatever offset remains; but the field where hysteresis closes is not an upper critical field, and without independent proof of superconductivity it says nothing about one. The subtraction is described only in supplementary material that was not available. A transition in resistance or ac susceptibility against field would resolve it.

#### I-2: Superconductivity and its attributed origin are not shown (F-01, F-08)

The paper states coexistence "with great certainty". No shielding fraction, resistance, spectroscopy or heat capacity is given, and magnetic alternatives are not excluded. Ref. [22], the earlier study, says its results "suggest" the two kinds of region [C-001]. The attribution to local stress and nitrogen rests on no measurement that locates grains or aggregates. The paper also words it as possible (p. 15) and concedes the gap to the theoretical nitrogen levels (p. 14), but that leaves a hypothesis, which the Conclusions state as an attribution. Independent evidence of superconductivity with a stated volume fraction would resolve it.

### 3.2 Major

#### I-3: The model decomposition does not carry the weight placed on it (B-02, B-05)

The Fig. 2 fits follow the outline of the loops but miss by 40–60% near 1 T under light. No component functions, residuals or uncertainties are given here, and alternatives such as cluster or spin-glass-like dynamics are not tested.

#### I-4: Light effects stated more completely than shown (C-02, B-08)

At 2.5 T the peak ZFC–FC splitting falls from about 87e-6 to 44e-6 emu and at 5 K changes little (47e-6 to 39e-6), so it does not vanish. No dark measurement after illumination and warming is shown, so "fully reversible" has no data behind it. The sign of the splitting over most of the range (ZFC above FC) is opposite to plain shielding and is not discussed here (C-01); Ref. [22] offers a low-field explanation.

#### I-5: Critical-state numbers (E-03, E-07, E-08)

2.5 T / (μ0 × 2e10 A/m2) = 9.95e-5 m: the radius is about 99 µm, not 99 nm. If "nm" is a slip for "µm", the grains are about 0.2 mm across and the loop-derived Jc is near 6e6 A/m2, against the 2e10 assumed. The printed Jc = 5.84e9 A/m2 appears to use 99 nm, and its formula equates a moment to a magnetization. Hp is defined as intergranular and then used for one grain; which branch of Fig. 5(b) it denotes is not explained.

#### I-6: Relaxation read as two superconducting regions and proof of creep (C-09, C-10)

Two exponentials with similar temperature and light dependence do not identify two regions. Ref. [22] fitted comparable data with one stretched exponential. Slow alignment of moments gives the same sign of m(t) as decaying shielding currents.

#### I-7: Mechanism of the light effect (D-05)

Under stated, generous assumptions, 160 µW/cm2 gives an excess quasiparticle density below 1e-4 of a plausible carrier density (calculation in D-05). The paper also finds relaxation times unchanged, which does not fit weakened pinning. The cited cuprate precedents show faster creep, not removed relaxation.

#### I-8: Structural support and microstructure (F-02, F-03, F-05)

Average values are a few hundred ppm nitrogen and 0.2–0.3 GPa; the cited theory concerns percent-level nitrogen, and in Ref. [47] pressure raises Tc only for 15% nitrogen (about 122 K at 20 GPa) while lowering it in most other cases [C-003, abstract]. Raman and birefringence show nitrogen-related broadening and strain, not local superconducting regions. Ref. [22] found the anomaly to correlate with isolated-nitrogen centres [C-001].

#### I-9: Critical temperature (E-05)

26 ± 2 K is an extrapolation of an assumed law through three points at or below 15 K that inherit the problems above.

## 4. Minor and cosmetic points

- A-01: the data are called raw, but Figs. 4(b) and 5(b) are background-subtracted, as the paper says. Whether Figs. 2–3 are unprocessed cannot be told; sample mass and holder signal would show it.
- B-07: the paramagnetic fit term falls under light at 6 and 8 K by up to 28%, though far less than the hysteretic term.
- D-04: the energy argument holds only for the 1.7 eV donor transition, because 1.47 eV acts like the higher energies; other defect charge processes are not excluded.
- E-10: the "11.9 T" attributed to boron-doped films is the calculated paramagnetic limit in Table 1 of Ref. [40]; measured Hc2(0) is 6.3–7.3 T, and 7.2 nm belongs to the 6.3 T film [C-005]. The order-of-magnitude comparison survives.
- D-01: liquid helium cannot surround a sample at 5–125 K.
- C-06: Eq. 2 needs negative amplitudes. C-07: τ1 and τ2 are interchanged relative to Fig. 9(a). C-03: "below T = 10 K" contradicts the inset.
- A-03: Eq. 3 gives 24 ppm, not 8 ppm, at 2.17 cm−1. A-05: against the measured reference the shift is 0.54 cm−1, about 0.2 GPa. A-04: Ref. [22] reports agreement with nominal nitrogen.
- A-02, A-07, A-08, B-04, B-06, B-09, C-08, C-11, D-03, D-06, E-02, E-06, E-09, F-04, F-06, F-07, F-09, F-10: see the claim blocks. F-07: the ZrZn2 superconductivity used as an analogy was traced to a spark-eroded surface layer [C-011].
- References: entries 41, 66, 67/68, 69, 72 and 74 have visible errors in volume, title or year. Ref. 44's compound is printed as Bi-2215 in the text.

## 6. References

Read in full: [22] (supports the earlier picture as a suggestion; differs on impurity level and nitrogen content), [40] (does not support the Hc2 value). Abstract only: [10], [11], [14], [15], [47], [49] (support in part or support), [50] (formula not checked). Not read: [21], [28], [37].

## 7. Methods

Sound: high-temperature nulls, a second crystal and instrument for the hysteresis, a reference crystal for Raman, low-noise relaxation data. Gaps: no holder or raw-data description, a decomposition without residuals or stated functions, circular critical-state estimates, one laser intensity and no recovery run, stress referenced to an unstated line position, no spatial link between structure and magnetism.

## 8. What would settle the open questions

The first two would resolve the Critical findings on superconductivity and Hc2; the last is also needed for the attributed origin.

1. Independent evidence for superconductivity: ac susceptibility with a shielding fraction, resistance, or specific heat, against temperature and field.
2. The raw 14 T data, the subtraction, and how Hc2 moves with the choice of paramagnetic function.
3. A dark–light–dark sequence with light-off decay and a power series.
4. Corrected Rg and Jc, with an independent grain size.
5. Model comparison for m(t) and m(H), including spin-glass-like descriptions.
6. Spatial Raman, infrared and TEM on the pieces measured magnetically.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: unusual dark hysteresis | established |
| B-02: explained by SPM plus SC coexistence | established in part |
| B-03: hysteresis largely disappears under light | established |
| C-01: irreversibility below 25 K | established |
| C-02: irreversibility vanishes under light | established in part |
| C-04: flux-creep-like relaxation | established |
| C-05: relaxation disappears under light | established |
| E-03: Hp ≈ 2.6 T | established in part |
| E-04: Hc2 ≈ 10.6 T | not established |
| F-01: attribution to stress and local nitrogen | not established |
| F-02: Raman and birefringence support | established in part |
| F-08: coexistence with great certainty | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Data shown raw | 1 | Contradicted | Minor | High |
| A-02 | No anisotropy | 1 | Unsupported | Minor | High |
| A-03 | Nitrogen content 415 ppm | 2 | Partially Supported | Minor | Medium |
| A-04 | Nitrogen matches Ref. [22] discrepancy | 1 | Contradicted | Minor | Medium |
| A-05 | Internal stress 0.314 GPa | 2 | Contradicted | Minor | High |
| A-06 | Birefringence shows internal strain | 1 | Supported |  | Medium |
| A-07 | Inhomogeneous nitrogen | 1 | Partially Supported | Minor | Medium |
| A-08 | Stress values very similar | 1 | Partially Supported | Cosmetic | Medium |
| B-01 | Unconventional dark hysteresis | 2 | Supported |  | High |
| B-02 | Coexistence explains the loops | 3 | Partially Supported | Major | Medium |
| B-03 | Light removes most hysteresis | 2 | Supported |  | High |
| B-04 | No wavelength dependence | 2 | Partially Supported | Minor | Medium |
| B-05 | Model describes data well | 2 | Partially Supported | Major | High |
| B-06 | Fit parameter ratios | 2 | Partially Supported | Minor | High |
| B-07 | SPM unaffected or slightly raised | 2 | Partially Supported | Minor | High |
| B-08 | Full reversibility | 2 | Unsupported | Major | High |
| B-09 | Better 840 nm data from longer acquisition | 1 | Partially Supported | Minor | Medium |
| C-01 | Irreversibility below 25 K | 2 | Supported |  | High |
| C-02 | Irreversibility vanishes under light | 2 | Partially Supported | Major | High |
| C-03 | Splitting gone below 10 K at highest field | 1 | Contradicted | Minor | High |
| C-04 | Slow relaxation in the dark | 2 | Supported |  | High |
| C-05 | Relaxation removed by light | 2 | Supported |  | High |
| C-06 | Two-exponential law fits | 1 | Partially Supported | Minor | High |
| C-07 | τ1 much larger than τ2 | 1 | Contradicted | Minor | High |
| C-08 | Light leaves relaxation times unchanged | 2 | Cannot Evaluate | Minor | Medium |
| C-09 | Two superconducting regions | 3 | Unsupported | Major | High |
| C-10 | Proof of flux creep | 3 | Unsupported | Major | Medium |
| C-11 | Dark m(t) consistent with Ref. [22] | 1 | Partially Supported | Minor | Medium |
| D-01 | Sample immersed in liquid helium | 1 | Contradicted | Minor | High |
| D-02 | Changes are not global heating | 2 | Supported |  | Medium |
| D-03 | Higher moment under light argues against heating | 1 | Partially Supported | Minor | High |
| D-04 | Photon energies exclude donor transitions | 2 | Partially Supported | Minor | Medium |
| D-05 | Pair breaking and weakened pinning | 3 | Unsupported | Major | Medium |
| D-06 | Similarity to known superconductors | 2 | Partially Supported | Minor | Medium |
| E-01 | Hysteresis gone above 25 K | 1 | Supported |  | Medium |
| E-02 | Second crystal resembles the first | 2 | Partially Supported | Minor | Medium |
| E-03 | Penetration field 2.6 T | 3 | Partially Supported | Major | Medium |
| E-04 | Critical field 10.6 T | 3 | Unsupported | Critical | Medium |
| E-05 | Critical temperature 26 K | 3 | Partially Supported | Major | Medium |
| E-06 | Coherence length 5.6 nm | 2 | Partially Supported | Minor | High |
| E-07 | Grain radius 99 nm | 2 | Contradicted | Major | High |
| E-08 | Critical current density 5.84e9 A/m2 | 2 | Unsupported | Major | High |
| E-09 | One order below Buga | 1 | Contradicted | Cosmetic | High |
| E-10 | Values match boron-doped films | 2 | Contradicted | Minor | High |
| F-01 | Attribution to stress and local nitrogen | 3 | Unsupported | Critical | Medium |
| F-02 | Raman and birefringence support it | 2 | Partially Supported | Major | High |
| F-03 | Link to platelets and voidites | 3 | Unsupported | Major | Medium |
| F-04 | Theory: acoustic coupling in N-doped diamond | 1 | Partially Supported | Minor | Medium |
| F-05 | Pressure raises Tc | 2 | Partially Supported | Major | Medium |
| F-06 | SPM not from ferromagnetic impurities | 2 | Partially Supported | Minor | Medium |
| F-07 | ZrZn2 analogy | 2 | Contradicted | Minor | High |
| F-08 | Coexistence with great certainty | 3 | Unsupported | Critical | Medium |
| F-09 | Above 25 K like undoped diamond | 1 | Contradicted | Minor | High |
| F-10 | First light-illumination results | 2 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Barzola-Quiquia et al., Unconventional Magnetization below 25 K in Nitrogen-doped Diamond provides hints for the existence of superconductivity and superparamagnetism, Sci. Rep. 9, 8743 (2019) | full_text | confirmed |
| C-002 | Y. Ma et al., First-principles study of electron-phonon coupling in hole- and electron-doped diamonds, Phys. Rev. B 72, 014306 (2005) | abstract | confirmed |
| C-003 | F. J. R. Costa and J. S. de Almeida, Theoretical investigation of superconductivity in diamond: Effects of doping and pressure, J. Appl. Phys. 129, 043903 (2021) | abstract | confirmed |
| C-004 | F. J. R. Costa and J. S. de Almeida, Superconductivity in highly doped diamond: Role of group III and V impurities, J. Appl. Phys. 130, 043903 (2021) | abstract | confirmed |
| C-005 | D. Kumar et al., Flux pinning and improved critical current density in superconducting boron doped diamond films, J. Phys. Commun. 2, 045015 (2018) | full_text | confirmed |
| C-006 | H. Hanzawa et al., Disorder effects of nitrogen impurities, irradiation-induced defects, and 13C isotope composition on the Raman spectrum in synthetic Ib diamond, Phys. Rev. B 54, 3793 (1996) | abstract | confirmed |
| C-007 | N. V. Surovtsev and I. N. Kupriyanov, Effect of Nitrogen Impurities on the Raman Line Width in Diamond, Revisited, Crystals 7, 239 (2017) | abstract | confirmed |
| C-008 | I. R. Testardi, Destruction of Superconductivity by Laser Light, Phys. Rev. B 4, 2189 (1971) | abstract | confirmed |
| C-009 | R. Laiho et al., Optically induced changes in the magnetic properties of the ceramic superconductor La1.8Ba0.2CuO4, Phys. Rev. B 42, 347 (1990) | abstract | confirmed |
| C-010 | R. Boppart, J. van Straaten and I. F. Silvera, Raman spectra of diamond at high pressures, Phys. Rev. B 32, 1423 (1985) | abstract | confirmed |
| C-011 | E. A. Yelland et al., Superconductivity induced by spark erosion in ZrZn2, Phys. Rev. B 72, 214523 (2005) | full_text | confirmed |
| C-012 | A. A. Wood et al., 3D-mapping and manipulation of photocurrent in an optoelectronic diamond device, arXiv:2402.07091 (2024) | full_text | confirmed |
| C-013 | E. A. Ekimov et al., Superconductivity in diamond, Nature 428, 542 (2004) | full_text | confirmed |
| C-016 | S. G. Buga et al., Effect of thermobaric treatment on magnetic and superconductive properties of HPHT-grown nitrogen-doped diamond crystals, Diam. Relat. Mater. 142, 110759 (2024) | metadata | unverified |
| C-017 | I. L. Landau and L. Rinderer, Influence of weak visible light on flux creep in YBCO film at low temperatures, Physica C 253, 168 (1995) | metadata | unverified |
| C-018 | R. G. Farrer, On the substitutional nitrogen donor in diamond, Solid State Commun. 7, 685 (1969) | metadata | unverified |
| C-019 | M. Sawicki, W. Stefanowicz and A. Ney, Sensitive SQUID magnetometry for studying nanomagnetism, Semicond. Sci. Technol. 26, 064006 (2011) | abstract | confirmed |
| C-020 | C. P. Bean, Magnetization of High-Field Superconductors, Rev. Mod. Phys. 36, 31 (1964) | abstract | confirmed |
| C-021 | Y. Yeshurun, A. P. Malozemoff and A. Shaulov, Magnetic relaxation in high-temperature superconductors, Rev. Mod. Phys. 68, 911 (1996) | abstract | confirmed |

## Appendix C: Limits of this review

- The supplementary material (Laue, heating estimate, background subtraction, Jc calculation) was not supplied; the supplement of Ref. [22] was not opened.
- Not reached beyond the bibliographic record: Refs. [21] (C-017), [28] (C-018) and [37] (C-016). Statements about what they report are the paper's, not checked. No Critical finding or Contradicted verdict rests on them.
- Read as abstract only: C-002, C-003, C-004, C-006 to C-010, C-019 to C-021. F-05 (Major) rests on the abstract of Ref. [47].
- Read as a preprint: Refs. [6] (C-013) and Yelland et al. (C-011). C-012 is a secondary statement of the nitrogen ionization threshold.
- Other references of the paper, including [23]–[25], [36] and [44], were checked at most as records.
- Values read from plots carry reading uncertainty; no raw data were available.
- F-10 (priority claim) was not searched exhaustively.
