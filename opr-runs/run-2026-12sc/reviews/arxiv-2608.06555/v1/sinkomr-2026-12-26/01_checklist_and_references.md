# Phase 1: Checklist and reference triage

## Part A: Checklist

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | SS 2–4 |
| P-3 | Does each quantity carry an uncertainty with its origin? | C-UNCERTAINTY | Figs. 2–4, S2 |
| P-4 | Are calibration and model assumptions carried into derived values (λ_L, B_u)? | C-UNCERTAINTY | SS 4 |
| P-5 | Is there a comparison where the effect should be absent (T > Tc)? | C-CONTROLS | Figs. 2–5, S7 |
| P-6 | Are ordinary alternatives tested for each headline interpretation? | C-CONTROLS | Figs. 4, 5 |
| P-7 | Is each processing step (windowing, peak selection) stated? | C-PROCESSING | SS 2 |
| P-8 | Do results survive reasonable processing choices? | C-PROCESSING | Figs. S9, S1 |
| P-9 | Is the evidence proportionate and are conclusions matched to results? | C-EVIDENCE | abstract, conclusions |
| P-10 | Same conditions and values everywhere? | C-CONSISTENCY | all |
| P-11 | Can derived numbers be recomputed? | C-CONSISTENCY | Figs. 3, S3 |
| P-12 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3–5, S20 |
| P-13 | Number of independent devices/repeats? | C-STATISTICS | Fig. 3 |
| P-14 | Does scatter match the quoted uncertainties? | C-STATISTICS | Figs. 3B, S3 |
| P-15 | Are the f_ESR–field pairs consistent with the NV ground-state Hamiltonian? | ad hoc (NV magnetometry; C-002) | captions |
| P-16 | Is the spin-wave/direct-field interference reading of fringes unambiguous (sign of k, other modes)? | ad hoc (NV spin-wave imaging; C-001) | Figs. 4, 5, S8 |
| P-17 | Is λ_L consistent between datasets on one film? | ad hoc (Meissner spin-wave dispersion; C-001) | Figs. 2–4 |
| P-18 | Are anisotropy values consistent with low-temperature YIG? | ad hoc (YIG FMR; C-003) | SS 4 |

The statistics card's sample-size and analysis-choice items apply only in this limited form (no hypothesis tests); effect-size and threshold items are dropped. The two card items on randomisation/blinding and on duplicated panels (P-style items) were considered: randomisation does not apply; no repeated panels were noticed.

Techniques: NV scanning magnetometry of spin waves (P-15, P-16), superconductor-modified dispersion modelling (P-17), YIG anisotropy (P-18).

## Part B: Reference triage

Record checks by identifier lookup in this run.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [21] Borst et al., Science 382, 430 (2023) | theoretical basis and method; prior experiment | intro, Sec. IV, supp [2] | matches (arXiv:2307.07581) | none seen | high |
| [24] Yu & Bauer, PRL 129, 117201 (2022) | theoretical basis | intro, Sec. IV | matches | none seen | medium |
| [14] Stigloher et al., PRL 117, 037204 (2016) | background (index by thickness) | intro | matches | none seen | medium |
| [39] Lee et al., Appl. Phys. A 130, 504 (2024) | benchmark for λ_L | Sec. IV | matches | none seen | medium |
| [40] Yu et al., IEEE TAS 15, 44 (2005) | benchmark for λ_L | Sec. IV | matches | none seen | medium |
| supp [6] Serha et al., npj Spintronics 2, 29 (2024) | source of Bc; support for B_u sign change | SS 4, Table S1 | matches | correction (doi:10.1038/s44306-025-00073-4) | high |
| supp [5] Dubs et al. (2020) | room-temperature B_u | SS 4 | not checked | not checked | medium |

Other references ([1]–[13], [15]–[20], [22], [23], [25]–[38], [41]–[43], supp [1], [3], [4], [7]–[9]) are background or standard methods, low priority, not checked.

Incomplete citations: supp [9] "Spin Waves: Theory and Applications (Springer US, Boston, MA, 2009)" is printed without authors.

Relevant uncited work: none that a claim depends on. [21] itself already reports temperature-tunable spin-wave wavelength under a superconductor and laser-induced local refraction; the paper cites [21] only for the dispersion modification.
