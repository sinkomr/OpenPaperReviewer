# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that carry the headline: in situ aberration-corrected STEM (HAADF) imaging and irradiation; dislocation-energy and climb modelling; electron-beam damage estimates; DFT/atomistic calculations. Ad hoc items were written for the first three. DFT details were not given separate items. All core cards apply.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available, including the movies? | C-AVAILABILITY | whole paper |
| P-2 | Do samples, values and units agree across text, figures, captions and supplement? | C-CONSISTENCY | whole paper |
| P-3 | Can derived numbers be recomputed from the inputs given? | C-CONSISTENCY | Figs. 4, S13, S15, S18; S8-S10 text |
| P-4 | Do the figures show what the text says? | C-CONSISTENCY | Figs. 2, 3, S8 |
| P-5 | Is there a control (irradiation off the core, imaging dose only, beam off)? | C-CONTROLS | Figs. 2, 3, S8 |
| P-6 | Are ordinary alternatives for each interpretation tested by measurement? | C-CONTROLS | mechanism |
| P-7 | Is the evidence in proportion to claims of arbitrary, general control? | C-EVIDENCE | abstract, conclusion |
| P-8 | Is every width-measurement and selection step described? | C-PROCESSING | Figs. 2, 3, S16, S17 |
| P-9 | How many dislocations and attempts, and how were shown examples chosen? | C-STATISTICS | whole paper |
| P-10 | Is the scatter consistent with the quoted error bars? | C-STATISTICS | Figs. 2I, S16H, S17H |
| P-11 | Do quantities carry uncertainties that are propagated? | C-UNCERTAINTY | widths, angles, η, τ, SFE |
| P-12 | Are maximum transferred energies, thresholds and the displacement (not only sputtering) dose evaluated for the actual stationary exposure? Benchmark: relativistic elastic kinematics and the Susi review [C-013] | ad hoc (beam damage) | p. 6; S8, S10 |
| P-13 | Are the climb driving force and step tied to the number of point defects absorbed (osmotic force)? Benchmark: derivation from conservation of atoms; textbook recollection, unverified | ad hoc (dislocation theory) | pp. 5-6 |
| P-14 | Is the probe position and drift during each exposure recorded, and the beam size at the specimen measured? | ad hoc (in situ STEM); unverified judgement | Figs. 2, 3, S5 |

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 23-25 | sole support for "only stochastic motion"; REDR limit | pp. 2, 6 | 24, 25 match; 23 not checked (no identifier in the paper) | none found for 24, 25 | high |
| 26-30 | SF ribbon structure; ">2 nm never observed" | pp. 2-4; Fig. 3 | 26, 27, 28 match; 29 found (doi:10.1103/23ns-6ttl); 30 found (doi:10.1080/14786435.2013.797617) | none found | high |
| 27 | source of the dissociation reaction and growth climb behaviour | pp. 2, 3 | matches | none found | high |
| 29, 36 | parallel-beam irradiation induces little change | p. 6 | 29, 36 found | none found | medium |
| 31 | 7-ring climb during growth | p. 4 | unpublished; cannot be checked | - | medium |
| 32, 33 | agreement of fitted η with experiment | p. 6 | 32 mismatch: year is 2003, not 2021; 33 matches | none found | high |
| 33, 34 | 300 keV displaces N, not Ga | p. 6; S8 | match | none found | medium |

Background, low priority: refs 1-22, 35, 37-67. Records of 12, 13, 14, 35 match; ref 16 matches and carries a published correction (doi:10.1038/s42254-019-0096-5), which no claim here depends on. The others were not checked.

Incomplete citations: ref 31 is "unpublished", with no accessible text.

Relevant work not cited: X. Li et al., Nat. Commun. 17, 7673 (2026), electron-beam-driven glide-to-climb transitions of dislocations in perovskites, controlled by pulsing the beam [C-012]. A reader would expect it beside the claim that beam irradiation had only produced stochastic motion.
