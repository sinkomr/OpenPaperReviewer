# Checklist and reference triage

## Part A: Checklist

Techniques: XRMS, representation analysis, single-crystal neutron diffraction, single-crystal XRD. Ad hoc items are written for each.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available or described enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do reported quantities carry uncertainties and are calibrations described? | C-UNCERTAINTY | Figs. 1–3 |
| P-3 | Is there a null or control for each effect, and are alternatives tested by measurement? | C-CONTROLS | magnetic and lattice claims |
| P-4 | Are fitting choices described and results robust to them? | C-PROCESSING | Fig. 3 |
| P-5 | Are conclusions no stronger than the results, with independent lines of evidence? | C-EVIDENCE | abstract, summary |
| P-6 | Do text, figures and captions agree? | C-CONSISTENCY | whole paper |
| P-7 | Is the number of crystals stated and is scatter consistent with error bars? | C-STATISTICS | Figs. 1–3 |
| P-8 | XRMS: is the moment direction fixed by azimuth dependence or reflections seen in a stated geometry? Benchmark C-009, C-002. | ad hoc | Fig. 1 |
| P-9 | Representation analysis: are basis vectors consistent with the site symmetry? Benchmark C-001, C-002. | ad hoc | p. 4 |
| P-10 | Neutrons: are alternative models compared with a figure of merit? Benchmark C-001. | ad hoc | Fig. 2f |
| P-11 | XRD: is a split reflection shown to be intrinsic, with a control reflection? Benchmark C-002. | ad hoc | Fig. 3 |

No core card was dropped. C-CONTROLS item 2 (blinding) does not apply.

## Part B: Reference triage

Record checks by `verify_citations.py` on the DOIs in the PDF's links.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [18] | resistivity upturn in members | intro | matches | medium |
| [19] | same | intro | matches | medium |
| [21] | comparison: GdCuAs2 structure, splitting, kink | intro, results, summary | matches | high |
| [22] | comparison: SmCuAs2 | intro, results | matches | high |
| [23] | theoretical basis for frustration scenario | intro | matches | medium |
| [27] | previous powder neutron result | intro, results | not checked by script (rate limit); opened directly | high |
| [32], [33] | basis of the mean-field lattice rule | results | matches | medium |
| [30] | E1 resonance | results | matches | low |
| [24] | monoclinic alternative | results | matches | low |
| [20] | upturn (master's thesis) | intro, methods | not checked (no identifier) | low |

Background, low priority: [1]–[17], [25], [26], [28], [29], [31]. The entry for [16] prints no authors (the record lists Li and co-authors); [13] has a PDF address pasted as an arXiv link. Records for the other background entries with a DOI either match or were not returned by the lookup; [1], [2], [4] were not checked. No notices were reported.

No incomplete placeholder citations in the text.
