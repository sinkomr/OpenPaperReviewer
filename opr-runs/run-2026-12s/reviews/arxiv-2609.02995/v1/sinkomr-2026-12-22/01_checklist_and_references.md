# Phase 1: Checklist and reference triage

## Checklist

Core cards (all apply; none dropped):
- P-1 (C-AVAILABILITY 1) Are the data behind the figures available? (p. 16)
- P-2 (C-AVAILABILITY 2) Is the analysis (step-size extraction, averaging) described well enough to repeat? (Fig. 4)
- P-3 (C-UNCERTAINTY 1) Do reported fields, sizes and distances carry uncertainties? (Figs. 2-6)
- P-4 (C-UNCERTAINTY 2) Are uncertainties carried into comparisons (1/R^3, coil)? (p. 7, 14)
- P-5 (C-UNCERTAINTY 3) Is the magnetometer and applied-field calibration described? (p. 6-7)
- P-6 (C-CONTROLS 1) Is there a case where the step should be absent and is shown absent? (Figs. 3-5)
- P-7 (C-CONTROLS 2) Were selection or blinding steps stated? (all)
- P-8 (C-CONTROLS 3) Is each ordinary alternative tested by measurement? (p. 10, 12)
- P-9 (C-PROCESSING 1) Is each processing step described? (all traces)
- P-10 (C-PROCESSING 2) Are unprocessed data shown for headline results? (Figs. 3-6)
- P-11 (C-PROCESSING 3) Do the steps survive processing choices? (Fig. 5d)
- P-12 (C-EVIDENCE 1) Is the evidence proportionate for novelty claims? (p. 12, 16)
- P-13 (C-EVIDENCE 2) Is there a second independent measurement for headline claims? (all)
- P-14 (C-EVIDENCE 3) Do abstract and conclusion match results? (p. 2, 16)
- P-15 (C-EVIDENCE 4) Does any value exceed established limits (sensor range)? (Fig. 5c)
- P-16 (C-CONSISTENCY 1) Same samples and values everywhere? (p. 2, 13, 14, 16)
- P-17 (C-CONSISTENCY 2) Do quoted numbers recompute? (p. 7, 12, 14)
- P-18 (C-CONSISTENCY 3) Do figures show what the text says? (Figs. 1-6)
- P-19 (C-CONSISTENCY 4) Are separate measurements separate data? (Figs. 3-6)
- P-20 (C-STATISTICS 1) Number of independent samples and repeats stated? (Figs. 3-6)
- P-21 (C-STATISTICS 2) Effect sizes with uncertainties? (Fig. 4f)
- P-22 (C-STATISTICS 3) Choice of shown traces and exclusions disclosed? (all)
- P-23 (C-STATISTICS 4) Scatter in keeping with the method? (Fig. 4f)

Techniques and ad hoc items. Techniques: field cooling and remanent-moment (trapped-flux) detection; zero-field optically pumped magnetometry; passive flux guiding.
- P-24 (ad hoc, trapped flux) Is the remanent signal followed against a measured temperature, so that its disappearance can be assigned to Tc? Benchmark: Minkov et al. 2023 [C-004].
- P-25 (ad hoc, trapped flux) Are field-cooling and zero-field protocols or other controls used to separate trapped flux from ferromagnetism or background? Benchmark: [C-004], [C-005].
- P-26 (ad hoc, OPM) Is the sensor's offset removed before absolute fields are claimed? Benchmark: [C-001].
- P-27 (ad hoc, OPM) Are signals within the linear/dynamic range? Benchmark: [C-001], [C-002].
- P-28 (ad hoc, flux guide) Is the guide's own remanence or background measured? Benchmark: unverified judgement.

## Reference triage

Record checks by DOI lookup (verify_citations.py, this run), except where noted.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [13] | support for the YBCO/REBCO demonstration | p. 4, 6 (also [12-14] p. 3) | matches | none | high |
| [14] | support for DAC constraints and laser damage | p. 3, 15 | matches (arXiv copy opened) | none | medium |
| [19] | support that direct detection is more compelling | p. 4 | matches (title differs in markup only) | none | high |
| [20] | theoretical basis of trapped-flux validation | p. 4 | matches | none | high |
| [21] | SQUID trapped-flux comparison | p. 4 | matches | author correction (doi:10.1038/s41567-025-02823-x) | high |
| [26] | method: field set by magnet distance | p. 6 | matches | none | medium |
| [27] | expected linear rise and saturation | p. 10 | matches | none | high |
| [28] | 1/R^3 dipole law | p. 13 | matches | none | low |
| [29] | method: flux concentrator | p. 13 | matches | none | medium |
| [25] | YBCO discovery | p. 4, 6 | matches | none | low |

Background, low priority: [1], [2], [4], [6]-[12], [16], [18], [22]-[24] match or were matched by DOI ([7] not checked: DOI lookup was rate-limited); [3] matches (record shows 2024 online publication, the list the 2025 volume; not counted as an error); [5] not checked (no DOI); [15] and [17] carry retractions, which the reference list itself labels, and are cited only as examples of controversial results.

Incomplete citations: none found. Uncited relevant work: none named as required.
