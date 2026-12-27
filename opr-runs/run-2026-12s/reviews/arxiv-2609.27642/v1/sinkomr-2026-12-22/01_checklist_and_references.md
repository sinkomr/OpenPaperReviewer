# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: field-dependent magnetotransport, and SQUID magnetometry of an ultrathin bilayer on a bulk substrate. Ad hoc items are written for both. XRD gets one item. All core cards apply; none dropped.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, code and analysis detail available? | C-AVAILABILITY | whole paper |
| P-2 | Do derived quantities carry uncertainties, propagated? | C-UNCERTAINTY | XRD, fits, Hp, MRp, Hcr |
| P-3 | Are instruments calibrated (field zero, moment)? | C-UNCERTAINTY | Hc, peak fields |
| P-4 | Is there a control in which each effect should be absent (single LCMO, single SIO, bare substrate)? | C-CONTROLS | M(T), M(H), MR |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | 42 K anomaly, asymmetry, positive MR |
| P-6 | Were steps taken against expectation bias? | C-CONTROLS | analysis |
| P-7 | Is evidence proportionate to the tier-3 claim, with independent lines? | C-EVIDENCE | interfacial pinning mechanism |
| P-8 | Do conclusions match results in scope and strength? | C-EVIDENCE | abstract, conclusion |
| P-9 | Do any values lie beyond established limits? | C-EVIDENCE | χ⁻¹, magnetization, resistivity |
| P-10 | Are all processing steps described (subtraction, symmetrisation, fits)? | C-PROCESSING | M(H), M(T), R(H) |
| P-11 | Are unprocessed data shown, and are results robust to processing? | C-PROCESSING | M(H), R(H) |
| P-12 | Are sample numbers and repeats stated? | C-STATISTICS | all |
| P-13 | Are exclusions and fit ranges disclosed? | C-STATISTICS | power-law fits |
| P-14 | Is the scatter in keeping with the measurement? | C-STATISTICS | Figs. 2-5, 7 |
| P-15 | Do values agree between text, figures, captions and abstract, and can they be recomputed? | C-CONSISTENCY | whole paper |
| P-16 | Is R_xx(H) separated from R_xy by field symmetrisation or contact exchange? Benchmark: an even/odd decomposition of measured resistivity in field (C-001). | ad hoc: magnetotransport | Figs. 4, 5 |
| P-17 | Are field history, sweep order and temperature stability reported, and is a field-sign asymmetry reproduced in both sweep directions? For a pinning origin, is it set and reversed by field cooling (C-002)? | ad hoc: magnetotransport | Figs. 4, 5 |
| P-18 | Is positive low-field MR tested against anisotropic MR from magnetization rotation (field-angle or current-angle dependence) (C-003)? | ad hoc: magnetotransport | Fig. 4b |
| P-19 | Is the substrate (and its impurities) measured or subtracted in a way that does not remove or create film signal (C-004, C-005)? | ad hoc: thin-film magnetometry | Fig. 2 |
| P-20 | Is an interfacial antiferromagnetic coupling shown by a loop shift or an element-resolved probe (C-002, C-006)? | ad hoc: thin-film magnetometry | Sec. III B, Fig. 6c |
| P-21 | Does the XRD analysis support orientation and epitaxy (in-plane scan, rocking curve)? Benchmark: the same group's earlier SrIrO3 film study did both (C-007). | ad hoc: XRD | Fig. 1a |

## Part B: Reference triage

Records were looked up in Crossref where a query returned the work; the reference list carries no DOIs or arXiv identifiers.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [9] Yin, APL 110, 122401 (2017) | chirality-dependent MR, theoretical basis | Intro, Discussion | matches | correction (erratum, APL 112, 249901, 2018; doi:10.1063/1.5041318), content not read | medium |
| [24] Hao, PRL 119, 027204 | ordering in SIO-based superlattices | Intro, Discussion | matches | none found | medium |
| [25] Hao, Nat. Phys. 14, 806 | same | Discussion | matches | none found | low |
| [26] Chaurasia, PRB 103, 064418 | weak FM in SIO films; support for SIO ordering | Sec. III B, Discussion | matches | none found | high |
| [34] Roy, Adv. Phys. Res. 3, 2300087 | comparison: LCMO(0.5)/SIO only negative MR | Discussion | matches (online 2023) | none found | medium |
| [35] Matsuno, PRL 114, 247209 | ordering up to about 150 K | Discussion | matches | none found | medium |
| [36] Wang, PRL 109, 137201 | MnIr ordering; anisotropy in MnIr junctions | Discussion | matches | none found | medium |
| [37-44] UMR papers | analogy for the asymmetry | Discussion | not checked individually; [37] topic checked through arXiv copy | none found | medium ([37]) |
| [45] Nogués and Schuller, JMMM 192, 203 | exchange bias | Discussion | matches | none found | medium |
| [32] Hwang, PRL 75, "5" | MR peaks near Tc | Sec. III D | mismatch: page is 914, not 5 | none found | low |
| [33] Gunes, MSEB 136, 41 | 60% MR comparison | Sec. III D | matches | none found | low |
| [18] Millis, Nature 392, 147 | LCMO Tc about 240 K | Intro, Sec. III B | matches (cited as "392, 6672", an issue number) | none found | low |
| [27] Kharkwal; [28] Kim | exchange bias; fringe formula | Discussion; Sec. III A | matches | none found | low |

Background, low priority, not checked: [1-8], [10-17], [19-23], [29-31], [46], [47].

**Incomplete citations.** Ref. [16] reads "SrIro3 4 multilayer" (garbled title). Several page fields give issue numbers. No placeholders.

**Relevant work not cited.** Anisotropic MR from magnetization rotation as a source of positive low-temperature MR in LCMO films in perpendicular field (C-003). Symmetry rules for even and odd parts of resistivity in field (C-001).
