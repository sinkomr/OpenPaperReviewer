# Review of "Realization and Investigation of Kagome spin ice state in the frustrated intermetallic compound HoAgGe"

| | |
|---|---|
| Paper | arXiv:2612.12384v1 (a review article) |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reviews HoAgGe as a crystalline kagome spin ice: multistage zero-field ordering, a 3D XY transition, a nonlinear magnetic susceptibility that separates time-reversal partners, plateaus under field, and Hall and nonlinear transport. The core picture of an ice-rule magnet with hysteretic field response is well supported. Several statements go further than, or differ from, the primary studies it summarizes. The most serious is the "topological Hall contribution" (E-09): the residual it rests on assumes a Hall term proportional to the magnetization, which the review's own Section 3.3 shows does not hold, and needs non-coplanar spins that are not demonstrated.

**In plain language.** The material does behave like a "spin ice" in which tiny magnets follow a local rule. Some finer conclusions, especially about one kind of electrical signal and the exact type of phase transition, are less secure than the text says. A few statements about the underlying studies do not match what those studies wrote.

## 2. What the paper establishes

- HoAgGe orders with a three-sublattice pattern obeying the kagome ice rule, with diffuse ice correlations above T2 (A-01, B-06, B-07, B-09), and a partial order with zero net sublattice sum at 10 K (B-08).
- Susceptibility and specific heat anomalies, entropy approaching Rln17 and the level scheme as fitted (B-01, B-02, B-03, B-05).
- The lower anomaly is a crossover in the model (C-06).
- Zero net magnetization with hysteretic, field-selectable response below about T2, so time reversal is broken (D-01, D-03, D-04).
- Fractional plateaus with ice-rule structures for the major ones (E-01, E-02, E-03); a second-harmonic transverse signal at 1.8 and 3 K (E-10); a large anomalous Hall conductivity for H//a (E-05).
- Transport hysteresis on the 1/3 and 2/3 plateaus without magnetization hysteresis there, with a symmetry argument for how two states can differ (F-02, F-04, F-05).
- Background and comparison statements that stand (A-02, A-04, F-09, F-12, E-08).

## 3. Main problems

### 3.1 Critical

#### I-1: The topological Hall interpretation (E-09)

The term is what remains after subtracting R0 H + Rs M. Fig. 9b shows the anomalous Hall resistivity (H//b) changing non-monotonically while M rises plateau by plateau, so proportionality to M is not safe. The structures in Section 3.1 are in-plane Ising spins, for which the scalar spin chirality vanishes. The cited Hall study [C-004] attributes the residual to non-coplanar structures, citing earlier neutron work; the neutron study reports spins reversed with negligible rotation from their local axes [C-001]. The degeneracy preprint reports out-of-plane components ordering near 2.5 K and says the usual subtraction is not directly applicable to this compound [C-002]. So a chiral contribution at 2 K is possible but not shown, and the residual persists to 11 K. The hump itself is observed (E-08). Resolution: show non-coplanar order in the field range of the hump, or call it an unexplained Hall residual.

### 3.2 Major

#### I-2: The 3D XY assignment is narrower than stated (C-04, C-05)

The experimental exponent 0.342(5) holds for a window very close to T2. The source gives 0.321(3) for 9 to 11.6 K [C-003], which an earlier study read as 3D Ising [C-001]; the review reports neither. The collapse is not shown and uses fixed exponents. Established: a quasi-2D model consistent with 3D XY, and data compatible with it near T2.

#### I-3: Simulation against experiment (C-03)

The agreement is qualitative: T2 is near 17.8 K against 11.6 K, and the entropy differs by more than a factor of 2. Fig. 5e's specific-heat axis appears to be in units of k_B per spin although labelled J/mol/K.

#### I-4: Origin of the anomalous Hall conductivity (E-07)

The band calculation cited is for a ferromagnetic state [C-004], not the measured field-induced states, and agrees with experiment only qualitatively.

#### I-5: Scope of the hysteresis statements (F-01, F-07)

The abstract says magnetization shows no hysteresis; it does at low field (Fig. 6c-e), and the contrast holds on the 1/3 and 2/3 plateaus. For the 2/3 plateau the source preprint finds one state unless an out-of-plane order is assumed [C-002].

#### I-6: Distortion's role in the ordering pathway (F-10)

No comparison with and without distortion isolates it; the source stresses three-dimensionality [C-003]. The difference in sequence from the two standard 2D routes stands.

## 4. Minor and cosmetic points

- C-01: the cited 2D study leaves the nature of its two transitions open [C-001]; two BKT transitions are a J1-J2 model result [C-013].
- D-02: symmetry gives chi_bbb = -chi_aab = -chi_aba = -chi_baa [C-003]. A field along a gives a magnetization along b, so "single nonvanishing component" and "exclusively" are wrong as written; the H//b conclusions stand.
- E-06: "surpassing the known AFM systems" rests on five plotted compounds; Section 4 says only "comparable".
- E-11: the cited transport study finds the nonlinear signal nearly zero from 7 to 11.6 K and disputes earlier phase assignments [C-005]; the review does not report this.
- F-03: diffraction is compatible with both plateau states and cannot separate them; "resolves" overstates this.
- F-06 (Cannot Evaluate): the cooling-history account comes with no data here. The published degeneracy article has a figure on field-sweep protocols that could not be inspected [C-002].
- A-03: the J1-J2 partial order is the older proposal; the next paragraph gives BKT, and a 2024 study ties such order to third-neighbour couplings [C-011].
- A-05: artificial ice "cannot reach the thermodynamic limit" is stronger than the reasons given.
- B-04: the induced moment along x is 6.5 against 8.1 Bohr magnetons along z at 6 T.
- F-11: Fig. 3d is a calculation and does not show ordered transverse moments.
- C-02: the interlayer coupling cannot be bracketed from distances alone.
- D-05: the increasing-field magnetostriction branch is constructed by antisymmetrization.
- E-04: the Dirac-to-Weyl splitting is only sketched.
- F-08: the Ce3MgBi5 chirality switch is a hypothesis in its source [C-006].
- E-05 (Supported) comes with a flag: from Fig. 9 (H//b) the anomalous conductivity estimate is 180 to 260 per ohm per cm, against 1110 quoted for H//a; geometries differ.
- Fig. 8 caption calls panel (b) resistivity; the axis is conductivity.
- Table 1 lists only 1/3 and 2/3 plateaus, and its note puts artificial ice at room temperature while the row cites a signal below about 50 K.
- Citation ranges [85-92] and [88-98] include works unrelated to the sentences; [43] has garbled author names and article number.
- The arXiv listing abstract lacks two sentences present in the PDF.

## 6. References

[37], [38], [39], [43], [41] and [100] support their use in part, as above. [101], [46] and [49] support their use. [20] could not be settled from its abstract. [27] supports the J1-J2 transition result. Sources [38], [39] and [100] were read as arXiv versions, which may differ from the published ones; for [38] the version read is the initial submission and the published title differs.

## 7. Methods

Sound: the neutron determination of the ice-rule ground state, size-dependence test of the two specific-heat features, and the zero-field magnetometry. Gaps: refinement non-uniqueness not conveyed; critical analysis without window scan; model-experiment comparison without common units; Hall decomposition under-specified; no data availability statement.

## 8. What would settle the open questions

Smallest set for the Critical finding: (1) polarized neutron refinement for out-of-plane or non-coplanar order in the hump's field range, or a Hall decomposition not assuming AHE proportional to M.

Further: (2) order-parameter exponent versus fit window, with the collapse shown; (3) transverse magnetization with H//a; (4) second-harmonic transport at 7 to 11.6 K after domain selection; (5) sweeps after zero-field and high-field cooling at several rates; (6) common-unit overlay of simulation and data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: faithful kagome spin ice | established |
| B-07: ice-rule ground state | established |
| B-08: zero-sum partial order | established |
| B-09: ice correlations above T2 | established |
| C-04: 3D XY class | established in part |
| C-05: exponent beta | established in part |
| C-06: T1 is a crossover | established |
| D-01: partners selected by nonlinear susceptibility | established |
| D-04: TRS broken at zero field | established |
| E-05: large anomalous Hall conductivity | established |
| E-09: topological Hall contribution | not established |
| E-10: second-harmonic signal | established |
| F-01: transport hysteresis without magnetization hysteresis | established in part |
| F-02: hysteresis on 1/3 and 2/3 plateaus | established |
| F-07: degeneracy on both plateaus | established in part |
| F-10: new pathway from distortion and coupling | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Faithful kagome spin ice | 2 | Supported | none | Medium |
| A-02 | Nearest-neighbour ice entropy | 1 | Supported | none | High |
| A-03 | J1-J2 partial-order route | 1 | Partially Supported | Minor | Medium |
| A-04 | J1-JDD charge-ordering route | 1 | Supported | none | Medium |
| A-05 | Limits of artificial spin ice | 1 | Partially Supported | Minor | Medium |
| B-01 | Susceptibility anomalies | 1 | Supported | none | High |
| B-02 | Entropy and CEF Schottky peak | 1 | Supported | none | High |
| B-03 | CEF level scheme | 2 | Supported | none | Medium |
| B-04 | Ising character of the low levels | 2 | Partially Supported | Minor | High |
| B-05 | Spin-phonon coupling | 1 | Supported | none | Medium |
| B-06 | Propagation vector and space group | 2 | Supported | none | High |
| B-07 | Ground state | 2 | Supported | none | High |
| B-08 | Partial order with zero sum | 2 | Supported | none | Medium |
| B-09 | Ice correlations above T2 | 2 | Supported | none | Medium |
| C-01 | 2D model with two BKT transitions | 2 | Contradicted | Minor | High |
| C-02 | Size of the interlayer coupling | 2 | Unsupported | Minor | Medium |
| C-03 | Simulation agrees with experiment | 2 | Partially Supported | Major | High |
| C-04 | T2 is in the 3D XY class | 3 | Partially Supported | Major | Medium |
| C-05 | Measured exponent beta | 2 | Partially Supported | Major | High |
| C-06 | T1 is a crossover | 2 | Supported | none | Medium |
| D-01 | Partners selected by nonlinear susceptibility | 3 | Supported | none | Medium |
| D-02 | Single tensor component, b only | 2 | Contradicted | Minor | High |
| D-03 | Ice-rule origin | 2 | Supported | none | Medium |
| D-04 | Zero-field TRS breaking | 2 | Supported | none | High |
| D-05 | Magnetostriction hysteresis | 2 | Partially Supported | Minor | High |
| E-01 | Plateau sequence | 2 | Supported | none | High |
| E-02 | Origin of the plateaus | 2 | Supported | none | Medium |
| E-03 | Field-induced structures | 2 | Supported | none | Medium |
| E-04 | Distortion splits Dirac cone | 2 | Unsupported | Minor | Medium |
| E-05 | Large anomalous Hall conductivity | 2 | Supported | none | Medium |
| E-06 | Intrinsic AHC beats known antiferromagnets | 3 | Unsupported | Minor | Medium |
| E-07 | Weyl points cause the AHC | 2 | Partially Supported | Major | Medium |
| E-08 | Hall hump observed | 2 | Supported | none | Medium |
| E-09 | Hump is a topological Hall effect | 3 | Unsupported | Critical | High |
| E-10 | Nonlinear transverse signal | 2 | Supported | none | Medium |
| E-11 | Symmetry accounts for both nonlinear effects | 2 | Partially Supported | Minor | Medium |
| F-01 | Transport hysteresis, none in magnetization | 2 | Partially Supported | Major | High |
| F-02 | Plateau hysteresis and degenerate states | 2 | Supported | none | High |
| F-03 | Two states from refinement | 2 | Partially Supported | Minor | Medium |
| F-04 | Symmetry-distinct, classically degenerate | 2 | Supported | none | Medium |
| F-05 | Time-reversal-like operation and Berry curvature | 3 | Supported | none | Medium |
| F-06 | Cooling-history explanation | 2 | Cannot Evaluate | Minor | Medium |
| F-07 | Degeneracy on both plateaus | 3 | Partially Supported | Major | Medium |
| F-08 | Ce3MgBi5 interpretation | 2 | Partially Supported | Minor | High |
| F-09 | Ce3MgBi5 ground state | 1 | Supported | none | High |
| F-10 | Pathway from distortion and coupling | 2 | Partially Supported | Major | Medium |
| F-11 | Moments not strictly Ising | 2 | Unsupported | Minor | High |
| F-12 | Information application | 2 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhao et al., Realization of the kagome spin ice state in a frustrated intermetallic compound, Science 367, 1218 (2020) (arXiv:2003.06483) | full_text | confirmed |
| C-002 | Zhao, Tokiwa, Chen, Gegenwart, Time-reversal-like degeneracies distinguished by the anomalous Hall effect in a metallic kagome ice compound, arXiv (2023) (arXiv:2311.14626); published as "Discrete degeneracies ...", Nature Physics (2024) | full_text (preprint) | confirmed |
| C-003 | Zhao et al., 3D XY Universality and Nonlinear magnetic susceptibility in a kagome ice compound, arXiv (2025), published in Phys. Rev. X 16, 021043 (2026) (arXiv:2505.22544) | full_text | confirmed |
| C-004 | Roychowdhury et al., Enhancement of the anomalous Hall effect by distorting the Kagome lattice in an antiferromagnetic material, PNAS 121, e2401970121 (2024) (doi:10.1073/pnas.2401970121) | full_text | confirmed |
| C-005 | Miyamoto et al., Nonlinear Transverse Conductivity in Antiferroic Types of Magnetic Toroidal Metal, Phys. Rev. Lett. 135, 076502 (2025) (doi:10.1103/gfl2-bsjk) | abstract | confirmed |
| C-006 | Wang et al., The distinction of time-reversal-like degeneracy by electronic transport in a new compound Ce3MgBi5, arXiv (2026), published in Phys. Rev. Research 8, 033195 (arXiv:2602.14711) | full_text | confirmed |
| C-007 | Han et al., Fractional magnetization plateaus and non-trivial magnetic ground state in Kagome antiferromagnet Ce3MgBi5, OSTI manuscript (url:https://www.osti.gov/pages/servlets/purl/17315654) | full_text | confirmed |
| C-008 | Wu et al., Lattice dynamics and spin-phonon coupling in the kagome spin ice HoAgGe, Phys. Rev. B 111, 125116 (2025) (arXiv:2502.15528) | abstract | confirmed |
| C-009 | Li et al., Complex magnetic phase diagram of the metallic kagome ice HoAgGe, Phys. Rev. B 112, 224426 (2025) (doi:10.1103/3dps-z6x7) | abstract | confirmed |
| C-010 | Campostrini, Hasenbusch, Pelissetto, Vicari, Theoretical estimates of the critical exponents of the superfluid transition in He4, Phys. Rev. B 74, 144506 (2006) (arXiv:cond-mat/0605083) | abstract | confirmed |
| C-011 | Andrade and Vojta, Partial magnetic order in kagome spin ice, Phys. Rev. B 109, L241102 (2024) (arXiv:2310.02803) | abstract | confirmed |
| C-012 | Wills, Ballou, Lacroix, Kagome spin ice, Phys. Rev. B 66, 144407 (2002) (arXiv:cond-mat/0208303) | abstract | confirmed |
| C-013 | Su, Hu, Cheng, Ma, BKT phase transitions in a kagome spin ice, Phys. Rev. B 108, 134422 (2023) (doi:10.1103/PhysRevB.108.134422) | abstract | confirmed |

## Appendix C: Limits of this review

- Read as preprints or manuscripts only: [37], [38], [39], [100] (arXiv) and [101] (OSTI manuscript, venue not confirmed). For [38] the arXiv text is the initial submission; of the published article only the abstract and figure captions were read, and its figures and supplement could not be reached. Findings F-03, F-06 and F-07 could change with them.
- Read as abstracts only: [20], [27], [41], [46], [49], and the records for the critical exponents [C-010] and the 2024 partial-order study [C-011].
- "Citation verification: all" means each source in Appendix B was opened at the access level shown, not that every one was read in full or in its published version.
- No raw data of the primary studies beyond what the texts read contain.
- Most of the 103 references were checked only by an automated record query.
- Values read from figures carry the reading uncertainty of reproduced, rescaled panels.
