# Review of "Solvent/Antisolvent-Driven Etching of 2D Layered Halide Perovskite Microcrystals toward Endo-Epitaxial Heterostructures"

| | |
|---|---|
| Paper | arXiv:2611.22529v1, with its Supporting Information |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper shows that acetonitrile/antisolvent mixtures cut well-defined cavities into 2D halide perovskite microcrystals, that hole size can be adjusted, that etching can be resumed, and that the method works across many compositions. Those results stand. The heterostructure claims are narrower than written: iodide material grows in the holes but also along outer edges, no interface measurement shows epitaxy, and the BA and Sn second phases emit far from the pure compounds they are named as. One tabulated AFM depth does not match the plotted profile. The activation energies are reported without uncertainty and are poorly determined. The closest prior work (Zhang et al., Nature 2026) already covered much of the control and etch-regrow route. The single most important point is that the regrown material's location, structure and composition are not established well enough for "confined, endo-epitaxial heterostructures".

**In plain language.** The authors can use a solvent mixture to make tiny rectangular pits in thin crystals, and they can control how big the pits get. They then grow a second material in the pits. The pits are convincing; that the second material sits only in the pits, fits the crystal atom for atom and has the stated composition is not yet shown.

## 2. What the paper establishes

- Cavity etching in PEA2PbBr4 by solvent/antisolvent, initiating on the top face (A-01, A-02), with walls along [100]/[010] (A-03).
- Size set by time, temperature and solvent ratio (B-01), with resumption over successive cycles (B-06), followed on individual crystals by microscopy and AFM.
- Extension to many compositions and four antisolvents (C-01, C-02, C-05).
- The host's peak PL position and out-of-plane lattice are unchanged (A-05, A-07, A-08, D-03).
- Faster etching of BA2PbBr4 than PEA2PbBr4 (B-11).

Methods done well: full size histograms for each condition; AFM of the same pit over successive steps; a simulation whose phenomenological nature the SI states.

## 3. Main problems

### 3.1 Critical

None. Every headline claim stands at least in a narrower form.

### 3.2 Major

#### I-1: Regrowth is neither confined to the cavities nor shown to be epitaxial (E-01, E-02)

Fig. 6d,f show a nearly continuous emitting rim around the crystal; S26 shows iodine at the rim; S28g shows rough growth over edges and surroundings. S26 aligned squares and the added reflections in S24 suggest oriented growth, but no in-plane or cross-interface measurement is shown. HRTEM evidence exists for the same pair grown in ligand-etched holes [C-001] and cannot be transferred to these walls. Resolution: before/after AFM of the same holes, an unetched-crystal regrowth control, and SAED or cross-section TEM across an interface.

#### I-2: The named BA and Sn heterostructures are not the named pure compounds (E-08)

The second PL bands are near 487 nm (S28d) and 555 nm (S28h). Pure (BA)2PbI4 emits at 525 nm and (BA)2SnI4 at 625 nm [C-002]; PEA2SnI4 near 626 nm [C-003]. The phases are most plausibly Br-alloyed (hypothesis; a composition map would test it). Resolution: EDS and XRD with pure reference spectra.

#### I-3: Sequential addition is asserted as a control without a series (E-10)

No cycle number or size-versus-cycle data are given. Resolution: the same marked holes after 1, 2, 3 and more additions.

#### I-4: Novelty and the route are stated more broadly than the prior work allows (F-01, F-02)

Zhang et al. [C-001] already reported time and temperature control of square holes, linear kinetics, activation energies, masked arrays and etch-regrow heterostructures including the three pairs made here. What is new here is the ligand-free solvent/antisolvent etchant, resumable etching, rectangular holes, and more compositions including double perovskites and n > 1. Resolution: state the difference against [24] directly.

#### I-5: Activation energies are not determined to the precision quoted (B-09)

Recomputed fits to the four points give 17.5 ± 8.8 and 19.0 ± 7.4 kJ/mol (1 s.e.); the 95% intervals (t = 4.30) are about ±38 and ±32 kJ/mol. The 30 °C BA and 40 °C PEA inputs disagree with their histogram labels or curves. The plotted 40 °C PEA 1 min width (0.73 µm, against 0.88 µm in S3g) matters: using 0.88 gives about 14 ± 15 kJ/mol. A value of 0–25 kJ/mol is typical of diffusion control [C-005], an alternative the paper does not address. Resolution: replicates, stirring or agitation series, corrected inputs.

#### I-6: The layer-by-layer topochemical mechanism is proposed without a test (D-02)

No step heights, spacer removal or defect correlation are measured. The cited reference [14] studies anion exchange [C-004]. Strain-driven initiation [C-001] and transport limitation are untested alternatives. Resolution: step-height statistics, strain or defect mapping, concentration and agitation dependence.

## 4. Minor and cosmetic points

- A-06: the PL shoulder narrows after etching, so "no change in peak profile" does not hold.
- B-02, B-03: size is not linear in temperature (concave) or acetonitrile content (convex).
- B-05, B-07: linearity holds for the optical population over 5–20 min; the 5 min data set in S5 and S6 is the same one, and 20 min lengths differ by 22%.
- B-08, B-10, B-12: arrest on termination, systematic rate rise and mask confinement are weaker than stated.
- C-03, C-04: dissolution times not shown; the cited BA2PbBr4 standard source reports iodides.
- D-05: a tabulated AFM depth does not match the profile it should come from. Fig. 5c gives about 24, 41, 43 and 67 nm at 2, 4, 6 and 11 min (±3 nm); Table S4 gives 23.4, 37.1, 52.0 and 67.4 nm. The 4 and 6 min curves coincide while the table differs by 15 nm. Overall deepening and every conclusion stand, but the authors should state the scan and line cut behind each value and supply the raw files.

![AFM cross-sections at successive times](figures/fig5c_crop.png)

*What to look at: the green (4 min) and blue (6 min) curves lie on each other, and their minima are near 30 nm (depth about 42 nm from a rim near 72 nm). From Fig. 5c of Singh et al., arXiv:2611.22529v1; cropped and enlarged.*

- D-01, D-04, D-06 to D-09: edges do recede in places; 4 and 6 min profiles coincide; the model agreement is a calibration; width deviations reach 0.15 µm (not ≤0.1); the depth rate falls from 11.7 to 3.1 nm/min, contrary to the SI.
- E-03: the 405–415 nm channel includes the 405 nm excitation.
- E-04, E-05, E-07, E-09, E-11: Br alloying and spatial selectivity are plausible but not measured quantitatively.
- E-06: the XRD does show added peaks near 16.2, 21.7, 27.1 and 32.6°, which supports the paper and should be reported.

![Top trace of Fig. S24](figures/figS24_top_trace.png)

*What to look at: small peaks beside the main reflections that the text says are absent. From Fig. S24 of Singh et al., arXiv:2611.22529v1; green heterostructure trace only, cropped and enlarged.*

- A-04: ensemble XRD cannot test the hole walls. A-09: the surface-energy source could not be read.
- Cosmetic: index labels in S15a repeat (003); Fig. 1c and S24 use different index conventions; two regrowth dilution factors are quoted (250× and about 500×); legend colours in S28d do not match; [13] and [15] lack years; [25] repeats [10].

## 6. References

[24] [C-001] supports the introduction's description of cavities and reports much of the control the paper calls restricted. [14] [C-004] supports only part of its use. SI [7] [C-002] reports iodides, not the bromide standard. [5] [C-006] could not be read.

## 7. Methods

Size statistics and AFM tracking are informative. Gaps: unstated number of crystals, no uncertainty on activation energies, a model tuned and not tested, regrown phases identified mostly by PL, an imaging window containing the laser line, and no data or code deposit found.

## 8. What would settle the open questions

1. SAED or cross-section TEM across a regrown interface, with EDS and XRD for all three pairs against pure references.
2. Before/after AFM of marked holes through regrowth cycles, plus regrowth on an unetched crystal.
3. Raw AFM files and line cuts behind Table S4.
4. Replicated kinetics with agitation and concentration series and stated E_a uncertainty.
5. A kMC prediction for a condition not used to tune it.
6. A direct comparison with [24].

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Solvent/antisolvent etching makes rectangular cavities | established |
| A-02: Initiation at the top surface | established |
| A-03: Walls along [100] and [010] | established |
| B-01: Size tuned by time, temperature, composition | established |
| B-06: Etching can be resumed | established |
| C-01: Works across compositions and antisolvents | established |
| E-01: Cavities are confined regrowth templates | established in part |
| E-02: Endo-epitaxial heterostructures | established in part |
| E-08: Three named heterostructures | established in part |
| E-10: Sequential addition controls regrowth | established in part |
| F-02: A route to internal heterointerfaces | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Rectangular cavities by solvent/antisolvent etching | 2 | Supported |  | High |
| A-02 | Initiation at the top surface | 1 | Supported |  | Medium |
| A-03 | Edges along [100] and [010] | 1 | Supported |  | Medium |
| A-04 | XRD after etching | 1 | Partially Supported | Minor | High |
| A-05 | PL peak position unchanged | 1 | Supported |  | High |
| A-06 | PL line shape unchanged | 1 | Contradicted | Minor | High |
| A-07 | AFM: flat top, rough floor | 1 | Supported |  | High |
| A-08 | Single-crystal character retained | 2 | Supported |  | Medium |
| A-09 | {100} surface energies | 1 | Cannot Evaluate | Minor | Low |
| B-01 | Size tuned by time, temperature, composition | 1 | Supported |  | High |
| B-02 | Linear in temperature | 1 | Partially Supported | Minor | High |
| B-03 | Linear in acetonitrile content | 1 | Contradicted | Minor | High |
| B-04 | Intermediate ratio needed | 1 | Supported |  | Medium |
| B-05 | Linear growth with time | 1 | Partially Supported | Minor | Medium |
| B-06 | Etching can be resumed | 2 | Supported |  | Medium |
| B-07 | Cycling matches continuous etching | 2 | Partially Supported | Minor | High |
| B-08 | Termination arrests morphology | 1 | Partially Supported | Minor | Medium |
| B-09 | Activation energies | 2 | Partially Supported | Major | High |
| B-10 | Rates rise systematically | 1 | Partially Supported | Minor | High |
| B-11 | Spacer changes absolute rate | 1 | Supported |  | Medium |
| B-12 | PMMA confinement | 2 | Partially Supported | Minor | Medium |
| C-01 | Scope across compositions and antisolvents | 2 | Supported |  | High |
| C-02 | Well-defined cavities in each case | 1 | Supported |  | Medium |
| C-03 | Double perovskites dissolve faster | 2 | Partially Supported | Minor | Medium |
| C-04 | Reference patterns for XRD | 1 | Contradicted | Minor | Medium |
| C-05 | Four antisolvents | 1 | Supported |  | High |
| D-01 | No edge or side-facet initiation | 2 | Partially Supported | Minor | Medium |
| D-02 | Layer-by-layer topochemical mechanism | 2 | Unsupported | Major | Medium |
| D-03 | Height preserved initially | 1 | Supported |  | High |
| D-04 | Shallow pit deepens and steepens | 2 | Partially Supported | Minor | High |
| D-05 | Stepwise deepening between 4 and 6 min | 2 | Contradicted | Minor | High |
| D-06 | Simulation matches experiment | 2 | Partially Supported | Minor | High |
| D-07 | Width deviations within 0.1 µm | 1 | Contradicted | Minor | High |
| D-08 | Depth rate does not decrease | 2 | Contradicted | Minor | High |
| D-09 | kMC insight into mechanism | 2 | Partially Supported | Minor | High |
| E-01 | Cavity-templated, confined regrowth | 2 | Partially Supported | Major | High |
| E-02 | Endo-epitaxial heterostructures | 2 | Partially Supported | Major | Medium |
| E-03 | Spatial map by confocal channels | 1 | Unsupported | Minor | Medium |
| E-04 | Blue shift from Br alloying | 2 | Partially Supported | Minor | Medium |
| E-05 | Larger domains nearly pure iodide | 2 | Partially Supported | Minor | Medium |
| E-06 | No new XRD peaks | 1 | Contradicted | Minor | High |
| E-07 | Iodine localized in regrown region | 1 | Partially Supported | Minor | Medium |
| E-08 | Three heterostructure compositions | 2 | Partially Supported | Major | High |
| E-09 | New phase occupies etched regions | 1 | Partially Supported | Minor | Medium |
| E-10 | Sequential addition controls regrowth | 2 | Partially Supported | Major | High |
| E-11 | Spatially selective iodide formation | 2 | Partially Supported | Minor | Medium |
| F-01 | Prior control highly restricted | 2 | Partially Supported | Major | High |
| F-02 | A route to internal heterointerfaces | 2 | Partially Supported | Major | High |
| F-03 | Description of prior work | 1 | Supported |  | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang et al., Nature 2026, doi:10.1038/s41586-025-09949-1 (accepted manuscript) | full_text | confirmed |
| C-002 | Mitzi, Chem. Mater. 1996, doi:10.1021/cm9505097 | abstract | confirmed |
| C-003 | Kahmann et al., arXiv:2104.10393v1 | full_text | confirmed |
| C-004 | Schleusener et al., Adv. Mater. 2024, doi:10.1002/adma.202402924 (repository copy) | full_text | confirmed |
| C-005 | Renard et al., arXiv:0801.0543v1 | full_text | confirmed |
| C-006 | Shi et al., Nature 2020, doi:10.1038/s41586-020-2219-7 | metadata | unverified |

## Appendix C: Limits of this review

- Reference [5] could not be read (paywall; the open repository copy is blocked by this run's network).
- SI reference [7] was read as an abstract only. The published versions of [24] and [14] were not opened.
- Four of the paper's references were on the in-depth list ([5] could not be read; SI [7] was read as an abstract); the rest of its reference list was checked as records only.
- Figure values were read from the embedded images; heights ±2–3 nm, sizes a few hundredths of a micrometre.
- No raw data or code was available. No person has checked this review.
