# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: dI/dV spectroscopy and line cuts (ad hoc items P-20 to P-23), slab tight-binding/BdG simulation (P-24 to P-27). Growth and STEM: no ad hoc items.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is simulation code or a full description available? | C-AVAILABILITY 2 | pp. 4-6 |
| P-3 | Do quantities carry uncertainties? | C-UNCERTAINTY 1 | p. 3, Figs. 2-3 |
| P-4 | Are they carried into derived values? | C-UNCERTAINTY 2 | E_C, fits |
| P-5 | Is the energy scale and resolution calibrated? | C-UNCERTAINTY 3 | p. 3 |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS 1 | Figs. 2-3 |
| P-7 | Blinding, randomisation or fixed analysis? | C-CONTROLS 2 | whole paper |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | pp. 3-6 |
| P-9 | Are processing steps described? | C-PROCESSING 1 | overlays |
| P-10 | Are unprocessed data shown? | C-PROCESSING 2 | Figs. 2-3 |
| P-11 | Do features survive processing choices? | C-PROCESSING 3 | Figs. 1-3 |
| P-12 | Is the evidence in proportion to each claim? | C-EVIDENCE 1 | p. 6 |
| P-13 | Independent lines of evidence? | C-EVIDENCE 2 | pp. 5-6 |
| P-14 | Do conclusions match results? | C-EVIDENCE 3 | abstract, summary |
| P-15 | Are values within established limits? | C-EVIDENCE 4 | Fig. 6 gaps |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY 1 | all |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | p. 6 |
| P-18 | Do figures show what the text says? | C-CONSISTENCY 3 | all |
| P-19 | Do separate measurements show separate data; number of samples and choice of spectra stated; scatter in keeping with noise? | C-CONSISTENCY 4, C-STATISTICS 1, 3, 4 | Figs. 1-3 |
| P-20 | Is energy resolution measured on a reference spectrum? | ad hoc; unverified judgement | p. 3 |
| P-21 | Do band features shift rigidly with the assigned chemical potential? | ad hoc; unverified judgement | Figs. 2-3 |
| P-22 | Are wide-range and gap-range spectra taken at the same positions? | ad hoc; unverified judgement | Figs. 2-3 |
| P-23 | Are tip condition and setpoint stated and constant? | ad hoc; unverified judgement | methods |
| P-24 | Is the BdG Hamiltonian particle-hole symmetric as written? | ad hoc; unverified judgement | Eq. 11 |
| P-25 | Are model inputs equal to measured values where measurements exist? | ad hoc; unverified judgement | Figs. 4-6 |
| P-26 | Are free parameters stated, justified and varied? | ad hoc; unverified judgement | Ld, η, Δ0 |
| P-27 | Does the test of an alternative model implement that alternative? | ad hoc; unverified judgement | Eq. 15 |

C-STATISTICS 2 (effect sizes against thresholds) dropped: no statistical tests.

## Part B: Reference triage

Record checks were run with verify_citations.py on DOIs that this review constructed from the printed volume and page, because the list prints none.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 16 | basis of the tight-binding model | p. 4 | matches | high |
| 18 | basis of gap-decay form | p. 5 | matches | medium |
| 19 | background; earlier bulk and surface gaps | p. 2 | matches | medium |
| 20 | prior result the work revisits | p. 2 | matches | high |
| 33-35 | "previously observed single broad peak" | p. 3 | match | medium |
| 36 | warping terms | p. 4 | matches | medium |
| 39 | support for bulk/surface superposition | p. 6 | matches | high |
| 40 | support for double gap | p. 6 | matches | medium |
| 30, 31 | material background; band structure | p. 2 | match | low |

Other references, background, low priority: 1-15, 17, 21-29, 32, 37, 38, 41-43. Records matched except: 4, 5, 27 not checked (lookup refused, HTTP 429); 7, 11, 29, 41 not checked (the DOI constructed here did not resolve to the cited work, which says nothing about the reference); 10 not checked (no identifier). No notice was reported for any record looked up.

Placeholder or missing citations: none seen.

Uncited work a reader would expect: D. Flötotto et al., Sci. Adv. 4, eaar7214 (2018), which reports proximity gaps on both surface and bulk states of a topological-insulator film on an s-wave superconductor.
