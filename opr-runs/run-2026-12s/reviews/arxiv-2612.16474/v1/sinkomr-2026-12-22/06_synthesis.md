# Review of "Alloy Engineering of Chiral-Anomaly Transport Signatures into a Group-IV Semiconductor"

| | |
|---|---|
| Paper | arXiv:2612.16474, v1 |
| Notices on the paper | none found (arXiv page; Crossref record of the listed DOI 10.1002/adma.75727, whose publisher page was not reachable) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that about 0.1 at.% carbon in ~300 nm GeSn films produces negative longitudinal magnetoresistance (NLMR) and a planar Hall signal, and reads their field, angle, temperature and composition dependence as the phenomenology of the chiral anomaly. The negative magnetoresistance at in-plane field is shown, is absent in the carbon-free film, and recurs in devices from other laboratories. The chiral-anomaly reading is not supported by the paper's own data. The single most important reason: with the field in the plane but perpendicular to the current, the resistivity of C12 at 9 T also drops below its zero-field value, by 22 µΩ cm against 25 µΩ cm with the field along the current, so most of the effect does not depend on the angle the anomaly is defined by. In addition, the two planar amplitudes are plotted with definitions differing by a factor of two, and several derived panels disagree with the measured traces.

**In plain language.** The films' electrical resistance goes down a little (about 1 %) in a strong magnetic field at low temperature. The paper says this happens for a special quantum reason seen in "topological" materials. That reason predicts the effect mainly when the field points along the current, but here it is nearly as large when the field points sideways within the film. So something is going on, but it has not been shown to be that special effect.

## 2. What the paper establishes

- Film compositions, doping trend and reference behaviour: A-01, A-04, A-05, A-07, A-08; Sn change alone is unlikely to explain the results: A-03. Two Sn methods, two carrier-density methods and a two-channel Hall test are good practice.
- NLMR at B ∥ I at 5 K in C6, C12, C18 and not in C0: B-01, with its loss on tilting out of plane: B-07. The fits follow the data: B-03. l_φ is angle independent: B-08. C0's fitted coefficient is negative at all angles: B-10.
- An even-in-field planar Hall signal: C-01, separated from the ordinary Hall term by periodicity: C-14.
- Quantum-limit transport and current jetting are excluded by estimates that check out: E-01, E-02.

## 3. Main problems

### 3.1 Critical

#### I-1: The chiral-anomaly phenomenology is not what the data show (F-03, C-10, E-06, B-11, B-12, F-05, F-07)

- In-plane angle (Fig. 3(a,f)): for C12 at 9 T, ρ0 = 1784, ρ(0°) = 1759, ρ(90°) = 1762 µΩ cm. About 88 % of the drop is common to both orientations. The statement that the orthogonal channel decreases "considerably more weakly" is contradicted (C-10). In C6, ρ(90°) − ρ0 = −0.46 %, no smaller than the −0.35 % in Fig. 2(a) at B ∥ I (different panels; within Fig. 3(e) it is about half the constructed parallel drop). In the Na3Bi test the paper cites, ρ across B rises while ρ along B falls [C-001].
- Polar angle (Fig. 2(e,f)): tilting out of plane adds orbital MR, so the θ crossover does not isolate E·B. The negative term survives 20 to 45° of tilt, whereas Na3Bi shows a narrow, field-sharpening plume [C-002, C-003] (B-11).
- Because of this, the angle-insensitivity argument against impurity conduction and related mechanisms does not work (E-06), and the field-and-angle conclusion (B-12), the design-route claim (F-05) and the platform claim (F-07) hold only in the narrower sense of "a small negative in-plane MR in carbon-alloyed, more heavily doped films".
- The authors' reply: the paper attributes an orthogonal enhancement to Berry curvature (ref. 8, read as an abstract) and calls it considerably weaker than the parallel one. The measured C12 traces do not show it as weak. SI-4.7 withholds only the assignment to a topological phase.
- Resolution: ρ(B) at φ = 0° and 90° measured directly, width of the angular dependence against field, and the same on a doped carbon-free control.

### 3.2 Major

#### I-2: PHE and AMR amplitudes are defined inconsistently (C-03, D-02, D-04)

Eq. (2) gives ρxy a peak-to-peak of Δρ. In Fig. 3(a,b) the transverse signals are 16 µΩ cm (C12) and 0.34 mΩ cm (C0) peak-to-peak, but Figs. 3(c,d) and 4(b,c) use 8 and 0.17. With one definition the C12 ratio at 5 K is about 5, not 2.7; at 25 K about 2, not 1; unity is reached only above about 100 K, as the nearly circular 250 K orbit in Fig. 4(d) shows. The ratio still falls fastest below about 25 K, but its stated approach to unity at 25 to 40 K, and the common-channel conclusion built on it, do not hold. A ratio of 5 is also outside the equality the anomaly theory requires [C-003]. C-02 and D-03 carry the same factor (Minor).

#### I-3: Derived panels do not match the measured traces (C-11, C-13; D-06, Minor)

- Fig. 3(e,f): ρ(90°) − ρ(0°) equals the plotted PHE amplitude (19 and 8 µΩ cm), not the measured ρxx anisotropy (3 for C12). ρ(0°) is therefore constructed, and "closely follows that of the PHE" is built in.
- Fig. 3(g) puts both C0 channels near 68 mΩ cm at 9 T; Fig. 3(b,d) show 64.7 and 68.2.
- Fig. 4(d,e): the text says ρ0(T) was subtracted; the orbits instead touch zero at an extremum. C12 at 5 K should lie at −25 to −22 µΩ cm, not −3 to 0. This removes from view the isotropic shift of I-1; the shape conclusions drawn from the orbits are unaffected.

#### I-4: Composition dependence and carbon attribution (A-06, B-05, B-09, F-04)

C_W rises 0.08, 0.23, 0.24 T⁻²Ω⁻¹cm⁻¹ (the net negative MR also grows above C6), but σ0 rises too; C_W/σ0 is about 3×10⁻⁴ to 4×10⁻⁴ T⁻² and not monotonic. Hole density changes about tenfold with carbon, and SI-4 assesses the Fermi-level shift only for impurity conduction. Sn differs little up to C12 and is unlikely to be the cause by itself (A-03). Relative to conductivity, the rise of the sign-change angle comes from weaker orbital MR at lower mobility. The carbon-free film also shows AMR and a planar Hall signal of the same sign, though the negative MR itself is absent in C0.

#### I-5: PHE signatures do not discriminate (C-04, C-05, E-07)

Relative PHE amplitude is 0.30 % in C0 and 0.45 to 0.50 % in C6 and C12. Short power-law segments do not identify a mechanism. Carbon films do have much weaker orbital MR (C-04). Orbital magnetoresistance can give the same angular forms, as a study the paper cites concludes for NiTe2 [C-009].

#### I-6: Comparison with established materials (B-06)

Cited coefficients use different definitions; ref. 41's C_W of 0.030 to 0.051 T⁻² [C-004] is about 100 times the relative value here, while the sheet value is of the order of thin WTe2 [C-005]. The NLMR is about 1.5 % at 9 T, against tens of per cent in TaAs and Cd3As2 [C-013, C-014].

#### I-7: Novelty statement omits a prior report (F-01)

Ref. 14, cited only for spin-orbit coupling and coherence, reports negative MR in a GeSn strip only for B ∥ E, read as consistent with the chiral anomaly [C-006, abstract]. Weyl-type signatures in tellurium, a semiconductor outside CMOS practice, are also reported [C-015].

## 4. Minor and cosmetic points

- A-02: Sn content is not monotonic among C0, C6, C12.
- B-02: only NLMR is reproduced in other devices; amplitudes differ severalfold.
- D-06: orbits are not referred to ρ0 as stated (see I-3).
- B-04: the two WAL models disagree on l_φ by a factor of two (Fig. S3(a)).
- C-02, D-03: amplitude factor (see I-2). C-06, C-07: no values or fitted lengths. C-08: ferromagnet comparison unsupported; (Ga,Mn)As has a far larger PHE [C-010].
- C-09: the parallel-channel decrease is real but shared with the orthogonal channel. C-12: priority not checkable.
- D-01: the 25 to 40 K window cannot be read from unlabelled curves. D-05: vertical ellipses are not what the anomaly predicts. D-07: alloy-disorder remark unsupported.
- E-03, E-05: inhomogeneity and magnetic impurities argued, not measured. E-04: L_T is 23 nm, not 16.5 nm. E-08: "exceptionally" has no benchmark.
- F-02: ref. 32 is an optical study per its abstract. F-06: no theory comparison shows current descriptions fail. F-08: ref. 22 concerns ordered digital alloys. F-09: the strained phase needs 41 to 60 % Sn [C-007].
- Also: Table 2 and 3 give different "low-B linear" values; SI text refers to Tables S1/S2; SI-4.1 writes a density in cm²/Vs; the C12 ρxy offset (15 % of ρxx) is called small; a stray "red" precedes a sentence on p. 2.

## 6. References

Refs. 55 and (in part) 6, 15, 22, 35 and 48 support their uses. Ref. 44 is at odds with the angular comparison; ref. 41 does not support the C_W comparison; ref. 14 is used for something its abstract does not report. Refs. 8, 31, 32, 33, 40 and 54 could not settle the point from what was read. The other references were only record-matched.

## 7. Methods

Sound: material growth and multi-method characterization, separation of the ordinary Hall term, two localization models, reproduction of NLMR in other devices, the current-jetting estimate. Gaps: the in-plane angle test is not followed to its conclusion; amplitude definitions; derived panels presented as channels and orbits; no doped control; no uncertainties on C_W or Δρ; data only on request or in an archive without identifier.

## 8. What would settle the open questions

1. (Resolves the Critical finding.) Measured ρ(B) at φ = 0° and 90° and angular widths against field, for C6, C12, C18.
2. (Resolves the Critical finding.) The same on p-type GeSn without carbon, matched in hole density and Sn.
3. Replot Figs. 3(c-g) and 4(b-e) with one amplitude definition, measured channels and ρ0 as origin.
4. C_W/σ0 with uncertainties and a like-for-like table against cited materials.
5. Contact-permutation tests; magnetic-impurity analysis.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: NLMR in CGeSn, not in C0 | established |
| C-01: planar Hall effect | established |
| B-05: C_W rises with carbon | established in part |
| B-12: conductivity-enhanced regime characteristic of the anomaly | established in part (the regime, not its character) |
| F-01: largely unexplored in CMOS semiconductors | established in part |
| F-03: dependences follow chiral-anomaly phenomenology | contradicted |
| F-05: dilute alloying as a route | established in part |
| F-07: CMOS-compatible platform for chiral transport | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sample set | 1 | Supported |  | High |
| A-02 | Carbon raises Sn content | 2 | Partially Supported | Minor | High |
| A-03 | Sn change not the cause | 2 | Supported |  | Medium |
| A-04 | Carrier density rises with carbon | 1 | Supported |  | High |
| A-05 | Insulating reference, weakly T-dependent alloys | 1 | Supported |  | High |
| A-06 | Fermi-level effect weak | 2 | Unsupported | Major | High |
| A-07 | Crystal quality | 1 | Supported |  | Medium |
| A-08 | Single-channel Hall model | 1 | Supported |  | Medium |
| B-01 | Negative longitudinal MR | 2 | Supported |  | High |
| B-02 | Reproduction across devices | 1 | Partially Supported | Minor | High |
| B-03 | Fit quality | 1 | Supported |  | Medium |
| B-04 | Two WAL models agree | 1 | Contradicted | Minor | High |
| B-05 | C_W increases with carbon | 2 | Partially Supported | Major | Medium |
| B-06 | C_W comparable to topological semimetals | 2 | Unsupported | Major | Medium |
| B-07 | Angular crossover | 1 | Supported |  | High |
| B-08 | Coherence length isotropic | 1 | Supported |  | Medium |
| B-09 | Sign-change angle shows role of carbon | 2 | Partially Supported | Major | Medium |
| B-10 | Reference coefficient stays negative | 1 | Supported |  | High |
| B-11 | Angular persistence comparable | 2 | Contradicted | Major | Medium |
| B-12 | Robust conductivity-enhanced regime | 3 | Partially Supported | Major | High |
| C-01 | Planar Hall effect observed | 2 | Supported |  | High |
| C-02 | Reference is AMR dominated by a factor over twenty | 1 | Contradicted | Minor | High |
| C-03 | PHE-to-AMR ratio 1.2 to 2.7 | 2 | Contradicted | Major | High |
| C-04 | Carbon suppresses orbital MR and promotes anomaly anisotropy | 3 | Partially Supported | Major | High |
| C-05 | Characteristic field evolution of PHE | 3 | Partially Supported | Major | Medium |
| C-06 | Longer chiral diffusion length in C6 | 2 | Unsupported | Minor | Medium |
| C-07 | PHE size comparable to topological semimetals | 2 | Unsupported | Minor | Medium |
| C-08 | Magnetic mechanisms ruled out by magnitude | 2 | Unsupported | Minor | Medium |
| C-09 | Parallel channel falls below zero-field value | 2 | Partially Supported | Minor | High |
| C-10 | Orthogonal channel changes considerably more weakly | 3 | Contradicted | Major | High |
| C-11 | Parallel and orthogonal channels extracted | 2 | Contradicted | Major | High |
| C-12 | Both channels enhanced: not reported before | 2 | Cannot Evaluate | Minor | Low |
| C-13 | Reference channels nearly coincide | 1 | Contradicted | Major | High |
| C-14 | Angular fit separates Hall terms | 1 | Supported |  | High |
| D-01 | NLMR vanishes between 25 and 40 K | 2 | Partially Supported | Minor | Medium |
| D-02 | Ratio falls to unity where NLMR vanishes | 2 | Contradicted | Major | High |
| D-03 | Reference ratio well below unity | 1 | Contradicted | Minor | High |
| D-04 | Common origin from coincident suppression | 3 | Unsupported | Major | High |
| D-05 | Orbit shapes evolve toward circles | 1 | Partially Supported | Minor | High |
| D-06 | Zero-field resistivity subtracted | 2 | Contradicted | Minor | High |
| D-07 | High-temperature scattering is alloy disorder | 1 | Unsupported | Minor | Medium |
| E-01 | Quantum limit excluded | 1 | Supported |  | High |
| E-02 | Current jetting excluded | 2 | Supported |  | High |
| E-03 | Inhomogeneity and percolation excluded | 2 | Partially Supported | Minor | Medium |
| E-04 | 2D localization excluded by thickness | 1 | Partially Supported | Cosmetic | High |
| E-05 | Magnetic impurities and Kondo excluded | 1 | Partially Supported | Minor | Medium |
| E-06 | Impurity conduction excluded | 2 | Unsupported | Major | Medium |
| E-07 | PHE/AMR cannot come from jetting or orbital transport | 2 | Contradicted | Major | Medium |
| E-08 | Exceptionally weak orbital MR | 1 | Partially Supported | Minor | Medium |
| F-01 | Signatures essentially unexplored in CMOS semiconductors | 2 | Partially Supported | Major | Medium |
| F-02 | Reference behaviour matches earlier GeSn | 1 | Partially Supported | Minor | Medium |
| F-03 | Dependences follow chiral-anomaly phenomenology | 3 | Contradicted | Critical | High |
| F-04 | Behaviour absent in reference, evolves with carbon | 2 | Partially Supported | Major | High |
| F-05 | Alloy engineering as a route | 3 | Partially Supported | Major | Medium |
| F-06 | Regime beyond theory | 2 | Unsupported | Minor | Medium |
| F-07 | CGeSn as platform | 2 | Partially Supported | Major | Medium |
| F-08 | Short-range order predicted to give topology | 1 | Partially Supported | Minor | High |
| F-09 | Strain does not prevent the topological phase | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Liang et al., ref. 48 | full_text | confirmed |
| C-002 | J. Xiong et al., ref. 44 | full_text | confirmed |
| C-003 | A. A. Burkov et al., ref. 6 | full_text | confirmed |
| C-004 | Y. Y. Lv et al., ref. 41 | full_text | confirmed |
| C-005 | Y. Wang et al., ref. 35 | full_text | confirmed |
| C-006 | K. Shu et al., ref. 14 | abstract | confirmed |
| C-007 | H. S. Lan et al., ref. 15 | full_text | confirmed |
| C-008 | Y. Liang et al., ref. 22 | full_text | confirmed |
| C-009 | Q. Liu et al., ref. 55 | full_text | confirmed |
| C-010 | H. X. Tang et al., ref. not cited by the paper | full_text | confirmed |
| C-011 | A. Marchionni et al., ref. 32 | abstract | confirmed |
| C-012 | D. Ma et al., ref. 8 | abstract | confirmed |
| C-013 | X. Huang et al., ref. 40 | full_text | confirmed |
| C-014 | C. Z. Li et al., ref. 33 | full_text | confirmed |
| C-015 | N. Zhang et al., ref. 36 | abstract | confirmed |
| C-016 | P. Kaul et al., ref. 13 | abstract | confirmed |
| C-017 | A. Bradicich et al., ref. 31 | abstract | confirmed |
| C-018 | H. Nakamura et al., ref. 39 | abstract | confirmed |
| C-019 | O. Concepción et al., ref. 20 | abstract | confirmed |
| C-021 | S. Kokado et al., ref. 54 | abstract | confirmed |
| C-023 | A. V. Andreev et al., ref. 46 | abstract | confirmed |

## Appendix C: Limits of this review

- The published Advanced Materials version was not read.
- Values were read from plots; raw data were not available. The factor-of-two and channel findings rest on those readings, which were cross-checked between panels.
- Several sources were read as abstracts only; ref. 44 through the same group's arXiv article.
- Not every one of the 87 references was checked for content; record matching was by text search.
