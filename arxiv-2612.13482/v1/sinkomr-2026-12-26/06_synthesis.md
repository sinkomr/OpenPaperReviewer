# Review of "Controlling fiber network structure and dynamics with active fluid"

| | |
|---|---|
| Paper | arXiv:2612.13482, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper drives a fascin-crosslinked actin network with a microtubule-kinesin active fluid and varies the fascin and motor concentrations. The central observations hold: activity restructures the network; at 0.5 µM fascin coarsening starts after about 2 h; more fascin gives finer final networks and longer-ranged, eventually oscillating motion; more motor gives more heterogeneous networks. The mechanistic statements go further than the data. The main one is the motor "threshold" below which microtubules are arrested: it rests on two concentrations, and at the lower one the alignment is still decaying when the 30 min record ends, so arrest cannot be told from a slower instability. An upper fascin bound for oscillations, a two-step percolation sequence and the inaccessibility of the structures by other routes are also not shown.

**In plain language.** The researchers stirred a soft web of protein fibres from inside using molecular motors. Stronger stirring and weaker glue gave a coarser, more uneven web, and enough glue made the whole web slosh back and forth. That weak motors are unable to stir the web at all is not yet shown; they may only be slower.

## 2. What the paper establishes

- Active flows assemble and restructure the actin-fascin network (B-01), with a fascin-free control that stays unchanged and a motor dose series.
- At 0.5 µM fascin, about 2 h pass before coarsening begins, ending in a heterogeneous bundled network (B-02, C-04). An earlier study of the same composite saw a similar lag [C-001].
- Final meshworks are finer at higher fascin (B-03), and velocity correlation grows from about 0.1 mm to about 1.7 mm, with regular oscillation shown at 1.5 µM (C-01, C-08).
- Final intensity variation rises steadily, close to linearly, with motor concentration and the pore distribution broadens (D-01, D-04, D-06).
- At 70 nM KSA the sheet buckles out of plane (D-03, E-04); at 250 nM it bends in plane and becomes disordered within minutes (E-05, E-06, F-08), in line with the motor-controlled transition reported without actin [C-002].

Method strengths: the same samples are followed by time lapse and imaged in three dimensions; both channels are imaged together at early times; the fascin-free control and the two concentration series are informative designs.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Motor threshold and arrest are not distinguished from slower kinetics (E-01, E-08, E-09)

Only 70 and 250 nM KSA have early-time data, one example each. At 70 nM the MT alignment Q stays near its start for about 15 min, then falls from 0.40 to 0.19 and is still falling at 30 min (Fig. 5A). If the instability rate scales with motor concentration c or c², the roughly 2 min seen at 250 nM becomes about 7 to 26 min at 70 nM before any elastic slowing (an estimate that assumes fixed geometry and viscosity). The network also restructures below the proposed threshold: it buckles, its CV is higher than at 25 nM and it is thinner (Fig. 4B, 4E). The data do show different early pathways at the two concentrations: at 70 nM the sheet contracts, the two filament types colocalize and the in-plane instability is far slower. The authors can also point to the 22 h structures, flat at 25 nM and still orderly wrinkled at 70 nM; these favour little restructuring at low motor levels but do not follow the MTs, so arrest by the mesh stays open. A related system without actin shows both static buckling at low motor levels and buckling that later turns turbulent [C-003]. Hours-long records at 70 nM and at several values up to 250 nM, showing where Q saturates, would settle it.

#### I-2: "Unique" and "not accessible" structures are not tested against other routes (B-08, F-01)

The passive comparison is each sample about 1 h after loading; at low fascin its pores could not be measured. No passive network is analysed at 22 h or under another assembly protocol. Of the two cited passive benchmarks, one fits distance distributions with Weibull and Gamma forms without stating in its abstract that they are peaked [C-010]; the other could not be judged [C-011, unverified]. Theory predicts that passive bundled morphology depends strongly on assembly kinetics [C-017, abstract]. What is shown: active flows give broader pore distributions than the samples had before activation. Matched no-ATP and alternative-kinetics samples through the same analysis would decide it.

#### I-3: No upper fascin limit for oscillations is observed (F-05)

The highest sample, 2.0 µM, is reported to coarsen and oscillate like the others (p. 3). It coarsens least and becomes coherent late (Fig. S3, after about 3 h), a trend but not a limit. The discussion nevertheless states a finite concentration range and that networks become too stiff at too high fascin. No sample above 2.0 µM is reported. Only the lower onset is observed. Samples at higher fascin with v_y traces would settle it.

#### I-4: The two-step bundling-then-percolation sequence is not measured (F-03)

The time series give intensity CV and velocity correlation length, which leave the baseline together after about 2 h. No direct connectivity measure against time is shown (the correlation length is an indirect one and rises together with CV), so neither the order of the two steps nor a percolation time is established. The earlier study measured cluster growth, but in a pre-bundled sample [C-001]. A largest-cluster analysis of time-resolved 3D stacks would settle it.

## 4. Minor and cosmetic points

- Pore sizes are called diameters; Fig. 2G-H plot radii, so diameters are about twice the quoted values (B-04, B-05).
- "Nearly flat" pore distributions: at 0.5 µM the large-radius part is isolated single pores; in Fig. S2 only the tail is level (B-06, B-07).
- "Almost seven-fold" is about 5.5-fold in CV; "∼50%" holds only from about 0.5 h, and is about 2.5-fold from the first frames (C-02, C-06).
- "System size of ∼2 mm": the chamber is 4 mm × 18 mm and the imaged width, from the Fig. 3A scale bar, about 3.5 mm (C-07).
- The 0.8 µM correlation length keeps rising after 2 h (C-05). Oscillation traces for 1.0 and 2.0 µM are not shown (C-09).
- Initial homogeneity against final heterogeneity is not strictly monotonic (B-09); the gradual against delayed pathway picture omits the delayed dynamics at 2.0 µM (C-10).
- Final thickness is not monotonic in motor concentration (D-05); its definition disagrees with the visible 25 nM slab (Topic 3).
- Neither stiffness nor stress is measured, so "tune the viscoelasticity" and "active stress dominated passive stiffness" are statements about concentrations (A-04, D-07).
- The rigidity link and the contrast with actomyosin structures are not demonstrated (F-06, F-02).
- Refs 43 and 44 do not show low-ATP buckling; ref 45 does (F-07). Refs 46-48 do not, in their abstracts, address the stated limit of elastomer models (F-09).
- Actin rotation rests on a video not supplied (E-07).
- The Fig. 5 caption describes panels that are not there and wrong views (E-10). Lowest KSA is 25 nM in Results and 30 nM in Methods (A-05). Also: "brown line" for the black 25 nM histogram, a broken reference "ṙeffig:...", and "Supplementary Fig. 2" where Fig. S3 is meant.

## 6. References

Refs 8, 9 (abstract), 13, 15, 16, 33 and 45 support the use made of them. Refs 18 (abstract), 32 and 43 support in part. Ref 44 does not support the low-ATP statement. Ref 26 (abstract) supports in part; ref 25 could not be judged. Refs 31 and 46-48 (abstracts) do not support the specific statements. Ref 8 also already reports a 2 h lag from an unbundled state, flow-driven percolation and width-dependent oscillations; a reader would want the present results placed against these.

## 7. Methods

- Replication is not stated for any condition, and the two series differ in PEP level.
- Controls: the fascin-free active sample and dose series are sound; a no-ATP sample at 22 h is absent.
- Image quantities: trends are clear; thresholds, fields of view and smoothing widths are not given.
- Velocimetry: the contrasts are large and robust; settings are missing and the field of view is given only by a scale bar.
- Early-time analysis: the 30 min window is too short for the threshold claim; the correlation is not defined.
- No data or code statement; the videos are not on arXiv.

## 8. What would settle the open questions

1. Long-time early-kinetics records at 70 nM and intermediate KSA values (I-1).
2. Fascin above 2.0 µM with v_y traces (I-3).
3. No-ATP and alternative-kinetics networks through the same pore pipeline (I-2).
4. Connectivity against time at 0.5 µM, in repeats (I-4).
5. Replicate counts, analysis parameters, corrected text and captions, deposited videos and data.

There is no Critical finding. Items 1-4 are the smallest set that resolves the Major ones; each could instead be met by narrowing the statement.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: activity assembles and restructures the network | established |
| B-02: low fascin, bundling after an induction time | established |
| B-03: more fascin, finer meshwork | established |
| C-01: longer-ranged coherence up to global oscillations | established |
| D-01: more motor, more heterogeneous networks | established |
| E-01: below a critical motor level MTs are arrested | established in part |
| F-01: unique structures and actuated dynamics | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | No biochemical actin-MT interaction | 1 | Supported |  | Medium |
| A-02 | Active stress magnitude | 1 | Supported |  | Medium |
| A-03 | Stress rises with motor concentration | 1 | Supported |  | High |
| A-04 | Passive and active stresses tuned independently | 2 | Partially Supported | Minor | Medium |
| A-05 | Lowest motor concentration | 1 | Contradicted | Cosmetic | High |
| B-01 | Activity assembles and restructures the network | 1 | Supported |  | High |
| B-02 | Bundling after an induction time at low fascin | 2 | Supported |  | Medium |
| B-03 | More fascin, finer final meshwork | 1 | Supported |  | Medium |
| B-04 | Initial pore size given as diameter | 1 | Contradicted | Minor | High |
| B-05 | Final pore size given as diameter | 1 | Contradicted | Minor | High |
| B-06 | Flat pore distribution at 0.5 µM | 2 | Partially Supported | Minor | Medium |
| B-07 | Flat distribution over a wide field | 2 | Partially Supported | Minor | Medium |
| B-08 | Morphologies inaccessible to conventional methods | 2 | Partially Supported | Major | Medium |
| B-09 | Homogeneous initial state, heterogeneous final state | 2 | Partially Supported | Minor | Medium |
| C-01 | Coherence grows with fascin up to global oscillations | 2 | Supported |  | Medium |
| C-02 | Seven-fold increase at 0.5 µM | 1 | Contradicted | Minor | Medium |
| C-03 | Correlation length at 0.5 µM | 1 | Supported |  | Medium |
| C-04 | Two-hour induction delay | 2 | Supported |  | Medium |
| C-05 | Linear rise then plateau at 0.8 µM | 1 | Partially Supported | Minor | Medium |
| C-06 | Fifty per cent increase at 1.5 µM | 1 | Partially Supported | Minor | Medium |
| C-07 | System size of about 2 mm | 1 | Contradicted | Minor | Medium |
| C-08 | Periodic edge velocity at 1.5 µM | 2 | Supported |  | High |
| C-09 | Same behaviour at 1.0 and 2.0 µM | 2 | Partially Supported | Minor | Medium |
| C-10 | Fascin selects the kinetic pathway | 2 | Partially Supported | Minor | Medium |
| D-01 | More motor, more heterogeneous networks | 2 | Supported |  | Medium |
| D-02 | Minimal remodelling at 25 nM | 1 | Supported |  | Medium |
| D-03 | Out-of-plane bend pattern at 70 nM | 2 | Supported |  | High |
| D-04 | Linear rise of intensity variation | 2 | Supported |  | Medium |
| D-05 | Thickness decreases with motor concentration | 1 | Partially Supported | Minor | High |
| D-06 | Pore distribution widens with motor concentration | 1 | Supported |  | High |
| D-07 | Active stress dominated passive stiffness | 2 | Unsupported | Minor | Medium |
| E-01 | Motor threshold and arrest | 2 | Partially Supported | Major | Medium |
| E-02 | Increasing actin-MT correlation at 70 nM | 2 | Supported |  | Medium |
| E-03 | Bend instability incomplete at 70 nM | 2 | Supported |  | Medium |
| E-04 | Well-defined wavelength | 2 | Supported |  | Medium |
| E-05 | In-plane instability then chaos at 250 nM | 1 | Supported |  | Medium |
| E-06 | Colocalize then decorrelate at 250 nM | 1 | Supported |  | High |
| E-07 | Actin rotates with the bend instability | 2 | Cannot Evaluate | Minor | Low |
| E-08 | Threshold to restructure rigid networks | 2 | Partially Supported | Major | Medium |
| E-09 | Suppression and caging below threshold | 2 | Partially Supported | Major | Medium |
| E-10 | Figure 5 caption layout | 1 | Contradicted | Cosmetic | High |
| F-01 | Unique structures and actuated dynamics | 2 | Partially Supported | Major | Medium |
| F-02 | Distinct from actomyosin structures | 2 | Unsupported | Minor | Low |
| F-03 | Two-step assembly with percolation | 2 | Unsupported | Major | Medium |
| F-04 | Largest pore comparable to active correlation length | 2 | Supported |  | Medium |
| F-05 | Finite fascin window for oscillations | 2 | Unsupported | Major | High |
| F-06 | Onset of oscillations and rigidity | 2 | Unsupported | Minor | Medium |
| F-07 | Out-of-plane buckling at low ATP | 1 | Partially Supported | Minor | High |
| F-08 | Transition from out-of-plane to in-plane | 2 | Supported |  | Medium |
| F-09 | Limits of active-elastomer models | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Berezney, S. Ray, I. Kolvin, F. Brauns, S. Chen, M. Bowick, S. Fraden, V. Vitelli, and  | full_text | confirmed |
| C-002 | B. Najma, M. Varghese, L. Tsidilkovski, L. Lemma, A. Baskaran, and G. Duclos, Competing in | full_text | confirmed |
| C-003 | A. Senoussi, S. Kashida, R. Voituriez, J.-C. Galas, A. Maitra, and A. Estevez-Torres, Tuna | full_text | confirmed |
| C-004 | T. Strübing, A. Khosravanizadeh, A. Vilfan, E. Bodenschatz, R. Golestanian, and I. Guido, | full_text | confirmed |
| C-005 | D. A. Gagnon, C. Dessi, J. P. Berezney, R. Boros, D. T.-N. Chen, Z. Dogic, and D. L. Blair | full_text | confirmed |
| C-006 | R. Adkins, I. Kolvin, Z. You, S. Witthaus, M. C. Marchetti, and Z. Dogic, Dynamics of acti | full_text | confirmed |
| C-007 | P. Chandrakar, M. Varghese, S. Aghvami, A. Baskaran, Z. Dogic, and G. Duclos, Confinement  | full_text | confirmed |
| C-008 | Y. Fan, K.-T. Wu, S. A. Aghvami, S. Fraden, and K. S. Breuer, Effects of confinement on th | full_text | confirmed |
| C-009 | J. Berezney, B. L. Goode, S. Fraden, and Z. Dogic, Extensile to contractile transition in  | full_text | confirmed |
| C-010 | F. Cavanna and J. Alvarado, Quantification of the mesh structure of bundled actin filament | abstract | corrected |
| C-011 | B. Grooman, I. Fujiwara, C. Otey, and A. Upadhyaya, Morphology and Viscoelasticity of Acti | abstract | unverified |
| C-012 | P. Ronceray, C. P. Broedersz, and M. Lenz, Fiber networks amplify active stress, Proceedin | abstract | confirmed |
| C-013 | Y. L. Han, P. Ronceray, G. Xu, A. Malandrino, R. D. Kamm, M. Lenz, C. P. Broedersz, and M. | abstract | confirmed |
| C-014 | K. Malakar, A. Countryman, and B. Chakraborty, Rectification of stress by fiber networks:  | abstract | confirmed |
| C-015 | G. Livne, S. Gat, S. Armon, and A. Bernheim-Groswasser, Self-assembled active actomyosin g | abstract | confirmed |
| C-016 | M. Levanon, N. S. Goldberg, D. Cohen, E. Bouchbinder, R. M. Adar, and A. M. Tayar, Active- | abstract | confirmed |
| C-017 | G. Foffano, N. Levernier, and M. Lenz, The dynamics of filament assembly define cytoskelet | abstract | confirmed |
| C-018 | S. Bolte and F. P. Cordelières, A guided tour into subcellular colocalization analysis in  | abstract | confirmed |
| C-019 | A. Sciacchitano, Uncertainty quantification in particle image velocimetry, Measurement Sci | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Videos 1-4 were not available; E-07 could not be judged and statements about motion in E-01, E-04 and E-05 rest partly on still figures.
- Ref 25 was read as an abstract only (publisher host blocked in this run). Refs 9, 18, 26, 31 and 46-48, and the two methods benchmarks [C-018, C-019], were read as abstracts only.
- Refs 8, 13, 15, 16, 32, 33, 43, 44 and 45 were read as arXiv versions, not the published ones; the passages bearing on each point were read, not the whole paper.
- Values read from plots carry the reading uncertainties given in the extraction.
- No raw images or data were available.
