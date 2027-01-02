# Review of "Type-I and Type-II Saddle Points and a Topological Flat Band in a Bi-Pyrochlore Superconductor CsBi2"

| | |
|---|---|
| Paper | arXiv:2604.07805, v2 |
| Notices on the paper | none found on the arXiv abstract page (checked 2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplemental material, which the main text relies on repeatedly, was not available.

## 1. Summary

The paper combines DFT, a tight-binding model and ARPES on the pyrochlore superconductor CsBi2 and reports a topological flat band near E_F and a pair of type-I and type-II saddle points joined by a second flat band. The calculated saddle points at L and W and the locally level bands are there, and the ARPES spectra near 3.2 eV follow the calculated trends. Two headline claims do not stand on what is shown. The Z2 values offered as proof that the flat bands are topological are running products over all lower bands, and for the band sets holding two of the named flat segments they come out trivial. The experimental identification of the near-E_F flat band is not visible in Fig. 2f or 2h. The ARPES fits support the type-I and type-II saddle points and the level band joining them at 3.2 eV, with caveats; the mechanism claims hold in a weaker form.

**In plain language.** The authors look for places in a crystal's electron energies where many electrons pile up at the same energy. Calculations show such places, and measurements at deep energies agree roughly with them. The label "topological" is not backed by the table given, and the flat band closest to the energy that matters for superconductivity cannot be seen in the measurements shown. Parts of the supporting material were not available to check.

## 2. What the paper establishes

- The s-orbital pyrochlore model has a flat band without spin-orbit coupling and keeps nearly level segments with it (A-01, A-03).
- DFT for CsBi2 gives Dirac points at X and quadratic contacts at Γ, no globally flat band, a DOS with a small hump below E_F and several sharp peaks, and bands that are level along short paths, including one near 0.12 eV along U-K (A-05, A-06, B-01, B-07).
- The calculated bands have stationary points of mixed curvature at L and W, so type-I and type-II saddle points coexist in the calculation (B-03), and several DOS peaks lie near their energies (B-06).
- Bi-p orbitals dominate the projected DOS (C-09; the text cites Fig. 2c, which carries no orbital information, where Fig. 1f is meant).
- ARPES shows broad Fermi-surface contours (C-01). Near 3.2-3.4 eV, fitted EDC peaks disperse with the calculated sense of curvature about L, the two points lie at nearly the same energy, and the L-W segment is level (D-01, D-04, D-05). These trends support the type-I point at L and the type-II point at W (D-02, D-03), though errors, photon energies and k_z are not given and the W-U shift is marginal. Showing the fitted EDCs for five cuts lets a reader judge these trends directly.
- The parity eigenvalues are listed in full and the arithmetic of Table I is correct.

## 3. Main problems

### 3.1 Critical

#### I-1: The Z2 values do not show that the flat bands are topological (B-09, B-08, B-11)

Table I's "Product of parity" columns are the product over all bands up to each row, so each Z2 entry belongs to a filling, not to a band. The text reads them as single-band properties ("only band 8 is trivial"). Each row's own parities give a nontrivial value for all eight, including band 8. Neither reading is meaningful for most bands, because Fig. 1e shows bands joined at X and Γ, and the Fu-Kane formula needs a gap above the filled bands [C-011]; the X degeneracy is symmetry-enforced [C-002].

Recomputed from Table I for the connected sets seen in Fig. 1e:

| Band set | Flat segment named in the paper | (ν0; ν1ν2ν3) |
|---|---|---|
| 2, 4, 6, 8 | U2-K2, L4-W4 | (0;000) |
| 10, 12 | U10-K10 | (1;000), if gapped from 14 |
| 14, 16 | U16-K16 | (0;000), if gapped from 12 |
| 10, 12, 14, 16 (if 12 and 14 touch) | U10-K10, U16-K16 | (1;000) |

So the table gives a trivial index for the set that holds the L4-W4 bridge of the title and conclusion (iii). The best reply concerns the U-K segments: rows 12 and 16 read (1;000), so if the gap above band 16 is open over the whole zone (not shown), the gap just above U16-K16 is Z2-nontrivial. That is a property of the gap, and it does not rescue the L4-W4 bridge. A Z2 index also does not attach to a momentum segment of a band. The statement that topology and spin-orbit coupling are essential for the singularities rests on this and on SM §6 and has no test of its own. The flat bands may carry some other topological character; SM §5, not seen, is cited for detail.

#### I-2: The near-E_F flat band is not visible in the ARPES data shown (C-06, C-07)

Fig. 2f has five rows of peak markers, the highest at about 0.38 eV. Fig. 2g, which overlays "peak positions of EDCs" on DFT, has a sixth row near 0.07 eV with no counterpart in Fig. 2f. The integrated spectrum (Fig. 2h) shows a Fermi edge, a nearly level stretch to about 0.2 eV and its first maximum at about 0.43 eV; there is no peak at the calculated 0.12 eV, only a shoulder near 0.07 eV. A level background cut by the Fermi function gives such a shoulder and could be fitted as a peak. If the 0.38 eV row is what is meant, it is 0.26 eV from the predicted band. The fits are said to be in SM §9, which could change this finding.

![Fig. 2f-h: ARPES along U-K, DFT with peak markers, and the integrated spectrum](figures/fig2fgh.png)

*What to look at: the top row of circles in (g) has no partner in (f), and (h) has no maximum between E_F and about 0.4 eV. From Fig. 2 of Y. Morita et al., arXiv:2604.07805v2, CC BY 4.0; cropped to panels (f)-(h) and rescaled.*

### 3.2 Major

#### I-3: The link between the U-K segment and the DOS hump is not shown (B-02)

The level segment and a small hump share an energy near 0.12 eV. No momentum-resolved DOS shows that one causes the other, and the same band spans about 0.05-0.5 eV elsewhere.

#### I-4: ARPES agreement along cut 2 is loose and not separated from integrated intensity (C-04)

Measured level features and DFT bands differ by up to about 0.3 eV, and calculated dispersions of about 0.2 eV are largely absent. The paper itself attributes one flat feature, at 1.0 eV, to momentum-integrated intensity; no test shows the others differ.

#### I-5: The cooperative DOS enhancement and its novelty are not demonstrated (D-06, E-01, E-02)

Fig. 3h integrates one cut (L-W), where a level band must give a peak; its 3.2 eV maximum is no taller than others, and the DOS spike sits near 3.0 eV. No decomposition shows that saddle points and the segment add more than a narrow band would. Saddle regions with high DOS and locally flat dispersion were already noted for RbBi2 [C-006].

#### I-6: The p-orbital priority claim is broader than the observation (E-03)

A level Bi-p-derived segment is seen along L-W near 3.2 eV (Fig. 3g). The near-E_F one is not (I-2), and that no p-orbital flat band had been observed in a 3D kagome or pyrochlore network before was not tested beyond one search.

## 4. Minor and cosmetic points

- U and K are not saddle points in the three-dimensional sense: symmetry leaves one velocity component free (a nearest-neighbour model gives |∇E| = 0.50|t|a). They are saddles within a plane, which ref. [62] calls noncritical [C-001], as p. 7 does for U. L and W are unaffected (A-02, B-04).
- The "single logarithmic spike" from degenerate points is not expected: ordinary 3D saddle points give finite cusps and the in-plane logarithm at U and K is quenched [C-001]. The conclusions claim only an enhancement (B-05).
- No test shows that topology is "essential" for the singularities (B-11).
- Fits for Fig. 3 lack errors, resolution, photon energies and k_z (D-01 to D-03).
- "Nearly divergent" DOS in the TB model is not shown; the peaks are finite (A-04).
- DFT and data agree only partly on the Fermi surface (C-02); the k_z assignment (C-03) and the 1.0 eV explanation (C-05) rest on missing SM.
- The flat-band link to strong-coupling superconductivity is unsupported: a band 0.1 eV below E_F is far outside a pairing window of order 10 meV (reviewer's estimate) (C-08).
- SOC sharpening of DOS peaks (B-10) and the extra U-point saddle (D-08) cannot be evaluated.
- The calculated bands in Fig. 3 sit about 0.2 eV deeper at L than in Fig. 1e, with no stated shift (D-07).
- Transfer to other pyrochlores is a model-based expectation (E-04).
- Fig. 2c is cited for p-orbital character and shows none (C-09).
- Reference [29] duplicates [28], with the first authors cut off (reference triage).
- "topologically nontrival" (p. 5) is a typo (B-09).
- Open circles in Fig. 1c,d are not defined in the caption (A-02).

## 6. References

Refs. [57] (Dirac points in RbBi2), [51], [46] and [61] (strong coupling) support their use. [40] and [41] support the type-II definition; their pairing results are for two-dimensional models. [58] gives the parity formula for a gapped filling, not for single touching bands. [62] supports the model figures and noncritical (in-plane saddle) points at U and K, but not 3D saddle points there or a logarithmic spike. [3] could not be read. [61] quotes a flat band near -0.1 eV from the present work, so it is not independent support.

## 7. Methods

Sound: EDCs and fits are shown for the saddle-point cuts; parities are tabulated and the index arithmetic is right; L and W critical points are symmetry-protected. Gaps: no resolution, fit errors or photon energies for Fig. 3; processing of Fig. 2f unstated; no off-cut control for level features; DOS not resolved in momentum; invariants not restricted to gapped sets; no data statement. DFT settings and sample details are in the missing SM.

## 8. What would settle the open questions

The first two would resolve the Critical findings.

1. Z2 (or symmetry indicators) for each isolated band group, with the direct gap shown over the zone, or a Wannier-obstruction argument for the flat bands.
2. Cut-2 EDCs from E_F to 0.3 eV, Fermi-function divided, with fits and errors, and the same on a dispersive control cut.
3. Gradients and Hessians at every marked point, and a momentum-resolved DOS.
4. Resolution, hν, k_z and error bars for Fig. 3, with a two-band fit.
5. The energy shift or settings behind the Fig. 3 calculated overlays.
6. The supplemental material.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: U-K flat segment produces the near-E_F DOS hump | established in part |
| B-03: type-I (L) and type-II (W) saddle points in the calculation | established |
| B-09: the flattened bands are topological | not established |
| C-06: ARPES identifies the near-E_F flat band | not established |
| C-09: flat bands have p-orbital character | established |
| D-02: ARPES confirms the type-I saddle point | established |
| D-03: ARPES supports the type-II saddle point | established |
| D-05: quasi-flat band joins them | established |
| E-01: they cooperatively enhance the DOS | established in part |
| E-02: a new mechanism of DOS enhancement | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | TB flat band without SOC | 1 | Supported | none | High |
| A-02 | SPs at K and U in the TB model | 2 | Partially Supported | Minor | Medium |
| A-03 | SOC gives quasi-flat segments | 1 | Supported | none | Medium |
| A-04 | 'Nearly divergent' DOS | 2 | Unsupported | Minor | Medium |
| A-05 | Dirac points at X, quadratic contacts at Γ | 1 | Supported | none | High |
| A-06 | No ideal flat band; DOS hump and spikes | 1 | Supported | none | High |
| B-01 | Locally flat bands along U-K | 1 | Supported | none | High |
| B-02 | The U-K flat segment produces the near-E_F hump | 2 | Partially Supported | Major | Medium |
| B-03 | Type-I SPs at L and type-II SPs at W (DFT) | 2 | Supported | none | Medium |
| B-04 | SPs at U and K in CsBi2 | 2 | Partially Supported | Minor | Medium |
| B-05 | One logarithmic DOS spike from degenerate SPs | 3 | Contradicted | Minor | Medium |
| B-06 | SP energies match DOS spikes | 1 | Supported | none | Medium |
| B-07 | Flat segments join degenerate SPs | 1 | Supported | none | Medium |
| B-08 | Only band 8 is Z2-trivial | 2 | Contradicted | Major | Medium |
| B-09 | The flattened bands are topological | 2 | Unsupported | Critical | Medium |
| B-10 | SOC sharpens DOS peaks | 2 | Cannot Evaluate | Minor | Low |
| B-11 | Topology and SOC are essential | 3 | Unsupported | Minor | Medium |
| C-01 | Fermi-surface observation | 1 | Supported | none | Medium |
| C-02 | DFT reproduces the dispersive band and pocket | 1 | Partially Supported | Minor | Medium |
| C-03 | Data reflect k_z = π/3 | 1 | Cannot Evaluate | Minor | Low |
| C-04 | Less-dispersive bands agree with DFT | 2 | Partially Supported | Major | Medium |
| C-05 | 1.0 eV flattening is extrinsic | 1 | Cannot Evaluate | Minor | Low |
| C-06 | The near-E_F band is the predicted U16-K16 flat band | 2 | Unsupported | Critical | Medium |
| C-07 | Near-E_F peak in the integrated EDC | 2 | Contradicted | Major | Medium |
| C-08 | Consistent with DOS enhancement; may drive pairing | 3 | Unsupported | Minor | Medium |
| C-09 | p-orbital character | 1 | Supported | none | Medium |
| D-01 | Opposite curvature of band 4 at L | 2 | Supported | none | Medium |
| D-02 | ARPES confirms the type-I SP at L | 2 | Supported | none | Medium |
| D-03 | ARPES supports a type-II SP at W | 2 | Supported | none | Medium |
| D-04 | Both SPs near 3.25 eV | 1 | Supported | none | High |
| D-05 | Quasi-flat band along L-W | 2 | Supported | none | Medium |
| D-06 | Clear peak in the integrated EDC matches the DOS | 2 | Partially Supported | Major | Medium |
| D-07 | Agreement with calculation at L | 1 | Partially Supported | Minor | Medium |
| D-08 | Another SP at U | 2 | Cannot Evaluate | Minor | Low |
| E-01 | SPs and flat band cooperatively enhance the DOS | 2 | Partially Supported | Major | Medium |
| E-02 | A new mechanism | 2 | Partially Supported | Major | Medium |
| E-03 | First experimental p-orbital flat bands in 3D | 2 | Partially Supported | Major | Medium |
| E-04 | Same features common in other pyrochlores | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Li et al., arXiv:2604.07806v4 | full_text | confirmed |
| C-002 | Young et al., PRL 108, 140405 (arXiv:1111.6483) | full_text | confirmed |
| C-003 | Oh et al., arXiv:2402.04509 | full_text | confirmed |
| C-004 | Yao and Yang, PRB 92, 035132 (arXiv:1312.0077) | full_text | confirmed |
| C-005 | Meng et al., PRB 91, 184509 (arXiv:1408.1407) | full_text | confirmed |
| C-006 | Philip et al., PRB 107, 035143 (OSTI manuscript) | full_text | confirmed |
| C-007 | Song et al., PRB 112, 245131 (arXiv:2511.18059) | full_text | confirmed |
| C-008 | Huang et al., arXiv:2304.09066 | full_text | confirmed |
| C-009 | Van Hove, Phys. Rev. 89, 1189 | metadata | unverified |
| C-011 | Fu and Kane, PRB 76, 045302 (arXiv:cond-mat/0611341) | full_text | confirmed |
| C-012 | Damascelli, Hussain, Shen, RMP 75, 473 (arXiv:cond-mat/0208504) | full_text | confirmed |

## Appendix C: Limits of this review

- The supplemental material (SM §1-§11, §13, §14) was not supplied and was not found; B-10, C-03, C-05 and D-08 could not be judged, and B-09 and C-06 could change if SM §5 or §9 contain more.
- Published versions of cited works were not opened; preprints or a repository manuscript were read. Only the relevant passages of the longer sources were read.
- Ref. [62] was read as v4, which is later than the paper under review.
- Ref. [3] could not be read.
- Values read from figures carry about ±0.03 eV. The band connectivity used in I-1 is read from Fig. 1e.
- The novelty of the p-orbital and mechanism claims was checked by one web search only.
- The recomputations used a nearest-neighbour model written by the reviewer and the paper's own parity table; no DFT was repeated.
- No person has checked this review.
