# Checklist and reference triage

## Part A: Checklist
Techniques central to the headline: single-crystal structure (SXRD, STEM, SHG), low-temperature magnetotransport (Tc, Bc2, Hall, anomalous metal), ARPES. Ad hoc items are written for transport (anomalous metal, Bc2/Ising) and structure.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties, propagated into derived ones? | C-UNCERTAINTY | Figs. 2, 3, S8-S10 |
| P-3 | Is there a control in which the effect is absent (e.g. same-geometry reference, field-angle)? | C-CONTROLS | transport |
| P-4 | Are ordinary alternatives tested by measurement? | C-CONTROLS | AMS, Ising, Tc |
| P-5 | Are processing steps (antisymmetrization, normalization, criteria, fits) described and robust? | C-PROCESSING | Figs. 2, 3, S8-S10 |
| P-6 | Is the evidence proportional to tier-3 claims, with independent lines? | C-EVIDENCE | AMS, spin-split bands |
| P-7 | Do values agree between figures, text, abstract, supplement? | C-CONSISTENCY | whole paper |
| P-8 | Do recomputed numbers agree (mobility, coherence lengths, anisotropy)? | C-CONSISTENCY | pp. 9, 28-29 |
| P-9 | Are any values beyond established limits, and accounted for? | C-EVIDENCE | mobility, Bc2 |
| P-10 | How many crystals, and which one gave which figure? | C-STATISTICS | all |
| P-11 | Is Hall data antisymmetrized, odd in B, with a stated noise floor? Benchmark: Breznay & Kapitulnik 2017. | ad hoc (anomalous metal) | Fig. 3a,b |
| P-12 | Is saturation shown to survive low-pass filtering and low excitation current? Benchmark: Tamir et al. 2019. | ad hoc (anomalous metal) | Fig. 3c,d |
| P-13 | Is the Ising fit stable across criteria, and compared with the expected spin-orbit splitting? Benchmark: Xi et al. 2016. | ad hoc (Ising) | Figs. 2g, S9 |
| P-14 | Is the clean limit shown by comparing a mean free path with ξ from Hall or Drude data? Benchmark: Devarakonda et al. 2020. | ad hoc (transport) | S8 |
| P-15 | Is the new structure supported by a refinement with space group and atom positions that fix layer orientation? Benchmark: the SC-XRD refinements in Fan et al. 2024. | ad hoc (structure) | Fig. 1, S2 |

No core card was dropped. The randomization and blinding item of C-CONTROLS does not apply.

## Part B: Reference triage
Records were checked in batch with verify_citations.py (DOIs looked up; four first guesses corrected by search and rechecked).

| Ref | Role; where cited | Record | Notices | Priority |
|---|---|---|---|---|
| 5 Xi 2016 | theoretical basis of the Ising fit; pp. 1, 9, SM | matches | none found | high |
| 26 Sohn 2018 | second source for the model; p. 9 | matches | none | medium |
| 38 Wan 2023 | FFLO basis; conclusion, SM | matches | none | high |
| 27 Farrell 1990 | anisotropy benchmark; p. 9 | matches | none | medium |
| 7 de la Barrera 2018; 28 Lu 2015 | anisotropy benchmarks; p. 9 | match | none | medium |
| 16 Devarakonda 2020 | weak-coupling background; p. 4 | matches | none | medium |
| 18 Shi 2024 | intercalated superlattices; p. 4 | matches | none | medium |
| 35 Tsen 2016; 34 Saito 2015 | AMS precedent; p. 11 | match | none | medium |
| 39 Varma 1989 | non-Fermi-liquid linear ρ; SM | matches | none | medium |
| 43 Qin 2022 | S pz interlayer coupling, with 37, 42; SM | matches | none | low |
| 17 Zhang 2022 | monolayer-like bands; p. 12 | matches | none | low |

Background, low priority, records checked: 1 (book, no DOI, not checked), 2-4, 6, 8-15, 19-25, 29-33, 36, 37, 40-42. Reference 22 (Li 2020) carries a correction notice; no claim leans on it. Citation-form note: ref. 9 is printed with year 2011; the record gives 2012.

Incomplete citations: none found. "see Methods" and "see SM for details" point to text that does not contain the equations.

Relevant work not cited:
- Fan, Shi, Li, Xiang, Chen, arXiv:2411.12231 (2024): Ba0.75ClNbS2 bulk superconductor with Tc ≈ 1 K, the paper's own comparison compound.
- Breznay & Kapitulnik, Sci. Adv. 3, e1700612 (2017): the vanishing-Hall criterion used here.
- Tamir et al., Sci. Adv. 5, eaau3826 (2019): filtering removes apparent metallic states.
