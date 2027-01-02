# Checklist and reference triage

## A. Checklist
Techniques: powder XRD, EDX/SEM, resistivity, ac susceptibility, ZF-µSR, TF-µSR (vortex-lattice analysis). Ad hoc items are written for TF-µSR, ZF-µSR and transport.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis detail available? | C-AVAILABILITY | whole paper |
| P-2 | Do quoted quantities carry uncertainties, carried into derived ones? | C-UNCERTAINTY | Fig. 3, p. 6 |
| P-3 | Is there a comparison where the effect is absent (normal state, type-I crystal)? | C-CONTROLS | Fig. 2 |
| P-4 | Is processing (multi-Gaussian fit, σnm subtraction) repeatable? | C-PROCESSING | p. 5 |
| P-5 | Is the evidence in proportion to the claim? | C-EVIDENCE | abstract, conclusion |
| P-6 | Are values consistent between text, equations and figures, and recomputable? | C-CONSISTENCY | p. 3–6 |
| P-7 | Is the number of samples stated and the scatter consistent with the errors? | C-STATISTICS | p. 2, Fig. 3 |
| P-8 | Is the σ(H)–λ relation used inside its stated range of κ and b? | ad hoc; benchmark E. H. Brandt, Phys. Rev. B 68, 054506 (2003) | Eq. 6 |
| P-9 | Can the λ(T) data separate a full gap from nodes with impurity scattering (T² law)? | ad hoc; benchmark Hirschfeld and Goldenfeld, Phys. Rev. B 48, 4219 (1993) | Fig. 3a |
| P-10 | Is the superconducting volume fraction from the TF fit reported? | ad hoc; unverified judgement | Fig. 2 |
| P-11 | Is a bound given on the ZF field change? | ad hoc; unverified judgement | Fig. 2a |
| P-12 | Is the mean free path derived with stated kF and ρ0, and checked against the type-I/II threshold? | ad hoc; benchmark M. V. Salis et al., Phys. Rev. B 105, 054508 (2022) | p. 4 |

No core card was dropped.

## B. Reference triage
Record checks with `verify_citations.py` (Crossref and arXiv). All listed records match the cited first author and year unless said otherwise.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 7 Leng 2017 | type-I, Bc, surface SC, two-step | p. 1–3 | matches | none | high |
| 11 Leng 2019 | type-I µSR, contrast | p. 1, 4 | matches | none | high |
| 14 Das 2018 | STS gap agreement; coexistence | p. 1, 6 | matches | none | high |
| 15 Le 2019 | 341 nm bound, mechanism | p. 2, 4 | matches | none | high |
| 18 Salis 2022 | disorder-induced type-II; Hc2 comparison | p. 2, 5 | matches | none | high |
| 26 Brandt 2003 | basis of λ, Hc2 | p. 6 | matches | none | high |
| 20 Amit 2018 | RRR > 200 | p. 2 | matches | none | high |
| 21 Leng 2019/2020 (pressure) | two-step behaviour | p. 2 | matches | none | medium |
| 25 Singh 2019 | inhomogeneous mean free path | p. 4 | matches | none | medium |
| 8 Clark 2018 | vortex core in STS | p. 1 | matches | none | medium |
| 13 Sirohi 2019 | coexistence | p. 1 | matches | none | medium |
| 34 Anemone 2021 | λe-ph = 0.58 | p. 6 | matches | none | medium |
| 35 Das 2021 | comparison ns values | p. 6 | matches | none | medium |
| 12 Salis 2018 | κ range, penetration depth | p. 1 | not found (no identifier resolved) | not checked | low |

Background, low priority: refs 2–5, 9, 10, 16, 17, 19, 22–24, 27–32, 36, 37 (records match; no notices found). Ref 1 carries two publisher errata (10.1038/nphys4328, 10.1038/nphys4315); ref 6 carries a correction (10.1038/s41467-017-02460-w); both are background. Ref 33 has no DOI tried here: not checked.

Incomplete citations: none found. "Tian et al." (p. 2, 4) refers to ref. 15, whose record and arXiv copy list Le as the family name.

Relevant work not cited: E. I. Timmons et al., Phys. Rev. Research 2, 023140 (2020), a controlled-disorder study of PdTe2 with penetration depth, which a reader would expect beside a claim that disorder changes the superconductivity. Refs. 28–33 are cited for the gap function.
