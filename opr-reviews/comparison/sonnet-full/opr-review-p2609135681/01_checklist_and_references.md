# Phase 1: Checklist and reference triage

Done in a single agent (no sub-agents were available, so Part A was not delegated).

## Part A: Checklist

### Cards selected

Core (all, in skill/references/checklists/): core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md.

Technique and claim cards (matched on `applies_when`):
- physics/condensed-matter/superconductivity.md (CL-SUPERCONDUCTIVITY): Tc and Hc2 from resistance.
- physics/condensed-matter/transport.md (T-TRANSPORT): four-probe resistance, sheet resistance, localization claims.
- physics/condensed-matter/thin-film-growth.md (T-THIN-FILM-GROWTH): sputtered films, thickness, composition.
- physics/condensed-matter/xrd.md (T-XRD): peak positions and crystallinity claims.
- physics/condensed-matter/electron-microscopy.md (T-ELECTRON-MICROSCOPY): SEM morphology and column widths.
- physics/methods/model-fitting.md (T-MODEL-FITTING): Hc2(T) fits and VRH fits.
- physics/methods/cryogenics-thermometry.md (T-CRYOGENICS-THERMOMETRY): measurements below 4 K, field thermometry.
- physics/methods/reproducibility-across-samples.md (T-REPRODUCIBILITY-ACROSS-SAMPLES): claims from several films.

Not selected: vacuum-surfaces (no surface-sensitive measurement), high-pressure, magnetometry (no magnetic measurement), quantum-transport (no mesoscopic device).

Techniques with no card: variable-range-hopping analysis of resistance (ad hoc items P-27 to P-29); structure-zone-diagram classification (P-30, ad hoc).

### Items

| Item | Question | Source | Where in the paper |
|---|---|---|---|
| P-1 | Are data behind the main results available and is their location stated? | C-AVAILABILITY 1 | whole paper (no statement) |
| P-2 | Is the analysis described well enough to repeat (fit ranges, definitions)? | C-AVAILABILITY 2 | Figs. 4, 5, 7, 8 |
| P-3 | Does each reported quantity carry an uncertainty and a stated method? | C-UNCERTAINTY 1 | Hc2(0), n, xi, T0, Tc, widths |
| P-4 | Are uncertainties carried into derived quantities (xi from Hc2(0); T0 from fits)? | C-UNCERTAINTY 2 | xi(0), Fig. 7 |
| P-5 | Is instrument calibration (thermometry, field, XRD angle) described? | C-UNCERTAINTY 3 | Sec. II |
| P-6 | Is there a comparison where the effect should be absent (conventional sputtering control for IBAS)? | C-CONTROLS 1 | IBAS claims |
| P-7 | Were steps taken against expectation shaping data (fit choices, sample selection)? | C-CONTROLS 2 | Figs. 7, 8 |
| P-8 | For each interpretation (VRH, granular decoupling, disorder-driven), are ordinary alternatives tested by measurement? | C-CONTROLS 3 | Secs. III, IV |
| P-9 | Is every processing step (smoothing, fit window, midpoint criterion) described? | C-PROCESSING 1 | Fig. 6 "smoothed", Figs. 5, 7 |
| P-10 | Is unprocessed data shown alongside processed data for headline results? | C-PROCESSING 2 | Figs. 5-8 |
| P-11 | Do features survive reasonable changes in fit window and criterion? | C-PROCESSING 3 | Hc2 fits, T0 window |
| P-12 | Is the number of independent samples stated for each result? | C-STATISTICS 1 | Figs. 2, 3d, 7, 8 |
| P-13 | Are effect sizes, not just thresholds, reported (R2 as sole discriminator)? | C-STATISTICS 2 | Fig. 4 fits |
| P-14 | Are analysis choices (which films shown) disclosed? | C-STATISTICS 3 | Figs. 2, 5, 6, 8 |
| P-15 | Does scatter match what the measurement should give? | C-STATISTICS 4 | Figs. 3d, 7, 8 |
| P-16 | Is each strong claim backed by evidence matching its size, by independent lines, and stated no more strongly than the result (including established limits such as the Pauli limit)? | C-EVIDENCE 1-4 | Abstract, Conclusion |
| P-17 | Does each quantity have one value everywhere; can numbers be recomputed; do figures show what the text says? | C-CONSISTENCY 1-4 | power density, R range, T ranges, Tc and T0 |
| P-18 | Does the resistance fall to zero with residual stated; which Tc criterion is used? | CL-SUPERCONDUCTIVITY 1, 4 | Figs. 1, 4, 8 |
| P-19 | Does the transition move with field; is the Hc2 criterion stated and compared with a thermodynamic probe? | CL-SUPERCONDUCTIVITY 5 | Fig. 4 |
| P-20 | Which contacts carried current and voltage; are contacts ohmic; was the excitation level checked? | T-TRANSPORT 1, 6 | Sec. II |
| P-21 | How was R converted to R-sheet, and how was thickness measured? | T-TRANSPORT 2 | Sec. II, all R values |
| P-22 | Growth conditions complete, including substrate temperature measurement and deposition rate? | T-THIN-FILM-GROWTH 1 | Sec. II, Table I |
| P-23 | Thickness measured on the films reported; composition (N/Zr, O) measured on the film? | T-THIN-FILM-GROWTH 2, 4 | Sec. II |
| P-24 | XRD: peak assignment, calibration of 2theta for the claimed shift, texture beyond a symmetric scan? | T-XRD 1, 3, 4, 8 | Fig. 2 |
| P-25 | SEM: voltage, number of columns measured, how regions were chosen? | T-ELECTRON-MICROSCOPY 5, 6 | Fig. 3 |
| P-26 | Fits: model justification, parameter number against data, correlations, weighting, residuals, model comparison criterion, fixed parameters, uncertainties? | T-MODEL-FITTING 1-7 | Fig. 4, 5 |
| P-27 | VRH (ad hoc): is the fitted T0 consistent with the model's regime (T well below T0), and are exponent alternatives distinguished quantitatively (log-derivative or reduced-activation analysis) and not by visual linearity? Benchmark: C-001 (Mott VRH as a low-temperature law), recorded as an unverified judgement beyond that. | ad hoc | Figs. 5-7 |
| P-28 | VRH (ad hoc): are other mechanisms for weakly T-dependent R in granular nitride films (weak localization and interaction corrections, grain-boundary tunnelling) tested? Unverified judgement. | ad hoc | Figs. 5-6 |
| P-29 | Hc2 (ad hoc): is the Pauli (Clogston-Chandrasekhar) limit compared with the extrapolated Hc2(0), and is the full WHH form with spin-orbit parameters considered? Benchmark: Clogston 1962 (metadata only), WHH III title (ref. 26). Unverified judgement. | ad hoc | Fig. 4, Eq. 2 |
| P-30 | Structure zone (ad hoc): are zone assignments tied to the parameters of the zone diagram (homologous temperature, energy flux) and to its corrigendum? Benchmark: Anders (ref. 23) and its 2024 corrigendum record. | ad hoc | Sec. III p.3 |
| P-31 | Thermometry: sensor position, equilibration, field effects on the thermometer, base temperature of Hc2 data? | T-CRYOGENICS-THERMOMETRY 1, 2, 6, 7 | Fig. 4, Sec. II |
| P-32 | Are the numbers of independent growth runs, best-versus-typical, and spread between samples related to measured sample properties? | T-REPRODUCIBILITY-ACROSS-SAMPLES 1-4 | Figs. 7, 8 |

Dropped card items: thin-film-growth 3 (RHEED), 5 (strain), 6 (interface), 8 (ALD); xrd 2, 5, 6, 7 (no purity, size, refinement or phase fractions claimed); electron-microscopy 1-4 (no TEM or diffraction); cryogenics 3-5 (no millikelovin device claims); superconductivity 2, 3, 6 (no magnetic or calorimetric claim; phase identity is not in question); transport 3-5 (no Hall or magnetoresistance in the high-field geometry claim); reproducibility 5-7. Superconductivity 1 and 4 are kept.

## Part B: Reference triage

Record checks used Crossref and OpenAlex records found by title search (the paper gives no DOIs), then `scripts/verify_citations.py` on the identifiers found.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 4 Draher et al., Sci. Rep. 13, 6315 (2023) | one of two supports that IBAS raises Tc; basis of the IBAS method choice | Intro; Sec. III | matches (doi:10.1038/s41598-023-31549-0) | none found | high |
| 8 Potjan et al., APL 123, 172602 (2023) | source of the comparison number (7 nm) for xi(0) | Sec. III p.4 | matches (doi:10.1063/5.0176060) | none found | high |
| 18 Polakovic et al., APL Mater. 6, 076107 (2018) | one of two supports that IBAS raises Tc (NbN) | Intro; Sec. III | matches (doi:10.1063/1.5031904) | none found | medium |
| 23 Anders, Thin Solid Films 518, 4087 (2010) | basis of the structure-zone assignments | Sec. III p.3 | matches; text says "2009", list says 2010 | a corrigendum (Thin Solid Films 808, 140574, Nov 2024; doi:10.1016/j.tsf.2024.140574) is on the record; reason not read | medium |
| 26, 27 Werthamer-Helfand-Hohenberg; Helfand-Werthamer | theoretical basis of the WHH comparison | Eq. 2 | ref. 26 matches (doi:10.1103/PhysRev.147.295); ref. 27 not checked | none found | high |
| 28 May et al., AIP Adv. 14, 125327 (2024); 29 Chen et al., Sci. Bull. 68, 674 (2023) | support for "lower deposition temperature gives more insulating behaviour" | Sec. III p.5 | ref. 29 matches (doi:10.1016/j.scib.2023.03.018); ref. 28 found as AIP Advances 14 (doi:10.1063/5.0242982, title and year match) | none found | medium |
| 19-22 Liang and Dai (twice, refs. 19 and 20); Patsalas and Logothetidis; Pilloud | support that high N2 gives disorder and higher R | Sec. III p.2-3 | ref. 19 matches; ref. 22 matches (doi:10.1016/s0257-8972(03)00613-3); ref. 21 not checked | none found | medium |
| 15-17 Dobrev; Hibbs et al.; Hirsch and Varga | support for IBAS benefits (densification, texture) | Intro | not checked (old records without DOI in the list) | not checked | medium |
| 24, 25 BCS; Gorter and Casimir | basis of Eq. 1 | Eq. 1 | not checked | not checked | low |

Background, low priority, no mismatch found: refs. 1-3, 5-7, 9-14 (ref. 1 duplicates ref. 22), 21, 30, 31, 34-36. Refs. 32 (Kou et al.; matches doi:10.1007/s10854-025-16462-8) and 33 (Haberkorn et al.; matches doi:10.1007/s00339-022-05893-3) are listed but not cited in the text. Not checked: refs. 3, 5, 6, 12-17, 21, 25, 27, 30, 31, 34-36 (no identifiers in the list; looking each up was judged unnecessary for background).

Incomplete or placeholder citations:
- Refs. 19 and 20 are the same paper; refs. 1 and 22 are the same paper.
- Refs. 30-36 appear in the list but are not cited in the text (the text suggests a passage on hopping in ZrNx films may have been removed).
- "Anders, 200923" in the text against 2010 in the list.
- Eq. 1 is cited to BCS (ref. 24) and Gorter-Casimir (ref. 25) as a "BCS/Gorter-Casimir interpolation"; neither was opened in this run, so whether they support that use is not judged.

Relevant work not cited: Clogston, Phys. Rev. Lett. 9, 266 (1962), "Upper Limit for the Critical Field in Hard Superconductors" (record opened; Crossref metadata only), because the extrapolated Hc2(0) of 6.4 T, 10.9 T and 13.0 T should be compared with the paramagnetic limit (item P-29). No other specific source is named.
