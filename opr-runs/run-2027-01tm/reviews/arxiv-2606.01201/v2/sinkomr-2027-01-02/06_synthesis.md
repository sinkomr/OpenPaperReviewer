# Review of "Giant enhancement in spin-to-charge conversion in Bi2Se3/NiFe heterostructure via interface engineering"

| | |
|---|---|
| Paper | arXiv:2606.01201v2 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a 3 nm Ti spacer between sputtered Bi2Se3 and NiFe raises the spin Hall angle about tenfold, from 0.14 to 1.36. The measured damping series for the Ti samples holds, including the 55% rise at 4 nm. The spin Hall angles and the tenfold figure are not established. The measured voltage differs by a factor of only about 1.5. The rest comes from computed spin currents that cannot be right as printed (more than eleven orders of magnitude above the spin-pumping maximum, though a unit slip of about 1000 may explain this), from voltages V_SP nearly twice the peaks shown, and from a very small damping excess for which no uncertainty budget supports the quoted ±0.03 on 1.36. Inputs needed to redo the calculation, and the whole supplement, are missing.

**In plain language.** The authors put a thin titanium layer between two materials to turn magnetic "spin" currents into electric voltage more efficiently. With titanium the voltage is somewhat larger. The claim of a tenfold better efficiency depends on calculations that cannot be checked and in places do not add up.

## 2. What the paper establishes

- Damping of the Ti-series films rises with Bi2Se3 thickness to 4 nm, about 55% above the Ti/NiFe reference, then falls (D-01, D-02, D-03). The broadband 4-17 GHz linewidth data are linear and their slopes reproduce the plotted values.
- Sputtered films on Si are a plausible scalable route (B-09); the as-deposited film shows no diffraction peaks (B-04).
- A 50 nm annealed film shows positive cusp-like magnetoresistance consistent with weak antilocalization (C-01).
- The background statements are sound (A-01 to A-03).
- In narrower form: A12 gives a larger voltage than B12 at 9 GHz (E-05), and Ti changes magnetization and damping in a way consistent with less interface reaction (G-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The spin Hall angles and the tenfold enhancement are not established (F-02, F-03, G-04, F-01, E-04, E-05, E-02)

- **J_s.** Table 1 gives 4.66 × 10⁸ and 1.85 × 10⁹ erg/cm². Spin pumping cannot exceed ħω g↑↓/4π, which from the paper's own damping is about 9 × 10⁻⁴ erg/cm² for A12 even at unit precession angle [C-006]. The most favourable reading is a unit slip: J_s near 5 × 10⁵ A/m² (1000 times below the printed number) would give θ_SH ≈ 1.0-1.5 and 0.14-0.22 through Eqs. 5 and 6 for assumed NiFe and Ti resistivities. Read directly as A/m², θ_SH would be about 10⁻³. The paper does not let a reader decide.
- **V_SP.** 15.32 and 9.75 µV against dips of 8.1 and 5.4 µV in Fig. 3d. An unhalved difference between the two field polarities could explain this; the fits are in the missing supplement. Both samples are affected alike, so this bears on the absolute values more than on their ratio.
- **Damping excess.** Δα for A12 is 0.40 × 10⁻³. Error bars at 0 and 12 nm are hidden inside the markers, so j_s could be uncertain by up to about 35%; θ_SH is quoted to 2%.
- **Ratio.** With Eqs. 5 and 6, shared resistivities give θ_A/θ_B of about 7 from the paper's V_SP and J_s; 9.7 would need unreported differences between the stacks, and the quoted errors (ratio 6.7-17) cover both. The measured voltage ratio is only about 1.5. The rest comes from B12's large damping, part of which may be interface loss (the paper itself reports FeSex and magnetic impurities there) rather than spin current reaching Bi2Se3. So no several-fold figure survives as a narrower claim.
- **Artefacts.** Rectification and NiFe self-induced voltages can be symmetric and are not excluded by controls [C-013, C-014].

Resolution: all inputs (resistivities, h_rf, g↑↓, j_s, λ_sd, V_SP fits), A0/B0 voltages, several thicknesses and replicates, and an independent torque measurement.

#### I-2: Surface-state claims go beyond the measurements (D-05, G-02, B-06, C-02, D-04, E-03)

No measurement probes surface states in any spin-pumping heterostructure. The damping excess almost vanishes at 12 and 16 nm, although the surface next to the spacer is still there. Sheet conductance falls from about 11 mS at 8 nm to 3.6 mS at 16 nm, which two decoupled conducting surfaces do not give. The voltage does not follow the paper's own Eq. 5 with thickness (predicted V16/V8 about 0.3-0.45 for assumed metal resistivities; observed 1.0). Weak antilocalization on one 50 nm film shows coherent spin-orbit-coupled channels but not that they are surface states. The 4 nm damping peak lies in the range where hybridization occurs [C-005], which is all that ties it to hybridization.

Resolution: magnetotransport and transport on the actual films, a surface-sensitive probe of capped films, and a measurement that separates surface from bulk absorption.

### 3.2 Major

#### I-3: The interdiffusion explanation is untested (G-01, B-08)

No interface was imaged or profiled. Higher magnetization and lower damping with Ti fit less reaction, and NiFe is known to react with Bi2Se3 [C-009]. Yet the 9 GHz resonance fields of A12 and B12 (975 and 957 Oe) imply similar effective magnetization (about 9 kG), whereas B12's VSM value is 6.7 kG. Large anisotropy could reconcile them but is not reported.

#### I-4: Structural indexing (B-01)

Two reflections of one family must give one lattice constant. With (00015) near 47.6°, (0006) belongs at 18.6° (Cu Kα); the strong A12 peak is at 19.65°.

## 4. Minor and cosmetic points

- The c-axis is described as in-plane; an out-of-plane (000n) scan means out-of-plane (B-02).
- B12's magnetization is 26% lower than A12's, not 35% (B-07).
- The text says series B peaks at 8 nm "the same as" series A, which peaks at 4 nm (D-06).
- Eq. 1 diverges at zero field; Eq. 2 has a sign error (C-03). Eq. 3 omits α (D-01).
- Figure 1 caption swaps (c) and (d). The text cites "Eq. (11) and Eq. (12)" for Eqs. 5 and 6.
- Ref. 41 is Science Advances, not "Science (1979)".
- Se:Bi is 1.72, not "almost 3:2" (B-05).
- Mellnik's 2.0-3.5 are lower-bound spin-torque ratios (F-05).
- The comparison with "sputtered" films cites two studies of MBE films, on Al2O3 [C-002] and on InP [C-003]; it should be corrected or removed (F-06).
- The weak-localization explanation for series B cites work on other systems [C-004, C-007, C-008], with no series B transport (G-03).
- Crystallinity comparison, dead-layer shift, two-interface loss, Xue analogy and polarity reversal are untested or unseen (B-03, D-07, F-04, D-08, E-01).

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

Refs 29 and 37 support their use (29 from the abstract). Refs 3, 14 and 28 support part of it. Refs 13, 16 and 17 do not support the sentences they are attached to. Refs 39 and 42 could not be judged from abstracts. Other references were not opened.

## 7. Methods

Broadband FMR with a spacer-matched reference is the strongest part. Gaps: XRD indexing, unexplained resistivity, misprinted equations, voltage analysis without shown controls, missing inputs for θ_SH, missing supplement (topics 1-6 of 05_methods.md).

## 8. What would settle the open questions

1. Release S1-S6, all Eq. 5/6 inputs, the J_s formula and raw voltage data. **(minimal set for I-1)**
2. A0/B0 voltages, power and angle dependence, reversed field. **(minimal set for I-1)**
3. θ_SH at several thicknesses with replicates, plus ST-FMR. **(minimal set for I-1)**
4. Surface-sensitive or gate-dependent measurement on the capped films. **(minimal set for I-2)**
5. TEM-EDS or XPS depth profiles of A12 and B12.
6. Indexed XRD with wavelength and fitted positions.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-03: 55% damping enhancement at 4 nm | established |
| D-04: consistent with hybridization | established in part |
| D-05: surface-state-mediated scattering above 4 nm | not established |
| C-02: surface conduction channel | established in part |
| F-02: θ_SH 1.36 and 0.14 | not established |
| F-03: tenfold enhancement with Ti | not established |
| G-01: Ti inhibits interdiffusion | established in part |
| G-02: surface states protected | not established |
| G-04: effective interface engineering | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | TI platform | 1 | Supported | none | Medium |
| A-02 | Bi2Se3 gap and Dirac cone | 1 | Supported | none | Medium |
| A-03 | Interface dependence | 1 | Supported | none | Medium |
| B-01 | XRD indexing | 2 | Unsupported | Major | Medium |
| B-02 | c-axis orientation | 1 | Contradicted | Minor | High |
| B-03 | Spacer and crystallinity | 2 | Partially Supported | Minor | Medium |
| B-04 | As-deposited film | 1 | Supported | none | Medium |
| B-05 | Composition | 1 | Partially Supported | Minor | High |
| B-06 | Resistivity and surface states | 2 | Unsupported | Major | High |
| B-07 | Ms deficit | 1 | Contradicted | Minor | High |
| B-08 | Cause of Ms deficit | 2 | Unsupported | Major | Medium |
| B-09 | Sputtered route | 1 | Supported | none | Medium |
| C-01 | Positive MR | 1 | Supported | none | High |
| C-02 | Surface channel from WAL | 2 | Partially Supported | Major | High |
| C-03 | WAL equations | 1 | Contradicted | Minor | High |
| D-01 | Linewidth fits | 1 | Supported | none | High |
| D-02 | Spin injection through Ti | 2 | Supported | none | Medium |
| D-03 | 55% at 4 nm | 2 | Supported | none | High |
| D-04 | Hybridization reading | 2 | Partially Supported | Major | Medium |
| D-05 | Surface-state dominance | 2 | Unsupported | Critical | High |
| D-06 | Series B peak | 1 | Contradicted | Minor | High |
| D-07 | Dead-layer explanation | 2 | Unsupported | Minor | Medium |
| D-08 | Xue analogy | 1 | Cannot Evaluate | Minor | Low |
| E-01 | Polarity reversal | 1 | Cannot Evaluate | Minor | High |
| E-02 | Lineshape separation | 2 | Partially Supported | Major | Medium |
| E-03 | Voltage vs thickness | 2 | Unsupported | Major | Medium |
| E-04 | V_SP values | 2 | Cannot Evaluate | Major | High |
| E-05 | Larger voltage as evidence | 2 | Partially Supported | Major | High |
| F-01 | Tabulated spin currents | 2 | Contradicted | Major | High |
| F-02 | Spin Hall angles | 3 | Unsupported | Critical | High |
| F-03 | Tenfold enhancement | 3 | Unsupported | Critical | High |
| F-04 | Two-interface loss | 2 | Unsupported | Minor | Medium |
| F-05 | Mellnik benchmark | 1 | Partially Supported | Minor | High |
| F-06 | Sputtered benchmark | 2 | Contradicted | Minor | High |
| G-01 | Ti blocks interdiffusion | 2 | Partially Supported | Major | Medium |
| G-02 | Surface states protected | 2 | Unsupported | Critical | High |
| G-03 | Weak localization in series B | 2 | Unsupported | Minor | High |
| G-04 | Interface engineering | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Mellnik et al., Spin-transfer torque generated by a topological insulator, Nature 511, 449 (2014) | full_text | confirmed |
| C-002 | Deorani et al., Observation of inverse spin Hall effect in bismuth selenide, Phys. Rev. B 90, 094403 (2014) | full_text | confirmed |
| C-003 | Jamali et al., Giant spin pumping and inverse spin Hall effect in the presence of surface and bulk spin-orbit coupling of topological insulator Bi2Se3, Nano Lett. 15, 7126 (2015) | full_text | confirmed |
| C-004 | He et al., Impurity effect on weak antilocalization in the topological insulator Bi2Te3, Phys. Rev. Lett. 106, 166805 (2011) | full_text | confirmed |
| C-005 | Zhang et al., Crossover of three-dimensional topological insulator of Bi2Se3 to the two-dimensional limit, arXiv:0911.3706 (2009) | full_text | confirmed |
| C-006 | Tserkovnyak, Brataas and Bauer, Enhanced Gilbert damping in thin ferromagnetic films, arXiv:cond-mat/0110247 (2001) | full_text | confirmed |
| C-007 | Cha et al., Effects of magnetic doping on weak antilocalization in narrow Bi2Se3 nanoribbons, Nano Lett. (2012) | full_text | confirmed |
| C-008 | Gautam et al., Signature of weak-antilocalization in sputtered topological insulator Bi2Se3 thin films with varying thickness, Sci. Rep. 12, 9770 (2022) | full_text | confirmed |
| C-009 | Walsh et al., Interface chemistry of contact metals and ferromagnets on the topological insulator Bi2Se3, J. Phys. Chem. C 121, 23551 (2017) | abstract | confirmed |
| C-010 | Manoj et al., Spin-orbit torque modulated by interface chemistry in topological BiSb/NiFe bilayers with titanium insertion, ACS Appl. Electron. Mater. 6, 4269 (2024) | abstract | confirmed |
| C-011 | Manoj et al., Thickness dependent spin to charge interconversion efficiency in polycrystalline BiSb layers deposited on Si substrate, J. Appl. Phys. 138, 053903 (2025) | abstract | confirmed |
| C-012 | Xue et al., Synergistic enhancement of Gilbert damping and spin relaxation time in Fe/Bi2Te3 heterostructures, Phys. Rev. B 111, 075104 (2025) | abstract | confirmed |
| C-013 | Tsukahara et al., Self-induced inverse spin Hall effect in permalloy at room temperature, Phys. Rev. B 89, 235317 (2014) | full_text | confirmed |
| C-014 | Harder, Gui and Hu, Electrical detection of magnetization dynamics via spin rectification effects, arXiv:1605.00710 (2016) | full_text | confirmed |
| C-015 | Mosendz et al., Detection and quantification of inverse spin Hall effect from spin pumping in permalloy/normal metal bilayers, arXiv:1009.5089 (2010) | full_text | confirmed |
| C-016 | Tao et al., Self-consistent determination of spin Hall angle and spin diffusion length in Pt and Pd, Sci. Adv. 4, eaat1670 (2018) | abstract | confirmed |

## Appendix C: Limits of this review

- The supplementary material was not available; no publisher version was found.
- Refs 28, 29, 39 and 42 were read only as abstracts. Open copies could not be fetched from cora.ucc.ie or mdr.nims.go.jp (network policy), and Zenodo refused (rate limit).
- Refs 13, 16, 17 and 3 were read as arXiv versions. Ref. 41 was checked by record and abstract only.
- Values read from figures carry the stated reading errors. Estimates of j_s and V(t) assume g = 2.1, γ/2π 2.8-2.95 GHz/kOe and, for V(t), assumed NiFe and Ti resistivities.
- No raw data were available. Background references were not opened.
