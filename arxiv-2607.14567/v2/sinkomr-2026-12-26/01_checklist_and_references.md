# Phase 1: Checklist and reference triage

## A. Checklist

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available or a reason given? | C-AVAILABILITY | whole paper |
| P-2 | Are T_c, ρ, periods and fitted quantities given with uncertainties and a stated criterion? | C-UNCERTAINTY | Figs. 1-3 |
| P-3 | Do controls separate the proposed cause from ordinary ones (no light, other substrate, alloying, heating)? | C-CONTROLS | p. 8, SI |
| P-4 | Are selection, normalisation, offsets and fits of data disclosed? | C-PROCESSING | Figs. 2a, 3b, 3e, SI 12 |
| P-5 | Is the evidence proportionate to each claim? | C-EVIDENCE | abstract, conclusions |
| P-6 | Do text, figures, captions and SI agree, and can derived numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-7 | How many devices and switching cycles support each statement? | C-STATISTICS | SI 5 |
| P-8 | Zero resistance: is the noise floor given, and are onset, midpoint and zero distinguished? Benchmark: Venditti et al. 2019 (arXiv:1905.01221), transport analysis of 2D transitions | ad hoc (transport) | Figs. 1, 2 |
| P-9 | BKT: does α(T) rise through 3 and keep rising on cooling, fitted above the noise, and is the stiffness consistent with it? Benchmark: Venditti et al. 2019, Eq. (1) | ad hoc (transport) | Fig. 3b |
| P-10 | Is the T_c of the new phase distinguished from known Al-Si metastable alloys? Benchmark: Lamoise et al. 1976; Chevrier et al. 1987 | ad hoc (materials) | p. 8 |
| P-11 | Is structure measured in the same state as transport, with controls on lamella preparation? Unverified judgement | ad hoc (TEM) | SI 3 |
| P-12 | Is the laser-heating estimate consistent with energy balance and with the melting and eutectic temperatures? Benchmark: Chesser et al. (arXiv:2301.11172), T_eu = 850 K | ad hoc (ultrafast) | Fig. 1d-f, SI 2, 6 |
| P-13 | Is superconductivity shown by a probe other than resistance (Meissner, gap, tunnelling)? Unverified judgement | ad hoc (superconductivity) | whole paper |

Techniques given ad hoc items: four-probe transport, materials/phase analysis, TEM, ultrafast laser excitation. No core card was dropped.

## B. Reference triage

Records were checked with `verify_citations.py` on 36 references for which an identifier could be assigned. The paper prints no DOIs; identifiers were supplied by the reviewer, so "not found" for a reviewer-supplied identifier was followed by a title search.

| Ref | Role | Where | Record check | Priority |
|---|---|---|---|---|
| 24 Venditti | comparison of I_c; BKT basis | p. 6 | matches | high |
| 33 Lamoise, 34 Meunier | Al-Si alloy T_c (alternative explanation) | p. 8 | 33 matches; 34 found by title | high |
| 37, 38 Chevrier | Al-Si alloy T_c and resistivity | p. 8 | match | high |
| 40 Fujikawa | diffusion barrier; also cited for quasiparticle traps | pp. 8, 10 | matches | high |
| 43 Yeh | other mechanisms raising T_c in Al | p. 8 | matches | medium |
| 51 Li | interface chemistry, carrier trapping | p. 9 | matches (title differs slightly) | high |
| 27 Ephron | basis of MQTV reading | p. 7 | year wrong: cited 1995, record 1996 | medium |
| 31 Sacépé | critical-current formula | p. 7 | matches; a publisher correction (doi:10.1038/s41567-018-0359-6) is on the record; its content was not checked | medium |
| 29 FGL, 30 Benfatto | creep formula; stiffness | p. 7 | match | medium |
| 44 Liu | thermally activated MD motion | p. 8 | matches | medium |
| 47 Gornostyrev | kinks and metastability | p. 9 | year wrong: cited 1998, record 1999 | medium |
| 41 Chang | hexagonal Si T_c | p. 8 | matches | low |

Background, low priority (records match where checked): 1, 2, 4, 5, 6, 8, 9, 18, 20, 22, 23, 26, 28, 42, 48, 49, 50, 52. Not checked (no identifier or title search not done): 3, 7, 10-17, 19, 21, 25, 32, 45, 46, 53-57; 35, 36, 39 exist or were not found under the reviewer-supplied identifier (35 and 36 found by title search; 39 not located).

Incomplete citations: ref. 21 ("arXiv (2026)", no identifier); ref. 56 (no venue or identifier).

Relevant work not cited: M. Suda, R. Kato, H. M. Yamamoto, "Light-induced superconductivity using a photoactive electric double layer", Science 347, 743 (2015): light-induced superconductivity with a reversibly photoswitched double layer (abstract read), which a reader would expect beside the statement that earlier routes "are not switchable by light" and the "first time" claim.
