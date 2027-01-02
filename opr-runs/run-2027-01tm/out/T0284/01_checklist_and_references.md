# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: DC/AC magnetometry of ground powders, single-crystal susceptibility, magnetoresistance, Hall effect. Ad hoc items written for all four.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data and analysis available or reproducible? | C-AVAILABILITY | whole paper |
| P-2 | Do derived values carry uncertainties, carried through? | C-UNCERTAINTY | Tables I, II; App. A, C |
| P-3 | Are controls present for grinding damage, oxide, bulk impurities? | C-CONTROLS | Fig. 1, Fig. 3 |
| P-4 | Is each processing step (backgrounds, offsets, χ0, antisymmetrization) described? | C-PROCESSING | Figs. 2, 3, 7, 9 |
| P-5 | Is evidence proportionate, and does each conclusion match a result? | C-EVIDENCE | abstract, p.6 |
| P-6 | Do values, units and sample descriptions agree everywhere and recompute? | C-CONSISTENCY | whole paper |
| P-7 | How many independent samples; are analysis choices disclosed? | C-STATISTICS | Figs. 1–4 |
| P-8 | Does the Weiss-temperature sign match the stated interaction? Benchmark: Mugiraneza and Hallas (2022) [C-001] | ad hoc (susceptibility) | p.4 |
| P-9 | Is spin-glass/superparamagnetic freezing tested by AC frequency dependence? Benchmark: Binder and Young (1986) [C-016] | ad hoc (AC magnetometry) | App. B |
| P-10 | Is the moment's scaling with measured surface area shown? Benchmark: unverified judgement (a surface term is proportional to area) | ad hoc (powders) | Fig. 1 |
| P-11 | Are the MR fit parameters identifiable on each axis? Benchmark: unverified judgement | ad hoc (MR) | Eq. 2, Table II |
| P-12 | Are multi-channel alternatives to anomalous Hall covered, not only bulk? Benchmark: unverified judgement | ad hoc (Hall) | App. D |

No core card was dropped.

## Part B: Reference triage

Record check by `verify_citations.py` (DOIs supplied by the reviewer where the paper prints none).

| Ref | Role and where cited | Record | Notices | Priority |
|---|---|---|---|---|
| [6] Petrovic 2005 | crystal growth; bulk spin-gap form; thermal activation (pp.2, 4) | matches | none found | high |
| [9] Eo 2023 | bulk activation, basis of two-carrier argument (pp.5, 9) | matches | none found | high |
| [14] Chikina 2020 | surface-state mechanism (p.1) | matches | none found | low |
| [15] Li 2024 | gapped surface states, spin gap (p.1) | matches | none found | high |
| [16] Horn 2026 | current-direction independence; surface magnetic anisotropy (pp.1, 4) | matches | none found | high |
| [17] Ohtsuka 2021 | FeSi film moment (Table I) | matches | none found | low |
| [19] Avers 2024 | FeSi powder moment (Table I) | matches | none found | medium |
| [31] Mazin 2021 | altermagnet prediction (p.1) | matches | none found | low |
| [35] Coey 2016 | oxide/surface alternative (pp.1, 4) | matches | none found | medium |
| [36] Li 2012 | cited for thermally activated moment (p.2) | matches (title: Sphericities of non-spherical objects) | none found | medium |
| [37] Mugiraneza 2022 | Curie-Weiss analysis (pp.2, 8) | matches | none found | medium |
| [38] Brantley 2000 | roughness factor 4–11 (pp.3, 9) | matches | none found | high |
| [40] Alves 2017 | wasp-waisted loops (p.3) | DOI tried by reviewer not in registry; not checked | not checked | low |
| [41] Binder 1986 | spin-glass behaviour (pp.3, 9) | matches | none found | medium |
| [42] Sundaresan 2006 | oxide alternative (p.4) | matches | none found | medium |
| [46] Takahashi 2011 | bulk mobility (p.9) | matches | none found | medium |
| [48] Du 2021 | Fe per cell (p.8) | matches | none found | low |

Background, low priority: [1]–[5], [7], [8], [10]–[13], [18], [20]–[30], [32]–[34], [39], [43]–[45], [47]. Of these [5], [7], [24], [25] match; the others were not checked.

Incomplete citations: [10], [29], [30], [34] lack page or venue detail; no placeholder found.

Relevant uncited work: Petrovic et al., Phys. Rev. B 67, 155205 (2003), arXiv:cond-mat/0206190, the single-crystal bulk susceptibility anisotropy of FeSb2 [C-006]. Hu et al., Phys. Rev. B 79, 064510 (2009), on Te-doped FeSb2, is cited by [16] for anisotropic moments and would bear on the bulk-defect alternative (abstract only opened) [C-019].

Also relevant and not cited: K.-J. Xu et al., arXiv:2611.19804 (15 Nov 2026), ARPES on the FeSb2 (010) surface [C-020].
