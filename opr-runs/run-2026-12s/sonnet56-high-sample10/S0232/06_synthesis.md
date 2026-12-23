# Review of "Unveiling Three-Dimensional Skyrmion Transitions Through Vortices and Monopoles"

| | |
|---|---|
| Paper | arXiv:2609.36261v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-23 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: high |
| Tool | Claude Code 2.1.357 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports three-dimensional reconstructions, from multi-projection small-angle neutron scattering (SANS), of a Co8Zn8Mn4 sample at 310 K, in which it finds skyrmioniums (rings with zero net topological charge), composite meron bundles, monopole-mediated merging of skyrmion tubes and vortex-antivortex lattices, and concludes that the latter mediate changes in topology. What holds: such structures, apart from the meron identification, appear in the reconstructed volumes and are candidates worth following up. What does not hold as written: that they are observed structures of the sample, that the objects called merons carry half charge, and that vortex-antivortex lattices mediate anything. The single most important reason is that the reconstructions are regularized, strongly under-determined solutions, described by the method paper itself [C-001] as representative and not as a one-to-one image of any part of the sample, and no phantom, repeated-seed or residual test is shown for the features claimed.

**In plain language.** Neutrons scattered from the whole crystal give only an averaged pattern, and a computer then builds one magnetic structure that is consistent with it. Many other structures would be consistent too. The interesting shapes in that one solution may be real, but the paper does not yet show that they are. It also does not show that the small swirls between them cause the changes it describes.

## 2. What the paper establishes

- The measurement was made under conditions matching the earlier characterization of the material (A-01), with a field-rotating tomographic geometry (A-07) and a Zeeman term tied to magnetometry (A-03).
- The reconstructed volumes contain a ring-like structure whose charge is close to zero (B-03) and whose width is about twice the skyrmion diameter (B-05); the plotted free-energy profile has the minima described (C-06).
- Vortex and antivortex textures are present between skyrmions in every reconstructed state (D-01). A hexagonal skyrmion lattice requires them geometrically, so their presence is expected.
- Background statements on composite string textures (F-01), the tilted-field decay of simulated skyrmioniums (F-07) and site disorder favouring jammed states (E-04) match the sources read.
- Sound practice: measuring ordered and disordered preparations over several fields; using random exchange to represent site disorder; a data set that does constrain average in-plane structure.

## 3. Main problems

### 3.1 Critical

#### I-1: Mediation by vortex-antivortex textures is not shown (D-06, D-07)

The evidence is coincidence in static reconstructions: textures present in all states, some non-zero window integrals, and antivortex-like patterns beside tube junctions (Figs. 3, 5). In-plane winding numbers must sum to zero over a periodic cell, so a hexagonal skyrmion lattice comes with interstitial vortices and antivortices, and where two tubes join a saddle must appear between them (derivation, Phase 3 group D). No sequence through a transition, no comparison without the textures and no energy barrier is given (p. 5). The body words this as a suggestion (p. 4); the Abstract states it as a result. Resolving it needs a time- or field-resolved sequence, or computed minimum-energy paths with and without the textures.

### 3.2 Major

#### I-2: The reconstructions do not establish particular structures in the sample (A-06, B-01, B-04, C-05, F-02)

The method paper says reconstructions may be read as containing the types and densities of structures common in the sample, but also that no portion of the sample looks exactly like one and that many reconstructions fit [C-001]. Its phantom tests compare averages and defect densities, sometimes with large disagreement, and do not test skyrmioniums or meron bundles. The present paper does not state these limits and presents its output as visualization of the sample's structures. There are about 1.7×10⁷ unknowns against about 5×10⁵ measured pixels, the objective function and seed are not described, and no residuals or phantom tests are shown. With ±10° rotation and ±5° tilt the period reached along the beam is about 0.7 µm at the lattice peak and about 0.17 µm at the detector edge (calculation); Fig. 2a covers 72 nm and Fig. 3 gives no depth scale. The first report of such a reconstruction is plausible; a visualization of objects "across the equilibrium phase" is more than is shown, since the structures come from one state. Resolution: phantoms with and without these objects at this coverage, several seeds, residuals, and object frequencies.

#### I-3: The meron-monopole pathway and the meron identification are not demonstrated (C-01, C-03, B-06)

The paper reserves "meron" for |Q| = 1/2 (p. 1, [C-003]), but reports no charge for any object called a meron, bimeron or meron-antimeron pair, and no tabulated value anywhere reaches 1/2 (Table I, Supp. Table I). Monopole-mediated merging was already known [C-011] and reported for this material by the same technique [C-001]. Junction positions and types can come from the regularizer. Resolution: charges and core polarity of the named objects, monopole charges with their threshold, and recovery of junctions on phantoms.

#### I-4: The vortex charges and the trends drawn from them do not hold up (D-02, D-03, D-04, D-05)

The values are integrals over hand-drawn regions about 2 to 3.5 voxels wide in one slice per state. A paper the authors cite shows that for vortex and meron textures such an integral over a chosen region is not a topological invariant [C-002]; another finds meaningful fractional charges under conditions not shown here [C-017]. The ordered state at 0.035 T gives 0.32 and 0.38 beside three zeros in one slice and only zeros in another (Supp. Table I and p. 16), and the total charge in the claimed inverse relation is never reported. The slice means do move as claimed, on too few regions to carry a trend. Resolution: all vortices in several slices and seeds, a fixed boundary rule, charge against region size, and totals per state.

#### I-5: Metastability and disorder-driven dynamics have no corresponding experiment (B-02, E-07)

Ordered and disordered states are reconstructed separately, but no object is followed through a perturbation, objects are not counted per state, disorder is not varied and no dynamics are measured (pp. 6, 7). Resolution: before-and-after reconstructions with counts, and a disorder series in simulation.

#### I-6: The simulation does not show the stated mechanism (E-01)

Fig. 4 shows labyrinth stripes with ring-like and C-shaped pieces, no isolated skyrmionium, and no vortex charges or emergent charge. The constants are those of the method paper's phantoms [C-001] and give a 32 nm helix period against about 121 nm in the sample; lattice size, temperature, step count and disorder strength are not stated. Resolution: full settings, matched reduced parameters and charges of the simulated objects.

## 4. Minor and cosmetic points

- Wavelength is 8 Å on p. 3 and 10 Å on p. 11 (A-05).
- Voxel size is stated as 14.8 nm, but Fig. 2c is sampled every 14.3 nm (A-04).
- No rocking curve supports the statement that the angular ranges capture the decay (A-02).
- The structures are said to have been removed by in-plane ordering, with no figure or count (B-07).
- The merging of four skyrmions is not visible as four in any slice (C-02); only two of five boxed slices mark a monopole pair (C-04).
- The conservation statement comes with no charge balance (D-08).
- The simulation's anisotropy term is named in the text and missing from Supp. Fig. 1, and its relation to the sample is not given (E-02); a static figure is said to reinforce metastability (E-03).
- Horizontal-tube nucleation and meron-driven ordering are hypotheses without a corresponding observation (E-05, E-06).
- Novelty of bulk meron pairs is asserted although related bulk work exists (F-03) [C-001; C-012; C-013].
- Ref. 58 is not the first proposal of meron-monopole coupling (F-04); ref. 63 does not concern skyrmion strings (F-05); ref. 67 is not a bulk-DMI system (F-06).
- The device outlook rests on no measured transport or control property (F-08).
- The Fig. 4 caption refers to panels b–g where only b–e exist; Fig. 3 slices have no depth labels.

## 6. References

Seventeen sources are used. Ref. 16 supports its use, as do 55, 66, 10, 56, 68 and 5. Refs. 21, 32, 33, 51, 57, 58, 67, 30 and 43 support their use only in part or narrow it: most consequentially, ref. 21 describes its reconstructions as representative, and ref. 33 cautions against reading such chosen-region integrals as invariants. Ref. 63 does not support the sentence on transition points along strings. All 70 reference records matched; ref. 39 carries a publisher correction. Refs. 5, 10, 32, 43 and 57 were read in abstract only. Phase 7 corrected what the review had attributed to six sources (C-001, C-007, C-008, C-009, C-011, C-014). References not on the reading list were checked as records, not for content.

## 7. Methods

- Tomography: constrains averaged structure; depth detail at the scale discussed is not shown to be constrained.
- Regularizer and uniqueness: not described or tested; the largest gap.
- Calibration: magnetometry-tied ⟨mz⟩ is sound; wavelength and voxel size are inconsistent.
- Topological charge: sound for the skyrmionium slice boundary; not for the small vortex windows; no meron or monopole values.
- Simulation: random exchange is a sensible representation of site disorder; settings and parameter mapping are missing.
- Replication: single examples, no counts or uncertainties.
- Availability: no data or code statement.

## 8. What would settle the open questions

Smallest set that would resolve the Critical issue (I-1): items 3 and, to know the objects are there at all, 1.

1. Phantom tests at this angular coverage, with and without skyrmioniums, meron bundles and junctions; several seeds and a regularizer-weight scan, with residuals.
2. Deposit of SANS patterns, inputs, code and reconstructions; object and vortex-charge statistics over whole volumes.
3. A field- or time-resolved sequence through a transition, or minimum-energy-path calculations with and without vortex-antivortex textures.
4. Charges, core polarity and monopole charge for every object named a meron, bimeron or monopole.
5. A simulation matched to the sample's period and field, with full settings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: disordered states reveal skyrmioniums and composite objects | established in part |
| C-01: transition pathways through coupled merons and monopoles | established in part |
| D-06: vortex-antivortex lattices mediate topology changes | not established |
| F-02: first experimental visualization of Q = 0 structures | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | measurement conditions | 1 | Supported | none | High |
| A-02 | angular range captures the rocking curves | 1 | Unsupported | Minor | High |
| A-03 | Zeeman term tuned to magnetometry | 1 | Supported | none | Medium |
| A-04 | voxel size | 1 | Partially Supported | Minor | Medium |
| A-05 | neutron wavelength | 1 | Contradicted | Minor | High |
| A-06 | three-dimensional access to bulk skyrmion systems | 3 | Partially Supported | Major | High |
| A-07 | static configuration during rotation | 2 | Supported | none | Medium |
| B-01 | skyrmioniums and composite objects in disordered states | 3 | Partially Supported | Major | Medium |
| B-02 | metastability | 3 | Unsupported | Major | Medium |
| B-03 | Q = 0 of the ring | 2 | Supported | none | Medium |
| B-04 | nested cylinders in three dimensions | 3 | Partially Supported | Major | Medium |
| B-05 | width of the skyrmionium | 1 | Supported | none | Medium |
| B-06 | bound meron-antimeron Q = 0 pairs | 3 | Unsupported | Major | High |
| B-07 | in-plane ordering removes the structures | 2 | Unsupported | Minor | High |
| C-01 | transition pathway through merons and monopoles | 3 | Partially Supported | Major | Medium |
| C-02 | merging of four skyrmions | 3 | Partially Supported | Minor | Medium |
| C-03 | antivortices become merons and bimerons | 3 | Unsupported | Major | High |
| C-04 | bimeron sites match monopole pairs | 2 | Partially Supported | Minor | Medium |
| C-05 | depth evolution experimentally visualized | 3 | Unsupported | Major | Medium |
| C-06 | energy minima in the profile | 1 | Supported | none | Medium |
| D-01 | vortex-antivortex structures in all reconstructions | 2 | Supported | none | High |
| D-02 | ordered states have trivial vortices, disordered ones fractional | 2 | Partially Supported | Major | Medium |
| D-03 | vortex charge and distance from the optimal field | 2 | Partially Supported | Major | Medium |
| D-04 | inverse relation with total charge | 2 | Unsupported | Major | High |
| D-05 | fractional charges of vortices | 2 | Partially Supported | Major | Medium |
| D-06 | vortex-antivortex lattices mediate changes in topology | 3 | Unsupported | Critical | Medium |
| D-07 | vortex cores lower nucleation barriers | 3 | Unsupported | Major | High |
| D-08 | meron-monopole coupling enforces conservation | 2 | Unsupported | Minor | Medium |
| E-01 | simulated skyrmioniums with vortex-mediated transitions | 2 | Partially Supported | Major | Medium |
| E-02 | simulation mimics the sample | 1 | Partially Supported | Minor | Medium |
| E-03 | simulation reinforces metastability | 2 | Unsupported | Minor | High |
| E-04 | site disorder may stabilize labyrinth domains | 1 | Supported | none | Medium |
| E-05 | evidence of nucleation through horizontal tubes | 3 | Unsupported | Minor | High |
| E-06 | merons mediate the disordered-to-ordered transition | 3 | Unsupported | Minor | High |
| E-07 | disorder as a tunable control | 3 | Unsupported | Major | High |
| F-01 | strings give composite structures | 1 | Supported | none | Medium |
| F-02 | first experimental visualization of Q = 0 structures | 3 | Partially Supported | Major | Medium |
| F-03 | meron pairs never observed or simulated in bulk | 3 | Unsupported | Minor | Medium |
| F-04 | origin of meron-monopole coupling | 1 | Partially Supported | Minor | Medium |
| F-05 | monopoles govern meron-mediated transitions along strings | 2 | Partially Supported | Cosmetic | High |
| F-06 | disorder-generated skyrmioniums with bulk DMI | 2 | Partially Supported | Minor | High |
| F-07 | tilted-field decay of simulated skyrmioniums | 2 | Supported | none | High |
| F-08 | outlook for spintronics | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Henderson et al., Nat. Phys. 19, 1617 (2023) | full text | corrected |
| C-002 | Rybakov, Eriksson, Kiselev, PRB 111, 134417 (2025) | full text | confirmed |
| C-003 | Tretiakov, Tchernyshyov, PRB 75, 012408 (2007) | full text | confirmed |
| C-004 | Henderson et al., Materials 14, 4689 (2021) | full text | confirmed |
| C-005 | Montero, Negele, PLB 533, 322 (2002) | full text | confirmed |
| C-006 | Tan et al., Nat. Mater. 23, 205 (2024) | full text | confirmed |
| C-007 | Zheng et al., Nat. Phys. 18, 863 (2022) | full text | corrected |
| C-008 | Zhang et al., Nat. Commun. 15, 3828 (2024) | full text | corrected |
| C-009 | Yu et al., Adv. Mater. 36, 2306441 (2024) | abstract | corrected |
| C-010 | Heacock et al., IUCrJ 7, 893 (2020) | full text | confirmed |
| C-011 | Milde et al., Science 340, 1076 (2013) | abstract | corrected |
| C-012 | Leonov, Pappas, Smalyukh, PRB 104, 064432 (2021) | full text | confirmed |
| C-013 | Leonov, Magnetism 3, 297 (2023) | abstract | confirmed |
| C-014 | Henderson et al., PRB 106, 094435 (2022) | full text | corrected |
| C-015 | Karube et al., PRB 102, 064408 (2020) | full text | confirmed |
| C-016 | Zheng et al., Nature 623, 718 (2023) | abstract | confirmed |
| C-017 | del Ser, El Achchi, Rosch, PRB 110, 094442 (2024) | abstract | confirmed |

"Full text" means the text was obtained and the passages bearing on the use made of it were read; not every source was read end to end.

## Appendix C: Limits of this review

- No data, code or reconstructed volumes are available, so nothing was re-reconstructed. Whether the features survive other seeds or regularizers is unknown, not shown to be false.
- The calculations of angular coverage, unknown-to-data ratio and illuminated volume use stated values and, for the crystal size, ref. 21; the paper gives no crystal size.
- Values read from figures (14.3 nm sampling, region sizes, energy minima) come from 300–600 dpi crops.
- No real-space or depth-resolved measurement independent of this technique was available for comparison.
- A search for an earlier three-dimensional skyrmionium reconstruction in a bulk magnet found none; it was not exhaustive.
- Not human-checked. The verification phase checks this review's citations and record, not the physics independently of the same kind of model.
