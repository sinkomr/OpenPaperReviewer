# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: photon-energy-dependent ARPES intensity analysis; interference / photoelectron-diffraction structural analysis; multiple-scattering modelling; EDC decomposition of momentum-integrated spectra. Ad hoc items are written for all four.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are raw data and analysis code available? | C-AVAILABILITY | data availability |
| P-2 | Do quantities carry uncertainties that are propagated? | C-UNCERTAINTY | d, V0, peak positions, I_R/I_π |
| P-3 | Is flux, energy and momentum calibration described? | C-UNCERTAINTY | Figs 3, 5, 6 |
| P-4 | Is there a comparison sample or measurement where the effect should be absent? | C-CONTROLS | substrate-induced resonances |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | resonances, replicas, states |
| P-6 | Are processing steps described and robust to their parameters? | C-PROCESSING | mask, fits |
| P-7 | Is the strength of evidence in proportion to tier-3 claims? | C-EVIDENCE | layer distances |
| P-8 | Does each conclusion match a result? | C-EVIDENCE | abstract, conclusions |
| P-9 | Do values agree between sections and recompute? | C-CONSISTENCY | p. 2, 6, 7 |
| P-10 | Do figures show what the text says? | C-CONSISTENCY | Figs 3, 5, 6, 9 |
| P-11 | Is the number of samples and repeat scans stated? | C-STATISTICS | all |
| P-12 | Are peak selection and fit choices disclosed? | C-STATISTICS | which peaks are "unexplained" |
| P-13 | Is the interference order, and every predicted order of each spacing, accounted for? | ad hoc (interference analysis; Fadley 1984, C-012, unverified) | Eq. (5) |
| P-14 | Are atomic scattering phases and amplitudes included in a structural determination? | ad hoc (photoelectron diffraction with multiple-scattering fit; C-001) | Eq. (5), App. C |
| P-15 | Does the structural model that reproduces the data contain the layers said to cause the features? | ad hoc (C-001) | MS model |
| P-16 | Is second-order light and its core-level background removed or measured? | ad hoc (unverified judgement) | 100 eV |
| P-17 | Are momentum-integrated or background spectra free of mask and alignment geometry before a feature is assigned? | ad hoc (spectral-function sum rule, unverified judgement; C-006 for the kink) | Fig. 6 |

No core card dropped.

## Part B: Reference triage

Record checks by `verify_citations.py` (Crossref) on 2026-12-22. No notices were reported by the lookup.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [20] Razado-Colambo 2018 | source of d, V0; comparison for headline | Fig. 1, IV A | matches | high |
| [28], [29], [15] | basis of MS method | III B | [15] matches; others not checked | medium |
| [41] Polley 2019 | one of two replica models | IV B | matches | high |
| [42] Huang 2017 | the competing replica model | IV B | matches | high |
| [46] Heinz 2013 | sole support for |t| rising with E and angle | IV B | not checked (book chapter) | high |
| [32-34] | contrast with initial-state resonances | IV A | [32] matches by title | medium |
| [44], [45] | IMFP | IV B | [45] matches; [44] found as doi:10.1063/5.0016284 | medium |
| [47], [48] | E2g kink | IV C | [47] matches; [48] lookup by abstract service | medium |
| [49] Emtsev 2008 | g1, g2, orbital character | IV C | matches | medium (no open text) |
| [54], [55] | DFT comparison | IV C | match | medium |
| [56] Yeh-Lindau | cross sections | IV C | matches | medium |
| [14] Kern 2023 | prior hν dependence | I, IV A | matches | medium |
| [22], [27], [37], [50-53], [60] | numbers or background | various | match ([60] lookup failed, HTTP 429) | low |

Other references ([1-13], [16-19], [21], [23-26], [30], [31], [35], [36], [38-40], [43], [57-59]): background, low priority, not checked.

Placeholder citations: none seen.

Relevant work not cited: none named; a search did not turn up a source that was opened and that a reader would clearly expect.
