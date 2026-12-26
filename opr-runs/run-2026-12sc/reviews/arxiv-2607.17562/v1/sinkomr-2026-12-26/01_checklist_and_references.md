# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: (a) parametric flux modulation of a transmon to activate a qubit–resonator sideband; (b) excited-state spectroscopy versus modulation detuning with a gated drive; (c) non-Hermitian two-level propagator modelling. Ad hoc items were written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data for the main figures available, and is this stated? | C-AVAILABILITY | whole paper |
| P-2 | Is the model code available, or are all simulation parameters given so the curves can be regenerated? | C-AVAILABILITY | Figs. 3, 4 |
| P-3 | Are the same conditions and values used throughout (τ, frequencies, duty-cycle labels)? | C-CONSISTENCY | Figs. 1, 3, 4; Sec. III |
| P-4 | Do quoted numbers follow from the inputs (ωm,0, spacing 1/2tc, sign conventions)? | C-CONSISTENCY | Sec. II.B, III.B |
| P-5 | Does each figure show what the text says it shows? | C-CONSISTENCY | Figs. 1, 3, 4 |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY | Figs. 1, 3, 4 |
| P-7 | Is there a comparison in which the effect should be absent (continuous drive, N = 1)? | C-CONTROLS | Figs. 1b, 3b |
| P-8 | Are ordinary alternatives for each interpretation tested by measurement? | C-CONTROLS | Sec. III.C |
| P-9 | Were analysis choices protected from expectation? | C-CONTROLS | fits in Fig. 3 |
| P-10 | Is evidence in proportion to each claim, with conclusions matched to results? | C-EVIDENCE | abstract, conclusion |
| P-11 | Does any value lie beyond an established limit? | C-EVIDENCE | Sec. II |
| P-12 | Is every processing and scaling step from raw signal to plotted Pe described? | C-PROCESSING | Figs. 1, 3, 4 |
| P-13 | Are numbers of averages, blocks N and sequence lengths stated? | C-STATISTICS | all figures |
| P-14 | Is the scatter of the data consistent with the measurement? | C-STATISTICS | Fig. 3 |
| P-15 | Do geff, κ, ωq,on and T1 carry uncertainties and a measurement procedure? | C-UNCERTAINTY | Sec. II.B |
| P-16 | Is readout calibrated (baseline below 1)? | C-UNCERTAINTY | Figs. 1, 3, 4 |
| P-17 | Is the flux bias point consistent with the assumed form of the frequency modulation (at a sweet spot a flux tone at ωp modulates the frequency at 2ωp)? Benchmark: Didier et al., doi:10.1103/PhysRevA.97.022330 | ad hoc (a) | Sec. II.A–B |
| P-18 | Is the sideband coupling rate measured (vacuum-Rabi or swap oscillation) and tied to a drive amplitude? Benchmark: Beaudoin et al., doi:10.1103/physreva.86.022305 | ad hoc (a) | Sec. II.B |
| P-19 | Are the gate's rise and fall times and the flux-line response characterised, since the signal depends on pulse edges? Benchmark: unverified judgement | ad hoc (b) | Sec. III.C |
| P-20 | Does the simulation use one stated parameter set across all panels, with fitted parameters identified? Benchmark: unverified judgement | ad hoc (c) | Figs. 3, 4 |
| P-21 | Is prior work on periodically switched coupling to a continuum acknowledged? Benchmark: Kofman and Kurizki, doi:10.1103/PhysRevLett.87.270405; Fischer et al., doi:10.1103/PhysRevLett.87.040402 | ad hoc (c) | Sec. I, IV |

Core-card items dropped: randomization and blinding of samples (single device, instrument-controlled sweeps); kept only in the analysis-choice form (P-9). Effect-size/significance-test items (no hypothesis tests are used).

## Part B: Reference triage

Record check: `verify_citations.py` run on the 54 references with a DOI or arXiv identifier: 52 match, 2 flagged. [5] (Purcell): the DOI is that of the meeting proceedings containing the abstract (record author "Anonymous"), a normal situation, not an error. [52]: a year flag caused by truncated reference text in the check input; the paper gives 2025, as does the record. [14] and [47] have no identifier in the extraction: not checked. Notices: [31] carries a published correction (doi:10.1038/s41586-019-1221-4); it is background.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [51] Maurya et al. 2024 | basis of the parametric-modulation method | Sec. I, II.A | matches | none found | high |
| [39] Beaudoin et al. 2012 | basis: sideband transitions by frequency modulation | Sec. I | matches | none found | medium |
| [40] Strand et al. 2013 | support: flux-driven sidebands | Sec. I | matches | none found | medium |
| [42] Caldwell et al. 2018 | support: parametric gates | Sec. I | matches | none found | low |
| [13], [49], [50] | support: parametric reset | Sec. I | matches | none found | low |
| [56] Gunderson et al. 2021 | outlook: non-Hermitian Floquet physics | Sec. IV | matches | none found | low |
| [53]–[55] | outlook: super/subradiance | Sec. IV | matches | none found | low |

Background, low priority: [1]–[12], [14]–[38], [41], [43]–[48], [52] (notes above on [5], [14], [31], [47], [52]).

Incomplete or placeholder citations: none found.

Relevant work not cited:
- A. G. Kofman and G. Kurizki, "Universal dynamical control of quantum mechanical decay: modulation of the coupling to the continuum", PRL 87, 270405 (2001), doi:10.1103/PhysRevLett.87.270405. It treats exactly a coupling to a continuum that is switched on and off periodically. A reader would expect it for the central idea.
- M. C. Fischer, B. Gutiérrez-Medina, M. G. Raizen, PRL 87, 040402 (2001), doi:10.1103/PhysRevLett.87.040402: experiment with a periodically interrupted decay channel (cold atoms).
- N. Didier et al., PRA 97, 022330 (2018), doi:10.1103/PhysRevA.97.022330: flux modulation at a sweet spot.
