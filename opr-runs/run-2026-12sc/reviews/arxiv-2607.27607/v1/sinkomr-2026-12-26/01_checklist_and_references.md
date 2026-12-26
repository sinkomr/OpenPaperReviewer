# 01 Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: synchrotron single-crystal XRD in a helium-loaded DAC (symmetry from systematic absences and lattice metric; weak superlattice reflection as an order parameter); resistivity (imported from Ref. [40]) for the superconducting region. Ad hoc items were written for both.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the figures available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis (lattice refinement, intensity integration) described enough to repeat? | C-AVAILABILITY, C-PROCESSING | Figs. 3, 4 |
| P-3 | Do samples and values agree everywhere, including with the cited companion work? | C-CONSISTENCY | crystals, lattice constants, Tc |
| P-4 | Do derived formulas and numbers recompute? | C-CONSISTENCY | cell transformation |
| P-5 | Do the figures show what the text says? | C-CONSISTENCY | Figs. 1d, 4d-e |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY | Fig. 3a-d, S2 |
| P-7 | Is there a condition where the claimed signal should be absent, and is it? | C-CONTROLS | 3 0 0 above transition; F-forbidden positions |
| P-8 | Is each ordinary alternative tested by measurement? | C-CONTROLS | multiple scattering, twins, coexistence, tilted tetragonal cell |
| P-9 | Is the evidence proportionate to "definitive" and "resolve"? | C-EVIDENCE | abstract, conclusion |
| P-10 | Do conclusions match results in scope? | C-EVIDENCE | conclusion |
| P-11 | How many independent crystals and pressure points carry each result? | C-STATISTICS | P-T diagram |
| P-12 | Does each quantity carry a stated uncertainty, including pressure? | C-UNCERTAINTY | Figs. 3e, 4b-e |
| P-13 | Are pressure, detector geometry and intensity calibrations described? | C-UNCERTAINTY | Methods |
| P-14 | Is multiple (Umweg) scattering excluded for the forbidden reflection by changing wavelength or azimuth? | ad hoc (unverified judgement) | 3 0 0 |
| P-15 | Is a space-group assignment backed by a structure refinement, or only by absences and metric? | ad hoc (ambient refinement practice as in arXiv:2603.25119) | I4/mmm, Am2m under pressure |
| P-16 | Is the transition bracketed on both the low- and high-temperature side, and is hysteresis tested for its order? | ad hoc (unverified judgement) | 10 GPa, first-order claim |
| P-17 | Is "bulk" superconductivity shown by zero resistance and a volume-sensitive probe? | ad hoc (Meissner plus resistance as in arXiv:2404.11369) | onset near 10 GPa |

No core card was dropped. Blinding and randomisation (C-CONTROLS 2) do not apply.

## Part B: Reference triage

Record checks by `verify_citations.py` on all 47 references: all records found; 42 match; 5 are flagged "year" only because the printed arXiv entries [5, 19, 33, 40] carry no year and [35] resolved to its preprint record. Notice: [30] has a published correction (doi:10.1038/s41467-024-54993-6); it is background here.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [40] Liu et al. | crystals, ambient structure, Tc values, "bulk" superconductivity | pp. 4, 6, 9, 14 | matches (no year printed) | none found | high |
| [33] Misawa et al. | ambient Am2m | pp. 3, 5 | matches (no year printed) | none found | high |
| [5] Zhang et al. | support for I4/mmm | pp. 2, 3, 6 | matches (no year printed) | none found | high |
| [1] Sun et al. | Fmmm; first bulk nickelate superconductor | pp. 2, 3, 7 | matches | none found | medium |
| [2] Wang L. et al. | I4/mmm, Fmmm | pp. 2, 3, 6, 7 | matches | none found | medium |
| [3] Li et al. | I4/mmm, Fmmm | pp. 2, 3, 6, 7 | matches | none found | medium |
| [4] Wang G. et al. | I4/mmm under pressure | pp. 2, 3, 6 | matches | none found | medium |
| [35] Xu et al. | earlier single-crystal pressure XRD | p. 3 | preprint record | none found | medium |
| [44] Shi et al. | degrees of freedom beyond structure | p. 8 | matches | none found | high |
| [39] Klotz et al. | hydrostaticity | pp. 4, 7 | matches | none found | low |

Background, low priority, records match: [6]-[32] (except those above), [34], [36]-[38], [41]-[43], [45]-[47].

Incomplete citations: [5], [33], [40] lack a year and version; no placeholder citations.

Relevant work: the conflicting results inside already-cited [3] (tetragonal only above 40 GPa, neon) and [44] (no transition to 25.6 GPa in La3Ni2O6.93, helium) are cited but not discussed.
