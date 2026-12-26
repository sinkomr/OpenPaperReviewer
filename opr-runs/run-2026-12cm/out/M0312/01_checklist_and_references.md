# Phase 1: checklist and reference triage

## Part A: checklist

Core cards (all seven apply; C-CONTROLS §2, randomization and blinding, and C-CONSISTENCY §4, duplicated panels, are not material here and are not listed).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data or analysis code available? | C-AVAILABILITY | whole paper |
| P-2 | Do BL, BKL, Be, BN and temperatures carry uncertainties, propagated into derived values? | C-UNCERTAINTY | pp. 6–11 |
| P-3 | Is the conversion ρ → BN calibrated, with its constants stated? | C-UNCERTAINTY | Figs. 2–4, Eq. 3 |
| P-4 | Is there a control that separates spin temperature from other responses? | C-CONTROLS | abstract, Fig. 4 |
| P-5 | Is each headline value supported by the data under reasonable changes of model and fit range? | C-PROCESSING | Figs. 4, 5 |
| P-6 | Is the evidence in proportion, and are conclusions no stronger than results? | C-EVIDENCE | abstract, conclusions |
| P-7 | Do numbers agree between sections and recompute from their inputs? | C-CONSISTENCY | Tables 1, 2, A1, A2; pp. 9–11 |
| P-8 | Are the number of runs and meaning of error bars stated? | C-STATISTICS | Figs. 3–5 |

Ad hoc items. Techniques used: Hanle-effect detection of the Overhauser field, adiabatic demagnetization and spin-temperature analysis, and longitudinal-field dependence of optical cooling. Items were written for all three.

| Item | Question | Benchmark source |
|---|---|---|
| P-9 | Is the Hanle curve used to convert ρ to field measured under the same excitation as the data, with its full functional form including any field-independent part? | Litvyak et al., Phys. Rev. B 108, 235204 (2023), Eqs. for the three-stage protocol (doi:10.1103/PhysRevB.108.235204) |
| P-10 | Is the nuclear spin temperature concept tested by a measurement that could fail? | Chekhovich et al., Nature Materials 16, 982 (2017), population mapping (doi:10.1038/nmat4959) |
| P-11 | Does the demagnetization model include every field acting during measurement (Knight field), and is the Knight field determined independently (for example from the zero of BN(Bz))? | Litvyak et al., Phys. Rev. B 114, 245202 (2026) (doi:10.1103/8l2t-ll3v) |
| P-12 | Are the Overhauser field at full polarization and the electron g factor consistent with each other? | Ulhaq et al., Phys. Rev. B 93, 165306 (2016); Nguyen et al., Phys. Rev. Lett. 131, 210805 (2023) |

## Part B: reference triage

Record check: `verify_citations.py` on the 25 references with identifiers, 2026-12-26. 24 match; no correction or retraction notice was reported. Titles of [10], [12], [15], [26] contain MathML in the registry record and were compared by eye: same works. [22] (ENSDF DOI) has no Crossref record; doi.org resolves it to https://www.osti.gov/servlets/purl/1845010/.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [8] | source of dot dimensions, temperature benchmark, 0.35 μK estimate | pp. 2, 8, 10 | matches | none reported | high |
| [12] | basis of method and of BL contributions; bulk value | pp. 3, 4, 7, 8 | matches | none reported | high |
| [13] | basis of method and Eqs. 1–2; ξ range | pp. 3, 4, 6, 9 | matches | none reported | high |
| [28] | theory for ξ(τc) | p. 9 | matches | none reported | high |
| [2] | alternative mechanism, Eq. 17 | pp. 2, 9, 10 | matches | none reported | high |
| [26] | strain benchmark, ge | pp. 8, 9 | matches | none reported | high |
| [29] | ge | p. 9 | matches | none reported | medium |
| [21] | InGaAs local field; bears on novelty | p. 7 | matches | none reported | high |
| [24], [25] | gradient-elastic constants | p. 9 | matches | none reported | medium |
| [6] | record polarization | p. 2 | matches | none reported | low |
| [27] | theory, ξ for short correlation time | p. 9 | not checked (no DOI) | not checked | medium |
| [20] | ξ range, GaAs:Mn local fields (conference abstract) | pp. 4, 9 | not checked (no identifier) | not checked | medium |

Background, low priority: [1], [3], [4], [5], [7], [9], [10], [11], [14], [15], [16], [17], [18], [19], [22], [23]; records match where an identifier exists ([22] as above); [9], [19] not checked.

Incomplete citations: [30] is in the reference list and is not cited in the text.

Relevant uncited work: none named.
