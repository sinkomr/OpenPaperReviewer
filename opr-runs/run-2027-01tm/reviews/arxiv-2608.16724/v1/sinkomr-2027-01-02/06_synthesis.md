# Review of "Resolving the Magnetic Ground State and Field-Induced Transitions in magnetic Dirac semimetal candidate EuMnSb2"

| | |
|---|---|
| Paper | arXiv:2608.16724v1 |
| Notices on the paper | none found on the arXiv abstract page (one version, no withdrawal) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper studies one Sn-flux EuMnSb2 crystal with spherical neutron polarimetry (SNP), unpolarized diffraction, pulsed-field XMCD and magnetometry, and a mean-field model. The Mn C-type order, the low-field transitions for H ∥ a and c, the Eu XMCD and a new high-field anomaly for H ∥ c are supported. The detailed Eu structure is less secure: several polarization elements miss the calculation, no fit statistics are given, and the text's "essentially the same" as Wilde et al. overstates the agreement below 9 K. The Mn "rigidity" rests on XMCD at one temperature and two field directions. The most important single finding is that the model Hamiltonian as written leaves the canting plane free, so by this review's calculation it neither selects the refined structure nor produces the H ∥ c spin flop the paper attributes to it. No claim was judged Critical: narrower forms of the headline results stand.

**In plain language.** The measurements show that the europium magnets in this crystal are tilted in a complicated pattern and rearrange in modest magnetic fields, while the manganese magnets show no visible net response where they were checked. The exact tilt pattern is not yet pinned down as firmly as the title suggests. The simple theory offered does not, as written, explain all that it is said to explain.

## 2. What the paper establishes

- The crystal is in the semiconducting class (A-03), with χ anomalies near 21 K (B-01).
- Eu order appears below about 21 K, seen in the forbidden (300) reflection, with a large component normal to a (B-04, B-05).
- Mn orders C-type along a (C-01), consistent with all four earlier studies (A-04).
- SNP is a good choice for a strongly absorbing Eu compound (A-05), and the ac-plane canting of about 35 degrees sits between earlier values (C-06).
- Eu moments cant progressively and approach saturation (D-01); no net Mn signal appears at 10 K to 30 T for H ∥ b, c (D-02), with an off-resonance reference.
- Transitions occur near 1.5 T (H ∥ a) and 0.5-0.7 T (H ∥ c) (E-01, E-02, E-03); saturation is near 19 T (E-05); a dM/dH anomaly Hc2 exists for H ∥ c (E-06), reasonably suggested to be a reorientation (E-07).
- The model's AFM exchange J1 sets the saturation scale (F-04); its limits along b are stated (F-08); the DM symmetry statement holds (F-10).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The Eu structure and angles are not yet demonstrated (C-04, C-05, C-09)

Measured and calculated elements in Fig. 5 differ at (200) (xz +0.06 against −0.30, zx +0.04 against +0.32) and (220) (zz −0.01 against +0.37), with error bars of about 0.05-0.07. Terms that symmetry sets to zero read about 0.1 ((020) xy, (010) yz), which indicates systematics but does not cover differences of 0.3-0.4. No χ², Eu moment, magnetic space group, domain or twin fraction, angle uncertainty or rival model is given, and the 2 K data behind Fig. 6 are not shown. For a pure magnetic (H00) peak, 2:1 twinning limits |P_zz| to 1/3 if both twins have the same structure; (300) reads 0.39 ± 0.03, a mild (about 2σ) tension that a stated twin fraction would settle.

![Measured polarization elements against calculation at (200) and (220)](figures/fig5_200_220.png)

*What to look at: black points against grey bars at (200) xz, zx and (220) xx, zz. From Fig. 5 of Y.-F. Chiu et al., arXiv:2608.16724v1, CC BY 4.0; cropped to two panels.*

**Would resolve it:** a refinement table with correlations, and Wilde, Gong and Soh structures fitted to the same data.

#### I-2: Mn inertness is shown only for part of the claimed range (D-03, D-04)

XMCD was taken at 10 K (above T_Eu2) for H ∥ b and c. The H ∥ a transition at 1.5 T was not probed, and at 10 K the H ∥ c transition has moved to about 2.8 T (Fig. 9b). No Mn detection limit is given. What stands: no net Mn moment at 10 K for H ∥ b, c. **Would resolve it:** normalized Mn XMCD or in-field diffraction, H ∥ a and c, below 9 K.

#### I-3: The stated Hamiltonian does not fix the canting plane or give the H ∥ c spin flop (F-02, F-06)

Calculation: in Eq. (2) the exchange is isotropic, and Eq. (3) gives σ_i and τ_i the same definition, so the two staggered fields are one field along (h_a, h_b, 0) with alternating sign. At zero applied field all spins can be rotated about it at no energy cost, including rotating the c components into the ab plane. Any small H ∥ c therefore picks the best orientation at once: minimization gives a constant M/H = 0.388 µB/T at 0.05-1 T. The same code reproduces the paper's H ∥ a curve, and its H ∥ b curve. The paper's own Fig. 11 shows the sign of it: its H ∥ c curve starts at about 0.74 of the plateau, where the ground state gives 1.00 and a higher-energy branch that keeps the c component along the field gives 0.73; the a and b curves start where the ground state does. That the authors' solver followed that branch is an inference, since their code was not available. Assumptions: S = 7/2, g = 2, two neighbours per bond type (none stated in the paper); the degeneracy does not depend on them. The best reply found, a different sign pattern for τ, lifts the degeneracy but gives no b canting and a flop near 0.05 T. **Would resolve it:** the code, or the missing anisotropy term.

#### I-4: Exchange values lack inputs, uncertainties and one justification (F-01, F-03)

S, g, neighbour counts and fit procedure are unstated. In this review's reading of the model the canting θ from the net field h follows cos θ = |h|/(2 J2 z2 S²), so J2 anywhere in 0.0015-0.0025 meV (the rounding range of its single figure) moves the ac angle from 0 to about 48 degrees. Single-ion anisotropy is dismissed as cancelled by symmetry without derivation; Eu occupies a mirror site where anisotropy is allowed, and it is a natural candidate for the term missing in I-3.

## 4. Minor and cosmetic points

- A-01: twin ratio asserted, data not shown. A-02: neither measurement shown tests for isolated Sn inclusions (χ was measured at 1000 Oe).
- B-02: "upturn in a and c" against Fig. 2b (c is flat) and the caption (upturn in b). B-03: the rise of χ_b below T_N is not discussed.
- C-02: Mn 4.2 µB has no uncertainty and differs from Wilde's 3.0(2). C-03: domain fraction not quoted. C-07: Wilde's b-c angle is about 59 degrees in the paper's definition, not 50.
- C-08: "essentially the same" as Wilde et al. holds for the kind of structure, not the direction below 9 K. Wilde's best 5 K fit has Eu components 2.4, 4.3, 2.6 µB along a, b, c [C-001], about 40 degrees from the direction here (b smallest). The paper states the smaller b, and Wilde's fit with a and c held at 12 K values is nearly as good.
- E-08: in-field χ(T) not shown; zero-field T_N reads 21.5 K (b) and 20.1 K (c). E-09: no test of isothermality. Fig. 9b plots an Hc2 point at T ≈ 0.
- E-04: the H ∥ b "spin flop" (pulsed-field dM/dH maximum near 0.5 T) conflicts with the statement that the 2 K H ∥ b curve shows no transition, with the model and with the conclusion, which lists only a and c. With 2:1 twinning a third of the signal comes from crystal with c along the field; this explanation is a hypothesis, and subtracting the scaled H ∥ c response would test it.
- E-05: saturation 7.4-7.6 µB/f.u. exceeds 7 µB, without comment.
- F-09: the proposed origin of Hc2 rests on the H ∥ a step in Fig. 11, where dM/dH falls to zero: that is essentially saturation (M = 6.84 of 7 µB at 17.6 T), for a field direction with no high-field data, while the measured Hc2 (16.4 T) lies below Hsat (18.5 T) for H ∥ c. The caption puts the step at 15.5 T, the curve near 17.5 T. The conclusion already says the model does not account for Hc2.
- F-05: "coupling between magnetism and electronic topology" is not studied. F-07: the model's low-field slope along a is about a third of the measured one. G-01: the generalization to AMnX2 is untested.
- Refs [1]/[5] and [3]/[7] are duplicates. "Hesuler" for Heusler.

## 6. References

Wilde et al. (preprint, full text) supports the ac angle and the two-phase history, the "same structure" statement only in part, and not the Mn moment. Soh (preprint; the published article carries a 2021 correction that was not opened), Zhang and Sun (preprints) support their use. Gong and Yi were read only as abstracts; Yi's does not contain the 2% composition figure.

## 7. Methods

Sound: one crystal for all techniques; an absorption-immune neutron ratio method; off-resonance XMCD references; empty-coil subtraction and MPMS calibration of pulsed data; stated model failures. Gaps: SNP fit reporting, no twin correction of pulsed data, no XMCD sensitivity limit, undefined critical-field criteria, unstated model inputs, no data or code statement.

## 8. What would settle the open questions

1. Release the model code and starting states, or state the extra term (I-3). Cheapest and most decisive.
2. Publish the SNP refinement table, twin and domain fractions, and rival-model χ² (I-1; C-08).
3. Twin-decompose the pulsed data (E-04).
4. Mn XMCD or in-field diffraction along a and c below 9 K with a limit per Mn (I-2).
5. High-field magnetization along a, and in-field diffraction near Hc2 (F-09).

No finding is Critical, so no minimal set for Critical findings applies.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: Mn C-type along a | established |
| C-04: zero-field structures determined | established in part |
| C-09: determination conclusive | established in part |
| D-04: sub-2 T transitions Eu only | established in part |
| E-01: H ∥ a transition at 1.5 T | established |
| E-02: H ∥ c spin flop | established |
| E-06: anomaly near saturation | established |
| F-02: staggered fields give canted state | established in part |
| F-03: model allows exchange estimate | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Twin ratio | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | No Sn inclusions | 1 | Unsupported | Minor | Medium |
| A-03 | Semiconducting class | 1 | Supported | none | High |
| A-04 | Prior neutron studies | 1 | Supported | none | High |
| A-05 | SNP and absorption | 1 | Supported | none | High |
| B-01 | Susceptibility anomalies | 1 | Supported | none | High |
| B-02 | Low-temperature upturns | 1 | Partially Supported | Minor | High |
| B-03 | Eu spins in ac plane | 1 | Partially Supported | Minor | Medium |
| B-04 | (300) is Eu AFM order | 1 | Supported | none | High |
| B-05 | Large bc component | 1 | Supported | none | High |
| C-01 | Mn C-type along a | 1 | Supported | none | High |
| C-02 | Mn moment value | 1 | Partially Supported | Minor | High |
| C-03 | Domain imbalance | 1 | Partially Supported | Minor | Medium |
| C-04 | Zero-field Eu structure | 2 | Partially Supported | Major | Medium |
| C-05 | Canting angles | 2 | Partially Supported | Major | Medium |
| C-06 | ac angle versus literature | 1 | Supported | none | High |
| C-07 | bc angle versus Wilde | 1 | Partially Supported | Minor | High |
| C-08 | Same structure as Wilde | 2 | Partially Supported | Minor | Medium |
| C-09 | Conclusive determination | 2 | Partially Supported | Major | Medium |
| D-01 | Eu XMCD | 1 | Supported | none | High |
| D-02 | Mn XMCD null | 1 | Supported | none | High |
| D-03 | Mn rigid at all T and H | 2 | Partially Supported | Major | High |
| D-04 | Sub-2 T transitions are Eu only | 2 | Partially Supported | Major | High |
| E-01 | H∥a spin flop | 1 | Supported | none | High |
| E-02 | H∥c spin flop | 1 | Supported | none | High |
| E-03 | H∥b has no transition | 1 | Supported | none | Medium |
| E-04 | Hc1 for H∥b is a spin flop | 2 | Unsupported | Minor | Medium |
| E-05 | Saturation near 19 T | 1 | Supported | none | High |
| E-06 | Hc2 anomaly | 2 | Supported | none | Medium |
| E-07 | Hc2 as reorientation | 2 | Supported | none | Medium |
| E-08 | Phase boundary T_N(H) | 1 | Cannot Evaluate | Minor | High |
| E-09 | Isothermal pulsed data | 1 | Unsupported | Minor | Low |
| F-01 | Anisotropy cancels by symmetry | 2 | Unsupported | Major | Medium |
| F-02 | Staggered fields give canted state | 2 | Partially Supported | Major | High |
| F-03 | Parameters and exchange estimate | 2 | Partially Supported | Major | Medium |
| F-04 | J1 dominates | 1 | Supported | none | Medium |
| F-05 | Interactions and topology | 3 | Unsupported | Minor | High |
| F-06 | H∥c spin flop in model | 2 | Contradicted | Major | High |
| F-07 | H∥a in model | 1 | Partially Supported | Minor | High |
| F-08 | H∥b discrepancy | 1 | Supported | none | High |
| F-09 | Hc2 from pair alignment | 2 | Unsupported | Minor | High |
| F-10 | DM interaction allowed | 1 | Supported | none | Medium |
| G-01 | Framework for AMnX2 | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wilde et al. 2022, arXiv:2204.00761v2 | full_text | confirmed |
| C-002 | Soh et al. 2019, arXiv:1907.05913v2 | full_text | confirmed |
| C-003 | Gong et al. 2020 | abstract | confirmed |
| C-004 | Zhang et al. 2022, arXiv:2010.10405v1 | full_text | confirmed |
| C-005 | Sun et al. 2021, arXiv:2104.09127v1 | full_text | confirmed |
| C-006 | Yi et al. 2017 | abstract | confirmed |

## Appendix C: Limits of this review

- Published versions of Wilde, Soh, Zhang and Sun were not opened (preprints read); Gong and Yi as abstracts only (APS refused the fetch). The corrections on refs [11] and [17] were not read. Ref [18] was not opened and supports no finding.
- The model check is this review's own T = 0 minimization with assumed S, g, neighbour counts and bond assignment, not the authors' code. It was repeated independently in Phase 7.
- Values read from figures carry reading uncertainties; SNP numbers were not available as a table.
- The Sn critical field mentioned under A-02 is from memory and unverified; the verdict does not rest on it.
- The XMCD canting estimate under D-03 assumes an exchange scale not given in the paper.
