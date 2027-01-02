# 01 Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply). Items dropped: C-CONTROLS 2 (blinding/randomisation, not applicable to a gate-sweep transport and capacitance study of single devices); C-STATISTICS 3's stopping rule (no sampling).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties including systematics? | C-UNCERTAINTY | Figs. 2–3, Table I |
| P-3 | Are uncertainties propagated from calibration and model choices? | C-UNCERTAINTY | SI IX, X |
| P-4 | Is there a comparison where the effect should be absent? | C-CONTROLS | CDW states, Ext. 4 |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | §II, IV |
| P-6 | Is each processing step described and robust to its choices? | C-PROCESSING | gap extraction, fan fits |
| P-7 | Is evidence in proportion for tier-3 claims, with independent methods? | C-EVIDENCE | H1, H7 |
| P-8 | Do conclusions match results? | C-EVIDENCE | abstract, §V |
| P-9 | Do values agree across text, figures, tables; can derived numbers be recomputed? | C-CONSISTENCY | throughout |
| P-10 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2, 4 |
| P-11 | How many devices stand behind each result? | C-STATISTICS | D1, D2 |

Techniques: penetration-field capacitance, magneto-transport, Landau-fan (Středa) analysis. Ad hoc items were written for all three.

| Id | Question | Benchmark | Where |
|---|---|---|---|
| P-12 | Are capacitance values read as compressibility only where the dissipative component is negligible (f ≪ 1/RC)? | Goodall, Higgins, Harrang, PRB 31, 6597 (1985), doi:10.1103/PhysRevB.31.6597 — record checked only; **unverified judgement** | Figs. 1b, 4; SI IX |
| P-13 | Is the chemical-potential jump robust to the background/zero level? | Aronson et al., PRX 15, 031026 (2025), arXiv:2408.11220 (gap extraction with background choice) | SI IX A |
| P-14 | Is Hall quantisation shown by a plateau with vanishing R_xx? | Lu et al., Nature 626, 759 (2024), arXiv:2309.17436 | Fig. 2d, g |
| P-15 | Does each Středa slope agree with the assigned C within a stated total uncertainty? | Ilani et al., Nature 427, 328 (2004), arXiv:cond-mat/0402026 (slopes quantised to νh/e) | Table I |
| P-16 | Is a near-zero non-local resistance enough to show a quantised edge? | unverified judgement (Landauer–Büttiker reasoning) | Fig. 4 |

## Part B: Reference triage

Record check: all 64 references carry DOI or arXiv links in the PDF; `verify_citations.py` found 64 of 64 records matching and reported no correction or retraction.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [3] Lu 2024 | prior FQAH states; resistive region; D2 origin | intro, §I, §II | matches | high |
| [4] Lu 2025 | EQAH; h/e² quantisation (sole support for "known to display quantised Hall resistance") | intro, §IV, V | matches | high |
| [15], [16], [21] | theory: 1/3 unstable to CDW | §V | matches | high |
| [30] Aronson 2025 | CDW in moiré-proximal; ν = 1 gap comparison | §I, §III | matches | high |
| [42] Choi 2025 | ν = 1 gap comparison | §III | matches | medium |
| [29] Han 2026 | Wigner crystal in unaligned R5G | §I | matches | medium |
| [25] Eisenstein 1994 | gap relation; GaAs comparison; negative compressibility | intro, §III | matches | medium (not openly available) |
| [45] Xiao 2011 | explanation of small gaps | §III | matches | medium |
| [39] Assouline 2024 | gap definitions, comparison | §III | matches | medium |
| [5] Xie 2025 | FQAH in other layer number | intro | matches | low |

Background, low priority, records match: [1, 2, 6–14, 17–20, 22–24, 26–28, 31–38, 40, 41, 43, 44, 46–64].

Placeholder citations: none. Reference numbering restarts in Methods/SI (separate lists).

Work a reader would expect:
- Pan et al., arXiv:2602.04561 (Feb 2026), a reported ν = −1/3 FQAH state in twisted MoTe2 (optical), not cited, and in tension with "missing in either FQAH system".
- Ilani et al., Nature 427, 328 (2004), compressible localized states inside quantised-Hall plateaus, relevant to the §V priority statement.
- The paper cites [30] but does not mention that [30] reports a ν = 1/3 FCI in R5G/hBN (moiré-proximal) down to 0.2 T.
