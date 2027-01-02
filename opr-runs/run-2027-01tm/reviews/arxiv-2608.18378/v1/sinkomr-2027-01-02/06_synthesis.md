# Review of "Magnetic interactions and origin of high Curie temperatures in high Mn content (MnSb2Te4)x(Sb2Te3)1-x quantum materials"

| | |
|---|---|
| Paper | arXiv:2608.18378v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper asks why MBE-grown Mn–Sb–Te films of mixed quintuple (QL) and septuple (SL) layers order at up to about 100 K, and why their moment per Mn is small. The measurements support excess Mn, ferromagnetic hysteresis, a low- and a high-temperature magnetic component, and a moment far below 5 µB per Mn. They do not establish that the high TC comes from an Sb2−yMnyTe3 QL alloy. The main reason: no measurement resolves the composition or magnetism of the QLs; the alloy is inferred from whole-film composition and a rough comparison with calculations for a bulk alloy.

**In plain language.** The films clearly contain more manganese than the ideal recipe and are magnetic to fairly high temperatures. Where the extra manganese sits, and which layer causes the high temperature, has not been measured.

## 2. What the paper establishes

- Films with x ≥ 0.7 have excess Mn, largest where TC is highest, as published earlier (A-01, A-02).
- Two features in the temperature dependence and a hysteresis loop at 5 K (A-04, D-01, D-02).
- Even at 40 kOe the moment is far below 5 µB per Mn and still rising (D-04). M(H) is shown from 4 to 120 K, and the review's Curie-Weiss extrapolation to 120 K and 40 kOe (0.31 µB) matches Fig. 5c.
- If the EDS fractions are accurate, Mn on Sb sites alone does not describe the composition (B-01, in part).
- x_Sb-based y values lie closer to the calculated curves than x_Mn-based ones (B-02).
- The two-term fit of Fig. 4b reproduces the captioned Curie constants, and the spin-model arithmetic of Table I reproduces (D-09). The TEM images are consistent with mixed SL/QL stacking (A-05).

## 3. Main problems

### 3.1 Critical

#### I-1: The Mn-rich QL alloy and its role in the high TC are inferred, not observed (B-08, E-01, E-02, E-03)

EDS averages the whole film; the Mn fraction is assumed equal in QLs and SLs; no layer-resolved chemistry or magnetism is shown, and no topological property is measured. The claimed first realization, the value y = 0.6 and the assignment of the high TC to the QLs therefore rest on that assumption plus a comparison of TC with calculations (I-2), which cannot say which layer holds the Mn. Refs 1 and 2 [C-001, C-002] state the same proposal from bulk composition. The best case for the authors, that stacked SLs cannot reach TC2 and so the QLs must, is an argument by elimination that leaves other Mn-rich regions and interlayer coupling open. Layer-resolved Mn content (atom-resolved EELS/EDS) and depth- or element-selective magnetometry between TC1 and TC2 would settle it.

### 3.2 Major

#### I-2: The comparison with theory does not select the favoured site model (B-03, B-05)

Fig. 2c plots TC against y from Eq. 2, exactly as Fig. 2b does; the Te-site fraction z never enters. This matches the calculation, which has Mn on Sb sites only [C-003], and the points are of similar size to the curves. But the agreement is then the same with or without Mn on Te. Whether Te-site Mn affects TC is not addressed: in the scenario-2 formula the QL contains y + 0.75z Mn (0.79, 0.96 and 1.07 for the slow-grown films), and if all of it counted, ref 4 would give about 146–220 K or more against 80–100 K measured. The exclusion of Sb on Te relies on the same unstated choice and on calculations that ref 4 calls qualitative. Resolve by stating how Te-site Mn enters TC and by measuring site occupancy.

![TC against QL Mn content](figures/fig2c_ql_mn.png)

*Open circles are the points as plotted; squares are the same films at the total QL Mn content of scenario 2, relevant only if Te-site Mn raises TC as Sb-site Mn does. Redrawn by this review from points read off Fig. 2a–c of Forrester et al., arXiv:2608.18378v1 (curves originally from Vergniory et al.); squares are the review's calculation.*

#### I-3: Site assignment and interstitial exclusion go beyond the data (B-09, B-06)

Two unknowns solved from three fractions reproduce any EDS result with the observed deficits, so the formula with Mn_Sb and Mn_Te is one possibility. The images argue against dense ordered interstitials (an estimated 0.23 of a Te column at occupancy 0.8) but no profile or simulation gives a limit.

#### I-4: The spin state is compatible with Mn2+, not confirmed (C-03)

The quoted µeff (5.55, 5.59 µB) is near the 5.92 µB of Mn2+. It cannot confirm "dominantly" high-spin Mn2+: an equal Mn2+/Mn3+ mixture would give 5.43 µB, within the spread of analysis choices. The paper's Conclusions word this more safely ("very good agreement").

#### I-5: The low moment has several possible causes (D-05, D-07)

Ferromagnetic correlation is shown by hysteresis. Antiferromagnetic coupling and the ferrimagnetic arrangement are plausible, but canting, spin freezing, anisotropy or inactive Mn are not tested, and the chosen spin orientation is matched to a remanent moment.

## 4. Minor and cosmetic points

- A-03: 110 K could not be checked; the preprint of ref 1 says above 100 K, and the published version was not reachable.
- B-04: the version of ref 5 read reports a ~10% Mn excess and leaves the defect type open; it does not report antisites. The Te-site conclusion does not rest on it.
- C-01: the fit drawn in Fig. 4a reproduces TC = 20 K but gives C = 1.74×10^-2 (axis factor taken as 10^-3; the printed 10^-5 is inconsistent with Fig. 4b), not 2.20×10^-2. With the paper's averaging µeff becomes 5.3 µB, within its quoted error. This rests on digitizing the drawn line.
- A-07: refs 3 and 5 do not predict the QL alloys; figure legends cite "3" for ref 4. "Slow Mn content" and "High Mn content" legend labels in Fig. 2b are garbled.
- B-01: the Te deficit needs a calibrated composition measurement.
- B-07: the 30% interstitial value of ref 7 was not checked.
- C-02: averaging a fit with an upper bound, and no volume or composition uncertainty, understate the error; units of C are inconsistent.
- C-04: no Hall TC is given for the SQUID films; Fig. 4b does not determine TC1 (one-term and two-term fits are equivalent).
- C-05: the flat (χ−χ0)T of Fig. S1a implies θ ≈ 0, not 19.9 K; χ0 is not given.
- D-03: background subtraction is not described.
- D-06: only 3 of 16 sign assignments are listed.
- E-04, E-05, E-06: background citation and general statements need narrowing.
- Methods: "0.199x10-21 cm-3" for a cell volume should be cm^3.

## 6. References

Ref 1 supports the EDS data and about 100 K (110 K not in the preprint). Ref 2 gives data and the same proposal, not a measurement of QL composition. Ref 4 supports calculated TC(y) for Mn on Sb sites, qualitatively; it does not address Te-site Mn. Ref 5, as read, does not report antisites. Ref 3 does not contain the alloy prediction it is grouped with. Ref 7 could not be read.

## 7. Methods

Direct magnetometry (loop, remanence, M(H) over a wide temperature range) is sound, and the stoichiometric algebra is correct. Gaps: EDS accuracy; comparison with theory without error bars or a stated treatment of Te-site Mn; Curie-Weiss χ0 and fit degeneracy; no background description; no quantitative TEM limit; no sample table; no data statement.

## 8. What would settle the open questions

1. Layer-resolved Mn content in QLs and SLs (atom-resolved EELS/EDS). This addresses the Critical issue; item 2 addresses the site model.
2. Site occupancy (diffraction or atom-resolved spectroscopy) on the same films, with calibrated composition.
3. Replot Fig. 2 with uncertainties and state how Te-site Mn enters TC.
4. Layer- or element-selective magnetization between TC1 and TC2.
5. Release χ(T), M(H) and substrate blanks; refit with χ0 reported.
6. ac susceptibility, higher fields and angle dependence for the low moment; Mn L-edge XAS for valence.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: scenario 2 agrees with theory, indicating Mn on Te | established in part |
| B-08: high TC from Mn-rich QL alloy | not established |
| B-09: composition with Mn_Sb and Mn_Te antisites | established in part |
| C-03: Mn dominantly high-spin Mn2+ | established in part |
| D-04: very low magnetization per Mn | established |
| D-05: evidence of FM and AFM couplings | established in part |
| D-07: ferrimagnetic explanation | established in part |
| E-01: first realization of the QL alloy | not established |
| E-02: y up to 0.6 in QLs | not established |
| E-03: Mn/Sb antisites in QLs drive the high TC | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Excess Mn above x = 0.7 | 1 | Supported | none | High |
| A-02 | 100 K record of the group’s films | 2 | Supported | none | Medium |
| A-03 | 110 K | 2 | Cannot Evaluate | Minor | Low |
| A-04 | Two TC components in Fig. 1a | 2 | Supported | none | Medium |
| A-05 | SL/QL distribution in TEM | 1 | Supported | none | Medium |
| A-06 | TC1 from Mn-rich stacked SLs | 1 | Supported | none | Medium |
| A-07 | Which references predict the QL alloys | 1 | Partially Supported | Cosmetic | High |
| B-01 | Single-substitution model rejected | 2 | Partially Supported | Minor | Medium |
| B-02 | x_Sb-based y lies closer to theory | 1 | Supported | none | High |
| B-03 | Scenario 2 "good agreement" and Te-site Mn | 3 | Partially Supported | Major | Medium |
| B-04 | MnTe antisite concentration from ref 5 | 2 | Unsupported | Minor | Medium |
| B-05 | Sb-on-Te scenario excluded | 2 | Unsupported | Major | Medium |
| B-06 | Interstitial Mn excluded by TEM | 2 | Partially Supported | Major | Medium |
| B-07 | Interstitial benchmark from ref 7 | 1 | Cannot Evaluate | Minor | Low |
| B-08 | High TC from the Mn-rich QL alloy | 3 | Unsupported | Critical | High |
| B-09 | Composition formula with both antisites | 3 | Partially Supported | Major | High |
| C-01 | Curie constant, single-TC sample | 1 | Partially Supported | Minor | Medium |
| C-02 | Curie constant, two-TC sample | 1 | Partially Supported | Minor | High |
| C-03 | Mn2+ high spin | 1 | Partially Supported | Major | Medium |
| C-04 | CW TC agrees with Hall TC | 2 | Unsupported | Minor | High |
| C-05 | High-temperature plateau of (χ−χ0)T | 1 | Partially Supported | Minor | High |
| D-01 | Hysteresis at 5 K | 1 | Supported | none | High |
| D-02 | Two TC signature in FC and remanence | 2 | Supported | none | Medium |
| D-03 | Moments per Mn | 2 | Partially Supported | Minor | Medium |
| D-04 | Moment far below saturation | 2 | Supported | none | Medium |
| D-05 | Low moment as evidence of FM and AFM couplings | 2 | Partially Supported | Major | Medium |
| D-06 | Orientation A closest to data | 2 | Partially Supported | Minor | High |
| D-07 | Ferrimagnetic explanation | 2 | Partially Supported | Major | Medium |
| D-08 | Super-exchange as possible origin | 1 | Supported | none | Medium |
| D-09 | Table I arithmetic | 1 | Supported | none | High |
| E-01 | First realization of the QL alloy | 3 | Unsupported | Critical | High |
| E-02 | y = 0.6 in QLs | 3 | Unsupported | Critical | High |
| E-03 | Main contributor to high TC | 3 | Unsupported | Critical | High |
| E-04 | Causes of reduced effective moment | 1 | Partially Supported | Minor | Medium |
| E-05 | General outlook | 1 | Unsupported | Minor | High |
| E-06 | Large disorder from excess Mn | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Forrester et al., APL Materials (2024) | full_text (preprint) | confirmed |
| C-002 | Levy et al., Sci. Rep. (2023) | full_text | confirmed |
| C-003 | Vergniory et al., PRB (2014) | full_text (preprint) | confirmed |
| C-004 | Chilcote et al., AFM (2024) | full_text (preprint) | confirmed |
| C-005 | Ge et al., PRB (2021) | full_text (preprint) | confirmed |
| C-006 | Kochetkova et al., Chem. Mater. (2025) | metadata | unverified |
| C-007 | Mugiraneza and Hallas, Commun. Phys. (2022) | full_text (preprint) | confirmed |
| C-008 | Lak et al., Adv. Sci. (2021) | full_text (preprint) | confirmed |
| C-009 | Jiang et al., PRL (2012) | metadata | unverified |
| C-010 | Larson and Lambrecht, PRB (2008) | metadata | unverified |
| C-011 | Zhang et al., PRB (2013) | metadata | unverified |
| C-012 | Jiang et al., Appl. Phys. Rev. (2021) | metadata | unverified |

## Appendix C: Limits of this review

- Ref 7 was not read (two repository hosts refused by the network policy); refs 6, 8, 9 and 12 were not opened.
- The published versions of refs 1 and 5 could not be reached; findings on them rest on preprints.
- Refs 1, 3, 4, 5, 10, 11 were read as arXiv preprints.
- Values were read from plots; the Curie-Weiss checks use digitized figures, not the raw data.
- The HAADF contrast figure is a rough estimate.
- Items P-20 to P-22 rest on the reviewer's judgement without a verified benchmark.
- No raw data are available.
