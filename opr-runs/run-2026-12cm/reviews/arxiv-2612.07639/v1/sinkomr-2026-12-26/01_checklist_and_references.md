# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: particle imaging and tracking; correlation functions and spectra of trajectories; structure factor and order parameters; MSD; size scaling. Ad hoc items are written for time-crystal criteria, glass dynamics and structural order parameters.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY | G, P, f_Bragg, S(f) |
| P-3 | Are samples and values the same everywhere? | C-CONSISTENCY | all |
| P-4 | Do derived numbers follow from the given values? | C-CONSISTENCY | p. 2–6 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–4 |
| P-6 | Are separate panels separate data? | C-CONSISTENCY | Figs. 1–3 |
| P-7 | Is there a control where the effect is absent? | C-CONTROLS | rotation |
| P-8 | Blinding or randomisation? | C-CONTROLS | runs |
| P-9 | Are alternatives tested by measurement? | C-CONTROLS | time crystal, glass |
| P-10 | Is evidence strong enough for tier-3 claims? | C-EVIDENCE | headline |
| P-11 | Is there an independent line of evidence? | C-EVIDENCE | headline |
| P-12 | Do conclusions match results? | C-EVIDENCE | abstract, discussion |
| P-13 | Is any value beyond established limits? | C-EVIDENCE | all |
| P-14 | Is each processing step described? | C-PROCESSING | G, S(f), S(q), P |
| P-15 | Are raw data shown beside processed data? | C-PROCESSING | trajectories |
| P-16 | Do features survive other processing choices? | C-PROCESSING | l_W, t*, windows |
| P-17 | Number of independent runs stated? | C-STATISTICS | all |
| P-18 | Effect sizes with intervals? | C-STATISTICS | P, ω, α |
| P-19 | Analysis choices disclosed? | C-STATISTICS | representative particles |
| P-20 | Does scatter fit the measurement? | C-STATISTICS | Figs. 2, 4 |
| P-21 | Are uncertainties stated? | C-UNCERTAINTY | f_p, α, P |
| P-22 | Are they propagated? | C-UNCERTAINTY | α |
| P-23 | Is calibration described? | C-UNCERTAINTY | imaging |
| P-24 | Is long-time order shown over many periods, with its behaviour at large size? Benchmark: Watanabe and Oshikawa (doi:10.1103/PhysRevLett.114.251603) define time order in the large-volume limit. | ad hoc (time crystal) | p. 2, 6 |
| P-25 | Is rigidity tested by perturbation, with random phase over repeats? Benchmark: the authors' Ref. [15] applies both tests (arXiv:2603.09649). | ad hoc (time crystal) | p. 2–3 |
| P-26 | Does the MSD or a relaxation function show a plateau or arrest in the state claimed to be glassy? Benchmark: Verstraten et al. (arXiv:2006.08786) describe glass MSD saturation. | ad hoc (glass) | Fig. 1b |
| P-27 | Does the order parameter have a stated baseline for an isotropic structure? Benchmark: Ref. [15] states a window of 10° (arXiv:2603.09649). | ad hoc (structure) | Eq. (2) |

No core item dropped.

## Part B: Reference triage

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [15] | setup, spacetime-crystal limit, γ | p. 1–3, 6 | matches | none seen | high |
| [23] | flower boundary, γ | p. 2, 6 | matches | none seen | high |
| [5] (with [3,4]) | no-go theorems | p. 1 | matches | none seen | medium |
| [8] (with [10–12]) | quantum realisations | p. 1 | matches | none seen | medium |
| [12] | quantum realisation | p. 1 | matches | none seen | medium |
| [19–21] | prior proposals of time glass and liquid | p. 1 | match ([19] found by title search) | none seen | medium |
| [13] | classical space-time crystals | p. 1 | matches | none seen | low |

Background, low priority, records match: [1–4], [6], [7], [9–11], [14], [17], [18], [22], [24–27]. [14], [19], [22] and [24] were located by title or volume search. [16] is a book with no identifier, printed as "W. Anderson": not checked.

No placeholder citations. Relevant work not cited: van Zuiden, Paulose, Irvine, Bartolo and Vitelli, PNAS 113, 12919 (2016) (arXiv:1606.03934), which simulates rigid-body rotation of both ordered and disordered (frozen) phases of confined active spinners with a torque balance giving a size dependence.
