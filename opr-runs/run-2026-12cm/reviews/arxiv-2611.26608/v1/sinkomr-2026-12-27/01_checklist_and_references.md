# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: two-pulse Raman–Bragg matter-wave interferometry; Fourier-transform fringe analysis; vortex preparation by moving obstacles; absorption imaging; comparison with 1D hydrodynamics. Ad hoc items were written for the first three. No core card was dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available or the analysis repeatable from the text? | C-AVAILABILITY | whole paper |
| P-2 | Do velocities and derived values carry uncertainties, carried through to comparisons? | C-UNCERTAINTY | Figs. 3–8 |
| P-3 | Are the calibrations (rT, φRB, static offsets, c0) described? | C-UNCERTAINTY | pp.2–4, 10–11 |
| P-4 | Is there a null measurement (stationary cloud) showing zero velocity? | C-CONTROLS | Fig. 2a, p.4 |
| P-5 | Are alternative origins of fringe shifts (interactions, inhomogeneous beams, pulse duration) tested by measurement? | C-CONTROLS | p.4, supplement |
| P-6 | Are all processing steps (Fourier filtering, unwrapping, averaging, offset subtraction) described? | C-PROCESSING | pp.3–4 |
| P-7 | Are raw interferograms shown for the headline results? | C-PROCESSING | Figs. 2–4 |
| P-8 | Is the strength of evidence matched to each claim? | C-EVIDENCE | abstract, conclusion |
| P-9 | Do quoted values and conditions agree across text, captions and supplement? | C-CONSISTENCY | whole paper |
| P-10 | Can derived numbers (Z0, η, Teff, ξ, resolution, theory curves) be recomputed? | C-CONSISTENCY | pp.2–3, 10–11 |
| P-11 | Are shot numbers, exclusions and selection rules stated? | C-STATISTICS | Figs. 2–8 |
| P-12 | Is the phase within the unambiguous range, or is unwrapping described? | ad hoc (unverified judgement; fringe analysis, benchmark would be C-001) | Fig. 3 |
| P-13 | Is the phase-gradient approximation (finite shear rT) valid at the smallest scales analysed? | ad hoc (unverified judgement; follows from Eq. 3) | Figs. 4, 6–8 |
| P-14 | Are interaction-induced phases during the interferometer accounted for? | ad hoc (C-002 describes expansion-induced phase as a systematic) | pp.2, 10 |
| P-15 | For prepared vortex states, are success rate and stability of the state shown? | ad hoc (C-003 reports a success rate; C-004 reports splitting of a doubly quantized vortex) | Figs. 4, 7, 8 |

## Part B: Reference triage

References are numbered as in the paper. Records looked up with `verify_citations.py` in this run unless marked.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [102] Samson 2016 | basis of vortex preparation | p.4 | matches | none found | high |
| [99] Ville 2018 | method for c0 (a number the collapse uses) | p.3 | matches | none found | high |
| [87] Supplemental Material | interaction, φRB, pulse corrections | p.2 | part of the PDF | — | read with the paper |
| [96] Wolf, Zwierlein 2026 | comparison | p.3 | matches | none found | medium |
| [71] Sharan 2025 | comparison; partial velocity reconstruction | pp.1, 3 | matches (checked in Phase 4 with its DOI) | none found | medium |
| [59]–[63] | prior interferometers of this type | p.2 | [59], [61], [63] match; [60], [62] not checked | none found | medium ([63] read) |
| [92], [93] Takeda | basis of fringe analysis | p.3 | [92] matches; [93] not checked | none found | medium |
| [90] Zhang 2026 | apparatus description | p.2 | not checked (no identifier in the paper) | not checked | medium |
| [94], [95], [97], [1] | theory of rarefaction waves and hydrodynamics | p.3 | not checked | not checked | low (textbook results re-derived in this review) |
| [54] | lattice phase measurement | p.1 | not checked as cited (no identifier) | not checked | low |

Background, low priority: all remaining references. Those with identifiers that were looked up ([18], [38], [39], [55], [64], [65], [69], [70], [76], [78], [98]) match their records; [78] is listed under a different title than the arXiv record ("Phase-Space Signatures of Correlated Quantum Many-Body States"). The others were not checked.

**Placeholders or incomplete citations:** none seen.

**Relevant work not cited:** C-005 (Kath et al., arXiv:2611.31502) reports a 2D velocity-field reconstruction by another method; it was submitted four days after this paper, so the paper could not have cited it. C-004 (Shin et al., instability of a doubly quantized vortex) bears on the "metastable multiply charged" statement in the Fig. 7 caption.
