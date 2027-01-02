# Checklist and reference triage

## Part A: checklist

Techniques behind the headline: polar MOKE spectroscopy; two-colour wide-field magneto-optical microscopy; Kerr/Voigt separation by symmetry under field cooling. Ad hoc items written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available or reproducible from the text? | C-AVAILABILITY | whole paper |
| P-2 | Do quantities carry uncertainties and calibration? | C-UNCERTAINTY | Figs. 1c, 2, 3c |
| P-3 | Is there a null where the effect should be absent (above TN, non-reversing regions)? | C-CONTROLS | Figs. 1e, 2 |
| P-4 | Are ordinary alternatives for each headline interpretation tested? | C-CONTROLS | Fig. 2f, Fig. 1e |
| P-5 | Is every processing step stated, with scales and raw frames? | C-PROCESSING | Figs. 1e, 2, 3 |
| P-6 | Is the evidence proportionate and do conclusions match results? | C-EVIDENCE | abstract, outlook |
| P-7 | Are samples and formulas the same everywhere? | C-CONSISTENCY | Methods, captions |
| P-8 | Do figures show what the text says, and are separate panels separate data? | C-CONSISTENCY | Figs. 2, 3 |
| P-9 | Are replication and number of thermal cycles stated? | C-STATISTICS | Figs. 2, 3 |
| P-10 | Does the Kerr part reverse with cooling field and vanish above TN (spectrum and images)? Benchmark: Watanabe et al., arXiv:2604.14947 [C-004] | ad hoc | Figs. 1c, 2 |
| P-11 | Is the Voigt assignment tested through its sin 2φ polarisation dependence and field parity? Benchmarks: Yang et al., arXiv:2605.24320 [C-006]; Liebman-Peláez et al., arXiv:2604.07653 [C-007] | ad hoc | Fig. 2f |
| P-12 | Are wide-field difference images protected against non-magnetic and parasitic contrast, with a stated reference protocol? Benchmark: Soldatov & Schäfer, arXiv:1612.02027 [C-008] | ad hoc | Methods |

No core card was dropped. Blinding and randomisation (C-CONTROLS item 2) do not bear on these measurements.

## Part B: reference triage

Record check: all 41 references were looked up with `verify_citations.py`; 40 match. Ref. 6 was reported not found only because the DOI breaks across a line in the text extraction; the DOI resolves. No notices were reported.

| Ref. | Role | Where | Record | Priority |
|---|---|---|---|---|
| 25 Amin 2024 | sole support for domain size, lithographic pinning, XMCD comparison | pp. 5–8 | matches | high |
| 19 Gonzalez Betancourt 2023 | disappearance of AHE below TN | p. 8 | matches | high |
| 41 Hajlaoui 2024 | disappearance of band splitting below TN | p. 8 | matches | high |
| 27 Watanabe 2026 | bulk scanning Kerr up to TN | pp. 2, 8 | matches | high |
| 10 Mazin 2023 | theoretical basis for the spectrum | p. 3 | matches | high |
| 24 Yang 2026 | large Voigt rotation | p. 4 | matches | medium |
| 28 Liebman-Peláez 2026 | Kerr/Voigt separation, large Voigt | pp. 3, 4 | matches | medium |
| 36 Soldatov 2017 | basis of the microscope method | pp. 5, 12 | matches | medium |
| 30 Mead 2026 | no spontaneous signal in films | p. 2 | matches | medium |
| 29 Yang 2026 | self-doping origin of sub-gap signal | p. 2 | matches | medium |
| 40 Sun 2025 | strain modulates magneto-optics | p. 5 | matches | low |

Background, low priority: refs. 1–9, 11–18, 20–23, 26, 31–35, 37–39.

Incomplete citations: none. "below the α-MnTe of ≈1.3eV" (p. 2) lacks the words "band gap" and a source for the value.

Uncited work: two web searches for earlier wide-field magneto-optical imaging of altermagnetic domains found none; no uncited source is named.
