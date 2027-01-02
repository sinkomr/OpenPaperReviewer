# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: SQUID magnetometry with weak-ferromagnet analysis; four-probe anisotropic resistivity; post-growth oxygen annealing; 139La NQR (cited, not repeated). Ad hoc items were written for annealing/phase purity, the magnetometry analysis and the transport.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2 | §3.1 |
| P-3 | Does each quantity carry an uncertainty? | C-UNCERTAINTY 1 | Table I |
| P-4 | Are uncertainties and model assumptions propagated? | C-UNCERTAINTY 2 | Table I |
| P-5 | Are instruments and constants calibrated or sourced? | C-UNCERTAINTY 3 | §2 |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS 1 | Figs. 2–7 |
| P-7 | Is each alternative tested by measurement? | C-CONTROLS 3 | §3, §4 |
| P-8 | Is each processing step described (demagnetization, ΔM, Hc)? | C-PROCESSING 1 | Figs. 1, 4 |
| P-9 | Do features survive reasonable processing choices? | C-PROCESSING 3 | Figs. 4, 8 |
| P-10 | Is the strength of evidence in proportion to tier-3 claims? | C-EVIDENCE 1 | §3.1, §4 |
| P-11 | Is there more than one independent line per headline claim? | C-EVIDENCE 2 | §3–4 |
| P-12 | Are conclusions no stronger than results? | C-EVIDENCE 3 | abstract, §5 |
| P-13 | Does any value exceed established limits or benchmarks? | C-EVIDENCE 4 | Table I, Fig. 6 |
| P-14 | Same samples and values everywhere? | C-CONSISTENCY 1 | whole paper |
| P-15 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | Table I |
| P-16 | Do figures show what the text says? | C-CONSISTENCY 3 | all figures |
| P-17 | Is the number of independent samples stated? | C-STATISTICS 1 | §2–3 |
| P-18 | Are selection choices (shown crystal) disclosed? | C-STATISTICS 3 | §3.2 |
| P-19 | Is scatter in keeping with the method? | C-STATISTICS 4 | figures |
| P-20 | Is phase separation excluded on the measured crystals, over the temperature range of the anomalies, with a stated detection limit? | ad hoc: Chou and Johnston 1996 [C-002] | §1, §4 |
| P-21 | Is the χ(T) peak shape distinguished from phase-separation sharpening? | ad hoc: Lavrov et al. 2001 [C-005] | Fig. 2 |
| P-22 | Is the derived Cu moment checked against direct moment determinations and the 2D Heisenberg value? | ad hoc: Reehuis et al. 2006 [C-007]; Sandvik 1997 [C-006] | Table I |
| P-23 | Is the in-plane exchange constrained by a measurement that does not assume TN? | ad hoc: Coldea et al. 2001 [C-009] | Eq. (10) |
| P-24 | Are absolute resistivities compared with published single-crystal values and the 2D quantum of resistance? | ad hoc: Ando et al. 2001 [C-008] | Fig. 6 |

Core items dropped: C-CONTROLS 2 (blinding does not apply), C-PROCESSING 2 covered by P-1, C-STATISTICS 2 (no significance tests), C-CONSISTENCY 4 (no repeated panels on inspection; covered in P-16).

## Part B: Reference triage

Record checks were run with verify_citations.py on 2026-12-26; no correction or retraction was reported for any record checked.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 25 Ihara 2025 | sole support for microscopic coexistence, homogeneity, 12 % field reduction | §1, §2, §3.1, §4 | matches | high |
| 36 Chou and Johnston 1996 | miscibility gap "not yet determined definitely" | p. 17 | matches | high |
| 34 Thio and Aharony 1994 | theoretical basis for Eqs. (1)–(7) | §3.1 | matches | high |
| 55 Manousakis 1991 | Eq. (6), (8) constants | p. 12 | matches | medium |
| 27 Thio 1988 | weak ferromagnetism, θ | §1, §3 | matches | medium |
| 59 Koga 1995 | earlier anomalies, phase separation | §3.2, §4 | matches | medium |
| 61 Yu 1996 | earlier anomalies | §3.2, §4 | first-author string differs ("J. D. Yu" against "Ding Yu" in the record); same work | medium |
| 38 Ando 2003 | antiphase domain boundaries | p. 14 | matches (printed article number 2470031; record 247003) | medium |
| 45 Lavrov | cited for phase separation behind the χ increase | p. 7 | mismatch: printed as Phys. Rev. Lett. 58, 2802 (1987); the Lavrov paper is 87, 017007 (2001) | medium |
| 46 Vaknin | φ(T) neutron result | p. 10 | mismatch: printed as Phys. Rev. Lett. 87, 0170071 (2001); Vaknin et al. is 58, 2802 (1987) | medium |
| 57 Maekawa and Fukuyama | localization lowers Tc | p. 15 | year differs: printed 1981, record 1982 | low |

Background, low priority, not checked individually: 1–24, 26, 28–33, 35, 37, 39–44, 47–54, 56, 58, 60, 62–69. Ref 1 prints "Z. Phys. 64" for Z. Phys. B 64.

No placeholder citations. Relevant work not cited: Reehuis et al., Phys. Rev. B 73, 144513 (2006), a neutron determination of the La2CuO4 moment that bears directly on Ms [C-007]; Ando et al., Phys. Rev. Lett. 87, 017001 (2001), in-plane resistivity of lightly doped La2−xSrxCuO4 crystals [C-008].
