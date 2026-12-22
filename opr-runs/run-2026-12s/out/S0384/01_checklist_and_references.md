# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: SQUID magnetometry, FMR, TEM/EDX, AHE, angle-resolved second-harmonic Hall (SHH), macrospin modelling. Ad hoc items are written for SHH and magnetometry, which carry the headline.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available or described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties that include Ms, thickness, R_AHE, B_sat and fit choices? | C-UNCERTAINTY | Fig. 8 |
| P-3 | Are instruments and thicknesses calibrated? | C-UNCERTAINTY | Methods |
| P-4 | Is there a control in which the claimed torque should be absent, and is it absent? | C-CONTROLS | SHH |
| P-5 | Are alternatives to the headline interpretation tested by measurement? | C-CONTROLS | DL sign, peak |
| P-6 | Are background subtraction and fitting described and robust? | C-PROCESSING | SQUID, SHH |
| P-7 | Is the evidence proportionate to the tier-3 claims, with independent lines? | C-EVIDENCE | DL claims |
| P-8 | Are conclusions no stronger than the results? | C-EVIDENCE | abstract, conclusion |
| P-9 | Does any value lie far beyond established values without account? | C-EVIDENCE | ξ_DL = 19.17 |
| P-10 | Do values, ratios and signs agree across text and figures and recompute? | C-CONSISTENCY | whole paper |
| P-11 | Are sample/device numbers, unit of replication and scatter stated? | C-STATISTICS | SHH, SQUID |
| P-12 | Are field-independent (ANE) and field-linear (ordinary Nernst) thermal terms separated from the DL torque, by field range or control? | ad hoc (SHH): C-Av, C-R, C-L | Eq. 5, Fig. 2b |
| P-13 | Is the magnetization saturated in plane over the SHH fields, so that the 1/(B_ext + B_sat) form holds? | ad hoc (SHH): C-Av | Figs. 4, 8 |
| P-14 | Is the DL torque checked against stack-order reversal and a sample with no spin or orbital source? | ad hoc (SHH): C-Av, C-L | Fig. 8 |
| P-15 | Are efficiencies formed from the measured areal moment of the same samples at the measurement temperature? | ad hoc (magnetometry): C-Sala | Eq. 6 |

Citation ids: C-Av is C-003, C-R is C-002, C-L is C-001, C-Sala is C-004. C-Av = Avci et al., Phys. Rev. B 90, 224427 (2014), arXiv:1412.0865. C-R = Roschewsky et al., Phys. Rev. B 99, 195103 (2019). C-L = Lyalin, Chiang, Chien, arXiv:2607.27813 (2026). C-Sala = Sala and Gambardella, Phys. Rev. Research 4, 033037 (2022).

No core item was dropped. Blinding does not apply in the usual sense (automated measurement).

## Part B: Reference triage

The paper's list prints no DOI or arXiv identifiers; DOIs below were supplied by this review and checked with verify_citations.py.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [16] Sala 2022 | theoretical basis, comparison | pp. 1, 7, 8 | matches | none found | high |
| [15] Lee 2021 | support for RE conversion | p. 1 | matches | none found | medium |
| [14] Ding 2024 | support for RE conversion | p. 1 | matches | none found | medium |
| [26] Ueno 2015 | source of Co literature Ms | p. 4 | matches | none found | medium |
| [27] Scheunert 2012 | source of Gd literature Ms | p. 4 | matches | correction (doi:10.1063/1.4764523) | medium |
| [17] Andrés 2002 | Gd/Co intermixing | p. 2 | matches | none found | medium |
| [19] Colino 1999 | Gd/Co intermixing | p. 2 | lookup failed (HTTP 429); title, authors and year seen at OpenAlex | not checked | low |

Background, record not checked (no identifier printed): [1]-[13], [18], [20]-[25].

No placeholder citations found.

Relevant work not cited:
- Lyalin, Chiang, Chien, arXiv:2607.27813 (30 Jul 2026): reports a damping-like signal that keeps its sign between Cr/Co and Co/Cr, and attributes artefacts to the ordinary Nernst effect. A reader would expect it because it concerns the same signal in the same materials.
- Roschewsky et al., Phys. Rev. B 99, 195103 (2019): ordinary Nernst effect mimics the DL angular dependence in in-plane harmonic Hall data.
