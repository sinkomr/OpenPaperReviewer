# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: XPS core-level band-offset analysis (Kraut), XPS depth profiling to a buried interface, PL bandgap determination, HRXRD/RSM. Ad hoc items are written for the first three; HRXRD is covered by the core cards.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis detail available? | C-AVAILABILITY | p. 20; p. 5 |
| P-2 | Do the reported offsets, gaps and compositions carry uncertainties, carried through to derived values? | C-UNCERTAINTY | pp. 15-17 |
| P-3 | Is the energy scale calibration and charging treatment described? | C-UNCERTAINTY | p. 5 |
| P-4 | Is there a comparison in which the effect should be absent (a Ge, x = 0, reference; a repeat sample)? | C-CONTROLS | whole paper |
| P-5 | Are ordinary alternatives (surface state, damage, oxide, charging) tested for the trend? | C-CONTROLS | pp. 11-16 |
| P-6 | Are VBM line fits and peak fits described and shown robust? | C-PROCESSING | Figs. 3-6 |
| P-7 | Is the evidence for each conclusion shown, and matched in strength? | C-EVIDENCE | abstract, p. 18 |
| P-8 | Do any values lie beyond established expectations without comment? | C-EVIDENCE | Table 1 |
| P-9 | Are values and samples the same in abstract, text, tables, figures and SI, and can derived numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-10 | Is the number of independent samples and spots stated? | C-STATISTICS | pp. 5, 16 |
| P-11 | Is each core-level-to-VBM difference of the bulk reference consistent with a material constant (literature value, sample to sample)? Benchmark: Kraut et al. 1980 [C-001]. | ad hoc (XPS offsets) | Table 1 |
| P-12 | Do the interface spectra show the intended chemistry (O, C, Al, SiOx)? Benchmark: the logic of the Kraut method, which assumes the two interface core levels come from the junction described [C-001]; otherwise reviewer judgement. | ad hoc (XPS offsets) | Figs. 4-6, S4-S6 |
| P-13 | Is the overlayer at analysis thin enough for substrate photoelectrons to escape? Benchmark: inelastic mean free path formula of Tanuma, Powell and Penn [C-005] (record only; unverified judgement). | ad hoc (depth profiling) | pp. 11-14, S4-S6 |
| P-14 | Is the sputter source condition (cluster size, current) stated, and ion damage to VB and core levels assessed? (unverified judgement) | ad hoc (depth profiling) | p. 5 |
| P-15 | Is the PL signal above noise, and is the gap extraction from a PL peak justified? (unverified judgement) | ad hoc (PL) | Fig. S7 |

No core card was dropped. There are no user concerns.

## Part B: Reference triage

Record checks by title search of OpenAlex in this run; no notices found on the records looked up.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [22] Liu et al., Si/Ge0.89Sn0.11 (2026) | procedure; prior single-composition result | pp. 3, 5 | matches (10.1002/admi.70670) | high |
| [25] Kraut et al. 1980 | basis of the method | p. 15 | matches (10.1103/physrevlett.44.1620) | high |
| [26] Karthikeyan et al. 2023 | support for the hybridization mechanism | p. 15 | matches (10.1039/d3tc01018j) | high |
| [27] Ghosh 2023, [28] Rainko 2019, [29] Wei 2021; SI [1]-[5] | source of the l-GeSn gap (0.53 eV); redshift comparison | p. 17, p. 31 | [27] [28] [29] SI[2] match; SI[5] not found by title search | high |
| [24] Oehme et al. 2013 | Raman assignment | p. 8 | matches (10.1016/j.jcrysgro.2013.09.018) | medium |
| [23] Nawwar et al. 2022 | Raman disorder statement | p. 8 | matches (10.1039/d2ra04181b) | medium |
| [30] Anderson 1960 | CBO construction | p. 17 | not checked | low |

Background, low priority, not checked (no DOI or arXiv identifier printed): [1]-[21].

Incomplete citations: none found in the text.

Relevant work not cited:
- The same group's comparison of grafted and directly bonded Si/Ge [C-003] (arXiv:2611.02259), which gives the x = 0 end of the same series. A reader would expect it because it applies the same grafting and Kraut analysis to Ge.
