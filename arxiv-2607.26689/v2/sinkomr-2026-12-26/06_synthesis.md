# Review of "Scanning Gate Microscopy Modulation of Supercurrent in Graphene Josephson Junctions"

| | |
|---|---|
| Paper | arXiv:2607.26689v2 (journal reference listed: Appl. Phys. Lett. 129, 162601) |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper moves a biased scanning-gate tip over two hBN-encapsulated graphene Josephson junctions and records the switching current at 300 mK. The central observation holds: the tip raises or lowers the switching current according to its sign and the carrier type, by hundreds of nA, and the effect decays with tip distance. Some quantitative and interpretive statements need narrowing. The headline tip efficiency is taken from the largest pixel of each map; the simulations are not shown to be independent of the data they match; the analytical formula fits well but its derivation omits the background doping; and no spatial resolution is measured. Values at nominally the same conditions also differ between datasets by tens to more than a hundred nA, which the paper does not discuss.

**In plain language.** A charged needle held just above a tiny superconducting device can turn its maximum lossless current up or down, and the paper shows this convincingly. Some of the numbers that describe how strongly it does so depend on how they were picked from the data. The computer and formula models agree with the data, but that agreement does not by itself show they describe the physics correctly.

## 2. What the paper establishes

- Sign-controlled, reversible modulation of Isw by the tip in two junctions, with hole-side reversal and flat zero-bias maps (B-01, B-11, B-06, B-12).
- A modulation range of roughly 280-430 nA at ±10 V and d = 100 nm (B-02).
- A monotonic decay with tip distance (D-01).
- A response localized near the junction, with a visible left-right asymmetry (B-09).
- Back-gate dependence, linear back-gate slope near the working point, and a transparency consistent with the cited definition (A-02 to A-05).
- A map contrast about two orders of magnitude above the earlier InSb experiment as reported in its preprint (E-02, E-03).

The sign-reversal and zero-bias controls, the two measurement geometries (maps and fixed position) and the parallel conductance maps are strengths of the data.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Tip efficiency (B-04)

The quoted 18.8 ± 0.8 nA/V fits the largest-change pixel of each map. The same quantity measured with the tip fixed at the junction centre is 14.1 ± 0.3 nA/V (Fig. S2b). The paper explains the gap by spatial asymmetry; choosing an extreme among noisy pixels also inflates it (estimated here at about 2 nA/V for a 15 nA selection bias, from a 7.7 nA zero-bias scatter), which the quoted fit error does not cover. Resolution: one stated estimator and a fitted spatial profile. The narrower statement that holds is a tip efficiency of about 14-19 nA/V.

#### I-2: Simulation agreement (C-01)

The simulated slope (18.0 ± 1.4 nA/V) matches the map-extreme data, but device-specific parameters (tip strength, a 436 nm tip width, a tip-dependent barrier term, disorder, lead doping) are given without a fitting procedure or independent origin, so the match is not a prediction. A stated parameter fit and a prediction of data not used in it would resolve this.

#### I-3: What the analytical formula establishes (D-02, D-03)

Eq. (1), with two free parameters, fits the J2 distance data to 6-8 nA rms (digitized here), better than the image-charge (10-12 nA) or 1/z (10-15 nA) forms tried. Its derivation does not carry that weight. It takes Δn = (V/πħvF)² (p. 16), the density change from the neutrality point. At the doped working point the paper's own n ∝ µ² (p. 14) adds a term 2µgV, which with the paper's parameters is larger than V². The kernel is also sign-blind, is the point-charge form the cited work says underestimates the long-range tail [C-003], and ignores screening and tip radius. The formula stands as an empirical description, not as a tested physical model.

#### I-4: Spatial resolution (E-07)

The paper says graphene junctions are the ideal platform for imaging with unprecedented spatial resolution. No resolution is measured, the responses are smooth over about a micrometre or more, and the simulation uses a 436 nm half-width. The large signal supports "a promising platform". A measured line-cut width against distance, or a resolved known feature, would support more.

## 4. Minor and cosmetic points

- B-05: the "16 %" and "±1.6 V" equivalence divide by a gate slope from Fig. 1d, where Isw at VBG = -3 V is about 420 nA against 283 nA in the tip data; with the centre value the ratio is 12 %.
- D-05: the J1 far-tip values (240-254 nA) lie below the zero-bias 283 nA, and datasets differ (J1 d = 100 nm centre: 123/405 nA in Fig. S2b, 101/370 nA in Fig. S7; J2 at -10 V: 97 nA in Fig. S4h, 172-180 nA in Fig. 3b). Tip-retracted references per dataset are needed.
- B-10: the strongest response is on opposite sides for opposite tip signs; the "likely" static-potential cause is not tested, and no repeat, scan-order or drift test is reported.
- C-02: the simulated maps cover only a strip around the junction and show no asymmetry; "quantitatively" and "all relevant features" need qualifying.
- A-06: how tip position, height (dvac = 70 nm) and map outlines were set at 300 mK is not described (B-03).
- A-01: ballistic transport is asserted, not analysed.
- B-07: larger disorder in J2 is inferred from an unquantified peak width.
- B-08: the centre-versus-map difference is only partly positional.
- C-03: the s-shape explanation is not tested, and sits awkwardly with the statement that the barrier is nearly independent of Vtip.
- C-04: the printed µg(Vbg) omits the neutrality-point offset.
- C-05: a = 14 nm with t = 67.5 meV gives vF about 1.4 times graphene's, unless a definition is missing.
- D-04: A differs by about 1.5 times between signs for J2.
- D-06: RLor = √2 zeff implies about 110 nm at d = 100 nm (εhBN = 3.5 assumed), not 436 nm.
- E-04: the 250 nm working distance attributed to Ref. [61] could not be confirmed; its preprint says 100 nm above the highest topography point.
- E-05: the hBN coupling argument is shown only against vacuum.
- E-06: "complete characterization" covers bias and distance at limited operating points.
- Cosmetic: references [36]/[39] and [11]/[66] are duplicates; Fig. 2f caption says "Critical current" for measured switching current.

## 6. References

Ref. [19] supports the transparency definition. Ref. [67] gives the scaling rule, which the table values do not appear to satisfy. Ref. [44] supports the point-charge form only with a limitation the paper does not carry over. Ref. [61] (preprint) supports the few-nA modulation and priority statement, not the 250 nm distance. All four were read as arXiv versions.

## 7. Methods

Sound: controls (zero bias, both signs, hole side), two junctions, conductance cross-check. Gaps: no sweep repeats or noise figure; inconsistent reduction of maps to single values; no common reference state across datasets; undocumented registry and height; model parameters without origin; data only as figures and no code.

## 8. What would settle the open questions

1. A smooth fit to each map and one stated estimator (I-1).
2. A list of fitted simulation parameters and a parameter-free test, for example Isw(d) (I-2).
3. A derivation of the distance law at the working density, or an electrostatic calculation of the tip potential (I-3).
4. A measured response width against distance (I-4).
5. Tip-retracted Isw references and a gate sweep for each dataset, with dates and order (B-05, D-05).
6. Repeated maps with alternating order and scan direction (B-10).

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: sign of the modulation | established |
| B-02: hundreds of nA | established |
| B-04: tip efficiency 18.8 nA/V | established in part |
| C-01: simulations agree | established in part |
| D-01: decay with distance | established |
| D-02: analytical model | established in part |
| E-07: unprecedented spatial resolution | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Ballistic regime, comparable junctions | 2 | Partially Supported | Minor | Medium |
| A-02 | Hole-side resistance | 1 | Supported | none | Medium |
| A-03 | Back-gate efficiency | 1 | Supported | none | High |
| A-04 | Mode number and transparency | 1 | Supported | none | Medium |
| A-05 | Back-gate dependence of Isw | 1 | Supported | none | High |
| A-06 | Tip position without topography | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Sign of the modulation | 1 | Supported | none | High |
| B-02 | Size of modulation | 2 | Supported | none | High |
| B-03 | Modulation localized over junction | 1 | Partially Supported | Minor | Medium |
| B-04 | Tip efficiency from maps | 2 | Partially Supported | Major | Medium |
| B-05 | Ratio to back gate | 2 | Partially Supported | Minor | Medium |
| B-06 | J2 consistent | 1 | Supported | none | Medium |
| B-07 | J2 disorder explanation | 2 | Unsupported | Minor | Medium |
| B-08 | Why the centre sweep is smaller | 2 | Partially Supported | Minor | Medium |
| B-09 | Left-right asymmetry seen | 1 | Supported | none | Medium |
| B-10 | Cause of the asymmetry | 2 | Unsupported | Minor | Medium |
| B-11 | Conductance follows Isw | 1 | Supported | none | High |
| B-12 | Hole-side ratio | 1 | Supported | none | Medium |
| C-01 | Simulated slope agrees | 2 | Partially Supported | Major | Medium |
| C-02 | Simulated maps capture features | 2 | Partially Supported | Minor | High |
| C-03 | Origin of s-shape | 2 | Unsupported | Minor | Medium |
| C-04 | Fermi energy conversion | 1 | Partially Supported | Minor | High |
| C-05 | Fermi velocity preserved | 1 | Contradicted | Minor | Medium |
| D-01 | Decay with distance | 1 | Supported | none | High |
| D-02 | Analytical model describes Isw(d) | 2 | Partially Supported | Major | Medium |
| D-03 | Validity of Eq. (1) | 2 | Partially Supported | Major | Medium |
| D-04 | Comparable fit parameters | 1 | Partially Supported | Minor | High |
| D-05 | Meaning of Ic,0 | 2 | Partially Supported | Minor | Medium |
| D-06 | Lorentzian link | 2 | Unsupported | Minor | Medium |
| D-07 | Map-centre points in Fig. 3 | 1 | Supported | none | Medium |
| E-01 | Background on graphene junctions | 1 | Supported | none | Medium |
| E-02 | Prior SGM on superconducting devices | 1 | Supported | none | Medium |
| E-03 | Two orders larger | 2 | Supported | none | Medium |
| E-04 | Working distance | 1 | Cannot Evaluate | Minor | Medium |
| E-05 | Dielectric constant of hBN | 1 | Partially Supported | Minor | Medium |
| E-06 | Complete characterization | 2 | Partially Supported | Minor | High |
| E-07 | Unprecedented resolution | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lombardi et al. 2025 (preprint read) | full_text | confirmed |
| C-002 | Ben Shalom et al. 2016 (preprint read) | full_text | confirmed |
| C-003 | Brun et al. 2020 (preprint read) | full_text | confirmed |
| C-004 | Liu et al. 2015 (preprint read) | full_text | confirmed |
| C-005 | Bhandari et al. 2020 (abstract) | abstract | confirmed |
| C-006 | Hegedüs et al. 2025 (abstract) | abstract | confirmed |
| C-007 | Huefner et al. 2009 (abstract) | abstract | confirmed |

## Appendix C: Limits of this review

- Published versions of the paper and of the sources were not opened. The paper's journal version may differ from v2.
- Background references of the paper that this review does not rely on were not opened or record-checked. Citation verification covers the sources in Appendix B; three of them only at abstract level.
- Numbers from maps and plots were digitized from the PDF (about ±10 nA; ±15 nA for insets); raw data are not available.
- The simulations were not rerun.
- No benchmark was opened for the switching-statistics checklist item (P-13).
