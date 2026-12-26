# Review of "A Four-State Potts Model in Nb4Se4I4"

| | |
|---|---|
| Paper | arXiv:2611.35075v2 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper proposes that the 93 K transition in Nb4Se4I4 is an ordering transition of a four-state Potts variable, the direction of a trigonal distortion on each Nb4 tetrahedron. The heat-capacity anomaly (A-01) and a split 3 Å feature in the neutron pair distribution function on both sides of it (C-01) are shown. The Potts interpretation is not (D-08, D-09): nothing measured shows the four-state variables ordering or changing at 93 K, the entropy released is only about a tenth of R ln 4, and the paper's own histogram of states is the same at 10 K and 140 K. No change of the Raman phonon modes tied to 93 K is shown (E-07), and two Raman assignments are not supported by, or conflict with, the paper's own data (E-03, E-04).

**In plain language.** The paper says small pyramid-shaped groups of niobium atoms can each stretch in one of four directions, and that a change at 93 K is these choices reorganising. The data show the groups are probably distorted, but not that any reorganisation of the four choices happens at that temperature. The idea remains a hypothesis to test.

## 2. What the paper establishes

- A heat-capacity anomaly near 93 K in two samples (A-01), in a compound that stays diamagnetic through it (A-02).
- A split feature near 2.8–3.0 Å in neutron G(r) at 10 and 140 K, consistent with locally distorted tetrahedra and with independent work (C-01). No test against termination ripples is shown.
- Four trigonal distortions on an fcc array of tetrahedra give a four-state variable (D-07).
- Weak reflections predicted for the published orthorhombic solution are absent from the 90 K synchrotron pattern as plotted (B-03).
- The PDF is nearly blind to whether neighbouring distortions are random or "antiferromagnetic" (D-03), a useful negative result that the paper reports itself.
- A cubic calculation gives a metal with SOC-split t2 states (E-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The Potts transition is not demonstrated (D-06, D-08, D-09)

No order parameter, correlation or set of accessible states is measured that changes at 93 K; no Hamiltonian or prediction is compared with data. The state histogram (Fig. 8a) is the same at 10 and 140 K, and if its pipeline is unreliable (D-02) it shows nothing either way. The entropy rises by about 0.8 J mol⁻¹ K⁻¹ from 87 to 100 K, 1.4 in total at 117 K (Fig. 2d), against R ln 4 = 11.5 J mol⁻¹ K⁻¹ for one four-state variable per formula unit, and the paper does not discuss this. The cited theory [41] reports, in its abstract, a first-order transition for q ≥ 3 in three dimensions [C-002]; no first-order signature is presented or looked for. No dynamic probe supports the "dynamic" picture. Resolution: inter-tetrahedron correlations measured through 93 K, with entropy accounting.

### 3.2 Major

#### I-2: No phonon change tied to the transition is shown (E-07)

Fig. 5 spectra change smoothly from 80 to 140 K, no mode parameters are fitted, and Sec. III says peak shapes do not distinctly change. Intensities and some widths do vary with temperature (Sec. IV C), so the statement holds only in that weaker form. Resolution: fitted mode parameters through 93 K.

#### I-3: Excluding a structural transition rests on the wrong or incomplete test (B-02)

Absence of peak splitting does not exclude one: the competing single-crystal solution also has none and is seen through weak superlattice peaks [C-001]. The 11-BM data are at 90 K (the Fig. 3a legend says 10 K), within the width of the anomaly. The neutron panel may be 10 K and shows no splitting, at lower resolution.

#### I-4: Local-structure comparisons are qualitative (C-03, D-01)

Trigonal versus tetragonal is judged by eye from two hand-built models with unfitted amplitudes. The 4.6 Å change is between 10 and 140 K only, although 70 and 90 K were measured.

#### I-5: The antiferromagnetic proposal is not supported (D-04)

No result supports it, yet Secs. IV D and V build degeneracy and order-by-disorder on it. The Fig. 8a histogram looks random, though that analysis is itself unreliable (D-02, Minor): the bars sum to about 10,900 tetrahedra, not the 13,500 of a 15³ box, and no test shows it can recover known order. The paper says the PDF cannot tell the two apart. Resolution: diffuse scattering compared with AF and random models.

#### I-6: The AF model does not have extensive degeneracy (D-05)

Exhaustive counting of 4-colourings on periodic fcc clusters (review calculation, group D) gives ln W/N falling from 0.17 (32 sites) to 0.065 (108 sites), with growth close to 6·2^L: the ground states are stacked planes, subextensive in number.

#### I-7: Raman assignments and computational corroboration (E-03, E-04, E-05, E-09)

Fig. 9 has no filled-to-empty pair near 75 meV (smallest gap about 0.35 eV). The 505 cm⁻¹ band is strong at 4 K although a sideband 100 cm⁻¹ below the main line needs a thermal phonon (occupation about 3×10⁻⁵ at 14 K). The calculated distortion amplitude came from a fragment calculation; only its trigonal symmetry is taken from experiment. What stands is that a trigonal distortion can open a gap, compatible with the insulating behaviour.

## 4. Minor and cosmetic points

- A-03: the digitised slope of ln ρ has a broad maximum at 90–100 K.
- A-04: [19], as read, does not call the transition "hidden order".
- B-01: no room-temperature refinement is shown.
- C-02: the resolution explanation for weaker splitting is not fitted.
- C-04: fits are only in the SI.
- C-05: an RMC misfit is not a local-versus-average comparison.
- D-02: the RMC state counting has count and cutoff inconsistencies; the paper itself says it is not sensitive to inter-tetrahedron order (Sec. IV B).
- D-10: agreement with [19] on distortions is rough.
- D-11: order-by-disorder is a hedged, untested suggestion.
- E-02: 1.28 eV is not identifiable in Fig. 9.
- E-06: sharp modes do not exclude disorder.
- E-08: the phonon calculation is not shown.
- Cosmetic: Fig. 1 caption labels e), f) for panels c), d); "T⁻²" for K⁻² in Fig. 2c; "G(r)" legend on diffraction data in Fig. 10; 600 vs 610 cm⁻¹; 514 vs 514.5 nm.

## 6. References

[37] supports, in its abstract, only that dilution can restore order in one frustrated Ising model (C-004). [19] supports the structure and temperature attributed to it but not the "hidden order" wording (C-001). For [41], only the abstract was reached; it reports first-order behaviour in 3D for q ≥ 3 but does not name the lattices (C-002).

## 7. Methods

Two samples in calorimetry, high-resolution diffraction and high-Qmax neutron PDF, a random null model and a stated laser-heating offset are sound. Gaps: batches not tied to transition temperatures, no refinement statistics, visual model comparison, untested RMC classification, unquantified entropy background, untested Raman assignments, no data or code statement.

## 8. What would settle the open questions

Smallest set for the Critical findings: (1) temperature series of local correlations through 93 K (single-crystal diffuse scattering or PDF at more temperatures); (2) entropy with a documented background.

Then: fitted Raman parameters through 93 K; superlattice search well below Tc on the same batches; fitted small-box PDF models; an RMC recovery test; heat capacity on the neutron batch; a second Raman laser line; calculations on refined coordinates; the SI.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: transition at 93 K | established |
| B-02: no simple structural transition | established in part |
| C-01: split 3 Å feature above and below | established |
| C-03: trigonal elongation best describes tetrahedra | established in part |
| D-01: 4.6 Å distances change across the transition | established in part |
| D-06: transition changes accessible distortions | not established |
| D-08: transition driven by four-state Potts model | not established |
| D-09: it is the known q = 4 fcc Potts transition | not established |
| E-09: computation and Raman corroborate the electronic structure | established in part |
| E-07: phonon modes change across the transition | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | heat-capacity anomaly at 93 K | 1 | Supported | none | High |
| A-02 | no magnetic driving force | 1 | Supported | none | High |
| A-03 | anomaly absent from resistivity | 1 | Partially Supported | Minor | Medium |
| A-04 | the anomaly was categorised as hidden order | 1 | Partially Supported | Minor | Medium |
| B-01 | cubic average structure at room temperature | 1 | Partially Supported | Minor | High |
| B-02 | no simple structural transition | 2 | Partially Supported | Major | High |
| B-03 | data differ from the P212121 prediction | 2 | Supported | none | Medium |
| C-01 | split 3 Å feature above and below the transition | 2 | Supported | none | Medium |
| C-02 | weaker splitting at high temperature is only resolution | 1 | Unsupported | Minor | Medium |
| C-03 | trigonal elongation describes the tetrahedra best | 2 | Partially Supported | Major | High |
| C-04 | x-ray small-box fits favour trigonal | 1 | Cannot Evaluate | Minor | High |
| C-05 | RMC fits show local and average structure differ | 1 | Unsupported | Minor | High |
| D-01 | inter-tetrahedron distances change across the transition | 2 | Partially Supported | Major | High |
| D-02 | RMC states are randomly distributed | 2 | Unsupported | Minor | High |
| D-03 | the PDF does not distinguish random from AF order | 1 | Supported | none | High |
| D-04 | the order is antiferromagnetic-Potts | 3 | Unsupported | Major | High |
| D-05 | the AF phase has extensive degeneracy | 3 | Contradicted | Major | High |
| D-06 | the transition changes the manifold of accessible distortions | 3 | Unsupported | Critical | High |
| D-07 | four distortions give a basis for a q=4 model | 1 | Supported | none | High |
| D-08 | the transition is driven by a four-state Potts model | 3 | Unsupported | Critical | High |
| D-09 | it is the known q=4 fcc Potts transition | 3 | Unsupported | Critical | High |
| D-10 | both studies find similar distortions consistent with the model | 1 | Partially Supported | Minor | High |
| D-11 | order-by-disorder explains the difference from Kojima et al. | 2 | Unsupported | Minor | Medium |
| E-01 | cubic structure is metallic, SOC splits the t2 states | 1 | Supported | none | Medium |
| E-02 | 1.28 eV trigonal splitting explains insulation | 2 | Partially Supported | Minor | Medium |
| E-03 | the 600 cm⁻¹ peak is an SOC-split electronic transition | 2 | Unsupported | Major | Medium |
| E-04 | 510 and 710 cm⁻¹ are phonon sidebands | 2 | Contradicted | Major | High |
| E-05 | the calculations quantitatively reinforce the PDF structure | 2 | Unsupported | Major | Medium |
| E-06 | sharp peaks imply degeneracy lifting, not disorder | 2 | Unsupported | Minor | Medium |
| E-07 | phonon modes change across the transition | 2 | Partially Supported | Major | High |
| E-08 | phonon range agrees with cubic calculations | 1 | Cannot Evaluate | Minor | High |
| E-09 | computation and Raman corroborate the electronic structure | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kojima et al., arXiv:2601.05562 | full_text | confirmed |
| C-002 | Kim and Joseph, J. Phys. A 8, 891 (1975) | abstract | confirmed |
| C-003 | McGreevy, J. Phys.: Condens. Matter 13, R877 (2001) | abstract | confirmed |
| C-004 | Villain et al., J. Phys. (Paris) 41, 1263 (1980) | abstract | confirmed |

Checklist items P-17 to P-20 are unverified judgement with no benchmark source. The method's core-card benchmarks are not cited by this review.

## Appendix C: Limits of this review

No supplementary material. No raw data or code. Values read from figures (entropy, resistivity slope, histogram heights, Fig. 9 energies) carry reading uncertainty. [41] read in abstract only; [17], [18], [37]–[40] not read. The degeneracy count covers small periodic clusters.
