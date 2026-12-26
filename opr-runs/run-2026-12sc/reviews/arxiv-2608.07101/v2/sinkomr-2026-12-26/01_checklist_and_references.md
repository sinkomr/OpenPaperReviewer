# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards: all seven apply. Dropped items: C-CONTROLS 2 (randomisation and blinding) does not apply to a film series measured on fixed instruments.

Techniques with ad hoc items: low-frequency kinetic-inductance resonator (superfluid stiffness); BKT analysis; mean-field (Finkel'stein, dirty-limit BCS) baseline; quantum-critical scaling. No ad hoc items for the BdG numerics or tunnelling (no method given for the latter).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available, or the analysis described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities (Js(0), Tc0, TBKT, RN) carry uncertainties? | C-UNCERTAINTY | Figs. 2, 3 |
| P-3 | Are model and definition uncertainties carried into the mean-field baseline? | C-UNCERTAINTY | Fig. 3f |
| P-4 | Are the L, C and TLS calibrations described and consistent? | C-UNCERTAINTY | pp. 15-19 |
| P-5 | Are ordinary alternatives for the stiffness deficit tested by measurement? | C-CONTROLS | pp. 5-6 |
| P-6 | Are processing steps (TLS subtraction, inflection Tc0, fits) described? | C-PROCESSING | pp. 18-20 |
| P-7 | Do results survive other reasonable processing and definition choices? | C-PROCESSING | Fig. 3 |
| P-8 | Does the evidence match the size of the claims about mechanism and order? | C-EVIDENCE | abstract, p. 6 |
| P-9 | Is each conclusion tied to a shown result at the same strength? | C-EVIDENCE | p. 6 |
| P-10 | Do any values lie beyond physical limits? | C-EVIDENCE | p. 18 |
| P-11 | Are sample lists, counts and values the same everywhere? | C-CONSISTENCY | whole paper |
| P-12 | Can derived numbers and curves be recomputed from the stated inputs? | C-CONSISTENCY | Eqs. 4-6, S.9 |
| P-13 | Do figures show what the text says, with correct axes and legends? | C-CONSISTENCY | Figs. 2, 3, ED 1, ED 4 |
| P-14 | Is the number and disorder coverage of samples enough for the regimes claimed? | C-STATISTICS | Fig. 3 |
| P-15 | Are fit ranges and fixed parameters in fits disclosed? | C-STATISTICS | Fig. 3f inset |
| P-16 | Is the BKT transition identified by a jump at Js = 2T/π, not only by an R(T) fit, at the highest disorder? | ad hoc (BKT; [C-001], [C-002]) | Fig. 2d |
| P-17 | Is the mean-field stiffness baseline built from a measured gap or a stated gap ratio? | ad hoc (stiffness; [C-003]) | Eq. 4 |
| P-18 | Is a critical exponent obtained with a fitted or independently fixed critical point, over a stated range? | ad hoc (scaling; [C-009]) | Fig. 3f inset |

## Part B: Reference triage

Record checks were run with `verify_citations.py` on the references with identifiers.

| Ref. | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [3], [55] | basis of the fermionic baseline | pp. 1, 9, 21 | [3] matches; [55] not checked | none found | medium |
| [7] | theory of phase fluctuations | pp. 1, 5 | matches | none found | medium |
| [15] | legend source of Js(0) points | Fig. 3e | matches | none found | high |
| [19] | Eq. 5 and Gi | pp. 2, 5, 9 | matches | none found | high |
| [21] | method, earlier BKT result | pp. 2, 3, 16-19 | matches | none found | high |
| [26] | InOx comparison, phase diagram | pp. 3, 6 | matches (Nature Physics 21, 104) | none found | high |
| [32] | zν = 2/3 benchmark | p. 5 | matches | none found | medium |
| [39] | µ/Js = π²/2 | p. 5 | matches | none found | medium |
| [40] | T0 ≈ 5.5 Js; legend source of T10%, Eg | p. 5, Fig. 3 | matches | none found | high |
| [46] | films like the sputtered ones | pp. 9, 14 | matches | none found | low |
| [48] | earlier µ, E* in NbN films | ED Fig. 3 | matches | none found | high |
| [35], [36] | gap and STS in NbN | p. 5 | match | none found | medium |
| [29], [30] | Δ-distribution and tunnelling data | pp. 3-5 | not checked: "in preparation", not available | | high, unreadable |

Background, record matches: [1], [2], [4], [5], [6], [11], [16], [17], [24], [25], [42], [45], [53], [54]. Not checked (no identifier or books, older journals): [8]-[10], [12]-[14], [18], [20], [22], [23], [27], [28], [31], [33], [34], [37], [38], [41], [43], [44], [47], [49]-[52], [56]-[58].

Incomplete or placeholder citations: "[cite A. Weitzel, A. Dutta, L.Pfaffinger et al., in preparation]" left in the Methods (p. 9). [29] and [30] are "in preparation" and supply data or statements used in Fig. 3 and the text.

Relevant work not cited where a reader would expect it:

- Haviland, Liu and Goldman, Phys. Rev. Lett. 62, 2180 (1989): named in the abstract, not in the list [C-012].
- [36] (Mondal et al. 2011) is cited only for STS; it also reports Js(0) falling below the BCS estimate near critical disorder in NbN and assigns it to phase fluctuations [C-003]. [48] (Yong et al. 2013) is cited only in ED Fig. 3; it reports a BKT transition that survives near the SIT in ultrathin NbN [C-002].
