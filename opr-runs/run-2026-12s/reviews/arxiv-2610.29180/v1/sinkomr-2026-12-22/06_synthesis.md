# Review of "Valence-Driven Structural Transformation and Phase Coexistence in Chemically Substituted EuPd2Si2"

| | |
|---|---|
| Paper | arXiv:2610.29180v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports synchrotron and laboratory diffraction, magnetometry and heat capacity on arc-melted EuPd2Si2 with 0, 2.5 and 5 % Ge on the Si site, and concludes that the valence transition leaves a phase-segregated Eu2+/Eu3+ ground state stabilized by strain. The data establish the susceptibility maxima at 143 and 87 K, lattice expansion along a with Ge, a resolved two-component (200) profile in EuPd2Si2 at 87 K, and growth of the peak widths on cooling. They do not establish an intrinsic segregated ground state, coexistence in all three samples, or a linear predictive law. The main reason is that sample inhomogeneity, a known cause of broadening in this compound, is not excluded, and diffraction does not measure valence.

**In plain language.** The material changes its crystal size when its europium atoms change charge. The authors see that, in the unsubstituted sample near 87 K, two slightly different crystal spacings exist together. The data do not show that this is a property of the material itself and not of uneven sample composition, and one of the three samples shows no splitting in the main measurement.

## 2. What the paper establishes

- Susceptibility maxima at about 143 K and 87 K (B-01); a heat-capacity anomaly near 125 K (B-09).
- Ge enlarges a by 0.15 and 0.27 % (A-05); c moves little through the transition (D-01); Eu-Pd, Eu-Si and Pd-Pd distances contract in EuPd2Si2 (D-09).
- Tv falls as a grows for the two measured points (E-03).
- A local moment persists to 2 K (B-04, B-07).
- Ge5% shows broadening without splitting down to 87 K (C-08). Room-temperature high-resolution fits are adequate (A-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: A segregated Eu2+/Eu3+ ground state is not shown (E-01, E-02, D-03)

Two components are resolved at 87 K (and fitted at 120 K) in EuPd2Si2. Below 87 K the paper's lab data give one a to 20 K. Both components shift with temperature, so the contraction is not only a transfer of phase fraction, and the lab a at 87 K equals the low-temperature component although the fit puts 47 % of the sample in the other one. Diffraction does not give valence; reported mean valences are about 2.2 at 300 K and 2.5-2.8 at low temperature [C-001] [C-004] [C-005]. Regions of different composition with different intermediate valence would give the same patterns. Resolution: 151Eu Mossbauer and synchrotron XRD below 20 K on composition-verified material.

#### I-2: Broadening is not tied to strain or to an intrinsic effect (C-04, C-05)

The (200) width grows little between 298 and 180 K, about 0.009° by 150 K and strongly below 120 K, so "well above Tv" overstates it. No strain analysis is given, and room-temperature widths differ threefold between samples. Earlier work reported the same broadening and found it absent in purer crystals [C-002].

#### I-3: Coexistence is not shown for all samples (C-09, C-07, C-10)

The x = 0.10 sample shows no splitting and is fitted with one a down to 87 K. The Ge2.5% profiles (Fig. 7a) have single maxima; at 100 K the two fitted a values differ by 0.006° in 2θ against a 0.047° width, with phase fractions near 50/50. Resolution: one- versus two-phase fit statistics and data below 87 K.

#### I-4: The 2 K magnetization is not free Eu2+, and the one-third match is absent (B-03, B-06)

The measured M(H) is about twice the J = 7/2 Brillouin function at 0.25 T (about 1.05 against 0.53 muB), which indicates correlated moments or a magnetic second phase. No structural result shows a one-third fraction; the nearest is about 47 % at 87 K.

#### I-5: The Tv-lattice law and its comparisons with other data (E-04, E-07, B-02)

The line rests on three points, one (Ge5%, about 60 K) without magnetometry and resting on supplementary diffraction that is absent. A published Ge series reports 105 K at nominal x = 0.05 (EDX 0.034) and 87 K at nominal x = 0.10 (EDX 0.058) [C-001], so the Ge2.5% value does not agree with it. For the 105 K crystal the line predicts about 56-59 K after removing the lattice-constant offset between the two studies (76-80 K without). Composition of these samples is needed.

#### I-6: Other body claims needing evidence (C-11, D-06)

The Ge5% splitting below 60 K is only in missing files. Phonon expansion does not vanish below 50 K for a Debye temperature of 215 K, though an excess may be present.

## 4. Minor and cosmetic points

- B-02: the Ge2.5% Tv does not agree with [22]. B-10: first-order character is not shown (no hysteresis or latent heat). C-03: earlier broadening was noticed and interpreted [C-002]. D-08: EuPd2Si2's z shows no clear trend, and Fig. 9d disagrees with Table 1 (Ge5%: 0.3777 against 0.3744).
- A-01: Pd2Si fraction not given. A-02, A-03: c falls from Ge2.5% to Ge5%; Ge5% z and displacement parameters differ from single-crystal data.
- B-05, B-08: impurity moments not considered; a plateau is not evidence of antiferromagnetism.
- C-01, C-02: splitting below 100 K rests on one temperature; fractions at 87 K are near equal.
- C-06: instrumental width 0.04° exceeds measured 0.027°. D-02: a changes by 0.07 A (1.7 %), not 0.04 A.
- D-04, D-05, D-07: instrument mix; over-precise expansion coefficients; linear instead of volume coefficient (about 0.6 GPa, not 0.3).
- D-10: no Ge2.5% data below its Tv. E-05: slope uncertainty is about ±1000 K/A, not ±5. E-06: the line gives about 45 K, not 48 K. E-08: strain explanation untested.
- Cosmetic: Fig. 7 width units "Å"; Fig. 9 axes all "Eu-Pd"; Fig. 8 caption names absent panels; "5% Ge" used for the 2.5 % sample (p. 7); Wyckoff "4s" in Table 1; references [14]/[15] duplicated, [2]/[38] duplicated, [19]/[37] merged, [36] on a different compound, [35] "[url]".

## 6. References

[22] does not support the stated agreement of the Ge2.5% Tv [C-001]. The broadening literature omits work on composition dependence [C-002]. [36], by its listed title, concerns Eu3O4 and EuGd2O4. The Debye temperature source [37] is a merged entry and could not be checked. [13], [18] were not opened.

## 7. Methods

Synchrotron data quality and room-temperature refinements are sound. Gaps: no measured composition; two-phase fits without statistics or alternative models; no instrument profile or strain analysis; no Ge5% magnetometry; no data statement; supplement absent.

## 8. What would settle the open questions

1. (Most decisive) WDX composition of the three ingots, then 151Eu Mossbauer from 4 to 150 K.
2. Synchrotron XRD from 120 K to below 20 K, cooling and warming, on composition-verified material.
3. One- versus two-phase fit statistics at every temperature; strain analysis.
4. Ge5% susceptibility; more Ge contents before fitting a law.
5. Release of the supplement and patterns.

Items 1 and 2 would decide I-1 to I-3.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Tv = 143 and 87 K | established |
| C-09: coexistence in all samples | established in part |
| C-04: FWHM rises well above Tv | established in part |
| C-05: strain stabilizes coexistence | established in part |
| E-01: phase-segregated ground state | established in part |
| E-03: Tv correlates with lattice parameter | established |
| E-04: inverse linear predictive relation | established in part |

"Established in part" for C-05 and E-01 means only the narrower observation (distributed lattice spacings; two components near the transition), not the stated mechanism or ground state.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Pd2Si secondary phase | 1 | Partially Supported | Minor | Medium |
| A-02 | Consistency with single-crystal data | 2 | Partially Supported | Minor | High |
| A-03 | a and c increase with Ge | 1 | Contradicted | Minor | High |
| A-04 | Quality of room-temperature fits | 1 | Supported | none | Medium |
| A-05 | Lattice expansion with Ge | 1 | Supported | none | High |
| B-01 | Tv = 143 K and 87 K | 1 | Supported | none | High |
| B-02 | Agreement with reported Tv | 2 | Contradicted | Minor | Medium |
| B-03 | 2 K magnetization follows Brillouin | 2 | Contradicted | Major | High |
| B-04 | Saturation moment 2.17 muB | 1 | Supported | none | High |
| B-05 | Origin of the reduced moment | 2 | Partially Supported | Minor | Medium |
| B-06 | Agreement with structural fraction | 2 | Unsupported | Major | High |
| B-07 | Divalent Eu persists, no order seen | 2 | Supported | none | Medium |
| B-08 | Antiferromagnetism near 5 K in Ge2.5% | 2 | Unsupported | Minor | Medium |
| B-09 | Heat-capacity anomaly | 1 | Supported | none | High |
| B-10 | First-order character | 2 | Unsupported | Minor | Medium |
| C-01 | Splitting of (200) in EPS below 100 K | 2 | Partially Supported | Minor | High |
| C-02 | Eu3+ phase clearly dominant at 87 K | 1 | Contradicted | Minor | High |
| C-03 | Coexistence overlooked before | 2 | Unsupported | Minor | Medium |
| C-04 | FWHM rises well above Tv | 2 | Partially Supported | Major | High |
| C-05 | Broadening shows strain stabilizes coexistence | 3 | Partially Supported | Major | Medium |
| C-06 | Instrumental width about 0.04° | 1 | Contradicted | Minor | High |
| C-07 | Splitting in Ge2.5% at 100 and 87 K | 2 | Contradicted | Major | High |
| C-08 | Ge5%: no splitting but broadening | 1 | Supported | none | High |
| C-09 | Coexistence in all three compositions | 2 | Partially Supported | Major | High |
| C-10 | Two sets of a in EPS and Ge2.5% | 2 | Partially Supported | Major | Medium |
| C-11 | Splitting below 60 K in Ge5% | 2 | Cannot Evaluate | Major | Low |
| D-01 | c nearly unchanged | 1 | Supported | none | High |
| D-02 | a changes by 0.04 A, about 1 % | 1 | Contradicted | Minor | High |
| D-03 | Contraction comes from phase fractions | 2 | Contradicted | Major | High |
| D-04 | Averaged analysis masks structure | 2 | Partially Supported | Minor | Medium |
| D-05 | Thermal expansion coefficients | 1 | Partially Supported | Minor | Medium |
| D-06 | No phonon expansion below 50 K | 2 | Partially Supported | Major | Medium |
| D-07 | Pressure estimate 300 MPa | 1 | Partially Supported | Minor | High |
| D-08 | z increases on cooling in all samples | 2 | Partially Supported | Minor | High |
| D-09 | EPS bond contraction below Tv | 1 | Supported | none | High |
| D-10 | Similar trend in Ge2.5% | 2 | Unsupported | Minor | Medium |
| E-01 | Phase-segregated ground state | 3 | Partially Supported | Major | Medium |
| E-02 | Eu2+- and Eu3+-rich domains | 3 | Partially Supported | Major | Medium |
| E-03 | Tv correlates with lattice parameter | 2 | Supported | none | Medium |
| E-04 | Inverse linear, predictive relation | 2 | Partially Supported | Major | High |
| E-05 | Slope and its uncertainty | 1 | Contradicted | Minor | High |
| E-06 | Extrapolated Tv = 48 K | 1 | Contradicted | Minor | Medium |
| E-07 | Ge5% has the lowest Tv | 2 | Cannot Evaluate | Major | Medium |
| E-08 | Strain precursor explains residual paramagnetism | 3 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Peters et al. 2023 | full_text | confirmed |
| C-002 | Kliemt et al. arXiv:2203.05136 | full_text | corrected |
| C-003 | Iyer et al. arXiv:1806.04985 | full_text | confirmed |
| C-004 | Fedchenko et al. arXiv:2310.06421 | abstract | confirmed |
| C-005 | Song et al. arXiv:2209.10354 | full_text | confirmed |
| C-006 | McCusker et al. 1999 | abstract | corrected |
| C-007 | Toby 2006 | abstract | confirmed |

## Appendix C: Limits of this review

Supplement (Table S1, Figs. S1-S5) not supplied. No raw data. [13], [18], [19], [21] and most background references not opened. Croft et al. 1987 and Wortmann et al. not read (one host was blocked by network settings; the latter is known only through [11]). McCusker et al. read as abstract only (publisher host not allowed by network settings). Values read from figures carry the stated reading uncertainty.
