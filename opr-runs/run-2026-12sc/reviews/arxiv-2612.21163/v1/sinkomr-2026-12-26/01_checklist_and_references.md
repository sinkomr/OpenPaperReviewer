# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: tunable-cavity haloscope data taking; haloscope analysis and limit setting. Ad hoc items written for both. No core card was dropped.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available or the analysis reproducible from the text? | C-AVAILABILITY | whole paper |
| P-2 | Do headline numbers carry uncertainties, propagated from gain, noise temperature, Veff, Q, β? | C-UNCERTAINTY | pp. 3–5 |
| P-3 | Are calibrations described? | C-UNCERTAINTY | p. 3 |
| P-4 | Is there a control or positive control showing a signal would be seen? | C-CONTROLS | p. 4 |
| P-5 | Were analysis choices (M, representative spectrum, threshold) fixed or disclosed? | C-CONTROLS, C-STATISTICS | pp. 3–4 |
| P-6 | Is every processing step described and robust to choices? | C-PROCESSING | pp. 3–4 |
| P-7 | Do conclusions match results in scope? | C-EVIDENCE | abstract, conclusions, Fig. 5 |
| P-8 | Do values agree between text, figures and cited work, and recompute? | C-CONSISTENCY | whole paper |
| P-9 | Is scatter consistent with the noise; are threshold statistics valid per bin? | C-STATISTICS | Fig. 4 |
| P-10 | Is signal recovery efficiency measured or simulated (injection, baseline-subtraction attenuation)? Benchmark: Brubaker et al., arXiv:1706.08388 [C-003] | ad hoc (analysis) | p. 4 |
| P-11 | Is the signal line shape and its position within a bin accounted for? Benchmark: [C-003] | ad hoc (analysis) | Eqs. (4)–(7) |
| P-12 | Is the fixed-polarization factor that of the stated confidence level, orientation and integration time? Benchmark: Caputo et al. [C-002] | ad hoc (analysis) | p. 4 |
| P-13 | Are Q, β and Veff known at each scanned frequency? Benchmark: the cavity paper [C-001] | ad hoc (haloscope) | p. 2, Eq. (8) |
| P-14 | Does the injected-noise penalty follow the radiometer relation (time ∝ T²)? Benchmark: [C-003] | ad hoc (haloscope) | p. 3 |

## Part B: Reference triage

Records were looked up with `verify_citations.py` using DOIs or arXiv identifiers supplied by the reviewer (the paper prints identifiers only for [7], [14], [48]).

| Ref | Role | Cited for | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [17] Maiello et al., Phys. Rev. Applied 26, 054032 | sole support for Q0 over the range; source of Veff | pp. 1, 2, 4 | matches (10.1103/k4tb-q2pd) | none found | high |
| [5] Caputo et al. 2021 | source of cos²θ and of the plotted limits | pp. 1, 4, 5 | matches | none found | high |
| [13], [14], [15] | scan-speed gains (background) | p. 1 | matches | none found | low |
| [2] Read 2014 | local density | p. 1 | matches | none found | low |
| [20], [21], [22] | cavity coating, QDM, gain method | pp. 1–3 | matches | none found | medium |

Background, low priority, record matches: [1], [3], [4], [6]–[12], [16], [18], [19], [23]–[28], [30]–[33], [35]–[51], [53]–[57]. [29] and [52] were located by title search in Crossref (10.1103/d7mg-6sqq; 10.1103/4dv9-72t5), volume and article number agreeing. [34] carries a publisher correction on its record (it is only a plotted limit here).

Placeholder or missing citations: none found.

Relevant work not cited: D. Vattolo et al., "Spectral shaping of Gaussian white noise for synthetic axion signal generation in microwave cavity haloscopes", arXiv:2609.28538 [C-004], which describes synthetic-signal injection for measuring recovery efficiency.
