# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply). Ad hoc items were written for two techniques: gate-dependent PL/reflectance spectroscopy of interlayer excitons, and spatial PL imaging of exciton transport. KPFM and DFT/BSE have no ad hoc items (KPFM data are not supplied; the calculation is supporting).

| P | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind main results available at a real identifier? | C-AVAILABILITY | p. 19 |
| P-2 | Are code and analysis steps described enough to repeat? | C-AVAILABILITY | Methods |
| P-3 | Does each headline quantity carry an uncertainty and a method for it? | C-UNCERTAINTY | p. 6-12 |
| P-4 | Are calibration assumptions (field conversion, interlayer distance) propagated? | C-UNCERTAINTY | p. 8, Fig. 4 |
| P-5 | Are field and imaging calibrations described? | C-UNCERTAINTY | Methods |
| P-6 | Is there a comparison where the effect should be absent (no-switching region, 2H, monolayer)? | C-CONTROLS | Figs. 3, 4 |
| P-7 | Is each headline interpretation tested against ordinary alternatives (doping, hysteretic charging, drift, focus)? | C-CONTROLS | Figs. 2-4 |
| P-8 | Are processing steps (fits, smoothing, thresholds, exclusion of points) described? | C-PROCESSING | Fig. 3d-e, Fig. 4 |
| P-9 | Do features survive other processing choices; are unprocessed data shown? | C-PROCESSING | Fig. 3d-e, 4c,g |
| P-10 | Do conclusions match results in strength? | C-EVIDENCE | abstract, conclusions |
| P-11 | Is there more than one independent line of evidence per headline claim? | C-EVIDENCE | Figs. 2-4 |
| P-12 | Do values and units agree across text, captions and figures? | C-CONSISTENCY | whole paper |
| P-13 | Can derived numbers be recomputed? | C-CONSISTENCY | p. 8, 11 |
| P-14 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1-4 |
| P-15 | Are panels presented as separate measurements different data? | C-CONSISTENCY | Figs. 2, 3, 4 |
| P-16 | How many devices, spots and sweep cycles? | C-STATISTICS | whole paper |
| P-17 | Does scatter fit the stated measurement? | C-STATISTICS | Figs. 3, 4 |
| P-18 | Are choices of spot and data shown disclosed? | C-STATISTICS | p. 9, Fig. 4b,f |
| P-19 | Is ferroelectric switching separated from gate doping or charge trapping (field sweeps at constant density, reproduced coercive fields, PL and RC agreeing)? Benchmark: Zhong et al., arXiv:2611.16475 (maps domains and repeats at a second position and device). | ad hoc (spectroscopy) | Fig. 2, 4 |
| P-20 | Is the dipole or built-in potential obtained from fields referred to the TMD, with the geometry stated? Benchmark: Li et al., arXiv:2509.02886 (ϕ0 = E_built-in × d). | ad hoc (spectroscopy) | p. 8 |
| P-21 | Is the exciton cloud compared with the excitation spot measured the same way? Benchmark: Tagarelli et al., arXiv:2303.00419 (laser-area reference). | ad hoc (imaging) | Fig. 3d-e |
| P-22 | Is the excitation power stated and is the transport effect checked against power? Benchmark: Tagarelli et al., arXiv:2303.00419. | ad hoc (imaging) | Fig. 3d-e |
| P-23 | Is a change in imaged area separated from changes in intensity, lifetime and focus, with repeat sweeps giving the same area for equivalent states? Benchmark: unverified judgement. | ad hoc (imaging) | Fig. 3d-g |

No core item was dropped.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 50 (Li, R-WSe2) | comparison for KΛ, hIX, intralayer splitting | p. 5, 8 | arXiv record matches title and authors (preprint 2025; journal year 2026) | none seen | high |
| 27 (Liang, 3R-MoS2) | dipole size comparison; intralayer splitting | p. 6, 8 | matches | none seen | medium |
| 31 (Liang, trilayer 3R-MoS2) | multi-interface switching | p. 4, 5, 9 | DOI found by search (10.1038/s41565-025-01862-y) | not checked by script | medium |
| 34 (Deb, cumulative polarisation) | basis for cumulative polarisation | p. 3, 4 | matches | none seen | high |
| 24 (Li, quadrupolar) | basis for QX and fit model | p. 2, 5, 11 | matches | none seen | high |
| 9 (Tagarelli, hIX transport) | exciton transport and field control | p. 2 | matches | none seen | medium |
| 5 (Jauregui) | lifetime control by field | p. 9, 10 | matches | none seen | medium |
| 48 (Scuri), 32 (Sung), 49 (Li 2022) | dipole size, VBM crossover, KΛ | p. 5-8 | matches | none seen | medium |
| 29, 28, 40 | domain-wall mapping in 3R-MoS2 | p. 9 | matches | none seen | low |

Background (record checked by script, low priority): 1-9, 19, 22-26, 28, 29, 32, 34-36, 39-51, 53, 59. All matched except ref 50 (year: preprint 2025 vs journal 2026). Not checked (no identifier supplied to the script): 10-18, 20, 21, 30, 33, 37, 38 (same work as 40), 52, 54-58, 60.

**Incomplete or duplicate citations.** Refs 38 and 40 are the same article. The data DOI is "XXXXXX" (p. 19). The text calls Supplementary Note 3 both the KPFM data (p. 4) and the DFT (Fig. 1 caption).

**Relevant work not cited.** W. Zhong et al., "Ferroelectric control of exciton photoluminescence in rhombohedrally stacked bilayer WSe2", arXiv:2611.16475 (12 November 2026, one week before this preprint): hysteretic switching of the same momentum-indirect exciton in the same material. It is concurrent work; a reader assessing the word "unprecedented" would want it.
