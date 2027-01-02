# Review of "Evolution of topological phases in atomically thin WTe2 films"

| | |
|---|---|
| Paper | arXiv:2604.16860v1 (listed as Chin. Phys. Lett. 43, 050702; publisher text not compared) |
| Notices on the paper | none found (arXiv listing, Crossref record, publisher page) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Every outside source the review relies on was opened, mostly as arXiv versions. The paper's background references and [39-41] were not opened, and no finding relies on them. The supplementary material was not available.

## 1. Summary

The paper reports ARPES on WTe2 films of one, two and three layers plus bulk, and GGA+U calculations of their topology. The valence-band structure and its change between one and two layers are clearly measured, and the calculated Z2 = 1 for the monolayer and 0 for the bilayer agree with published work. The gap-versus-thickness series is not demonstrated: no energy distribution curves, uncertainties or visible conduction band are shown, and the trilayer spectrum has no band that can be followed across the Fermi level. The topology beyond the calculated monolayer and bilayer is stated more strongly than shown, and the proposed origin of the Z2 alternation in interlayer coupling is not tested; stacking uncoupled monolayers would already give the same 1, 0, 1 sequence. The main reason for concern is that the spectra and calculations shown do not carry the quantitative and general statements made from them; no finding is rated Critical, since narrower forms of the headline claims stand.

**In plain language.** The authors grew very thin crystals and measured how their electrons behave. The measurements show clear differences between one and two layers. The specific energy gaps and the claim that three layers are metallic are not well shown by the pictures provided. The explanation for an alternating mathematical property with layer number has not been tested against a simpler one.

## 2. What the paper establishes

- A crystalline monolayer film whose hole-like bands match earlier work (B-01, E-01).
- Bulk spectra with bands reaching the Fermi level (B-05).
- A new band near -0.30 eV and a small upward shift of the valence-band top in the bilayer (C-03, C-04).
- Calculated Z2 = 1 with edge states for the monolayer and Z2 = 0 for the bilayer (E-02, E-03, E-04), consistent with published transport (A-05, E-06).
- Agreement of the expected trilayer metallicity with exfoliated samples reported by others (C-08).
- The hedged remark that strain or fields could tune the topology (F-05).
- Done well: intensity maps are shown beside second derivatives, and both edge spectra and Wannier-centre flow are given.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The gap values and their evolution are not demonstrated (B-02, B-03, C-05, C-11)

The text says the conduction band at -30 meV is revealed in Fig. 2(a); the only mark at that position is the overlaid calculated curve, and the unoverlaid half shows no pocket. The monolayer gap of ~55 meV equals the value of an earlier MBE study, which quotes 55 ± 20 meV [C-003], and another study gives 66 ± 7 meV [C-008]; the paper shows no EDC, fit or uncertainty of its own. The bilayer ~30 meV is attributed to EDC line-shape fitting that is not shown, with no visible bilayer conduction band. Other studies report a vanishing or slightly negative bilayer gap on exfoliated samples [C-008, C-009]; those were measured above 20 K (the paper at 10 K) and differ in doping, so this is not a contradiction. The unavailable supplement is not cited for the fits but could hold them. The Fig. 4 series therefore has no demonstrated error bars or, for the bilayer, data. Needed: EDC fits at both edges for N = 1-3 with resolution and uncertainties.

#### I-2: Topology with thickness is stated beyond what was computed (E-07, E-08, F-04)

Calculations exist for N = 1-3 only. "Oscillates with the addition of layers" and the "Trivial Semimetal" label at N = 4 in Fig. 4 have no calculation behind them. The trilayer Z2 = 1 is for a metal, so it needs a direct gap at every k [C-012]; only the Gamma-X line is shown, where the bands nearly touch, and no minimum direct gap or second-functional result is given for it. Gap signs in this material are functional-dependent [C-008]. The measurements do not probe topology, so the non-monotonic dependence is a calculated result for three thicknesses. Needed: N = 4 and beyond, a 2D map of the direct gap, and HSE06 results.

#### I-3: Trilayer metallicity is not shown by the data (C-06)

The text says the valence band crosses the Fermi level at N = 3. In Fig. 2(a) the trilayer intensity is diffuse, and in the second derivative the only near-E_F feature is a flat line across all momenta. A weaker line of the same kind sits in the one- and two-layer panels, where the valence bands stop below E_F, so it may be the Fermi cutoff of background.

![Second-derivative ARPES for one, two and three layers](figures/fig2b.png)

*Look at the line just below 0 eV: in the trilayer (right) it is flat across the whole momentum range. From Fig. 2(b) of Qiao et al., arXiv:2604.16860v1; cropped and resized, nothing else changed.*

Published work on exfoliated trilayers does find them metallic [C-007, C-009], so the statement is likely right; these spectra do not establish it. Needed: a Fermi crossing in momentum distribution curves from a film of verified thickness.

#### I-4: The stated origin of the Z2 alternation is not tested (E-09)

The abstract says the oscillation originates "from the interlayer coupling-induced change in band crossing". No calculation isolates the coupling. For N decoupled layers, each with Z2 = 1, the total invariant is N mod 2 (derivation: Z2 adds modulo 2 over decoupled insulating layers), which is 1, 0, 1 for N = 1, 2, 3, exactly what is reported. The invariant cannot change unless the direct gap closes [C-012], and no such closing and reopening is shown. This does not say coupling plays no role: it clearly changes the bands. It says the paper has not shown that it causes the alternation. The finding is a logical one about what the calculations can distinguish; confidence is Medium. It is rated Major, not Critical: the clause is an appended explanation that no result or conclusion builds on, and the weaker statement on p. 7, that the phases are "intimately related to the changes in the electronic bands", stands. A calculation of Z2 against interlayer spacing would settle it: if 1, 0, 1 persists with no gap closing as the layers are pulled apart, coupling is not the origin.

#### I-5: Layer number is not verified for the multilayers (A-01)

Growth characterization is shown for a monolayer only, and the manuscript does not say how two and three layers were set. Mixed coverage would broaden the spectra, and every thickness-dependent statement rests on these labels. Needed: thickness calibration and coverage (STM or equivalent).

#### I-6: The bulk Weyl state is imported prediction (F-03)

The abstract's statement that the system evolves into a Weyl semimetal described by a Chern number rests on published theory [C-006]; the paper computes no bulk bands, Weyl points or charges and shows no intermediate thickness. Observed surface arcs in bulk WTe2 do not by themselves establish Weyl points [C-004]. It should be worded as a prediction from prior work.

## 4. Minor and cosmetic points

- C-07: "already bulklike" has no quantitative comparison with the bulk spectrum; only the closing of the gap is in common.
- E-10: the "Trivial Semimetal" label at N = 4 in Fig. 4 has no calculation behind it and should be marked as expected.
- A-02: the RHEED streaks are broad and faint rather than "sharp".
- A-03: a survey core-level scan cannot show that 1T' is the only phase.
- A-04: the Td-versus-1T' energies are not given (Cannot Evaluate).
- B-04: the origin of the n-doping is not tested.
- C-01: calculated and measured bands differ by about 0.12 eV for the second monolayer band.
- C-02: van der Waals bonding does not exclude charge transfer from graphene.
- C-09: matrix elements are plausible but untested.
- C-10, D-01, D-02, D-04, D-05, D-06: depend on Figs. S1-S3 (Cannot Evaluate).
- D-03: the link between a 55 meV gap and a 100 K limit is qualitative; k_B T is 8.6 meV at 100 K and 25.9 meV at 300 K.
- E-05: the bilayer edge-state termination cannot be seen at the plotted scale.
- F-01: bulk WTe2 is a predicted, not established, Weyl semimetal [C-006, C-004, C-008].
- F-02: reference [29] is a study of MoTe2, not WTe2 [C-005].
- Cosmetic: Fig. 1(c) axis reads "Intersity" and does not say binding energy; there is no methods section (which He line, resolution, U value).

## 6. References

Supporting their use: [23], [24], [25], [34], [36], [38]. Supporting in part: [27] (finds arcs trivial), [33] (a prediction), [35] (supports a smaller bilayer gap, not 30 meV; finds about zero). Not supporting: [29] (MoTe2). All were read as the versions listed in the reference files. [1-22], [26], [28], [30-32], [37], [39-53] were not opened. A relevant study not cited: excitonic-insulator evidence in neutral monolayer WTe2 [C-013], a different doping regime from these films.

## 7. Methods

Growth: thickness of multilayers unverified. ARPES: valence bands are well measured; gap edges lack EDCs, resolution and reference. Processing: maps and derivatives shown, but no control for the Fermi cutoff. Calculations: edge spectra and Wannier flow shown, but structure, U, direct-gap minima and functional dependence of Z2 are missing. No uncertainties, sample counts or data statement.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. EDC fits at both band edges with resolution and uncertainty (I-1).
2. Minimum direct gap and Z2 for N = 1-4 under GGA+U and HSE06 (I-2).
3. Near-E_F momentum distribution curves for N = 3 with a Fermi-edge reference (I-3).
4. Z2 versus interlayer spacing, with gap closings identified (I-4).
5. Thickness calibration and STM coverage (I-5).
6. The supplementary figures S1-S4 and S7.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: monolayer gap ~55 meV | established in part |
| C-06: trilayer is metallic | established in part |
| C-11: ARPES reveals band and gap evolution | established in part |
| E-02: monolayer is a QSH insulator | established |
| E-04: bilayer Z2 = 0 | established |
| E-07: trilayer Z2 = 1 | established in part |
| E-08: Z2 oscillates with layers | established in part |
| F-03: evolves into a Weyl semimetal | established in part |
| F-04: non-monotonic topology | established in part |

The abstract's clause tracing the oscillation to interlayer coupling (E-09) is not counted as a headline claim; it is not established (I-4).

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Films grown | 2 | Partially Supported | Major | Medium |
| A-02 | Monolayer RHEED | 1 | Partially Supported | Minor | Medium |
| A-03 | Core levels | 1 | Partially Supported | Minor | Medium |
| A-04 | Td versus 1T' | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | Literature on mono- and bilayer | 1 | Supported | none | High |
| B-01 | Monolayer dispersion | 1 | Supported | none | High |
| B-02 | Conduction band at -30 meV | 2 | Unsupported | Major | Medium |
| B-03 | Monolayer gap 55 meV | 2 | Partially Supported | Major | Medium |
| B-04 | Origin of metallicity | 1 | Partially Supported | Minor | Medium |
| B-05 | Bulk is semimetallic | 1 | Supported | none | Medium |
| C-01 | DFT agrees with ARPES | 1 | Partially Supported | Minor | Medium |
| C-02 | Substrate influence negligible | 1 | Unsupported | Minor | Medium |
| C-03 | Bilayer quantum-well band | 1 | Supported | none | High |
| C-04 | Valence top moves up | 1 | Supported | none | Medium |
| C-05 | Bilayer gap 30 meV | 2 | Unsupported | Major | Medium |
| C-06 | Trilayer metallic | 2 | Partially Supported | Major | Medium |
| C-07 | Trilayer already bulklike | 2 | Unsupported | Minor | Medium |
| C-08 | Agrees with exfoliated trilayers | 1 | Supported | none | High |
| C-09 | Missing subbands | 1 | Partially Supported | Minor | Medium |
| C-10 | Band shape and doping | 1 | Cannot Evaluate | Minor | Medium |
| C-11 | Gap evolution with thickness | 2 | Partially Supported | Major | Medium |
| D-01 | Room-temperature spectra | 1 | Cannot Evaluate | Minor | High |
| D-02 | Gap stable to 300 K | 2 | Cannot Evaluate | Minor | Medium |
| D-03 | 100 K limit from gap size | 1 | Partially Supported | Minor | Medium |
| D-04 | Excitonic effects negligible | 2 | Cannot Evaluate | Minor | Medium |
| D-05 | Rb doping closes gap | 2 | Cannot Evaluate | Minor | High |
| D-06 | Non-rigid doping effect | 2 | Cannot Evaluate | Minor | Medium |
| E-01 | Monolayer inversion and gap | 1 | Supported | none | Medium |
| E-02 | Monolayer Z2 = 1 | 1 | Supported | none | High |
| E-03 | Calculated edge states | 1 | Supported | none | Medium |
| E-04 | Bilayer Z2 = 0 | 2 | Supported | none | Medium |
| E-05 | Bilayer edge states | 2 | Cannot Evaluate | Minor | Medium |
| E-06 | Consistent with bilayer transport | 1 | Supported | none | High |
| E-07 | Trilayer Z2 = 1 | 2 | Partially Supported | Major | Medium |
| E-08 | Z2 oscillation | 2 | Partially Supported | Major | High |
| E-09 | Origin in interlayer coupling | 2 | Unsupported | Major | Medium |
| E-10 | Trivial semimetal at N = 4 | 2 | Unsupported | Minor | High |
| F-01 | Bulk WTe2 a Weyl semimetal | 2 | Partially Supported | Minor | High |
| F-02 | Citation for Weyl points | 1 | Partially Supported | Minor | High |
| F-03 | Evolves into Weyl semimetal | 2 | Partially Supported | Major | High |
| F-04 | Non-monotonic dependence | 2 | Partially Supported | Major | Medium |
| F-05 | External tuning | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Qian X, Liu J, Fu L, Li J, Quantum spin Hall effect in two-dimensional transition metal dichalcogenides, Science 346, 1344 (2014) | full_text | confirmed |
| C-002 | Wu S et al., Observation of the quantum spin Hall effect up to 100 kelvin in a monolayer crystal, Science 359, 76 (2018) | full_text | confirmed |
| C-003 | Tang S et al., Quantum spin Hall state in monolayer 1T'-WTe2, Nature Physics 13, 683 (2017) | full_text | confirmed |
| C-004 | Bruno F Y et al., Observation of large topologically trivial Fermi arcs in the candidate type-II Weyl semimetal WTe2, Phys. Rev. B 94, 121112 (2016) | full_text | confirmed |
| C-005 | Huang L et al., Spectroscopic evidence for a type II Weyl semimetallic state in MoTe2, Nature Materials 15, 1155 (2016) | full_text | confirmed |
| C-006 | Soluyanov A A et al., Type-II Weyl semimetals, Nature 527, 495 (2015) | full_text | confirmed |
| C-007 | Fei Z et al., Ferroelectric switching of a two-dimensional metal, Nature 560, 336 (2018) | full_text | confirmed |
| C-008 | Cucchi I et al., Microfocus laser-angle-resolved photoemission on encapsulated mono-, bi-, and few-layer 1T'-WTe2, Nano Letters 19, 554 (2019) | full_text | confirmed |
| C-009 | Jing R et al., Terahertz response of monolayer and few-layer WTe2 at the nanoscale, Nature Communications 12, 5594 (2021) | full_text | confirmed |
| C-010 | Fei Z et al., Edge conduction in monolayer WTe2, Nature Physics 13, 677 (2017) | full_text | confirmed |
| C-011 | Sobota J A, He Y, Shen Z-X, Angle-resolved photoemission studies of quantum materials, Rev. Mod. Phys. 93, 025006 (2021) | full_text | confirmed |
| C-012 | Soluyanov A A, Vanderbilt D, Computing topological invariants without inversion symmetry, Phys. Rev. B 83, 235401 (2011) | full_text | confirmed |
| C-013 | Jia Y et al., Evidence for a monolayer excitonic insulator, Nature Physics 18, 87 (2022) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary Figs. S1-S4, S7 and Refs. [42-53] were not available; claims resting on them are Cannot Evaluate. The supplement may also hold material, such as EDC fits or parameters of the calculations, that the main text does not point to.
- The published journal text is paywalled and was not compared with arXiv v1.
- Sources other than [36] were read as arXiv preprints, by searching for the relevant passages.
- No raw data; values were read from rendered figures (about ±0.02 eV).
- Background references and [39-41] were not opened.
