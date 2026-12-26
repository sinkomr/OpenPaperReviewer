# Review of "Competing Orders Driven by Wigner Crystal Phase in Rhombohedral Graphene"

| | |
|---|---|
| Paper | arXiv:2607.15014v1 |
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

The paper maps transport in two dual-gated pentalayer rhombohedral graphene devices and reports a Wigner crystal, a hole-doped metallic Wigner crystal, field-stabilised superconductivity and unconventional reentrant quantum Hall states, all linked to the crystal. The measurements show a rich phase diagram, and the reentrant states with quantised plateaus are well documented. The identifications and links are weaker than stated: the Wigner crystal rests on one current-voltage loop, the metallic crystal on the sign of the Hall resistance, the superconductor keeps about half its normal longitudinal resistance, and the connections between phases rest on proximity and a hand-drawn line. No finding is rated Critical because a narrower form of each headline claim stands.

**In plain language.** Stacked graphene can be tuned so that electrons behave in unusual ways. The experiments find several distinct behaviours side by side, and one of them (special quantised Hall states) is convincing. Whether the electrons form a crystal, whether another region is a true superconductor, and whether the crystal causes the other behaviours are not yet settled by these data.

## 2. What the paper establishes

- A region of very high resistance at finite density beside the superconducting regions, with threshold and hysteresis at the point measured (A-02, A-03, A-04).
- A neighbouring region with negative Hall resistance at 1 T that disappears at high bias or on warming (B-01, B-05).
- The paper's description of what a metallic Wigner crystal is agrees with the source checked (B-02).
- At 1 T, three anomalous regions, region I splitting into two parts with different Rxy; in the upper part Rxx and Rxy fall on cooling and are destroyed by bias, and the Rxy collapse recurs in the second device (C-01 to C-05).
- Reentrant quantised Hall states with plateau values far from the local filling, with temperature dependence and a C = 3 state in the second device (D-01, D-07). Their fan trajectories mostly depart from dn/dB = C e/h; the reviewer's fits of the drawn lines give C_eff = 2.93, 3.47 and 4.04 for lines labelled 3, 4, 5 (Fig. 2b) and 2.62 for those labelled 3 (Fig. 4c,d) (D-04).
- Supporting context claims A-01 and C-09 agree with their sources.

The use of two devices and several cryostats, symmetrised field data, and full plateau temperature series are methodological strengths.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The Wigner crystal assignment rests on one current-voltage loop (A-05, A-06)

Fig. 1c shows switching at about 1.55 mV and back near 1.1 mV at one point, one temperature. Electron overheating in a strongly temperature-dependent insulator also produces hysteretic jumps (C-002); the power dissipated once switched on, about 40 µS × (1.55 mV)² ≈ 0.1 nW at a 20 mK bath, is not shown to be harmless (the paper's [43] tests for heating by sweep rate, C-015). An independent report on rhombohedral graphene (C-001) reaches a pinned-crystal assignment with density and temperature contrasts, which makes it plausible, and also notes that dc transport may not separate it from a disorder-dominated solid. That report already covers the pentalayer family; the paper cites it only for the metallic state. **Would resolve it:** threshold, hysteresis and noise against n, D, T and B.

#### I-2: A negative Hall resistance does not show a hole-doped metallic crystal (B-03)

Rxy is antisymmetrised between ±1 T. No low-field slope, field-sweep hysteresis, Hall density or two-carrier analysis is given, so an anomalous Hall contribution is not separated (C-001 treats exactly this), and coexistence of itinerant carriers with a lattice is not measured. **Would resolve it:** Rxy(B) loops and a hole density against n and D.

#### I-3: Superconductivity in region I is a candidate, not a demonstration (C-06)

Rxx falls only from about 750 to 390 Ω (Fig. 3b), and by about half in the second device. A reduced Rxy is not specific: in region III at 1.5 T it falls to about 40% of its high-bias value at low bias while Rxx is above its high-temperature value (Fig. E4d,e; C-08). The comparison work in hexalayer graphene reports both resistances vanishing (C-003); anomalous metals in films also show vanishing Hall response (C-004, C-016). The paper notes the finite Rxx and calls for further tests, but abstract and conclusion state superconductivity. The field-induced reduction of Rxx is visible on comparing Fig. 1b with 1 T data. **Would resolve it:** critical current against field with interference, a coherence or noise probe, or zero Rxx.

#### I-4: Connection, continuity and a causal role of the crystal are asserted more than shown (E-01, E-02, E-03, E-04)

The linking boundary is a guide to the eye (Fig. 3e). "All four states" have comparable critical temperatures, yet no temperature dependence of the insulating state appears; the other three scales (about 0.6, 0.35-0.55 and 0.2-0.4 K) use different criteria. No measurement tests continuity across a boundary. What stands is that the states are neighbours in n, D and B. **Would resolve it:** one stated criterion for boundaries and temperatures, applied to all four states including the insulator, and tracking across boundaries.

## 4. Minor and cosmetic points

- D-06: the text twice names C₈ = 5 where Figs. 4a-d show C = 3 (p. 7 says 3); "Similar to Fig. 1b" should read Fig. 2b.
- C-08: region III "drop in resistance" is mainly in Rxy (Rxx has only a small dip at 1 T); at 1.5 T low-bias Rxx is raised (Fig. E4b,d); Fig. E1 is not region III.
- D-02: the C = 5 state at 4.6 T keeps Rxx ≈ 0.6 kΩ; "vanishing Rxx" does not hold for it.
- D-05: the C = 4 state has no line cut.
- D-03: extrapolated intercepts need fit details and uncertainties.
- D-09: "most likely" an electron-doped metallic crystal is not established: the support is an extrapolation of fan lines, and comparable states in hexalayer graphene were explained by carriers on a charge-density-wave background (C-003). The Conclusion already words it as a potential reading.
- D-10: recomputed itinerant fraction is about 50-67%, not a single "approximately 50%".
- D-11: a zero-field charge-ordered state in region II is inferred from 1 T data.
- B-04: antisymmetrised Rxy vanishes at B = 0 by construction.
- B-06, E-05: melting and "similar temperature dependence" are qualitative.
- C-07: the source proposes particle-hole symmetry; the sentence states it.
- D-08: [3], [9] and [55] report Wigner solids or crystals, not reentrant Hall states.
- Cosmetic, no claim: unresolved citation "[2? –10]"; Fig. 2 states 10 mK while the lowest listed base temperature is 11 mK; the [45] arXiv record carries a different title (C-017).

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

[44] supports the metallic-crystal comparison and also reports the insulating crystal (C-001). [36] supports the superconducting regions and the neighbouring resistive region (C-005). [53] supports the hexalayer comparison, where Rxx vanishes (C-003). [52] supports the particle-hole idea only as a suggestion (C-004). Of the references cited for earlier reentrant states, [5], [56], [57] report them, [3], [9] and [55] report Wigner solids or crystals (C-008 to C-013); [54] was not opened.

## 7. Methods

Device design, Hall-calibrated densities, field symmetrisation, two devices and plateau temperature series are sound. Gaps: one I-V loop for the crystal assignment; no separation of anomalous from ordinary Hall response; no coherence or critical-field test of superconductivity; trajectories and boundaries drawn without stated fits or criteria; no uncertainties; data on request only.

## 8. What would settle the open questions

1. Threshold, hysteresis and noise in the insulator against n, D, T, B (with I-1 and I-4 this is the most decisive set).
2. Critical current versus field and coherence or noise measurements in upper region I.
3. Rxy(B) loops, Hall density and two-carrier fits in the negative-Rxy region.
4. A common temperature and boundary criterion for all four states.
5. Fitted fan slopes and intercepts with uncertainties; local probe of charge order.

There are no Critical findings, so no set is marked for them.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: insulator is a Wigner crystal | established in part |
| B-03: hole-doped metallic Wigner crystal | established in part |
| C-06: field-stabilised superconductivity | established in part |
| D-01: unconventional reentrant states | established |
| E-03: phases connected and continuous | established in part |
| E-04: crystal plays an important role | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Low-density insulator in other RG systems | 1 | Supported | none | High |
| A-02 | Two cSC regions at zero field | 1 | Supported | none | High |
| A-03 | Highly insulating region | 1 | Supported | none | Medium |
| A-04 | Threshold and hysteresis | 2 | Supported | none | High |
| A-05 | Threshold/hysteresis as WC signature | 2 | Partially Supported | Major | Medium |
| A-06 | The insulator is a Wigner crystal | 2 | Partially Supported | Major | Medium |
| B-01 | Adjacent region with reversed Hall sign | 2 | Supported | none | Medium |
| B-02 | Description of the metallic Wigner crystal | 1 | Supported | none | High |
| B-03 | Hole-doped metallic Wigner crystal | 3 | Partially Supported | Major | Medium |
| B-04 | Sign reversal only at finite field | 2 | Partially Supported | Minor | Medium |
| B-05 | Electron-like response at high bias | 1 | Supported | none | High |
| B-06 | Sign recovery on warming | 2 | Partially Supported | Minor | Medium |
| C-01 | Three anomalous regions | 1 | Supported | none | High |
| C-02 | Two parts of region I | 2 | Supported | none | High |
| C-03 | Saturation and steep rise with temperature | 1 | Supported | none | High |
| C-04 | Nonlinearity and critical current | 2 | Supported | none | High |
| C-05 | Reproduced in the second device | 2 | Supported | none | High |
| C-06 | Upper part of region I is a superconductor | 3 | Partially Supported | Major | Medium |
| C-07 | Particle-hole symmetry as origin of Rxy = 0 | 2 | Partially Supported | Minor | Medium |
| C-08 | Region III behaves alike | 2 | Partially Supported | Minor | High |
| C-09 | Similar R6G report | 1 | Supported | none | High |
| D-01 | Unconventional reentrant states exist | 2 | Supported | none | High |
| D-02 | Quantised Rxy and vanishing Rxx | 2 | Partially Supported | Minor | High |
| D-03 | States emerge from the WC boundary | 2 | Partially Supported | Minor | Medium |
| D-04 | Departure from the Středa relation | 2 | Supported | none | Medium |
| D-05 | C = 4 state at 4.6 T | 1 | Partially Supported | Minor | Medium |
| D-06 | State label in the fan diagrams | 1 | Contradicted | Minor | High |
| D-07 | Lower critical temperature than integer states | 1 | Supported | none | High |
| D-08 | Prior RIQH observations | 1 | Partially Supported | Minor | Medium |
| D-09 | Electron-doped metallic WC | 3 | Unsupported | Minor | Medium |
| D-10 | Half the carriers itinerant | 2 | Partially Supported | Minor | Medium |
| D-11 | Charge order in region II at zero field | 2 | Unsupported | Minor | High |
| E-01 | Boundaries join continuously | 3 | Unsupported | Major | Medium |
| E-02 | Comparable critical temperatures | 2 | Unsupported | Major | High |
| E-03 | Phases connected and continuous | 3 | Partially Supported | Major | Medium |
| E-04 | WC phase plays an important role | 2 | Partially Supported | Major | Medium |
| E-05 | Similar temperature dependence of mWC and fSC | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Tonghang Han et al., Evidence of Metallic Wigner Crystal in Rhombohedral Graphene, arXiv:2604.00113 (2026) | full_text | confirmed |
| C-002 | B. L. Altshuler, V. E. Kravtsov, I. V. Lerner, I. L. Aleiner, Jumps in current-voltage characteristics in disordered films, Phys. Rev. Lett. 102, 176803 (2009) | abstract | confirmed |
| C-003 | R. Q. Nguyen et al., A hierarchy of superconductivity and topological charge density wave states in rhombohedral graphene, arXiv:2507.22026 (2025) | full_text | confirmed |
| C-004 | N. P. Breznay and A. Kapitulnik, Particle-hole symmetry reveals failed superconductivity in the metallic phase of two-dimensional superconducting films, Sci. Adv. 3, e1700612 (2017) | abstract | confirmed |
| C-005 | T. Han et al., Signatures of chiral superconductivity in rhombohedral graphene, Nature 643, 654 (2025) | full_text | confirmed |
| C-006 | Z. Lu et al., Fractional quantum anomalous Hall effect in multilayer graphene, Nature 626, 759 (2024) | full_text | confirmed |
| C-007 | Z. Lu et al., Extended quantum anomalous Hall states in graphene/hBN moiré superlattices, Nature 637, 1090 (2025) | full_text | confirmed |
| C-008 | E. Andrei et al., Observation of a magnetically induced Wigner solid, Phys. Rev. Lett. 60, 2765 (1988) | abstract | confirmed |
| C-010 | V. Goldman et al., Evidence for two-dimentional quantum Wigner crystal, Phys. Rev. Lett. 65, 2189 (1990) | abstract | confirmed |
| C-011 | S. Chen et al., Competing fractional quantum Hall and electron solid phases in graphene, Phys. Rev. Lett. 122, 026802 (2019) | abstract | confirmed |
| C-012 | J. P. Eisenstein et al., Insulating and fractional quantum Hall states in the first excited Landau level, Phys. Rev. Lett. 88, 076801 (2002) | abstract | confirmed |
| C-013 | W. Li et al., Observation of reentrant phases induced by short-range disorder in the lowest Landau level, Phys. Rev. Lett. 105, 076803 (2010) | abstract | confirmed |
| C-009 | Y.-C. Tsui et al., Direct observation of a magnetic-field-induced Wigner crystal, Nature 628, 287 (2024) | abstract | confirmed |
| C-015 | S. Munyan et al., Evidence of zero-field Wigner solids in ultrathin films of cadmium arsenide, Phys. Rev. X 14, 041037 (2024) | full_text | confirmed |
| C-016 | A. Kapitulnik, S. A. Kivelson, B. Spivak, Colloquium: Anomalous metals: Failed superconductors, Rev. Mod. Phys. 91, 011002 (2019) | full_text | corrected |
| C-017 | P. Qin et al., Stripe Order in the Metallic and Superconducting Phases of Rhombohedral Hexalayer Graphene, arXiv:2504.05129 (2025) | abstract | confirmed |

## Appendix C: Limits of this review

- Values from figures are pixel or colour-scale readings of the preprint PDF; fan-line fits apply to the drawn dashes, not to the underlying data.
- Raw data are not public and were not requested.
- Several sources were read as arXiv versions; some only in the passages relevant here or as abstracts.
- [54] was not looked up; [46]-[49], [51] and most background references were not opened.
- No search was made for later work testing these claims beyond the sources named.
