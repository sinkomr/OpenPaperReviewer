# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards read: consistency, controls, evidence, processing, statistics, uncertainty, availability. Techniques written for: inelastic neutron scattering (time-of-flight and triple-axis). Phenomenological Landau/symmetry modelling: items P-13, P-14.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Same values and positions everywhere and consistent with cited sources? | C-CONSISTENCY 1 | text, figures |
| P-2 | Do derived numbers follow from stated inputs? | C-CONSISTENCY 2 | Eq. 1, Fig. 4 |
| P-3 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 1-3 |
| P-4 | Is there a null where the effect should be absent? | C-CONTROLS 1 | 12 T data |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | central mode |
| P-6 | Is evidence in proportion to tier-3 claims, with independent lines? | C-EVIDENCE 1-3 | abstract, discussion |
| P-7 | Are processing steps described and features robust to them? | C-PROCESSING 1-3 | Figs. 3 |
| P-8 | Are uncertainties given and significance stated for peaks? | C-STATISTICS, C-UNCERTAINTY | Fig. 3 |
| P-9 | Are data and analysis available? | C-AVAILABILITY | p. 8 |
| P-10 | Is each resonance identified against a reference state (above Tc or Hc2) and at matched resolution? | ad hoc: C-011 (Stock 2008), C-001 (Stock 2012) | Fig. 3 |
| P-11 | Is spin character established by polarization analysis? | ad hoc: C-003 (Raymond 2015) | abstract, p. 6 |
| P-12 | Are peak energies, widths and intensities from fits reported with uncertainties and resolution? | ad hoc: C-001 (Stock 2012) | Figs. 1c, 3h |
| P-13 | Are model parameters constrained by data, and does the model agree with data at all fields including H = 0? | ad hoc: C-001 (Stock 2012) | Eq. 1, Fig. 4 |
| P-14 | Is the intensity of a condensate-enabled channel consistent with the order-parameter field dependence? | ad hoc: C-005 (Gerber 2013) | p. 7 |

Dropped: C-CONTROLS 2 (blinding; not applicable), C-CONSISTENCY 4 is covered under P-3, C-EVIDENCE 4 (no value beyond an established limit).

## Part B: Reference triage

Record lookup run on all 35 references with a DOI (verify_citations.py): all resolve to the cited work; five (12, 14, 22, 31, 40) omit year or journal name in the list. Refs 35, 36 (ILL data DOIs written as text), 38, 39 and 24 (placeholder) carry no checked DOI. No correction or retraction notice was reported by the lookup.

| Ref | Role | Cited at | Record | Priority |
|---|---|---|---|---|
| 16 Stock 2012 | splitting, softening, upper branch, intensity ratio | pp. 2-7, Figs. 1c, 4d | matches | high |
| 21 Song 2020 | upward dispersion, splitting, intensity ratio | pp. 2-6 | matches | high |
| 19 Raymond 2015 | wavevector δ, precursor interpretation | pp. 2-3 | matches | high |
| 29 Gerber 2013 | wavevector selection, Q phase | p. 5 | matches | high |
| 31 Koutroulakis 2010 | explains central mode below HQ | p. 7 | matches (year not given) | high |
| 40 Raymond 2011 | field data in Fig. 1c | Fig. 1c | matches (year not given) | high |
| 13 Bianchi 2002 | Pauli limit; Q phase as SDW | pp. 2 | matches | medium |
| 22 Shimahara 2000 | triplet favoured at high field | p. 4 | matches (year not given) | medium |
| 15 Stock 2008 | zero-field resonance | p. 2 | matches | medium |

Background, low priority (record checked): 1-12, 14, 17, 18, 20, 23, 25-28, 30, 32-34, 37.

Incomplete citations: Ref. 24 ("link will be inserted").

Relevant work not cited:
- Akbari and Thalmeier, Phys. Rev. B 86, 134516 (2012): explains the in-plane doublet splitting within a spin-exciton model (C-009).
- Demler and Zhang, Phys. Rev. Lett. 75, 4126 (1995): neutron resonance as a finite-momentum spin-triplet particle-particle mode seen through the condensate (C-010).
