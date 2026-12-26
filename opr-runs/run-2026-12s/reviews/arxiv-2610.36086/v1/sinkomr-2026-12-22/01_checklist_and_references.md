# Checklist and references

## Part A: Checklist

Techniques behind the headline: analytical STEM data release (ADF imaging, EDS and EELS spectrum imaging) and metadata-based dataset construction. Ad hoc items were written for dataset documentation and release.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data available, with a location and identifier? | C-AVAILABILITY 1 | Sec. 5 |
| P-2 | Is the code available or described well enough to rewrite? | C-AVAILABILITY 2 | Sec. 2, A.3 |
| P-3 | Do counts carry uncertainties where they are inferred? | C-UNCERTAINTY 1-2 | 1,095 samples, element labels |
| P-4 | Are instrument calibrations described? | C-UNCERTAINTY 3 | Sec. 2 |
| P-5 | Are the inference steps tested against a known truth? | C-CONTROLS 1, 3 | sessions, samples, trajectories |
| P-6 | Is every processing and exclusion step described? | C-PROCESSING 1 | Sec. 2, A.3 |
| P-7 | Do results survive other thresholds? | C-PROCESSING 3 | trajectory thresholds |
| P-8 | Does each conclusion match a result? | C-EVIDENCE 3 | abstract, Sec. 4 |
| P-9 | Do counts agree across text, tables and figures, and recompute? | C-CONSISTENCY 1-3 | Tables 1-3, Figs. 2, A.1 |
| P-10 | Are sample size and unit of counting defined? | C-STATISTICS 1 | SI counts, samples, audit |
| P-11 | Are selection and audit choices disclosed? | C-STATISTICS 3 | Fig. A.1, Table A.1 |
| P-12 | Is there a datasheet-style account: composition, collection, errors and noise, redundancies, splits? (Gebru et al., arXiv:1803.09010) | ad hoc | whole paper |
| P-13 | Does the release have a persistent identifier and rich, searchable metadata? (Wilkinson et al., doi:10.1038/sdata.2016.18) | ad hoc | Sec. 5 |
| P-14 | Are spectroscopy acquisition conditions (voltage, angles, dispersion, dwell) available per spectrum? (unverified judgement) | ad hoc | Sec. 2 |

Dropped: C-CONTROLS 2 (blinding), except as it bears on the label audit (P-11); C-EVIDENCE 1, 2, 4 (no physical effect claimed); C-PROCESSING 2 (raw files are the release); C-STATISTICS 2 and 4 (no effects or fitted data).

## Part B: Reference triage

The reference list is author-year. Record checks used verify_citations.py.

| Reference | Role | Where | Record | Priority |
|---|---|---|---|---|
| Ede 2020 | comparison | Sec. 1.1, Table 1 | matches | high |
| Channing et al. 2026 | comparison | Sec. 1.1, Table 1 | arXiv:2604.24909 found | high |
| Sytwu et al. 2023 | comparison | Sec. 1.1, Table 1 | no identifier given; preprint arXiv:2306.11853 found | high |
| Ewels et al. 2016 | comparison | Sec. 1.1, 3, Table 1 | matches | high |
| Wall et al. 2026 | support for a statement on prior automation | Sec. 1 | matches | medium |
| Ivanova et al. 2025 | support | Sec. 1 | matches | medium |
| Kalinin et al. 2026 | support | Sec. 1 | matches | medium |

Background, low priority: Pennycook and Nellist 2011, Li 2025, Jamali 2026, Kalinin 2024, Fultz and Howe 2013, Annys 2023 (records match); Embodiment Collaboration (record year 2023, cited as 2025, arXiv:2310.08864); Ahn and Krivanek 1983 and Williams and Carter 2008 (not checked). No notices were seen on any record checked.

Incomplete citations: the Sytwu entry has no venue or identifier. No placeholders.

Uncited relevant work: none that can be named from a source opened here.
