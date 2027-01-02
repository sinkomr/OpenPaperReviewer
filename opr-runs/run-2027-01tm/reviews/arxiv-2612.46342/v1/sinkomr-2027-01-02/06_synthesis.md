# Review of "Thermally robust and fragile surface states in the magnetic Weyl semimetal Co3Sn2S2"

| | |
|---|---|
| Paper | arXiv:2612.46342, v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ARPES on Co3Sn2S2 near the K points, identifies three near-Fermi-level features (SS1-SS3), assigns them to surface states of S, Sn and Co terminations, and concludes that the Sn-type state (SS2) withstands thermal cycling better than the Co-type state (SS3). The loss of SS3 in one warm-cool cycle is shown clearly. The headline comparison is not: no thermal cycle of SS2 is presented. The termination assignments are also not established, because no termination was identified experimentally and no slab (surface-state) calculation is compared with the data. Surface character is weakly tested, the K point used for distances is inconsistent with the hexagonal zone, and one cited study reports the opposite of what it is cited for.

**In plain language.** Crystals of this magnetic material can break along different atomic layers, and each exposed layer can host its own electronic states. The paper says one such state survives heating and another does not. The data show one disappearing, but never put the other through the same test. They also do not show which atomic layer was being looked at.

## 2. What the paper establishes

- SS3 behaves as a surface-sensitive state: it is lost while a bulk band recovers (E-02, in part).
- A broad feature near K is visible with vertically polarised 100 eV light at 60 K and does not return after warming to 200 K and cooling (E-01, E-03). This rests on one cycle.
- Intensity attributed to the bulk beta band moves towards the Fermi level on warming, consistent with earlier work (B-01, B-03).
- Introductory statements on termination-dependent connectivity and on two earlier temperature studies match their sources (A-01, A-02, A-04, A-05, A-06).
- A spin-orbit gap in a kagome model is a standard result (F-03).
- Several light polarisations, photon energies and sample orientations were used, and a bulk band was tracked alongside SS3 through the cycle.

## 3. Main problems

### 3.1 Critical

#### I-1: SS2 was not put through a thermal cycle (D-03)

Fig. 5(a-d) compares 30 K with 250 K and does not return. Fig. 5(e-h) is a crystal cleaved at 300 K and then cooled, so there is no initial cold state. SS3 was measured 60, 200, 30 K with different light (Fig. 6). The shown data would look the same if SS2 were lost as readily as SS3. That SS2 is reported on a surface cleaved at 300 K (Sec. III.D) while SS3 is not seen there (Sec. III.F, supplement not supplied) concerns how the states arise, not their stability under cycling. To resolve: measure both states through one cycle on one spot.

#### I-2: The three termination assignments are not established (G-02, G-07)

No slab calculation is overlaid on the data and no core level or spatial map identifies the termination. Mazzola et al., who identify S and Sn terminations with a 4 um2 spot, state that Co-terminated areas are much smaller than that and study only S and Sn (arXiv:2308.09589, read in full). Morali et al. find the Co termination rare (arXiv:1903.00509). The paper states no beam-spot size. Differences between features measured with different light, cleaves and histories cannot be attributed to termination. Sec. IV says the comparison with earlier work "is not absolute", but the Abstract and Sec. IV still assign all three terminations. To resolve: termination-resolved small-spot ARPES compared with slab bands.

### 3.2 Major

#### I-3: Surface character is weakly shown or not shown (C-02, C-03, D-01, E-02, G-01)

SS1 is tested against photon energy only over kz = 5.56-5.88 1/A, about 22% of a bulk period (2*pi*3/c = 1.43 1/A with c = 13.176 A), with a drawn line in place of fitted positions. SS2 and SS3 have no such test in the material shown; polarisation dependence does not separate surface from bulk. The irreversible loss of SS3, while a bulk band recovers, does suggest that SS3 is surface-sensitive. The sentence assigning SS1 gives "non zero dispersion along the kz direction" as its reason, the opposite of the criterion the paper states. Three features are seen; that each is a surface state is not yet shown.

#### I-4: The K point is inconsistent with the zone, and so are distances from it (G-03)

The paper's overlays put the outer zone vertex at |kx| = 0.78 1/A, equal to 4*pi/(3a) for a = 5.3689 A. A regular hexagon then has its other corners at 0.39 1/A, but they are drawn at 0.45, and K is marked at 0.43-0.45 on the zone-edge cuts. With K at 0.39, SS1 (kx = 0.49) lies 0.10 1/A from K, not 0.05, close to the 0.13 given for SS2, and SS3 is also farther than stated. SS2 was referenced to a K at 0.78, which is consistent. A momentum-scale error would be an alternative explanation and would also change the distances.

![Fig. 2(a) with a regular hexagon overlaid](figures/fig2a_regular_hexagon.png)

*Green dashes: regular hexagon with vertex 0.78 1/A; black: the paper's overlay, whose top and bottom corners lie further out. From Fig. 2(a) of H. Lohani, arXiv:2612.46342v1; cropped, enlarged, dashed hexagon added.*

#### I-5: The Co-termination match cites a figure that appears to show something else (G-04)

The text points to supplementary Fig. 4 of Mazzola et al. In the arXiv version the fourth supplementary figure is a projection for the S termination, and no Co-terminated calculation was found there. The journal supplement was not opened and may be numbered differently. No overlay with SS3 is shown. The main text of Morali et al. does show a Co-termination calculation, and their supplementary figure, also cited, was not seen.

#### I-6: What the one SS1 cycle shows (C-04)

The 30 K momentum curve of Fig. 4(d) is noisy, and after the cycle only a weak shoulder remains near SS1. Intensities are not normalised or fitted with uncertainties. "Survives, weakened" may hold; "robust" is not quantified.

#### I-7: The cause of the SS3 loss is open (E-06)

Recovery of the bulk band beta-prime is used to argue that the beam spot did not move. A bulk band would be seen from a neighbouring patch of another termination too. Ageing, adsorption and spot movement are not separated.

#### I-8: SS2 above Tc is not shown (D-02)

Figs. 5(d) and 5(g) show no resolvable SS2 dispersion; there is only broad weight at EF. The study cited for a Z2-type state persisting above Tc reports the opposite (Section 4).

#### I-9: The doping comparison cannot be judged (G-05)

All doped-sample data are in supplementary material that was not supplied, and no cleave counts are given.

## 4. Minor and cosmetic points

- A-03: the introduction says the Sn-termination surface state of ref. [22] persists above Tc. The paper of that title (Phys. Rev. B 104, 205140; cited as volume 105) states in its abstract that the surface Fermi arcs disappear, and in its arXiv text that the surface states do too. Its calculation indicates a topological-insulator phase, which is not an observation. No headline claim rests on it; the Z2 remark in Sec. IV should be dropped.
- F-02: the gap model places a Sn atom at the surface while SS3 is assigned to the Co termination, and gives no parameters or energy scale. Sec. III.F itself offers spin-orbit coupling instead and leaves the question open.
- B-02, C-01, E-04: bands are traced by hand or at one photon energy; give fitted positions.
- C-05, G-06: contamination and surface-potential explanations are untested, though worded as possibilities.
- E-05: the temperature series locating the loss near Tc is in missing material.
- F-01, F-04, F-05: gap identification tentative; occurrence counts and ref. [29] cannot be checked.
- The Z2 transformation is attributed to [4], whose preprint has no temperature dependence.
- Temperatures differ between text and figures (15/30 K, 200/250 K, 250/300 K); Fig. 6(e) colours are swapped in the text; cut numbering in Fig. 8 differs from the source figures; supplementary numbering is inconsistent.

## 6. References

Supports: [1], [15], [19], [21], [23], [24], [28]. Supports in part: [20] (S and Sn, not Co), [27] (ageing with time, another material). Contradicts: [22] on persistence above Tc. Could not access the relevant content: [4] (preprint lacks it), [29] (no copy). All were read as arXiv versions.

## 7. Methods

Varied light and orientation are a strength. Gaps: no systematic kz test, no termination identification, no SS2 cycle or ageing control, hand-placed overlays with no uncertainties, inconsistent zone corners, no cleave statistics, no data statement, supplement unavailable.

## 8. What would settle the open questions

1. One thermal cycle recording SS2 and SS3 on the same spot, with a cold ageing series of equal length. (Resolves I-1.)
2. Termination identification by core levels at a small spot, with slab-band overlays. (Resolves I-2, with item 1 the smallest set for the Critical findings.)
3. Photon-energy scans with fitted positions for all three states.
4. Momentum calibration and revised distances from K.
5. The supplement, with doped-sample data and cleave counts.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| G-01: three surface states identified | established in part |
| G-02: resemblance to S, Sn, Co terminations | not established |
| G-07: direct insight into termination dependence | not established |
| D-03: SS2 robust, SS3 fragile | not established |
| G-05: SS2 but not SS3 under doping | not established |
| C-04: SS1 survives the cycle | established in part |
| E-03: SS3 lost and not recovered | established |

G-05 could not be evaluated; "not established" refers to the material available.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | termination-dependent connectivity | 1 | Supported | none | High |
| A-02 | arcs mostly above EF | 1 | Supported | none | High |
| A-03 | surface state persists above Tc | 2 | Contradicted | Minor | High |
| A-04 | Belopolski et al. result | 1 | Supported | none | High |
| A-05 | Rossi et al. result | 1 | Supported | none | High |
| A-06 | renormalisation factor | 1 | Supported | none | High |
| B-01 | beta band moves up on warming | 2 | Supported | none | Medium |
| B-02 | rigid-shift description of hv dependence | 1 | Partially Supported | Minor | Medium |
| B-03 | beta is a Weyl band | 1 | Supported | none | Medium |
| C-01 | linear band called SS1 | 2 | Partially Supported | Minor | Medium |
| C-02 | SS1 independent of photon energy | 2 | Partially Supported | Major | Medium |
| C-03 | SS1 assigned to a surface state | 2 | Partially Supported | Major | Medium |
| C-04 | SS1 survives the thermal cycle | 2 | Partially Supported | Major | Medium |
| C-05 | contamination as cause | 2 | Unsupported | Minor | Medium |
| D-01 | SS2 linear surface state | 2 | Partially Supported | Major | Medium |
| D-02 | SS2 visible above Tc | 2 | Unsupported | Major | Medium |
| D-03 | SS2 thermally robust, SS3 fragile | 2 | Unsupported | Critical | High |
| E-01 | band near K in LV | 1 | Supported | none | High |
| E-02 | SS3 is a surface state | 2 | Partially Supported | Major | Medium |
| E-03 | SS3 lost and not recovered | 2 | Supported | none | High |
| E-04 | bulk beta-prime band | 1 | Partially Supported | Minor | Medium |
| E-05 | loss sets in near Tc | 2 | Cannot Evaluate | Minor | High |
| E-06 | surface degradation, not spot movement | 2 | Unsupported | Major | High |
| F-01 | humps as a gap | 2 | Partially Supported | Minor | Medium |
| F-02 | gap from Sn-surface hybridisation | 2 | Unsupported | Minor | High |
| F-03 | SOC alternative | 1 | Supported | none | High |
| F-04 | seen three times on cold cleaves | 1 | Cannot Evaluate | Minor | High |
| F-05 | cleaving temperature in another compound | 2 | Cannot Evaluate | Minor | High |
| G-01 | three surface states identified | 2 | Partially Supported | Major | High |
| G-02 | resemblance to S, Sn, Co terminations | 3 | Unsupported | Critical | High |
| G-03 | distances from K | 2 | Contradicted | Major | High |
| G-04 | SS3 matches Co-termination prediction | 3 | Unsupported | Major | Medium |
| G-05 | SS2 but not SS3 in doped samples | 2 | Cannot Evaluate | Major | High |
| G-06 | surface potential explanation | 2 | Unsupported | Minor | Medium |
| G-07 | direct insight into termination dependence | 2 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | D. F. Liu et al., Topological phase transition in a magnetic Weyl semimetal, PRB 104, 205140 (2021) | full_text | confirmed |
| C-002 | Mazzola et al., Nano Lett. 23, 8035 (2023) | full_text | confirmed |
| C-003 | Morali et al., Science 365, 1286 (2019) | full_text | confirmed |
| C-004 | E. Liu et al., Nat. Phys. 14, 1125 (2018) | full_text | confirmed |
| C-005 | Belopolski et al., PRL 127, 256403 (2021) | full_text | confirmed |
| C-006 | Rossi et al., PRB 104, 155115 (2021) | full_text | confirmed |
| C-007 | Veenstra et al., PRL 110, 097004 (2013) | full_text | confirmed |
| C-008 | Guo and Franz, PRB 80, 113102 (2009) | full_text | confirmed |
| C-009 | Lohani et al., PRB 107, 245119 (2023) | full_text | confirmed |
| C-010 | D. F. Liu et al., Science 365, 1282 (2019) | full_text | confirmed |
| C-011 | Xu et al., PRB 97, 235416 (2018) | full_text | confirmed |
| C-012 | Hessdoerfer et al., ref. [29] of the paper (under review) | none | unverified |

## Appendix C: Limits of this review

- Ref. [29] of the paper was not opened (C-012, unverified); no finding rests on it, only the Cannot Evaluate on F-05.
- Supplementary material (Supp. Info. I-VIII, Figs. S1-S8) was not available; G-05, E-05 and F-04 could not be evaluated.
- All sources were read as arXiv versions; published versions and journal supplements were not opened. This matters most for I-5 and I-8 (the published abstract of [22] was read).
- Ref. [29] and supplementary figures of [4] and [19] were not seen.
- Raw data are not available; values were read from figures at the resolution of the PDF.
- No human has checked this review.
