# Review of "Anomalous metallic states at magnetic interfaces in an antiferromagnetic topological insulator candidate DyPtBi with ferroquadrupolar order"

| | |
|---|---|
| Paper | arXiv:2608.22260v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code (cloud session) 2.1.358 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial.

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that DyPtBi undergoes a coupled transition near 3.2 K with a large resistivity jump and a softening of the shear modulus C44, that 30 MPa of uniaxial stress raises the transition temperature and the low-temperature resistivity, and that stress along [111] depopulates one magnetic domain type seen by neutrons. It concludes that magnetic domain walls carry metallic, topological states. The measured effects hold up; the conclusion about walls does not yet follow from them. The single most important reason: no measurement follows the walls, and the bulk has not been excluded. In particular, after the stress is released the transition temperature stays raised along with the resistivity (Fig. 5a inset), so the persistence of the resistivity cannot show that the bulk is back to its starting state.

**In plain language.** Squeezing this crystal makes it conduct a little less at very low temperature. The authors say this is because squeezing removes internal boundaries that conduct electricity. The squeeze also changes the crystal itself, and some of that change stays after letting go, so the boundaries are one possible explanation among several that were not tested.

## 2. What the paper establishes

- A sharp, hysteretic, roughly fivefold resistivity increase at the transition (A-01), a first-order heat-capacity anomaly (A-06), a lattice anomaly at TN (A-07) and a Curie-Weiss response consistent with Dy3+ (A-05).
- Strong softening of C44 with little change in (C11-C12)/2 (B-01, B-03): Gamma-5 quadrupole-strain coupling is involved.
- A crystal-field level scheme of two Gamma-8 quartets about 71 K apart. This review recomputed it and the calculated magnetization curves from the stated parameters and they agree with Fig. 3 (B-07).
- Under 30 MPa, resistivity below TN is about 7 % ([111]) and 15 % ([1-10]) higher while unchanged above TN (D-01). The agreement above TN is a useful internal control.
- Under [111] stress, the q parallel to the stress is strongly suppressed relative to another q (C-01, in part).
- "Candidate" antiferromagnetic topological insulator is a fair label (E-01).

## 3. Main problems

### 3.1 Critical

#### I-1: Conducting wall states are not shown (D-04, E-02, D-02, D-03, D-06)

*Established from the paper.* Resistivity below TN depends on stress (Fig. 5a). No wall is imaged, counted or probed, and no measurement tests topology.

The paper's arguments against a bulk origin do not hold as shown. (a) The paper argues a bulk effect should follow TN; but the two TN differ by only about 0.06 K and two stress directions of different symmetry need not give bulk changes ordered by TN. (b) It argues that the resistivity persists after release. In the same inset the jump stays near 3.26 K, against 3.08 K before loading and 3.38 K under load (values read, +/- 0.04 K). The paper attributes this to 25 kPa residual stress, 1/1200 of the load. A bulk quantity, TN, is therefore also not restored. Irreversible strain, damage or a persisting mounting constraint would explain both. (c) The paper also says that zero-field resistivity is larger after a field has been applied, with the bulk unchanged. Those data are only in the supplement, and field-induced changes of magnetic structure and lattice (C-001, preprint) could leave a bulk history effect.

The result that the [1-10] state is more resistive although it is said to keep more domain types runs against the model and is absorbed by assuming wall-type-dependent channels.

*Alternatives not excluded (hypotheses).* Bulk piezoresistance in the ordered phase; repopulation of domains whose bulk resistivity is anisotropic, as in detwinned crystals of another material (C-004); residual damage; surface conduction, for which photoemission found metallic surface bands in DyPtBi (C-003). A limit on one of these: with the paper's own trigonal domain assignment, a single bulk anisotropy tensor alone would move the [111] and [1-10] resistivities in opposite directions from the unstressed average, so that version does not explain both. q-dependent and lower-symmetry terms are not constrained.

*What would falsify the wall hypothesis.* Local conductance mapping below TN showing no enhancement at walls, or a crystal removed from the cell after loading whose TN returns while the resistivity does not follow the wall density.

### 3.2 Major

#### I-2: The domain configuration is assumed, not measured (B-10, C-02, C-03, C-06)

Neutrons probe q1 and one other q family, under [111] stress only. The abstract ties this to a 14 % resistivity rise, but 14 % belongs to [1-10] stress; the neutron-characterised direction gives 7 %. Moment (m) domains are not measured. The paper's magnetization is a check: if only one moment direction survived, the susceptibility below TN should change relative to the four-direction average (mean cos^2 from 1/3 to 1 for field along [111]), yet all curves read 0.035 muB at 2.1 K. This assumes the field is along the stress axis (not stated) and that parallel and perpendicular susceptibilities differ. The assumed <111> moment also conflicts with the cited refinement, whose preprint says the zero-field spins are in an ab plane (C-001; published version not opened).

#### I-3: The wall conductivity numbers inherit the assumption (D-07, D-08, D-09)

*Recomputation.* 1/34.7 - 1/39.8 mOhm cm = 3.7 S/cm; 3.6/0.01 = 360 S/cm. The arithmetic is right. The 3.6 S/cm is a sample-averaged difference between two states; it is a lower limit on wall conduction only if all of it is wall conduction. Comparing it with 0.77 S/cm for Nd2Ir2O7 compares two averages that scale with unmeasured wall densities (the 0.77 value was not verified). The 1 % volume fraction was not found in the preprint of the cited review (C-009, unverified).

#### I-4: Gap and quadrupolar order go beyond the data (A-03, B-06)

The rise of rho is a strong reconstruction, but no gap is measured: below TN, rho changes only from about 31 to 35 mOhm cm between 2.8 and 2.0 K. Ultrasound shows quadrupole coupling; that ferroquadrupolar order drives the transition is not shown (this review estimates the quadrupole-only instability of the fit at about 2.4 K, below TN; mean-field, using Table II).

#### I-5: The magnetic-field control is not in the material supplied (D-05)

The abstract says the walls are controllable by field; the main text states that resistivity is larger after a field is applied, but the data are only in a supplementary note that is not on arXiv. It cannot be judged. Field-induced first-order changes of magnetic structure reported for DyPtBi (C-001) are another possible source of history effects.

## 4. Minor and cosmetic points

- A-02: the jump is called distinct among RPtBi; the cited abstract reports sharp increases at ordering in lighter members (C-002).
- A-04: rho still rises about 10 % from 2.8 to 2.0 K; "saturated" is not shown.
- B-02: softening from Fig. 3(a) is about 7.4 % from the maximum; 6 % needs an unstated reference.
- B-04: g' is 1.50e-2 K in Fig. 3(a) and 2.15e-2 K in Table II; only the latter reproduces the curve. Operator normalisation is unstated.
- B-05: a positive g' shows ferro-type coupling, not concomitance.
- B-09: TN rises almost as much under [1-10] stress as under [111], so it does not identify a [111] distortion.
- B-08: extrapolation of saturation moments is only in the supplement.
- C-01: "completely" lacks a zero-stress reference; a difference feature near h = 2.52 is not discussed.
- C-04: TN shift differs between probes (about 0.1-0.3 K); neutrons alone show no shift.
- C-05: a TN shift does not exclude anisotropy-driven domain selection.
- E-03: the AFTI state is stated as realised, after a "subsequent" ordering, though one transition is seen and no gap or invariant is shown; the sentence should be conditional.
- E-04: "promising route" names no testable topological property.

## 6. References

Ref. [43] supports the q vector; its preprint does not match the paper's description of the moment direction, and it already reports a resistivity jump and structural distortion, with much smaller resistivity (about 0.3-0.7 mOhm cm). Ref. [15] (abstract) runs against the statement it is cited for. Refs. [6] and [58] support their use. Refs. [55], [52], [46], [36] support narrower statements. The 0.77 S/cm value (refs. [54, 55]) and the 1 % fraction (ref. [60]) could not be confirmed. Not cited: photoemission on DyPtBi (C-003) and detwinned-crystal anisotropy (C-004).

## 7. Methods

Ultrasound data are dense and the crystal-field analysis largely reproduces. The neutron difference method shows a strong q1/q2 imbalance but lacks a same-crystal zero-stress scan. The stress transport has a good above-TN control but one crystal, one stress value, no verified return to zero stress and one current direction. Ordered-state structure is inferred. No uncertainties on TN, rho, fit parameters or sigma_DW; no data statement; supplement absent.

## 8. What would settle the open questions

The first two form the smallest set for the Critical issue.

1. Spatially resolved conductance (microwave impedance or conductive probe) on a multidomain crystal below TN.
2. Several stress values and current directions, then removal from the cell and remeasurement of TN and rho.
3. Neutron domain populations (all q, moment directions) at zero stress and under both axes, on the transport crystal or an equivalent.
4. Refinement and lattice measurement below TN.
5. Hall effect and a spectroscopic gap measurement.
6. Posting the supplement, including field-dependence data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: hysteretic resistivity jump | established |
| A-03: bulk gap from quadrupolar distortion | established in part |
| B-01: C44 softening | established |
| B-06: vital role of ferroquadrupolar order | established in part |
| C-02: stress aligns the domain state | established in part |
| C-03: 14 % from alignment, walls eliminated | established in part |
| D-01: stress raises rho below TN only | established |
| D-04: metallic states at magnetic interfaces | not established |
| D-05: field control | not established (cannot be evaluated) |
| E-01: AFTI candidate | established |
| E-02: topological states entangled with multipoles | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Resistivity jump with hysteresis | 1 | Supported | none | High |
| A-02 | Jump said to be unique in RPtBi | 2 | Contradicted | Minor | Medium |
| A-03 | Bulk charge gap from quadrupole-driven distortion | 2 | Partially Supported | Major | Medium |
| A-04 | Low-temperature saturation | 1 | Partially Supported | Minor | High |
| A-05 | Curie-Weiss parameters | 1 | Supported | none | High |
| A-06 | First-order transition | 1 | Supported | none | High |
| A-07 | Magnetic and structural transition | 1 | Supported | none | Medium |
| B-01 | C44 softens towards TN | 1 | Supported | none | High |
| B-02 | Size of the softening | 1 | Partially Supported | Minor | High |
| B-03 | Gamma-3 mode barely softens | 1 | Supported | none | High |
| B-04 | Crystal-field fit to the elastic constants | 1 | Partially Supported | Minor | Medium |
| B-05 | Positive quadrupole coupling and concomitance | 2 | Partially Supported | Minor | Medium |
| B-06 | Vital role of ferroquadrupolar order | 2 | Partially Supported | Major | Medium |
| B-07 | Crystal-field level scheme | 1 | Supported | none | High |
| B-08 | Saturation moments agree with calculation | 1 | Cannot Evaluate | Minor | High |
| B-09 | Distortion axis inferred from stress | 2 | Unsupported | Minor | High |
| B-10 | Moment direction and the earlier refinement | 2 | Unsupported | Major | Medium |
| C-01 | q1 domain suppressed | 2 | Partially Supported | Minor | Medium |
| C-02 | Stress aligns the domain state | 2 | Partially Supported | Major | High |
| C-03 | 14 % enhancement attributed to the neutron-observed alignment | 3 | Partially Supported | Major | High |
| C-04 | Size of the TN shift | 1 | Partially Supported | Minor | High |
| C-05 | TN shift excludes anisotropy mechanism | 2 | Unsupported | Minor | Medium |
| C-06 | Surviving domains under [111] stress | 2 | Unsupported | Major | Medium |
| D-01 | Resistivity rises under stress below TN only | 2 | Supported | none | High |
| D-02 | Bulk origin excluded by ordering of TN | 2 | Unsupported | Major | High |
| D-03 | Bulk origin excluded by persistence after release | 2 | Unsupported | Major | High |
| D-04 | Conducting states at magnetic interfaces | 3 | Unsupported | Critical | Medium |
| D-05 | Magnetic-field control of the resistivity | 3 | Cannot Evaluate | Major | High |
| D-06 | Wall-type-dependent channels | 3 | Unsupported | Major | High |
| D-07 | Lower limit on wall conductivity | 3 | Partially Supported | Major | High |
| D-08 | Comparison with Nd2Ir2O7 | 3 | Unsupported | Major | Medium |
| D-09 | Conduction not from local destruction of order | 3 | Unsupported | Major | Medium |
| E-01 | AFTI candidate | 2 | Supported | none | Medium |
| E-02 | Topological states entangled with multipoles | 3 | Unsupported | Critical | High |
| E-03 | Gap and AFTI state realised in sequence | 3 | Unsupported | Minor | High |
| E-04 | Route to in situ control | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H. Zhang, doi:10.1103/PhysRevB.102.094424 | full_text | confirmed |
| C-002 | P. C. Canfield et al., doi:10.1063/1.350141 | abstract | confirmed |
| C-003 | C. Liu et al., doi:10.1103/PhysRevB.83.205133 | full_text | confirmed |
| C-004 | J.-H. Chu et al., doi:10.1126/science.1190482 | abstract | confirmed |
| C-005 | R. S. K. Mong, doi:10.1103/PhysRevB.81.245209 | full_text | confirmed |
| C-006 | E. Y. Ma et al., doi:10.1126/science.aac8289 | abstract | confirmed |
| C-007 | K. Ueda et al., doi:10.1103/PhysRevB.89.075127 | abstract | confirmed |
| C-008 | K. Ueda et al., doi:10.1103/PhysRevLett.115.056402 | full_text | confirmed |
| C-009 | V. Baltz et al., doi:10.1103/RevModPhys.90.015005 | full_text | unverified |
| C-010 | L. Klein et al., doi:10.1103/PhysRevLett.84.6090 | full_text | confirmed |
| C-011 | Z. Liu et al., arXiv:2509.19582 | full_text | confirmed |
| C-012 | I. Ishii et al., doi:10.7566/JPSJ.87.013602 | abstract | corrected |

## Appendix C: Limits of this review

- The supplementary material was not available: field dependence of resistivity, extrapolated saturation moments and q1 analysis were not checked.
- Refs. [43], [55], [6], [46], [52], [60] were read as preprints; the B-10 finding rests on the preprint of [43].
- Refs. [15], [54], [58], [36] and the Chu et al. source were read as abstracts only.
- Plot values were read from rendered figures; no raw data were available.
- The neutron intensity estimate uses form-factor coefficients recalled from tables, not checked.
- No independent human check.
