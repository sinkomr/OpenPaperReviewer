# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: FTIR photocurrent spectroscopy; Fano line-shape analysis; continuum/tight-binding model of electron-phonon coupling; identification of hBN phonon modes. Ad hoc items are written for all four. Core-card items dropped: C-CONTROLS 2 (blinding and randomization) and C-CONSISTENCY 4 is kept only for the overlap with earlier published spectra.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data available, and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Are analysis steps and model described well enough to redo? | C-AVAILABILITY 2 | p. 2–4, SM |
| P-3 | Does each quantity carry an uncertainty with a stated origin? | C-UNCERTAINTY 1 | Figs 1d, 3b, 4d |
| P-4 | Are uncertainties carried into derived quantities (D to Δ, η, γ ratios)? | C-UNCERTAINTY 2 | Fig. 3b, p. 5 |
| P-5 | Is the calibration of energy scale, resolution and D described? | C-UNCERTAINTY 3 | p. 2 |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS 1 | Fig. 1c, Fig. 4 |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | p. 2–5 |
| P-8 | Is background removal and fitting described? | C-PROCESSING 1 | Fig. 1d, 4d |
| P-9 | Is unprocessed data shown? | C-PROCESSING 2 | Fig. 1d |
| P-10 | Do features survive processing choices? | C-PROCESSING 3 | Fig. 1d, 4d |
| P-11 | Is tier-3 evidence strong enough? | C-EVIDENCE 1 | priority claim |
| P-12 | Is there more than one independent line of evidence? | C-EVIDENCE 2 | headline claims |
| P-13 | Do abstract and summary match results? | C-EVIDENCE 3 | abstract, p. 6 |
| P-14 | Do values exceed established limits? | C-EVIDENCE 4 | λM, γ |
| P-15 | Same samples and values everywhere? | C-CONSISTENCY 1 | whole paper |
| P-16 | Can quoted ratios and conversions be recomputed? | C-CONSISTENCY 2 | p. 5 |
| P-17 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs 2–4 |
| P-18 | Are data presented as new distinct from earlier published data? | C-CONSISTENCY 4 | Fig. 1d |
| P-19 | How many devices stand behind each result? | C-STATISTICS 1 | all |
| P-20 | Are effect sizes with uncertainties used for conclusions? | C-STATISTICS 2 | p. 5 |
| P-21 | Are selection and exclusion choices disclosed? | C-STATISTICS 3 | Fig. 1d (D values shown) |
| P-22 | Does scatter fit the measurement noise? | C-STATISTICS 4 | Figs 1d, 3b |
| P-23 | Is the spectral resolution stated and small compared with the fitted 2γ? | ad hoc (benchmark: Li et al. 2012, which states 0.25 meV; C-006) | Figs 1d, 3b, 4d |
| P-24 | Are the fit model, free parameters and background stated? | ad hoc (Tang et al. 2010, Fano analysis with stated background procedure; C-004) | Eq. (1) |
| P-25 | Are the selection rules of the candidate hBN modes addressed, including the c-axis infrared-active branch? | ad hoc (Geick et al. 1966, C-002; Caldwell et al. 2014, C-003) | p. 2 |
| P-26 | Are fitted model parameters counted and compared with independent values? | ad hoc (Tang et al. 2010, bare energy and width stated as fitting parameters; C-004) | Fig. 3b |

## Part B: Reference triage

Record checks were made with `verify_citations.py` on DOIs supplied by the reviewer (the paper prints none); all looked-up records match, and no notice was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [11] | source of λM | p. 2 | matches | medium |
| [33] | interlayer EPC precedent; ZO energy | p. 2, 4 | matches | medium |
| [39], [40] | support for moiré EPC statement | p. 2 | matches | medium |
| [41] | method; BLG non-observation | p. 2, 4 | matches | medium |
| [51], [52] | sole support that ZO mode is silent | p. 3 | matches ([52] title truncated in the reference list, which prints no titles) | high |
| [53], [54], [62], [63] | Fano form; intralayer EPC comparison | p. 3, 5 | match | medium |
| [59], [60], [61] | ZO energy | p. 4 | match | medium |
| [64] | moiré gaps in tBLG | p. 5 | matches | medium |
| [18], [55]–[58] | model basis | p. 3 | [18], [55] match; [56]–[58] not checked | low |

All other references ([1]–[10], [12]–[17], [19]–[32], [34]–[38], [42]–[50], [65]–[70]) are background or unprinted-SM support, low priority, records not checked (no identifiers printed). [42] is a placeholder: "[URL will be inserted by publisher]".

### Incomplete citations

Ref. [42] has no URL.

### Relevant work not cited

- J. Yang, G. Chen, T. Han et al., "Spectroscopy signatures of electron correlations in a trilayer graphene/hBN moiré superlattice", Science 375, 1295 (2022), arXiv:2202.12330 (C-001). It reports FTIR photocurrent spectra of an ABC TLG/hBN moiré device with a sharp peak near 102 meV and attributes it to interlayer electron-phonon coupling. A reader would expect it because it bears directly on the priority claim.
