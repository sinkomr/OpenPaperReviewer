# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind Figs. 2–4 available? | C-AVAILABILITY | p. 5 |
| P-2 | Are code and analysis described well enough to repeat? | C-AVAILABILITY | SM |
| P-3 | Is there a control in which the claimed signatures should be absent? | C-CONTROLS | Fig. 2 |
| P-4 | Are ordinary alternatives tested by measurement? | C-CONTROLS | pp. 2–4 |
| P-5 | Does more than one independent measurement support the Dirac state? | C-EVIDENCE | whole |
| P-6 | Do conclusions match results in strength? | C-EVIDENCE | abstract, summary |
| P-7 | Do values exceed known limits without comment? | C-EVIDENCE | Fig. 2 |
| P-8 | Same samples and values everywhere? | C-CONSISTENCY | main, SM |
| P-9 | Can derived numbers be recomputed? | C-CONSISTENCY | pp. 2–3 |
| P-10 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2, 4 |
| P-11 | Are separate measurements separate data? | C-CONSISTENCY | Fig. 2 |
| P-12 | Is the number of independent samples stated? | C-STATISTICS | SM |
| P-13 | Are effect sizes given, not only words? | C-STATISTICS | p. 2 |
| P-14 | Are analysis choices (which crystal, which run) disclosed? | C-STATISTICS | SM |
| P-15 | Is scatter consistent with the measurement? | C-STATISTICS | Fig. 2 |
| P-16 | Do quantities carry uncertainties, propagated? | C-UNCERTAINTY | pp. 2–3 |
| P-17 | Is calibration/geometry factor described? | C-UNCERTAINTY | SM |
| P-18 | Is processing described? | C-PROCESSING | Fig. 2 |

The card items on randomization/blinding and on image processing are dropped as not applicable.

Ad hoc items. Techniques: magnetotransport (P-19 to P-23), single-crystal XRD (P-24), DFT with Wannier analysis (P-25, P-26).

| Id | Question | Benchmark | Where |
|---|---|---|---|
| P-19 | Does interlayer MR follow the zero-mode form (ρzz ∝ 1/(B+B0)), with field sweeps and angle dependence? | Tajima et al., PRL 102, 176403 (2009) | Fig. 2b |
| P-20 | Does in-plane MR scale as reported for organic Dirac systems? | Kobara et al., JPSJ 89, 113703 (2020) | Fig. 2a |
| P-21 | Are carrier density and mobility measured (Hall)? | Tajima et al., JPSJ 69, 543 (2000) | p. 2 |
| P-22 | Is negative longitudinal MR checked against current-path artefacts (contact placement)? | dos Reis et al., New J. Phys. 18, 085006 (2016) | Fig. 2b |
| P-23 | Is zero-field ρ(T) compared quantitatively with the reference Dirac system? | Liu et al., PRL 116, 226401 (2016) | p. 2 |
| P-24 | Are refinement statistics and deposition given? | unverified judgement | p. 5 |
| P-25 | Is SOC strength consistent with independent estimates? | Winter et al., PRB 95, 060404 (2017) | p. 3 |
| P-26 | Are compared calculations done on structures at matching conditions? | unverified judgement | SM p. 2 |

## Part B: Reference triage

Records checked with `verify_citations.py` on 28 references with DOIs: all 28 match (first author and year; titles are not printed in the paper). Notices: ref. 18 (Ohki et al., PRB 107, L041108) carries a Crossref "correction" entry dated 2023-02-06; its content was not obtained. Refs. 22 and 33–40 are included in the check.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 6 | resemblance to α-(ET)2I3 | p. 2 | matches | medium |
| 8 | α-(BETS)2I3 Dirac-like with gap; I3 structure | p. 1, 2 | matches | medium |
| 9 | anisotropy ∼10³ and upturn of α-(BETS)2I3; correlation TI | p. 1, 2 | matches | high |
| 19 | ambient-pressure [Pt(dmdt)2] | p. 1 | matches | medium |
| 22 (SM 1) | earlier report of the AuCl2 salt | SM p. 1 | matches | high |
| 33 | anisotropy of α-(ET)2I3 | p. 2 | matches | high |
| 35 | zero-field resemblance to α-(ET)2I3 | p. 2 | matches | high |
| 37 | two-step in-plane MR | p. 2 | matches | high |
| 38, 39 | interlayer negative MR and interpretation | p. 3, 4 | matches | high |
| 40 | SOC scale | p. 3 | matches | medium |

Background (low), records match: 1–5, 7, 10–18, 34, 36. Refs. 23–31, 41–43 are software, methods, footnote or repository entries; not individually checked beyond the Crossref list.

**Incomplete citations.** Ref. 22 has volume but no page.

**Relevant work not cited.** T. Naito and R. Doi, "Band Structure and Physical Properties of α-STF2I3: Dirac Electrons in Disordered Conduction Sheets", Crystals 10, 270 (2020), doi:10.3390/cryst10040270: ambient-pressure transport, susceptibility and optics on a Dirac candidate, bearing on the "only organic conductor" sentence (p. 1).
