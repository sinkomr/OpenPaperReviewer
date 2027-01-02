# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: scanning tunnelling microscopy/spectroscopy (STM/STS) in a vector field (ad hoc items); slab DFT (ad hoc items); tight-binding modelling (core cards only); magnetometry (core cards only).

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do peak positions carry an uncertainty with a stated method? | C-UNCERTAINTY | Figs. 3, 4 |
| P-3 | Is there a control in which the effect should be absent? | C-CONTROLS | Fig. 4a, h |
| P-4 | Are normalization and window averaging described and robust? | C-PROCESSING | Fig. 4 |
| P-5 | Is the evidence proportionate to each headline claim? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do values agree between figures, text and abstract? | C-CONSISTENCY | Figs. 3–6 |
| P-7 | Are numbers of crystals, locations and repeats stated? | C-STATISTICS | Figs. 2–4 |
| P-8 | Is the spectroscopic feature shown to be spatially reproducible, including its field shift? Benchmark: the field-shift map and multiple samples in C-001. | ad hoc | Figs. 3, 4 |
| P-9 | Is momentum-space character tested experimentally (e.g. quasiparticle-interference imaging)? Unverified judgement. | ad hoc | Sec. II B |
| P-10 | Is a Zeeman-like shift decomposed into spin and orbital parts? Benchmark: C-001, which compares the measured moment with the spin value. | ad hoc | Fig. 4i |
| P-11 | Is the energy match between DFT and dI/dV tested against E_F alignment and computational choices? Unverified judgement. | ad hoc | Figs. 2d, 5 |
| P-12 | Are DFT slab thickness, functional and broadening stated? Unverified judgement. | ad hoc | Figs. 3, 5 |

No core card was dropped. Randomization and blinding (C-CONTROLS item 2) are not usual for this kind of measurement.

## Part B: Reference triage

Record check by `verify_citations.py` (51 references with identifiers): 50 match; 1 reported mismatch, ref. [5] (year), which comes from the reference being split over two columns in the text extraction; the PDF prints 2011, as the record does. [48] is the paper's own Supplemental Material placeholder.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [29] Yin 2018 | Fe3Sn2 STM; basis for inactive in-plane Kane–Mele SOC; bilayer termination | pp. 2, 3, 7 | matches | none reported | high |
| [30] Lin 2018 | identical wide-range spectrum and termination | pp. 2, 3 | matches | none reported | high |
| [44] Prodan 2025 | moment orientation vs field | pp. 2, 5 | matches | none reported | high |
| [46] Fang 2022 | helical nodal lines and surface flat bands | p. 2 | matches | none reported | high |
| [48] Supplemental Material | bulk orbital magnetism, data, methods | p. 7 | no record (placeholder) | — | high, not available |
| [16], [17] | N-layer surface bands | p. 2 | matches | none reported | medium |
| [36], [49], [50] | anomalous Hall anisotropy; orbital moments | p. 7 | matches | none reported | medium |
| [20] | orbital magnetism in rhombohedral graphene | p. 8 | matches | none reported | low |

Background, low priority (records match): [1]–[15], [18], [19], [21]–[28], [31]–[35], [37]–[43], [45], [47], [51], [52].

### Incomplete citations

- [48] "[URL will be inserted by publisher]".
- Appendices A and B are cited but absent.

### Relevant work not discussed

- Ref. [8] (Yin et al. 2019, Co3Sn2S2) is cited only in a list of kagome compounds, although it reports a near-E_F dI/dV peak with a field-sign-independent upward shift of about 0.17 meV/T [C-001]. A reader would expect a comparison.
- Ref. [30] is not mentioned as a flat-band report, although its abstract claims one near E_F in Fe3Sn2 [C-002].
