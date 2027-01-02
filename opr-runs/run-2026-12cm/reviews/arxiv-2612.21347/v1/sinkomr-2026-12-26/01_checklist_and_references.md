# Phase 1: Checklist and reference triage

Techniques: single-target rf sputtering and annealing; XRD/RSM; ICP-OES; XPS; in-plane broadband FMR; SQUID magnetometry. Ad hoc items were written for ICP/XPS composition, FMR damping and XRD strain.

## Part A: Checklist

| Item | Source | Question | Applies to |
|---|---|---|---|
| P-1 | C-AVAILABILITY | Are data and analysis detail available? | data statement, FMR fits |
| P-2 | C-UNCERTAINTY | Do x, d, Ms, Meff, α carry uncertainties with a stated origin? | Figs. 1, 3, 4 |
| P-3 | C-CONTROLS | Are other PAr-driven variables separated from composition? | Secs. III C, D |
| P-4 | C-PROCESSING | Are fits, scaling factors and subtractions described? | Eqs. (1)-(3), Fig. 1e |
| P-5 | C-EVIDENCE | Are headline statements no stronger than the data? | abstract, conclusion |
| P-6 | C-CONSISTENCY | Do text, figures and captions agree? | whole paper |
| P-7 | C-STATISTICS | How many independent films per condition? | Figs. 3e, 3f, 4 |
| P-8 | ad hoc (unverified judgement) | Is composition from ICP-OES validated against a film of known composition, with substrate dissolution accounted for? | Appendix A |
| P-9 | ad hoc; benchmark Liu et al. 2020 (arXiv:1810.07384) and Jermain et al. 2016 (arXiv:1612.01954) | Is two-magnon scattering tested by a fit with that term or by out-of-plane FMR, not by linearity alone? | Fig. 3d |
| P-10 | ad hoc; benchmark Gallagher et al. 2016 (doi:10.1063/1.4961371) | Are thickness and lattice constants reported film by film and strain referred to stated bulk constants? | Fig. 1 |
| P-11 | ad hoc (unverified judgement) | Is the Fe valence quantified from XPS for more than one film? | Fig. 2 |

No core card was dropped. Blinding and randomization (part of C-CONTROLS) do not apply in a meaningful way.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on identifiers supplied by the review (the paper's list gives none).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 8 Chang 2014 | benchmark for lowest single-target α | pp.2, 5, 6 | matches | none found | high |
| 9 Wang 2014 | benchmark for lowest single-target α | pp.2, 5, 6 | matches | none found | high |
| 41 Xie 2024 | co-sputtering comparison | p.6, Fig. 4 | matches | none found | high |
| 40 Guo 2023 | strain has little effect on α | p.6 | matches | none found | high |
| 15 Tan 2020 | antisite defects | pp.2, 5, 7 | matches | none found | medium |
| 10 Lustikova 2014 | single-target literature | p.2 | matches | none found | medium |
| 11 Gallagher 2016 | interface layer, literature | pp.2, 3 | matches | none found | medium |
| 12 Liu 2014 | single-target literature | p.2 | matches | none found | medium |
| 16 Su 2021; 17 Santiso 2023 | off-stoichiometric YIG crystallizes | p.2 | match | none found | medium |
| 38 Liu 2020 | PMA needs about +1% strain | p.5 | matches | none found | medium |
| 26 Metselaar 1977 | oxygen deficiency small | p.5 | not found under the identifier tried | not checked | medium |
| 5 Cornelissen 2015 | magnon transport | p.2 | matches | none found | low |
| 6 Giles 2015 | magnon transport | p.2 | mismatch: title printed is that of Ref. 5; record is "Long-range pure magnon spin diffusion observed in a nonlocal spin-Seebeck geometry" | none found | low |
| 25 Wagner 1981; 35 Fu 2017; 37 Li 2019; 39 Meng 2024; 42 Ogawa 2025; 32 McMichael 2004 | method or background | pp.4-7 | match | none found | low |

Background, record not checked (no identifier in the paper): 1-4, 7, 13, 14, 18-24, 27-31, 33, 34, 36, 43-46.

Incomplete or placeholder citations: none found in the text.

Relevant work not cited: none named.
