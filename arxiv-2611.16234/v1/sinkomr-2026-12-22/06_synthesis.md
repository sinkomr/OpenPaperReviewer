# Review of "High-Quality InSb Nanowires Grown by Molecular-Beam Epitaxy via Precise Catalyst Modulation"

| | |
|---|---|
| Paper | arXiv:2611.16234v1 |
| Notices on the paper | none found (arXiv listing; Crossref record of the related DOI 10.1021/acs.jpclett.6c02486) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows InSb nanowires by MBE without foreign catalysts, by growing Ga-catalyzed GaAs stems on Si(111), replacing the Ga droplet with In and growing InSb from it. The growth route and the strong reduction of radial growth at low flux are shown. The quantitative and general statements run ahead of the data: "linear" length tuning rests on two growth times; a fault-free "pure zinc-blende structure" on small imaged regions of an unstated number of wires; the mobility on one device shown, with a model-dependent capacitance; and the quantum-dot and Kondo claims on a supplement that was not available. The main reason for caution is that almost every headline number or property comes from very few samples, without statistics.

**In plain language.** The authors found a neat way to grow a useful semiconductor wire without gold. The wires look good in the pictures shown. But only a handful of measurements back the numbers, and some of the broader promises have not been tested.

## 2. What the paper establishes

- A self-catalyzed sequence produces axial InSb segments with In-rich tips on GaAs stems (A-01, A-02, A-05).
- At fixed V/III ratio, a roughly 6-fold lower flux gives much thinner, high-aspect-ratio segments (B-01).
- The imaged InSb regions are zinc blende with uniform lattice from centre to facets (C-02, C-06, and the narrower form of C-01).
- The wires can be made into gated low-temperature devices showing pinch-off and a field-developed conductance level near e²/h.
- The recipe, to the limit of a brief search, differs from the cited InAs-stem routes (E-09).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "Linear" length tuning rests on two growth times (B-02)

Fig. 2 gives 25 and 60 min only. Lengths at 25 min are about 0.86 μm; at 60 min visible wires span about 0.9-2.4 μm, and the text quotes 2.6 μm as a maximum. Two points cannot test linearity. Resolution: length distributions at three or more times.

#### I-2: Phase purity is shown for small regions only (C-01)

Side-view lattice images cover small fields; the number of wires is not stated; the cross-section is viewed along the growth axis, where (111) faults normal to the axis are not revealed. Resolution: <110>-zone imaging along several whole wires.

#### I-3: Mobility rests on one shown device with a model-dependent capacitance (D-01)

The fit reproduces μ ≈ 19 000 cm²/Vs with C = 24.4 aF, and μ scales as 1/C. The cited method [C-001] plots about 27 aF at this length, for a thinner wire and oxide (about 17 000). This review's electrostatic estimate with that paper's 20% quantum reduction is 30-34 aF (14 000-15 500), but its solver reads about 20% above that paper's model; scaled to it, 25-29 aF (16 000-18 500). Without the reduction the mobility would be lower. So the value agrees with the cited method and is at the upper end of the model range. No uncertainty or second device is given in the main text; the supplement (S6, not available) is said to hold more mobility data. Resolution: state the model; report several devices.

#### I-4: Ballistic, quantum-dot and Kondo evidence is thin or unseen (D-03, D-06)

Quasi-ballistic transport rests on one plateau-like level near e²/h in one device at finite field, without bias spectroscopy (main text; more data are said to be in S6). Quantum dots and Kondo correlations are only in Figure S5, which could not be read, so they are not judged either way.

#### I-5: Generality and robustness are not tested (E-01, E-02, E-03)

One substrate, one material pair, no reproducibility or device statistics. "Substrate-independent", "robust material platform" and a "general strategy" for III-V nanowires "on arbitrary substrates" are prospects.

## 4. Minor and cosmetic points

- A-03: Ga droplets trapping In is not measured; the cited simulation has no Ga droplets.
- A-04: droplet control rests on unsupplied S1.
- B-03: diameters read from Fig. 2c,d are about 80-130 nm, not about 150 nm.
- B-04: the high-flux thickening mechanism is a hypothesis; similar lengths at 6 times different flux are not discussed.
- C-03: a dislocation-free interface at about 14.6% mismatch is not shown by one unfiltered image.
- C-04: Fig. 3j shows Ga and As falling sharply, but staying inside InSb at about half their GaAs-side counts, not near zero.
- C-05: the paper reports about 4% As. If atomic percent, this is about InSb0.92As0.08; "very low" understates it and the abstract says only InSb. The paper states the As and a remedy (p. 15-16).
- D-02: capacitance inputs and correction are not given.
- D-04: only the 0.5 level is clear; 1.0 and 1.5 are short shoulders.
- D-05: g ≈ 25 needs a lever arm that is not shown.
- E-04: no superconductor was grown.
- E-05, E-06: statements about earlier work are stronger than the cited sources allow.
- E-07: interface disorder is called unavoidable, though a cited paper reports a hard gap with MOVPE InSb.
- Not a registry claim: the GaAs stem at the interface is indexed as wurtzite (Fig. 3c) and shows banded contrast (Fig. 3a); the text does not say so.
- Supplement numbering is inconsistent; the Fig. 3j caption says "catalyst region".

## 5. Concerns raised at intake

None; standard review.

## 6. References

All 36 records exist and match; [10] has a data-availability correction. [36] supports the method. [33] does not support the Ga-droplet statement. [30], [31] and [35] support their use only in part. [31] was read as abstract only. Most background references were checked by record only.

## 7. Methods

Sound: the growth design, lattice imaging at several positions, and the standard form of the mobility fit. Gaps: no sample statistics, two-time kinetics, an axial view used for fault-free statements, unstated capacitance model, no bias spectroscopy, no data statement, supplement not available.

## 8. What would settle the open questions

No Critical finding. In order of weight:

1. Several devices with mobility, both sweep directions and the capacitance model.
2. Length and diameter histograms at three or more growth times.
3. Full-length <110> TEM of several wires.
4. The supplement, especially S5 and S6, and bias spectroscopy of device B.
5. Quantified As and Ga composition.
6. Growth on a second substrate.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: self-catalyzed, no foreign catalyst | established |
| A-02: Ga-to-In exchange and axial InSb growth | established |
| B-01: low flux suppresses radial growth | established |
| B-02: linear tuning 0.8-2.6 μm | established in part |
| C-01: pure fault-free zinc blende | established in part |
| D-01: mobility near 19 000 cm²/Vs | established in part |
| D-03: quasi-ballistic transport | established in part |
| D-06: quantum dots and Kondo | not established |
| E-01: substrate-independent route | established in part |
| E-02: robust device platform | established in part |

D-06 is "not established" only because its evidence could not be seen.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | self-catalyzed growth without foreign catalysts | 2 | Supported | none | High |
| A-02 | Ga-to-In catalyst exchange and axial growth on GaAs | 2 | Supported | none | Medium |
| A-03 | Ga droplet as template that traps In | 2 | Unsupported | Minor | High |
| A-04 | droplet state controlled by As time | 1 | Cannot Evaluate | Minor | High |
| A-05 | In-rich particle implies self-catalyzed VLS | 1 | Supported | none | Medium |
| B-01 | low flux suppresses radial growth | 1 | Supported | none | High |
| B-02 | linear length tuning 0.8-2.6 μm | 2 | Partially Supported | Major | High |
| B-03 | diameter stays near 150 nm | 1 | Partially Supported | Minor | Medium |
| B-04 | mechanism of high-flux thickening | 2 | Unsupported | Minor | Medium |
| C-01 | pure zinc blende, no twins or stacking faults | 2 | Partially Supported | Major | Medium |
| C-02 | GaAs segment lattice continuity | 1 | Supported | none | Medium |
| C-03 | no misfit dislocations at the interface | 3 | Unsupported | Minor | Medium |
| C-04 | Ga and As drop to near zero | 1 | Partially Supported | Minor | Medium |
| C-05 | As content about 4%, "very low" | 1 | Partially Supported | Minor | Medium |
| C-06 | cross-section ordering and no strain distortion | 1 | Supported | none | Medium |
| D-01 | mobility near 19 000 cm²/Vs | 2 | Partially Supported | Major | Medium |
| D-02 | capacitance 24.4 aF | 1 | Partially Supported | Minor | Low |
| D-03 | quasi-ballistic transport | 2 | Partially Supported | Major | Medium |
| D-04 | 0.5, 1.0 and 1.5 plateaus | 2 | Partially Supported | Minor | Medium |
| D-05 | g-factor about 25 | 2 | Unsupported | Minor | Medium |
| D-06 | quantum dots and Kondo correlations | 2 | Cannot Evaluate | Major | High |
| E-01 | substrate-independent route | 2 | Partially Supported | Major | High |
| E-02 | robust material platform | 2 | Partially Supported | Major | Medium |
| E-03 | general strategy for III-V on arbitrary substrates | 3 | Unsupported | Major | High |
| E-04 | basis for in situ superconductor epitaxy | 2 | Unsupported | Minor | High |
| E-05 | InSb nanowire preparation still relies on foreign catalysts | 1 | Contradicted | Minor | High |
| E-06 | earlier self-catalyzed wires are defective or have a narrow window | 2 | Unsupported | Minor | Medium |
| E-07 | unavoidable interface disorder | 1 | Partially Supported | Minor | High |
| E-08 | foreign catalysts can introduce impurities | 1 | Supported | none | Medium |
| E-09 | a new growth scheme | 2 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Gül et al., Towards high mobility InSb nanowire devices, Nanotechnology 26, 215202 (2015) | full_text | confirmed |
| C-002 | So et al., Foreign-catalyst-free growth of InAs/InSb axial heterostructure nanowires on Si(111) by molecular-beam epitaxy, Nanotechnology 28, 135704 (2017) | abstract | confirmed |
| C-003 | Mandl et al., Crystal structure control in Au-free self-seeded InSb wire growth, Nanotechnology 22, 145603 (2011) | abstract | confirmed |
| C-004 | Arif et al., Growth of Self-Catalyzed InAs/InSb Axial Heterostructured Nanowires, Nanomaterials 10, 494 (2020) | full_text | confirmed |
| C-005 | Anandan et al., Crystal phase control in self-catalyzed InSb nanowires using basic growth parameter V/III ratio, J. Cryst. Growth 522, 30 (2019) | abstract | confirmed |
| C-006 | Dukhan et al., Study of In/GaAs nanodroplet formation in conditions of non-stationary supersaturation during droplet epitaxy, J. Phys.: Conf. Ser. 2086, 012005 (2021) | full_text | confirmed |
| C-007 | Dubrovskii and Leshchenko, Modeling the Radial Growth of Self-Catalyzed III-V Nanowires, Nanomaterials 12, 1698 (2022) | full_text | confirmed |
| C-008 | Dubrovskii et al., Asymptotic Stage of Self-Catalyzed Growth of III-V Nanowires by Molecular Beam Epitaxy, Tech. Phys. Lett. 50, 106 (2024) | abstract | confirmed |
| C-009 | Op het Veld et al., In-plane selective area InSb-Al nanowire quantum networks, Commun. Phys. 3, 59 (2020) | full_text | confirmed |
| C-010 | Op het Veld et al., Author Correction: In-plane selective area InSb-Al nanowire quantum networks, Commun. Phys. 4, 63 (2021) | full_text | confirmed |
| C-011 | F. Glas, Critical dimensions for the plastic relaxation of strained axial heterostructures in free-standing nanowires, Phys. Rev. B 74, 121302 (2006) | abstract | confirmed |
| C-012 | Bar-Sadan et al., Direct Imaging of Single Au Atoms Within GaAs Nanowires, Nano Lett. 12, 2352 (2012) | abstract | confirmed |
| C-013 | Breuer et al., Suitability of Au- and Self-Assisted GaAs Nanowires for Optoelectronic Applications, Nano Lett. 11, 1276 (2011) | abstract | confirmed |
| C-014 | Kammhuber et al., Conductance Quantization at Zero Magnetic Field in InSb Nanowires, Nano Lett. 16, 3482 (2016) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary material (S1-S6) not available: no arXiv ancillary files; publisher page returned HTTP 403. The published version was not read.
- Values read from SEM and EDS panels carry the reading uncertainties stated.
- The capacitance estimate is this review's own simplified electrostatics; it reads about 20% above the cited paper's model.
- Several sources were read as abstracts only; publisher and some repository hosts were blocked.
- The novelty search was brief.
