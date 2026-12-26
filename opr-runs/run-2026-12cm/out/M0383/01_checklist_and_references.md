# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: (i) Fourier-plane homodyne (dispersive) light scattering; (ii) normalization and intensity calibration of the difference signal; (iii) thermometry and density modelling of a trapped Bose gas; (iv) effective optical depth from transmission. Ad hoc items were written for (i), (iii) and (iv). No user concerns (standard review). All core cards apply; C-CONSISTENCY item 4 (separate data) was checked and no repeated panel was found.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis retrievable and described well enough to repeat? | C-AVAILABILITY | §V, Supp. |
| P-2 | Do headline quantities carry uncertainties, carried through (N, Tc, fits)? | C-UNCERTAINTY | Figs. 3, 4 |
| P-3 | Is there a comparison where the claimed effect should be absent (ideal gas, no statistics, density only, non-condensing gas)? | C-CONTROLS | Figs. 3, 4, S6 |
| P-4 | Is each ordinary alternative (mean density, refraction, atom number, heating) excluded by a measurement? | C-CONTROLS | §III |
| P-5 | Is each processing step described (normalization, peak/dip location, background subtraction, fits)? | C-PROCESSING | Eqs. 3–5 |
| P-6 | Is the evidence proportionate, and is there a second independent line? | C-EVIDENCE | abstract |
| P-7 | Are abstract and conclusions stated no more strongly than the results? | C-EVIDENCE | abstract, §IV |
| P-8 | Are samples, values and definitions the same everywhere, and do derived numbers recompute? | C-CONSISTENCY | whole paper |
| P-9 | Are sample sizes, exclusions and error bars defined? | C-STATISTICS | captions |
| P-10 | Does the homodyne signal separate the mean (coherent) field from fluctuation (incoherent) scattering before attributing it to g⁽²⁾? | ad hoc (i); benchmark: Ketterle, Durfee, Stamper-Kurn, arXiv:cond-mat/9904034, §3 | Eqs. 2–4 |
| P-11 | Is the probe weak enough (photons per atom) that the gas stays at the stated temperature? | ad hoc (i); benchmark: Lu, Margalit, Ketterle, arXiv:2204.06639 | §II, Supp. II |
| P-12 | Is the signal proportional to probe intensity and time as the definition requires? | ad hoc (i); benchmark: the paper's Eqs. 3–4 (logic) | Fig. S3 |
| P-13 | Are the interaction and ideal-gas predictions compared, with no free parameter beyond an overall scale? | ad hoc (iii); benchmark: Lu et al., arXiv:2204.06639 | Figs. 3, S6 |
| P-14 | Is refraction (lensing) by the cloud modelled before transmission is read as scattering? | ad hoc (iv); benchmark: Deb and Kjærgaard, arXiv:2103.02319 | Eq. 5, Fig. 4 |

## Part B: Reference triage

Record checks by `verify_citations.py` on the DOIs linked in the PDF. All checked identifiers match the reference list (the script reports the online year, 2022, for [17], cited as 2023). No retraction or correction notice was reported.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [14] Deb, Kjærgaard 2021 | basis of ODeff; prior observation | p. 1, Eq. 5 | matches | none | high |
| [17] Lu, Margalit, Ketterle 2023 | prior observation; repulsion vs stimulation; weak thermal enhancement | pp. 1, 3, 4 | matches (year 2022 online) | none | high |
| [18] Konstantinou et al. 2026 | same as [17] | pp. 1, 3, 4 | matches | none | high |
| [19] Lu et al. 2026 | density-profile (coherent) term | p. 7 | matches | none | high |
| [25] Stringari, Pitaevskii | structure factor, compressibility | pp. 2, 4 | not checked (book, no identifier) | n/a | medium |
| [27] Naraschewski, Glauber 1999 | g⁽²⁾ of trapped gas | p. 7 | matches | none | high |
| [28] Gerbier et al. 2004 | Hartree-Fock densities | p. 7 | matches | none | medium |

Background, low priority, records match unless noted: [1], [2], [4]–[7], [9]–[13], [15], [16], [20]–[24], [26]. Not checked (no DOI or arXiv identifier): [3], [8].

**Incomplete or placeholder citations:** none found.

**Relevant work not cited:** D. M. Stamper-Kurn et al., "Excitation of phonons in a Bose-Einstein condensate by light scattering", Phys. Rev. Lett. 83, 2876 (1999), arXiv:cond-mat/9906035: small-angle light scattering measured the suppression of S(q) by interactions, which bears on "forward scattering at small momentum transfers remains largely unexplored". Ketterle, Durfee and Stamper-Kurn, arXiv:cond-mat/9904034: the standard account of which part of the scattered light a phase-contrast (homodyne) signal detects.
