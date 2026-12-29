# Review of "Short-Range Correlated Disorder Revealed by X-ray Diffuse Scattering in Magnetoplumbite Gallate Single Crystals"

| | |
|---|---|
| Paper | arXiv:2612.26927v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper maps diffuse X-ray scattering from (Mg,Zr):SrGa12O19 and models it with correlated c-axis displacements. The measurement is clear: broad halos, stronger at h−k = 3n for odd l, nearly uniform for even l, unchanged between 115 and 300 K. The argument that the trigonal-bipyramidal Ga alone cannot produce the h−k modulation is correct. The main conclusion that unit cells carry no net dipole does not follow and conflicts with the paper's own tables: if every cell were antipolar on both modelled sites, the even-l halos at h−k = 3n would be exactly zero, but data and simulation show them. The necessity of 2d/4f distortions, the choice of Ga4 and the quoted 13 Å correlation length also need to be narrowed or corrected.

**In plain language.** The crystal has small, locally organized irregularities, and the X-ray pictures showing them look sound. The paper's explanation of which atoms move is one possibility, not the only one shown. Its statement that these irregularities have no electric polarity is not supported. The size of the organized patches is smaller or differently defined than stated.

## 2. What the paper establishes

- A three-dimensional reciprocal-space map with broad halos around reflections (A-01, B-01), with stronger halos at h−k = 3n at L = 15 and near uniformity at L = 14 (B-02, B-03).
- The halos are not mainly thermal (B-04, B-05). Sharp intensity is seen at an extinct position (B-06), which a finite simulation does not produce (D-02).
- The symmetry algebra is right: c displacements on the 2b/4e site give no h,k dependence (C-02, C-03); antipolar 4f changes give a 4:1 contrast at odd l (C-08), and the data do not fix whether inversion survives (C-09).
- Ga2 combined with 2d or 4f displacements can reproduce the odd-l pattern qualitatively (D-10, D-04); a width-tuned simulation matches the measured width (D-01).
- Mg/Zr substitution and displacements are both plausible contributors (E-06). Earlier reports of split bipyramidal Ga are consistent with the abstracts read (A-02, A-03).

## 3. Main problems

### 3.1 Critical

#### I-1: Zero net polarity does not follow, and even-l data require polar Ga2 changes in the paper's model (D-09, E-01, C-07, C-10, E-02)

*Calculation from the paper's Tables I and A1.* At even l, |ΔF|² is zero for antipolar 2b changes at every (h,k), and zero for antipolar 4f (and 2d) changes at h−k = 3n. A crystal whose cells are all antipolar on Ga2 and Ga4 therefore has no diffuse intensity at, for example, (2,−1,14). Fig. 2c shows a halo there, and so does the paper's simulation in Fig. 4c. That simulation must include Ga2 states with both pseudospins equal, which move both bipyramidal Ga the same way (0.33 Å each). Those cells have a net dipole, larger than anything Ga4 (0.046 Å) contributes.

The inference used only the odd-l h−k ratio, which constrains orbits with x, y ≠ 0 and says nothing about Ga2. Weaker intensity at l = 14 than at 15 does not test polarity (C-10). A search over all subsets of the 16 combined Ga2/Ga4 states found uniform even-l intensity with odd-l contrast only when polar Ga2 states are present. A possible reply, that Mg/Zr disorder or other modes supply the even-l intensity, would need a different model from the one shown, and would still leave Ga2 polarity unmeasured. The paper’s p. 8 sentence, that the pattern “is consistent with displacements of 4f sites with no net polarization”, is correct for the odd-l contrast (C-08) but is about one sublattice, not the unit cell.

What stands: the 2d/4f site pairs change mainly antipolarly (C-07), and the P63/mmc average has no macroscopic polarization (E-02). "Each unit cell carries no net dipole" and "displacements that cancel the net polarity … show quantitative agreement" do not.

**To resolve:** state the Ga2 states simulated; fit their fractions to odd- and even-l halos together.

### 3.2 Major

#### I-2: Which atoms move is less constrained than stated (C-04, C-05, D-05, D-07)

6h and 12k orbits are dismissed as "unlikely" without calculation. The 12k Ga has x ≈ 1/6, where its phases depend on h−k mod 3; on their own, symmetry-averaged c-displacement patterns give odd-l 3n contrast up to 4.4 (12k Ga) and 3.5 (6h O). Combined with Ga2 in one restricted coupling, a 12k Ga pattern with near-uniform even l reached only 1.2 to 1.6, so no fit with these orbits is shown here either. They are neither excluded nor shown to fit: "2d and 4f … are necessary" is not established, while "2d/4f can produce the pattern" is. The preference for Ga4 rests on Fig. S1 and on nearness. Fig. S1 (no data overlaid) does show that, as run, Ga4 and O2 keep halos at h−k = 3n at L = 14 while Sr and Ga3 lose them, but it does not separate Ga4 from O2, and the dips depend on state choices that are not given. Ga4 is the closest 2d/4f Ga site; on isostructural coordinates Sr (3.36 Å) is closer to Ga2 than Ga4 (3.51 Å) [C-001]. Ga4 is a plausible partner; "most plausible" is not established.

**To resolve:** fit all candidate modes with amplitude limits from the Bragg refinement; use Ga/Zr-edge anomalous scattering for element contrast.

#### I-3: Correlation length (E-03)

The only definition given is the inverse FWHM in r.l.u. (p. 10). 1/0.45 = 2.2 counts (010) spacings of about 5.0 Å, so it is 11 Å, not the 13 Å quoted (E-04). With the usual Lorentzian definition ξ = 1/HWHM (in Å⁻¹) the same width gives 3.6 Å, about 0.6 a. One reflection, one direction, no fit or uncertainty. The robust statement is that correlations are short-ranged.

#### I-4: l dependence does not identify displacive 4f/2d disorder (E-05)

Ga2 displacement alone grows as sin²(2πlδ) (0.34 to 0.94 from l = 7 to 15), and 4f phase factors oscillate with l for displacive and chemical disorder alike. In the paper's own model the Ga2 diffuse weight is roughly 14 to 21 times the Ga4 weight, so Ga4 cannot be the dominant disorder there. Fig. S3 is not corrected or modelled.

## 4. Minor and cosmetic points

- C-06: 2d distortions match the data at odd l only; say so.
- D-06: "closest" holds among 2d/4f Ga sites, not among all neighbours.
- D-08: the Ga4 amplitude has no stated procedure or uncertainty, and Ga2 states and their coupling to Ga4 are not given. In a reconstruction by this review (not the authors' code) that reproduces 2.56 at (2,−1,15)/(2,−2,15), the ratio is 1.04, 1.66, 2.56, 3.82 and 7.7 for Ga4 Δz = 0 to 0.005, and 0.41 if the Ga4 sign is reversed.
- E-04: 13 Å should be about 11 Å (hexagonal metric).
- A-04: ref. [20]'s Mg/Zr site assignment could not be checked.
- B-07: algebraic correlations are a hypothesis; rule out multiple scattering and harmonics (ψ scan, energy change). The K = −1 spike also differs between 115 and 300 K.
- C-01, E-07: the method is general; its exclusions depend on occupied sites and coordinates.
- D-03, D-11: give the Ga2/Ga4 state table and the reflections behind the 2.6; simulated L = 14 halos appear to alternate in height, as they do in this review's reconstruction.
- Not separately registered: ref. [15] is listed but never cited; refs. [13], [14] have no venue; the abstract's "one-third of the reciprocal lattice points satisfying h−k = 3n" should read "at the one-third of points that satisfy".

## 6. References

[8], [16], [18], [19] support their use (abstracts for [8], [18], [19]). [33] supports only in part (a different system). [9], [17] could be confirmed only as records, and [20], [34] did not settle the specific statement from their abstracts. [19] describes local polarization from this Ga, which the paper's no-dipole conclusion does not discuss.

## 7. Methods

Sound: full 3D mapping, two temperatures with a lattice-constant check, clear orbit algebra, averaged simulations with windowing. Gaps: intensity corrections and background not described; no quantitative fit; state set and code not given; one FWHM with no fit; no data or code statement.

## 8. What would settle the open questions

Smallest set for the Critical finding: (1) the list of simulated Ga2/Ga4 states; (2) a joint odd- and even-l fit of state fractions, giving the polar fraction with uncertainty.

Further: fit including 6h, 12k, in-plane modes and Mg/Zr substitution; anomalous-scattering contrast; line-shape fits for the correlation length; ψ/energy scans of the extinct reflections.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: halos around Bragg peaks | established |
| B-02: odd-l h−k modulation | established |
| B-03: even-l uniformity | established |
| C-03: bipyramidal displacements insufficient | established |
| C-05: 2d and 4f necessary | established in part |
| D-09: polarity-cancelling model agrees | contradicted |
| D-10: 2d/4f models reproduce the pattern | established |
| D-07: most plausibly Ga4 | established in part |
| E-01: no net dipole per cell | contradicted |
| E-02: no polar bias on films | established in part |
| E-03: correlation length 2.2 cells | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Measured volume | 1 | Supported |  | High |
| A-02 | Mg/Zr doping enables large crystals | 1 | Supported |  | Medium |
| A-03 | Earlier reports of split trigonal-bipyramidal Ga | 1 | Supported |  | Medium |
| A-04 | Rhode et al. place Mg and Zr on 4f | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Halos around Bragg peaks | 1 | Supported |  | High |
| B-02 | Odd-l modulation by h−k | 2 | Supported |  | Medium |
| B-03 | Even-l uniformity | 1 | Supported |  | Medium |
| B-04 | Not thermal diffuse scattering | 1 | Supported |  | High |
| B-05 | Peak shift matches thermal expansion | 1 | Supported |  | Medium |
| B-06 | Sharp peak at a forbidden position | 1 | Supported |  | High |
| B-07 | Algebraic correlations as origin | 3 | Unsupported | Minor | Medium |
| C-01 | Analysis is structure-agnostic | 1 | Partially Supported | Minor | High |
| C-02 | No h,k dependence from 2b displacements | 1 | Supported |  | High |
| C-03 | Trigonal-bipyramidal displacements insufficient | 2 | Supported |  | High |
| C-04 | 6h and 12k discounted | 2 | Unsupported | Major | Medium |
| C-05 | 2d and 4f distortions necessary | 2 | Partially Supported | Major | Medium |
| C-06 | 2d distortions consistent with data | 2 | Partially Supported | Minor | High |
| C-07 | Antipolar motifs dominate | 2 | Partially Supported | Major | High |
| C-08 | 4f antipolar contrast of four | 1 | Supported |  | High |
| C-09 | Data do not fix inversion | 1 | Supported |  | High |
| C-10 | Weaker l = 14 intensity as evidence | 2 | Unsupported | Major | High |
| D-01 | Simulated width matches | 1 | Supported |  | Medium |
| D-02 | Forbidden peak is finite size | 1 | Supported |  | High |
| D-03 | Simulated ratio 2.6 | 2 | Partially Supported | Minor | Medium |
| D-04 | Interference lowers the ratio | 1 | Supported |  | High |
| D-05 | Ga4 best matches L = 14 | 2 | Partially Supported | Major | Medium |
| D-06 | Ga4 is closest to Ga2 | 1 | Partially Supported | Minor | Medium |
| D-07 | Ga4 is the most plausible partner | 2 | Partially Supported | Major | Medium |
| D-08 | Ga4 amplitude | 2 | Unsupported | Minor | Medium |
| D-09 | Zero-polarity displacements agree quantitatively | 2 | Contradicted | Critical | High |
| D-10 | Correlated 2d/4f displacements reproduce the pattern | 2 | Supported |  | Medium |
| D-11 | Simulated L = 14 is uniform | 1 | Partially Supported | Minor | Low |
| E-01 | No net dipole per cell | 2 | Contradicted | Critical | Medium |
| E-02 | No polar bias on films | 2 | Partially Supported | Major | Medium |
| E-03 | Correlation length 2.2 cells | 2 | Partially Supported | Major | High |
| E-04 | 13 Å in the basal plane | 2 | Contradicted | Minor | High |
| E-05 | Displacive disorder dominates | 2 | Unsupported | Major | High |
| E-06 | Both mechanisms plausible | 1 | Supported |  | Medium |
| E-07 | Transfers to any structure | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Kumar et al. (arXiv:2410.07885) | full_text | confirmed |
| C-002 | H. Graetsch and W. Gebert (doi:10.1524/zkri.1994.209.4.338) | abstract | confirmed |
| C-003 | Harikrishnan et al. (doi:10.1093/micmic/ozad067.835) | abstract | confirmed |
| C-004 | C. Rhode et al. (doi:10.1515/zkri-2026-0009) | abstract | confirmed |
| C-005 | C. Guguschev et al. (doi:10.1021/acs.cgd.2c00030) | abstract | confirmed |
| C-006 | D. Klimm et al. (doi:10.1007/s10973-021-11050-4) | full_text | confirmed |
| C-007 | D. Mateika and H. Laurien (doi:10.1016/0022-0248(81)90341-9) | metadata | unverified |
| C-008 | Kimura et al. (doi:10.1016/0022-4596(90)90081-8) | metadata | unverified |
| C-009 | M. Münchhalfen et al. (doi:10.1063/5.0252715) | abstract | confirmed |
| C-010 | T. Giamarchi and P. Le Doussal (doi:10.1103/PhysRevB.52.1242) | full_text | confirmed |
| C-011 | Y. E. Li et al. (doi:10.1126/sciadv.aec5221) | full_text | confirmed |
| C-012 | T. R. Welberry and D. J. Goossens (doi:10.1107/S205225251402065X) | abstract | confirmed |

## Appendix C: Limits of this review

- Publisher and database hosts were blocked, so [8], [18]–[20], [34] were read as abstracts only and [9], [17] not at all; [16] and [33] were read as preprints.
- The SGMZ atomic coordinates were not available; distances and calculations use an isostructural aluminate [C-001].
- The raw data and simulation code are not available. Halo heights and widths were read from log-scale figures.
- The reviewer calculation assumes kinematic scattering and c displacements; the Ga2–Ga4 coupling in it is a reconstruction.
- References without identifiers were not checked.
- The test of 12k Ga combined with Ga2 covers one restricted coupling only.
