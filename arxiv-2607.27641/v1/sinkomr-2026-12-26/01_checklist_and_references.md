# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that carry the headline: lock-in harmonic transport, four-probe R(T, B, VBG) of a 2D superconductor, power-law and linear fitting, TDGL fluctuation theory. Ad hoc items were written for harmonic transport, 2D superconducting transport and fluctuation theory.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do quantities carry uncertainties, and are they propagated (α*, I*, T*, Tc, ξ)? | C-UNCERTAINTY | Figs. 2(d), 3(e), 4(b),(d) |
| P-3 | Is lock-in phase, amplitude convention and sign stated and consistent? | C-UNCERTAINTY | Figs. 1–3 |
| P-4 | Is there a control where the effect should be absent (normal state, reference resistor, non-superconducting device)? | C-CONTROLS | Figs. 1–3 |
| P-5 | Are ordinary alternatives (heating, contacts, critical current, vortex flow) tested by measurement? | C-CONTROLS | p.3–5 |
| P-6 | Are fit windows, normalizations and corrections described and robust? | C-PROCESSING | Figs. 2, 3(e), 4 |
| P-7 | Is the evidence proportionate to the claim, with more than one independent line? | C-EVIDENCE | abstract, summary |
| P-8 | Do conclusions match results in strength and scope? | C-EVIDENCE | abstract, p.5 |
| P-9 | Do the same quantities agree across figures, text and captions? | C-CONSISTENCY | Figs. 1–4 |
| P-10 | Can derived numbers be recomputed? | C-CONSISTENCY | p.2, p.4 |
| P-11 | How many devices stand behind each result? | C-STATISTICS | p.2 |
| P-12 | Is the third harmonic consistent with the measured first harmonic of the same I–V? [C-005] | ad hoc (harmonic transport) | Fig. 1(c),(d) |
| P-13 | Is V3ω ∝ I³ shown over a range of current, with V3ω small compared with V1ω, as the perturbative expansion requires? [C-005] | ad hoc (harmonic transport) | Fig. 2 |
| P-14 | Is self-heating excluded as a source of nonlinearity? [C-006] | ad hoc (2D superconducting transport) | p.5 |
| P-15 | Are inhomogeneity and vortex physics separated from the claimed mechanism in nonlinear I–V? [C-004] | ad hoc (2D superconducting transport) | p.3–4 |
| P-16 | Is the fluctuation expression used inside its range (T above Tc, weak field), and set against earlier theory? [C-002], [C-003] | ad hoc (fluctuation theory) | p.3 |

No core card was dropped. Randomization and blinding (C-CONTROLS 2) and image-duplication tests (C-CONSISTENCY 4) apply only loosely.

## Part B: Reference triage

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [31] Mi et al., arXiv:2312.05824 | comparison (magnitude, non-monotonic current dependence) | p.2 | matches | none | high |
| [19] Ye et al., PRB 106, 045414 | comparison (magnitude) | p.2 | matches | none | high |
| [33] He et al., Nat. Nanotechnol. 19, 1460 | comparison, analysis procedure, e–e mechanism | p.1, 2 | matches | none | high |
| [49] Jindal et al., Nature 613, 48 | support for compensation-point optimum | p.5 | matches | none | medium |
| [47] Rhodes et al., Nano Lett. 21, 2505 | Pauli limit, two-band Hall | p.4, 5 | matches | none | medium |
| [48] Tang et al., Nano Lett. 23, 7516 | Pauli limit | p.4 | matches | none | medium |
| [46] Hoshino et al., PRB 98, 054510 | Josephson relation, theory basis | p.3 | matches | none | medium |
| [45] Minnhagen, RMP 59, 1001 | vortex physics | p.3 | matches | none | low |
| [43] Aslamazov and Larkin 1968; [44] Schmid 1969 | theory basis | p.3 | [44] matches; [43] not checked (no identifier) | none | medium |

Other references checked and matching, no notice: [1], [2], [16], [20], [26], [28], [32], [38], [59]. The remaining references are background and were not checked. [59] duplicates [45].

**Incomplete citations:** ref. [42] gives the supplement location as "[URL]".

**Relevant work not cited:**
- Mishonov, Posazhennikova and Indekeu, arXiv:cond-mat/0106168 (2001): proposes third-harmonic measurement of fluctuation conductivity above Tc within TDGL. [C-002]
- Dorsey, PRB 43, 7575 (1991): nonlinear conductivity near Tc with TDGL. [C-003]
- Venditti et al., PRB 100, 064506 (2019): inhomogeneity as a source of nonlinear I–V in 2D superconductors. [C-004]
