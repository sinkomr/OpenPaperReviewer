# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: magnetotransport (ad hoc items written), magnetometry (ad hoc items written), heat capacity (ad hoc items written). XRD and EDS support sample identity only. No core card was dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Do values carry uncertainties, and are derived values traceable to calibration? | C-UNCERTAINTY | TN, µeff, M, B1-B4 |
| P-3 | Is there a comparison where the effect should be absent (above TN, B∥ab)? | C-CONTROLS | hysteresis, asymmetry, B = 0 peak |
| P-4 | Are ordinary alternatives (drift, relaxation, contact mixing, impurity) tested? | C-CONTROLS | mechanism claims |
| P-5 | Are symmetrization, offsets, derivatives and transition criteria described? | C-PROCESSING | Figs. 2, 3d, 5, 6 |
| P-6 | Is the evidence in proportion to each claim, with independent probes? | C-EVIDENCE | headline claims |
| P-7 | Do values agree between text, figures and panels? | C-CONSISTENCY | TN2, M, µeff, ρxx, TN3 onset |
| P-8 | Are axes and labels readable and correct? | C-CONSISTENCY | Fig. 3c |
| P-9 | How many crystals and repeat sweeps lie behind each result? | C-STATISTICS | whole paper |
| P-10 | Is ρxx symmetrized and ρyx antisymmetrized over the two field polarities (hysteretic branches paired correctly)? | ad hoc, magnetotransport; unverified judgement (follows from Onsager reciprocity) | Figs. 2, 4, 5 |
| P-11 | Is the field-sweep hysteresis shown to be independent of sweep rate and temperature stability? | ad hoc, magnetotransport; benchmark Honda et al. [31], who show relaxation data (C-005) | Fig. 2d, Sec. III |
| P-12 | Does the Curie-Weiss analysis state the model, including any χ0, and report θ? | ad hoc, magnetometry; benchmark Laha et al. [22] (C-001) | Fig. 3a |
| P-13 | Do M(T) and M(B) agree where they overlap? | ad hoc, magnetometry; unverified judgement | Fig. 3 |
| P-14 | Is each claimed transition visible in Cp (or its derivative) with a stated criterion? | ad hoc, heat capacity; unverified judgement | Fig. 4a |
| P-15 | Is a noncentrosymmetric space group distinguished from the disordered centrosymmetric one by the diffraction data? | ad hoc, structure; benchmark Nakano et al. [30], who use second-harmonic generation (C-002) | Fig. 1 |

## Part B: Reference triage

Records were checked with `verify_citations.py` on 23 references with identifiers. One lookup (ref. 23) used an identifier guessed by this review, which was wrong; the correct DOI, 10.1088/1674-1056/ad41ba, was found by search. Ref. 34's guessed identifier was not found and it was not checked further.

| Ref | Role and where cited | Record | Notices | Priority |
|---|---|---|---|---|
| [22] Laha 2024 | prior single TN; lattice parameters; weak anisotropy (pp. 1-3) | matches | none found | high |
| [23] Gong 2024 | prior single TN "through susceptibility" (p. 1) | matches (DOI found by search) | none found | high |
| [30] Nakano 2025 | cycloidal ground state; basis of phase I and DM picture (pp. 3-5) | matches | none found | high |
| [31] Honda 2019, [32] Prokleška 2010 | resistive anomalies decoupled from magnetism; FOMPT (pp. 4-5) | [31] matches; [32] found (10.1016/j.jmmm.2009.09.017) | none found | medium |
| [29] Xia 2025 | simple collinear AFM behaviour (p. 3) | matches | none found | medium |
| [12] Guo 2023 (with [11]) | Berry curvature in collinear AFM (p. 1) | matches | none found | medium |
| [19], [21] | helical magnetism in NdAlSi, SmAlSi (p. 1) | matches | none found | low |
| [27], [18] | spin glass (p. 3) | matches | none found | low |

Background, low priority: [1]-[11], [13]-[18], [20], [24]-[28], [33], [34]. Records checked match where an identifier was used; [2] carries a published erratum (doi:10.1038/nphys3493), and no claim leans on it. [5]-[10], [24], [27], [28], [32], [33] were not run through the record script.

- **Incomplete or placeholder citations:** none.
- **Relevant work not cited:** none that this review can name and that a claim depends on.
