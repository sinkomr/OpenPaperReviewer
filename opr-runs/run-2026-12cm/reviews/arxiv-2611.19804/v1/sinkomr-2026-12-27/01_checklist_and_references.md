# Checklist and reference triage

## Part A: Checklist

Techniques: ARPES (MDC lineshape fitting, temperature and doping series); symmetry analysis of band splitting. Ad hoc items were written for both. No core card was dropped.

| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | Figs. 3, 4 |
| P-3 | Do quoted values carry uncertainties, carried into derived ones? | C-UNCERTAINTY | Δk, 4.5 % |
| P-4 | Are energy and momentum calibration and resolution described? | C-UNCERTAINTY | all ARPES |
| P-5 | Is there a control where the effect should be absent? | C-CONTROLS | Fig. 4 |
| P-6 | Is each ordinary alternative tested by measurement? | C-CONTROLS | pp. 3-5 |
| P-7 | Do features survive other processing choices? | C-PROCESSING | Fig. 3 |
| P-8 | Are samples and values consistent everywhere? | C-CONSISTENCY | whole paper |
| P-9 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2-4 |
| P-10 | Is evidence in proportion for tier-3 claims? | C-EVIDENCE | title, abstract |
| P-11 | Do independent lines of evidence support each headline claim? | C-EVIDENCE | magnetism |
| P-12 | Are numbers of independent samples stated? | C-STATISTICS | Figs. 2-4 |
| P-13 | Would the unchanged splitting be resolvable at the broadened linewidth (finite resolution and background taken into account)? | ad hoc [ARPES review, Sec. II.D] | Figs. 3, 4 |
| P-14 | Are matrix-element (photon energy, polarization) effects on split-peak weight considered? | ad hoc [ARPES review, Sec. II.D] | Figs. 2, 3 |
| P-15 | Is the symmetry used to assign a spin splitting one that the measured surface actually has? | ad hoc [altermagnet symmetry paper] | p. 5 |

Benchmarks: A. Damascelli, Z. Hussain, Z.-X. Shen, Rev. Mod. Phys. 75, 473 (2003), arXiv:cond-mat/0208504; L. Šmejkal, J. Sinova, T. Jungwirth, Phys. Rev. X 12, 031042 (2022), arXiv:2105.05820.

## Part B: Reference triage

Record checks were made with `verify_citations.py`. The paper's list gives no DOIs for journal articles; the DOIs looked up were supplied by the reviewer.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [16] Mazin 2021 | theoretical basis: bulk altermagnet | pp. 2, 5 | matches | high |
| [8] Xu 2020 | main support: surface states, ky independence | p. 2 | matches | high |
| [25] Cao 2026 | support: small splitting on minimal direction | p. 2 | matches the Chin. Phys. B work (arXiv:2609.24854 read) | high |
| [23] Hu 2009 | sole support with [31]: Te gives ferromagnetic metal | pp. 3, 4, 5 | matches | high |
| [31] Sun 2011 | same | p. 4 | record found by title search: doi:10.1002/andp.201100033 | medium |
| [32] Hayami 2020, [33] Yu 2025 | sole support: collinear order can be p-wave-like | p. 5 | [32] matches; [33] read as arXiv:2501.02057 | high |
| [18] Šmejkal 2022 | altermagnetism | p. 2 | matches | high |
| [28] Vajna 2012 | Rashba symmetry argument | p. 3 | matches | medium |
| [6] Alexandrov 2015 | theory of surface Kondo breakdown | p. 1 | matches | medium |
| [12] Xu 2026 | molecular-orbital ground state | pp. 1, 5 | matches | medium |
| [22] Shawon 2026 | doping has not given altermagnetism | p. 2 | matches | medium |

Background, low priority: [1]-[5], [7], [9]-[11], [13]-[15], [17], [19]-[21], [24], [27], [29], [30], [34]-[38]. Records matched for those looked up; [29] is printed as 2014 while the arXiv record is 2013; [1], [15], [27] were not checked. No notice was reported.

Incomplete citations: [26] is a placeholder, "(link to be inserted by publisher)".

Relevant work not cited: none that the findings require. R. Hu et al., arXiv:1604.02139 (Te-doped FeSb2 phase diagram) bears on the doping argument and is used below.
