# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: single-crystal XRD, magnetometry with Curie-Weiss analysis, resistivity (ambient and pressure) with power-law fits, low-temperature specific heat, DFT band structure. Ad hoc items were written for the last four; none for XRD.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Do derived numbers (gamma, theta, mu_eff, R_H, KW ratio) carry uncertainties and propagated systematics? | C-UNCERTAINTY | Figs. 2-4, Table S2 |
| P-3 | Are calibrations and pressure determination described? | C-UNCERTAINTY | p. 8 |
| P-4 | Is there a control or reference (phonon background, other samples, null)? | C-CONTROLS | Figs. S2, 2e |
| P-5 | Are ordinary alternatives (CDW, impurity, fit artefact, instrument) excluded? | C-CONTROLS | pp. 4-7 |
| P-6 | Are backgrounds, fit ranges and symmetrisation described, and are results robust to them? | C-PROCESSING | Figs. 2-4 |
| P-7 | Is each conclusion stated no more strongly than its result? Independent lines of evidence? | C-EVIDENCE | abstract, summary |
| P-8 | Do text, figures, captions and tables give the same values and units? | C-CONSISTENCY | whole paper |
| P-9 | Can derived numbers be recomputed? | C-CONSISTENCY | Figs. 2c-d, S3, Table S1 |
| P-10 | How many crystals carry each result; is reproducibility shown? | C-STATISTICS | p. 8 |
| P-11 | Is a power-law exponent established over a wide enough temperature range, with stated rho0 treatment? (benchmark: v. Loehneysen et al., arXiv:cond-mat/0606317, Sec. II) | ad hoc, transport | Figs. 2b, 4 |
| P-12 | Is a Kadowaki-Woods placement based on a measured T^2 regime, with carrier density and dimensionality considered? (benchmark: Jacko et al., arXiv:0805.4275) | ad hoc, transport/heat capacity | Fig. 3c |
| P-13 | Is quantum criticality shown by an order parameter vanishing with enhanced scattering or mass, compared on a common scale? (benchmark: arXiv:cond-mat/0606317) | ad hoc, transport | Fig. 4 |
| P-14 | Is a claim of magnetic frustration consistent with f = abs(theta)/T_N >~ 10 used for strong geometrical frustration? (benchmark: Ramirez and Syzranov, arXiv:2408.16054) | ad hoc, magnetometry | p. 4 |
| P-15 | Is gamma extracted where C/T = gamma + beta T^2 actually holds? (unverified judgement) | ad hoc, heat capacity | Fig. 3b |
| P-16 | Is "topological" shown by an invariant or an equivalent analysis, and is the magnetic state treated? (benchmark for classification: Regnault et al., arXiv:2106.05287) | ad hoc, DFT | Fig. 5 |

No core card was dropped. No user concerns.

## Part B: Reference triage

Record check: `verify_citations.py` on 32 references with DOIs or arXiv ids supplied by the reviewer: all matched, no correction or retraction notices reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 4 CsCr3Sb5 (Liu 2024) | comparison of gamma and KW ratio; analogue | pp. 2, 5, Fig. 3c | matches | high |
| 29 Ni3In (Ye 2024) | source of KW diagram data and comparison | p. 5, Fig. 3c | matches | high |
| 30 CsV3Sb5 (Duan) | benchmark gamma | p. 5 | matches | medium |
| 20 CsV3Sb5 (Ortiz 2020) | benchmark D(E_F) | p. 7 | matches | medium |
| 33 diatomic kagome (Sethi) | basis of the model, t2/t1 | p. 7 | matches | high |
| 26 (Zhou) | source of model band structure (caption) | Fig. 5 | matches | medium (no open copy found) |
| 17 (Liu, Meng, Liu) | kagome-like bands without ideal kagome | pp. 2, 7 | matches | medium |
| 31 (Kadowaki-Woods), 32 (Jacko) | KW ratio | p. 5 | matches | medium |
| 28 (Dai) | SDW analogy | p. 4 | matches | low |

Background, low priority: 1-3, 6, 10, 12-15, 19, 21-25, 27, 34-39 (records match); 5, 7, 8, 9, 11, 16, 18 have no identifier in the paper and were not checked.

Incomplete citations: none found. Reference 34 lists no journal name.

Relevant work not cited (all opened in this run): Xiao et al., arXiv:2603.08565 (v1 9 Mar 2026), and Zhao et al., Chin. Phys. Lett. 43, 060703 / arXiv:2603.16625, both report Cs3V9Te13 with structure, transport, magnetisation and (the first) specific heat. Both were posted before this preprint (9 and 17 March 2026, against 29 March). A later theory paper (arXiv:2610.21854, Oct 2026) computes a noncollinear magnetic ground state.
