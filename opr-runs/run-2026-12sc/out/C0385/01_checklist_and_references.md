# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply). C-CONTROLS item "protection against expectation" is dropped (no subjects or selection step is involved).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available and described? | C-AVAILABILITY | data, code, supplement |
| P-2 | Do measured and derived quantities carry uncertainties, carried into derived values? | C-UNCERTAINTY | K, κ, ω0, shifts |
| P-3 | Is the calibration (drive amplitude, detuning reference) described? | C-UNCERTAINTY | F, Δ̄ |
| P-4 | Is there a comparison where the effect should be absent? | C-CONTROLS | Fig. 2 |
| P-5 | Are ordinary alternatives for each interpretation tested? | C-CONTROLS | Stark shift, central feature |
| P-6 | Is each processing step from raw data to plots described? | C-PROCESSING | Fig. 2 |
| P-7 | Is the evidence proportional to the claim, with independent lines? | C-EVIDENCE | abstract claims |
| P-8 | Do abstract and conclusions match specific results? | C-EVIDENCE | abstract, p.5 |
| P-9 | Do values agree across text, figures and code? | C-CONSISTENCY | p.2-5 |
| P-10 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2-4 |
| P-11 | Is replication and the unit of replication stated? | C-STATISTICS | one device |
| P-12 | Is the pump amplitude calibrated in situ, for example from the photon-number-proportional ac Stark shift at a known detuning? (benchmark C-005) | ad hoc: microwave spectroscopy | Fig. 2, F |
| P-13 | Is the reduced theoretical model checked against the unreduced equations it approximates? | ad hoc: driven-oscillator simulation (benchmark C-001, displaced-pump single-mode treatment) | Eqs. (3)-(6) |
| P-14 | Are numerical cutoffs and dissipators stated and tested for convergence? | ad hoc: open-system numerics (unverified judgement) | Figs. 3, 4 |
| P-15 | Are the validity conditions of the truncated Wigner method addressed at occupations of order one? (benchmark C-006) | ad hoc: phase-space methods | Fig. 4(a,b) |

Techniques listed: two-tone microwave transmission spectroscopy (P-12), Lindblad and Floquet numerics (P-13, P-14), truncated Wigner (P-15).

## Part B: Reference triage

Record check: all 82 references with DOIs were looked up with verify_citations.py (77 match; 4 mismatches are collaboration-author or parsing-of-year differences; the Zenodo DOI [82] is a DataCite record, confirmed through the Zenodo API). Notices: [10] carries a correction (10.1038/s41586-024-07565-z); it is background only. [34] shows a correction entry pointing at its own DOI.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [59] | basis of the pump-counting quantization | p.3 (with [40,56-60]) | matches | high |
| [60] | the multi-mode quantum harmonic balance method | p.3 | "in preparation": cannot be read | high (unavailable) |
| [38] | coherent-pump assumption; effective parametric drive | pp.2, 3 | matches | high |
| [37] | two-tone degenerate parametric drive | p.2 | matches | medium |
| [55] | analytic dissipative transition boundary | p.3 | matches | medium |
| [31]-[34] | drawbacks of flux pumping | p.2 | match | medium |
| [75] | truncated Wigner method | p.4 | matches | medium |

Background, low priority (records checked): all other numbered references. Not checked (no identifier): [35], [36], [40], [60].

Incomplete citations: [40] points to Supplemental Material that is not available; [60] is an unpublished work "in preparation".

Relevant uncited work: none named as required; D. I. Schuster et al., Phys. Rev. Lett. 94, 123602 (2005), is brought in by the review as a benchmark for Stark-shift photon calibration (C-005).
