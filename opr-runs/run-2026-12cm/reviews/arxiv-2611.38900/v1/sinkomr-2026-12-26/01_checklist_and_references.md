# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that carry the headline: oscillatory shear rheology with time-temperature superposition (TTS), dynamic vapor sorption (DVS) with ENSIC and Zimm-Lundberg analysis, image analysis of bubble growth with a cavitation scaling argument.

| Id | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | p.14 |
| P-2 | Do fitted constants and derived values carry uncertainties, carried through? | C-UNCERTAINTY | pp.6-13 |
| P-3 | Is there a comparison in which the claimed effect is absent; are ordinary alternatives (plasticizer mass dilution, Tg shift, free volume) tested? | C-CONTROLS | pp.7, 10-13 |
| P-4 | Is each processing step (TTS shifting, D fitting, curve matching, image thresholding) described and robust? | C-PROCESSING | pp.3-5 |
| P-5 | Is each conclusion no stronger than its result, with independent support? | C-EVIDENCE | abstract, p.13-14 |
| P-6 | Do values agree between text, captions, figures and equations, and can derived numbers be recomputed? | C-CONSISTENCY | all |
| P-7 | How many independent specimens stand behind each curve? | C-STATISTICS | pp.3-5 |
| P-8 | Is TTS validity tested (van Gurp-Palmen), and is a collapse of two materials checked on G', G'' and phase angle together with stated shift factors? | ad hoc (TTS); benchmark: the paper's ref. [9], not opened: unverified judgement | pp.6-9 |
| P-9 | Do constants quoted for a sorption model, used in a cluster-size formula, refer to the same concentration variable? | ad hoc (sorption); benchmark: logic; ref. [42] not opened: unverified judgement | pp.9-10 |
| P-10 | Does a bubble growth-rate law follow from the cited cavitation theory, with every gas that drives growth? | ad hoc (bubbling); benchmark: Gent & Tompkins 1969 (abstract), arXiv:2412.04617 (full text) | pp.12-13 |

No core card was dropped. Randomization and blinding (C-CONTROLS item 2) do not apply in a material way.

## Part B: Reference triage

Records were checked with Crossref-based lookup (`verify_citations.py`) where a DOI could be found for the reference; the printed list gives no DOIs and no titles, so identifiers were matched by the reviewer.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [24] Arauz-Moreno 2023 | source of all C-PVB water-transport data; diffusion model, heat of solution | pp.4, 9-12 | matches | high |
| [34] Stevels 2024 | sole source of 27 and 17 wt% plasticizer | p.3 | not checked (no matching record found) | high |
| [30] Stevels, D'Haene 2020 | sole source of Tg 28 and 43 °C | pp.3, 8 | incomplete entry: no title or venue | high |
| [36] Shabbir 2015 | basis of the hydrogen-bond signatures | pp.7, 13 | matches | high |
| [50] Gent & Tompkins 1969 | basis of growth-rate law | p.12 | matches | high |
| [51] Henzel 2022 | basis of growth-rate law | p.12 | matches | high |
| [42] Favre 1996, [43], [44] | ENSIC and cluster-size theory | pp.9-10 | [42], [44] match; [43] author field garbled ("TrongáNguyen, Q. et al.") | medium |
| [31] Arauz-Moreno 2022 | comparison of C-PVB rheology (SI) | p.3-4 | matches | medium |
| [19], [15]-[17], [21], [37], [49] | hydrogen-bond background and interpretation | pp.2-12 | [15], [17], [19], [21], [37], [49] match | medium |
| [39], [40] Eastman datasheets | PVB density | p.8 | not checked | medium |

Background, low priority, record checked where an identifier was found: [1]-[14], [16], [18], [20], [22], [23], [25]-[29], [32], [33], [35], [38], [41], [45]-[48]. [18] and [20] are theses (not checked). No notice was found by the lookup on any checked record.

Incomplete citations: [30] has no title or venue; [39], [40] have no URL; [2] lists one author twice ("Doi, M.; Edwards, S. F.; Edwards, S. F.").

Uncited relevant work: C. Arauz-Moreno et al., arXiv:2412.04617 (bubbling of RB41 with a relaxation modulus along the heating ramp, DG41 bake test). A reader would expect it because the top inset of Fig. 12 plots A/A0 against a modulus, which that preprint does for RB41.
