# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: broadband FMR damping analysis; spin-pumping voltage (SP-FMR); CVD growth and structural characterization (TEM, Raman, AFM). Ad hoc items were written for all three. No core card was dropped.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data, and where to get them, stated? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | Sec. 2–4 |
| P-3 | Do quantities carry uncertainties carried through to derived values? | C-UNCERTAINTY | Tables 1–2, θ, λ |
| P-4 | Are instruments and h_RF calibrated? | C-UNCERTAINTY | SP-FMR |
| P-5 | Is there a control where the effect should be absent, on a matched substrate? | C-CONTROLS | FMR, SP-FMR |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | α, voltage |
| P-7 | Are fit choices (weights, model, excluded points) disclosed and robust? | C-PROCESSING, C-STATISTICS | Fig. 2–4 |
| P-8 | Does evidence match the size of claims; values within known limits? | C-EVIDENCE | g_eff, θ |
| P-9 | Do text, tables, figures and abstract agree; do numbers recompute? | C-CONSISTENCY | whole paper |
| P-10 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 2–3 |
| P-11 | Number of samples and devices stated? | C-STATISTICS | all |
| P-12 | Is scatter consistent with quoted errors? | C-STATISTICS | Figs. 2B, 3B, 3C |
| P-13 | Is two-magnon scattering / inhomogeneity separated from spin pumping (e.g. thickness of the ferromagnet, out-of-plane FMR)? | ad hoc; benchmark C-003 | g_eff |
| P-14 | Is g_eff compatible with the Sharvin-limited mixing conductance of the metal it crosses? | ad hoc; benchmark C-001, C-002 | g_eff |
| P-15 | Is rectification and thermal signal separated (angle, power, thickness dependence of voltage)? | ad hoc; unverified judgement | SP-FMR |
| P-16 | Are Raman mode labels allowed by the symmetry of the claimed phase? | ad hoc; benchmark C-004 | Fig. 1C |

## Part B: Reference triage

Record checks by verify_citations.py on DOIs found through Crossref; no correction or retraction notices were reported for any record checked.

| Ref | Role | Cited at | Record check | Priority |
|---|---|---|---|---|
| 5 Tummala | growth protocol, sample basis | p. 1, 2, 9 | matches | high |
| 15 Zheng 1T'-MoTe2 | main comparison for g, λ, θ | p. 2, 7, 9 | matches (DOI 10.1016/j.jallcom.2025.178775) | high |
| 31 Safeer | λ range | p. 7 | matches | medium |
| 14 Zheng WTe2 | comparison λ, g | p. 2, 7 | matches | medium |
| 34, 35 Isasa erratum, Chen | heavy-metal θ benchmark | p. 9 | matches | high |
| 32, 33 Tserkovnyak, Feng | spin-pumping theory, lineshape | p. 7 | matches | medium |
| 18, 19 Tokaç, Beaujour | g = 2.25 | p. 4 | matches | medium |
| 6, 7, 9, 10 Longo, Fettizio | Au-interlayer precedent | p. 2, 5 | matches (7: record has no authors or year) | medium |
| 11, 36 Paul, Tsipas | Td phase at room temperature | p. 2, 9 | matches | medium |
| 3, 12 Berger, Deng | Td transition, Fermi arcs | p. 1, 2 | matches | medium |
| 24–29 Barin, Madakson, Ahmed, Thajitr, Kumar | interface thermodynamics | p. 5 | 26 corrected DOI 10.1063/1.349565; 27–29 match; 24, 25 not checked | medium |
| 37 Martella | growth details | p. 9 | DOI 10.1021/acs.cgd.1c00130 found by title | medium |

Background, low priority: 1, 2, 4, 8, 13, 16, 17, 20, 21, 22, 23, 30, 38. Record notes: Ref. 4 is printed with first author "Cheong, H., Cheon, Y." and the record lists Cheon first; 1 and 22 lookups were rate-limited in the batch (1 confirmed through OpenAlex).

Incomplete citations: Ref. 23 lacks a page number ("80,."); Ref. 24 title repeated.

Relevant work not cited: Zwierzycki et al. 2005 (C-001), the calculated limit on the spin-mixing conductance, which a reader would expect beside a value about 6 to 13 times above it.
