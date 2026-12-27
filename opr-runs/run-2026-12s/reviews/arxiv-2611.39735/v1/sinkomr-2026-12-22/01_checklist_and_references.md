# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques: IS, IMPS, IMVS with equivalent-circuit global fitting (ad hoc items written for these); JV characterisation (core cards only).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do reported quantities carry uncertainties with a stated origin, propagated to derived ones? | C-UNCERTAINTY | Table S1 |
| P-3 | Are calibrations (photon flux, LED, absorptance, solar simulator) described? | C-UNCERTAINTY | pp. 23-24 |
| P-4 | Is there a comparison where the effect should be absent? | C-CONTROLS | Figs 2 vs 3 |
| P-5 | Is each alternative to a headline interpretation tested by a measurement? | C-CONTROLS | §2.3, 2.4 |
| P-6 | Are fitting procedures described and features robust to them? | C-PROCESSING | Figs 2-4 |
| P-7 | Does each headline claim have independent lines of evidence, and are conclusions matched to results? | C-EVIDENCE | abstract, §4 |
| P-8 | Do values agree across text, figures, table and SI, and can derived numbers be recomputed? | C-CONSISTENCY | throughout |
| P-9 | Number of independent devices and repeatability | C-STATISTICS | pp. 23, 12-20 |
| P-10 | Are the three spectra taken in the same, stable, linear steady state (sweep repeats, Kramers-Kronig or Eq. (1) test)? Benchmark: Boukamp 1995 (doi:10.1149/1.2044210); ref. 24 | ad hoc (IS/IMPS/IMVS) | Figs 2-4 |
| P-11 | Is the circuit unique: were other topologies tried, and are parameters identifiable? Benchmark: ref. 24 | ad hoc (circuit fitting) | §2 |
| P-12 | Are resistances compared between devices at matched photogeneration (Rrec scales as 1/J)? Benchmark: diode small-signal relation; Pockett 2015 (doi:10.1021/jp510837q) | ad hoc (IS at open circuit) | §2.3, 2.4 |
| P-13 | Is the DC limit of the spectra consistent with the JV slope? | ad hoc (IS) | Figs 2-4 |

No core card dropped. Blinding and randomisation (C-CONTROLS 2) do not apply.

## Part B: Reference triage
Records were checked with `verify_citations.py` on 49 references with a DOI: 47 match; refs 14 and 15 returned HTTP 429 (checked later through OpenAlex, titles agree); ref. 28 was not parsed by the script input and was checked through OpenAlex (title, year agree). No notices were reported.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 24 | basis of Eq. (1), method and circuits | §1, 2.1, 2.2, SI | matches | high |
| 19 | basis of the inductive-branch interpretation | §1, 2.4 | matches | high |
| 29 | prior work used for the novelty statement | §1 | matches | medium |
| 28 | prior work used for the novelty statement | §1 | matches (OpenAlex) | medium |
| 36 | device fabrication, passivation effect | §2.2, 2.3, methods | matches | high |
| 18 | three-arc precedent | §1, 2.3 | matches | medium |
| 50 | LED correction protocol | methods | matches | low |

Background (low): 1-17, 20-23, 25-27, 30-35, 37-49.

**Incomplete citations.** Ref. 36 (Potsdam fabrication) is also cited for the Pavia fabrication (p. 23) alongside 48 and 49; it looks misplaced.

**Relevant work not cited.** A. Pockett et al., J. Phys. Chem. C 2015, 119, 3456 (doi:10.1021/jp510837q): IS, IMVS and IMPS on planar perovskite cells, with recombination resistance studied against light intensity.
