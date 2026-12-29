# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: (i) alpha-source fluence estimate, (ii) SRIM/Geant4 dose and DPA, (iii) cryogenic electrical characterization, (iv) SNSPD photon and dark counting. Ad hoc items were written for all four. They are marked as unverified judgement: no standard was opened in this run.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is code or analysis detail enough to repeat? | C-AVAILABILITY | simulations, Fig. 5 |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | fluence, dose, DPA, Tc, Isw |
| P-4 | Are uncertainties carried into derived values? | C-UNCERTAINTY | dose, DPA, Δ(Ib/Ic) |
| P-5 | Is the calibration of source and instruments described? | C-UNCERTAINTY | source activity, currents, thermometry |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS | control devices |
| P-7 | Were assignment and analysis protected against expectation? | C-CONTROLS | device allocation |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS | stability claims |
| P-9 | Is each processing step described? | C-PROCESSING | normalization, fits |
| P-10 | Is unprocessed data shown beside processed? | C-PROCESSING | Fig. 5 |
| P-11 | Do features survive other processing choices? | C-PROCESSING | Δ(Ib/Ic), slope fits |
| P-12 | Does evidence match the size of the claim? | C-EVIDENCE | resilience, application |
| P-13 | Is there more than one independent line of evidence? | C-EVIDENCE | headline |
| P-14 | Do conclusions match results? | C-EVIDENCE | abstract, Sec. IV |
| P-15 | Is any value beyond established limits? | C-EVIDENCE | Figs. 3-5 |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY | text, captions, figures |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY | fluence, Fig. 5c,d |
| P-18 | Do figures show what the text says? | C-CONSISTENCY | Figs. 4, 5 |
| P-19 | Do separate panels show separate data? | C-CONSISTENCY | Fig. 5a, b |
| P-20 | Sample size and unit of replication stated? | C-STATISTICS | two devices per group |
| P-21 | Effect sizes, not only thresholds? | C-STATISTICS | "no systematic degradation" |
| P-22 | Analysis choices and exclusions disclosed? | C-STATISTICS | Fig. 5c fit |
| P-23 | Is scatter consistent with the measurement? | C-STATISTICS | Figs. 4, 5 |
| P-24 | Is the fraction of nameplate activity reaching the sample justified (4π emission, self-absorption, foil, dosimetry)? | ad hoc, unverified judgement | Sec. II-B |
| P-25 | Are code versions, physics list, damage mode, Ed for each material and primary counts stated? | ad hoc, unverified judgement | Sec. II-C |
| P-26 | Is absolute detection efficiency (count rate at fixed optical power) compared before and after? | ad hoc, unverified judgement | Fig. 5 |
| P-27 | Is irradiation condition (temperature, bias) representative of use, with annealing considered? | ad hoc, unverified judgement | Sec. II-B, IV |
| P-28 | Is repeatability of Tc established by repeated cooldowns? | ad hoc, unverified judgement | Fig. 4c |

No core card was dropped.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on 34 references with a DOI (33 match; [5] first-author order differs from the Crossref record). Notices: [3] and [25] carry published corrections (background use only).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [28] | main support for He+ comparison and dose estimate | Sec. III-D | matches | none | high |
| [29] | support for He+ comparison (thesis) | Sec. III-D | not checked (no DOI) | none found | high |
| [34] | source of numbers for NbN neutron radiation hardness | Sec. I | matches | none | high |
| [40] | source of the alpha source specification | Sec. II-B | not checked (web page) | none found | high |
| [42] | basis of the silicon dose scale | Sec. III-D | not checked (web page) | none found | medium |
| [11] | semiconductor comparison | Secs. I, III-D | matches | none | medium |
| [32] | particle detection by nanowires | Sec. I | matches | none | medium |
| [41] | basis of NRT method | Sec. II-C | matches | none | medium (standard method; not deep-dived) |
| [35], [36], [37] | basis of simulation codes | Sec. II-C | matches | none | medium (standard codes; not deep-dived) |

Background, low priority: [1]-[10], [12]-[27], [30], [31], [33], [38], [39], [43], [44] (mismatch only [5]; [8], [9], [13], [15], [20], [24], [39] not checked).

- Placeholder or incomplete citations: none found.
- Uncited work a reader would expect: none named (none was verified in this run).
