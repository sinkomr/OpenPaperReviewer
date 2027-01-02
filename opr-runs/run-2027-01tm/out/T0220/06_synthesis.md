# Review of "Disentangling High Harmonic Generation from Surface and Bulk States of a Topological Insulator"

| | |
|---|---|
| Paper | arXiv:2604.06051, v1 |
| Notices on the paper | none found on the arXiv listing (a journal version, doi:10.1038/s41467-026-74310-7, appeared in a search and was not opened) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures high harmonics (orders 5–11) from Bi2Se3 films in transmission, and uses a terahertz field to probe inversion asymmetry. The central measurements are clear: even-order harmonics are far stronger in a 6 nm film than in a 50 nm film, and the terahertz field produces large differences between opposite crystal orientations at 6 nm and almost none at 50 nm. What is not shown is that the asymmetric signal comes from the topological surface states. Interfaces, trivial surface states, twin domains and the hybridization of the two faces near six quintuple layers are not excluded by any measurement, and no topologically trivial control or film characterization is reported. The same limit applies to the stated influence of shift vector and Berry curvature, which rests on a qualitative model.

**In plain language.** Shining strong infrared light on a thin crystal makes new colours of light. Some of these colours can only appear where the crystal is lopsided, such as at its faces, and the paper shows they grow much stronger in very thin films. It does not show that the special "topological" electrons on those faces are the cause.

## 2. What the paper establishes

- Even-order yield rises steeply below about 10 nm and is about 25 times larger at 6 nm than at 50 nm in the summed data (B-02 gives 25–90 by order). The rise from 11 to 6 nm is not an absorption effect (B-10).
- Odd-order emission at 50 nm is mainly from the volume (B-07).
- Reversing the crystal relative to the terahertz field changes the 6 nm harmonics strongly (H6 to H10) and the 50 nm harmonics hardly at all; the fifth harmonic at 6 nm is an internal null (C-03, C-04). This is a well-designed comparison.
- Polarization selection rules are clean (A-04, C-01, D-01). Along ΓK the perpendicular channel excludes the bulk by symmetry, and the terahertz field suppresses even and creates odd orders there (D-03). This is the most secure surface-or-interface measurement in the paper.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Inversion-broken signal is assigned to topological surface states without a discriminating test (B-06, C-05)

Even orders and orientation contrast show broken inversion symmetry. Any polar source along the field gives the same: substrate or capping interface fields, trivial two-dimensional states, unequal twin domains. The 6 nm film is at the six-quintuple-layer edge below which the surface states gap [C-001], and this was not checked. The paper proposes trivial-film comparisons only as future work (p. 9). The orientation-odd signal also does not give separate bulk and surface fractions. One feature is left open: at −1.5 ps the 6 nm sixth-harmonic yields differ by a factor of about 2.3, as large a contrast as near the field crest, while the plotted terahertz field is about 5% of its peak (Fig. 5b). The sign follows the field and the dependence need not be linear, so this is not a shown inconsistency, but the paper does not discuss it. What would resolve it: the same measurements on trivial (Bi,In)2Se3 films, ARPES on the 6 nm film, and a terahertz amplitude scan.

#### I-2: The impact of shift vector and Berry curvature is not isolated by the experiment (D-05)

Nothing in the experiment varies either quantity; symmetry alone gives the observed behaviour for any source with the same point group. The simulation removes the shift vector (Fig. S5), but for the Berry curvature its own anomalous current is about two orders below the total perpendicular signal at the fourth harmonic and above it at the eighth, where terms cancel (Fig. S6b). A quantitative fit or a sample in which these quantities differ would be needed.

#### I-3: The films of the thickness series are not characterized (A-01)

No structural, twin or carrier-density data are shown. Twin domains cancel second-order surface responses [C-006], and second-harmonic output of Bi2Se3 films has been reported to change about 100-fold between 40 and 10 nm, which its authors attribute to photo-induced electric fields [C-005]. The 6 nm film's three-fold pattern (Fig. S3b) shows net orientation for that film only. The smooth rise from 8 to 6 nm (SI §1) argues against random scatter between films, not against a property that changes systematically with thickness.

#### I-4: Harmonic generation at 6 nm is not "dominated by the surface states" as a whole (B-04)

Even orders are 3% of the 6 nm total (Fig. 4), and the fifth harmonic, which carries about 80–90% of the summed peak heights (Fig. 3), is bulk-dominated by the paper's own analysis (p. 8). The statement holds at most for the sixth to tenth orders, and there for "surface or interface".

#### I-5: Bulk-to-surface scattering is a hypothesis, not a shown mechanism (B-11)

No measurement selects it over interface, twin or hybridization effects. The cited photoemission work finds phonon-assisted transfer at 300 K that peaks somewhat under 1 ps after excitation, and none at 15 K [C-002], while harmonics are emitted within a 60 fs pulse. A pre-pulse delay scan at two thicknesses would test it. The 5 nm coupling length (B-12) depends on it.

## 4. Minor and cosmetic points

- B-02: "nearly two orders of magnitude" is a factor of 25 in Fig. 4, 34–40 along ΓM and about 90 along ΓK.
- B-03: odd and even orders are commensurate from H6 to H9; H5 is about 20 times H6.
- B-08, B-09: causes of saturation and the behaviour beyond 50 nm are not tested.
- B-14: Fig. 4 axis reads "%" but the values are fractions.
- B-15, E-02, E-03, E-04: comparisons with cited values could not be checked.
- C-02, C-06, D-02: contrast and perpendicular emission identify broken symmetry, not its origin or share.
- C-07: the reason given for bulk-dominated H5 is untested.
- C-08, D-04: simulations agree in pattern, not in size, beyond H6 and H7.
- D-08: Eq. (4a) has prefactor 1/4; Eq. (2) gives 1/2. Check which the code uses.
- A-03: the long heating scan is not shown. E-07: source data are not with v1.
- E-01, E-05, E-06: priority, breadth and outlook statements are stronger than what is shown.
- Wording and record slips: SI §4 says "Eq. 7" is propagated where Eqs. (5) are meant; the spectrum formula on p. 13 omits the square on |j·s|; ref. 27 year is 2023 (record) [C-009]; ref. 28 title repeats "Bi2Te3".

## 6. References

Refs 44, 45 and 46 were read as preprints. Ref. 44 supports the six-quintuple-layer crossover. Refs 45 and 46 support that bulk–surface scattering exists, but ref. 46 places the photo-driven transfer on a time scale longer than the laser pulse. Ref. 47 was read as an abstract only. Refs 13, 15, 28 and 39 were not opened. Relevant uncited work: second-harmonic thickness dependence [C-005], twin domains [C-006], earlier surface–bulk separation in Bi2Se3 harmonics [C-007]; a further theory paper [C-008, unverified, record only].

## 7. Methods

Polarization analysis is sound. The two-orientation terahertz design with internal nulls is a strength. Gaps: no film characterization, unstated replication and per-figure intensities, no field-strength dependence or trivial control, a simulation with fixed parameters and unreleased code.

## 8. What would settle the open questions

1. Thickness and terahertz measurements on topologically trivial (Bi,In)2Se3 films. (Resolves I-1.)
2. Twin fraction, carrier density and ARPES for the films used. (I-1, I-3.)
3. Terahertz amplitude dependence of the contrast at two delays. (I-1.)
4. Quantitative simulation against yields per order, varying shift vector, Berry curvature, T2 and Fermi level. (I-2.)
5. Pre-pulse delay scan of even orders at two thicknesses. (I-5.)
6. Order-by-order surface fraction for the 6 nm film. (I-4.)

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: 6 nm film enhances surface-state HHG | established in part |
| B-07: bulk dominates at 50 nm | established |
| C-03: orientation differences at 6 nm, not at 50 nm | established |
| C-05: THz field disentangles bulk and surface | established in part |
| D-03: THz suppresses even and creates odd perpendicular orders | established |
| D-05: impact of shift vector and Berry curvature | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | film quality across the thickness series | 1 | Unsupported | Major | High |
| A-02 | intensity noise 1% | 1 | Supported | none | Medium |
| A-03 | long-lived THz heating | 1 | Unsupported | Minor | Medium |
| A-04 | polarization purity | 1 | Supported | none | High |
| B-01 | total yield ratio | 1 | Supported | none | High |
| B-02 | size of the even-order enhancement | 2 | Partially Supported | Minor | High |
| B-03 | commensurate adjacent orders | 1 | Partially Supported | Minor | High |
| B-04 | HHG "dominated by the surface states" at 6 nm | 2 | Partially Supported | Major | High |
| B-05 | total yield peaks near 20 nm | 1 | Supported | none | High |
| B-06 | surface-state enhancement in the 6 nm film | 2 | Partially Supported | Major | Medium |
| B-07 | bulk dominance at 50 nm | 2 | Supported | none | Medium |
| B-08 | causes of saturation | 1 | Unsupported | Minor | Medium |
| B-09 | no gain beyond 50 nm | 1 | Unsupported | Minor | High |
| B-10 | rise below 10 nm is not absorption | 1 | Supported | none | High |
| B-11 | bulk-to-surface scattering as the mechanism | 2 | Unsupported | Major | Medium |
| B-12 | 5 nm coupling length | 2 | Unsupported | Minor | Medium |
| B-13 | no layer-parity effect | 1 | Supported | none | Medium |
| B-14 | transmission due to interference | 1 | Partially Supported | Cosmetic | High |
| B-15 | even-to-odd ratio above earlier work | 2 | Cannot Evaluate | Minor | Low |
| C-01 | parallel polarization along ΓM | 1 | Supported | none | High |
| C-02 | contrast measures surface strength | 2 | Partially Supported | Minor | High |
| C-03 | orientation differences by thickness | 2 | Supported | none | High |
| C-04 | H5 bulk-dominated | 2 | Supported | none | Medium |
| C-05 | disentangling bulk and surface with THz | 2 | Partially Supported | Major | Medium |
| C-06 | "unambiguous" and valid for all orders | 2 | Partially Supported | Minor | Medium |
| C-07 | reason for bulk-dominated H5 | 1 | Unsupported | Minor | Medium |
| C-08 | simulations reproduce low-order contrasts | 2 | Partially Supported | Minor | High |
| D-01 | ΓK selection rules | 1 | Supported | none | High |
| D-02 | perpendicular modulation is surface only | 2 | Partially Supported | Minor | High |
| D-03 | THz suppresses even, creates odd | 1 | Supported | none | High |
| D-04 | simulation captures modulations accurately | 2 | Partially Supported | Minor | High |
| D-05 | shift vector and Berry curvature revealed | 2 | Partially Supported | Major | Medium |
| D-06 | no even orders without R | 1 | Supported | none | Medium |
| D-07 | anomalous contribution present | 1 | Supported | none | Medium |
| D-08 | transition dipole prefactor | 1 | Contradicted | Minor | High |
| E-01 | novelty against earlier work | 1 | Partially Supported | Minor | Medium |
| E-02 | even orders 2–3 decades weaker before | 1 | Cannot Evaluate | Minor | Low |
| E-03 | absorption lengths | 1 | Cannot Evaluate | Minor | Low |
| E-04 | ZnO shift-vector statement | 1 | Cannot Evaluate | Minor | Low |
| E-05 | broad applicability | 1 | Partially Supported | Minor | Medium |
| E-06 | "opens the door" to the topology debate | 2 | Unsupported | Minor | High |
| E-07 | source data provided | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. Zhang et al., Crossover of the three-dimensional topological insulator Bi2Se3 to the two-dimensional limit, | full_text | confirmed |
| C-002 | Y. H. Wang et al., Measurement of intrinsic Dirac fermion cooling on the surface of the topological insulator  | full_text | corrected |
| C-003 | S. Kim et al., Surface scattering via bulk continuum states in the 3D topological insulator Bi2Se3, Phys. Rev. | full_text | confirmed |
| C-004 | Z. Wang et al., The roles of photo-carrier doping and driving wavelength in high harmonic generation from a se | abstract | confirmed |
| C-005 | Y. D. Glinka et al., Resonance-type thickness dependence of optical second harmonic generation in thin-films o | full_text | corrected |
| C-006 | J. Stensberg et al., Observation of terahertz second harmonic generation from Dirac surface states in the topo | full_text | confirmed |
| C-007 | D. Baykusheva et al., All-optical probe of three-dimensional topological insulators based on high-harmonic gen | full_text | confirmed |
| C-008 | S. Jiang et al., Distinguishing high-harmonic generation from surface and bulk states in topological insulator | metadata | unverified |
| C-009 | O. Neufeld et al., Are there universal signatures of topological phases in high-harmonic generation?, Phys. Rev. X (paper ref. 27) | metadata | unverified |

## Appendix C: Limits of this review

- References 13, 15, 28, 39 and the remaining background references were not opened; no arXiv copy of 13, 15 or 39 was found by web search, and no index lookup was possible for entries without identifiers. Ref. 47: abstract only.
- Refs 44, 45, 46 read as preprints; the erratum to ref. 44 was not opened.
- Values were read from figures; no raw data or code were available.
- The journal version and any material published with it were not opened.
