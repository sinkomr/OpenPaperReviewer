# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (none dropped; C-PROCESSING applies to fitted and normalised data):

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | Figs. 2-7 |
| P-3 | Uncertainties stated and propagated? | C-UNCERTAINTY | Tc, Ic, Δ, P |
| P-4 | Calibration described? | C-UNCERTAINTY | THz, STM, ε, P |
| P-5 | Control with the effect absent? | C-CONTROLS | THz, barrier |
| P-6 | Alternatives (shorts, heating, rectification, pickup) measured? | C-CONTROLS | Ic, gap |
| P-7 | Same values everywhere? | C-CONSISTENCY | all |
| P-8 | Quoted numbers recomputable? | C-CONSISTENCY | Table 2, Fraunhofer, fits |
| P-9 | Figures show what the text says? | C-CONSISTENCY | all |
| P-10 | Separate measurements show separate data? | C-CONSISTENCY | Fig. 5 panels |
| P-11 | Evidence in proportion to tier-3 claims, independent lines, conclusions matched, values within limits? | C-EVIDENCE | headline claims |
| P-12 | Number of devices and unit of replication? | C-STATISTICS | all figures |
| P-13 | Scatter consistent with measurement? | C-STATISTICS | Figs. 2-7 |

Ad hoc items (techniques: Josephson junction transport; microwave/THz response; tunnelling spectroscopy; THz optical conductivity; thin-film XRD/XRR; ferroelectric measurement):

| Item | Question | Benchmark |
|---|---|---|
| P-14 | Josephson: a zero-voltage branch, and Ic(B) with the period set by junction geometry with field in the junction plane | Navarro et al., arXiv:2005.01236 |
| P-15 | Barrier thickness compatible with tunnelling or a demonstrated proximity effect, microshorts excluded | Delin and Kleinsasser, doi:10.1088/0953-2048/9/4/001 |
| P-16 | Shapiro response at V = n hf/2e, with supercurrent at n = 0 | unverified judgement (textbook Josephson relation) |
| P-17 | Tunnelling spectra: features compatible with thermal broadening 3.5 kBT | unverified judgement (textbook result); calculation in the blocks |
| P-18 | XRD reflections index to the stated lattice parameters | unverified judgement (Bragg's law) |

## Part B: Reference triage

Record checks by OpenAlex title search for the references below; all matched and none carries a retraction flag.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [11] Navarro 2020, BaTiO3 Josephson junctions | prior result on ferroelectric barriers | p. 2 | matches | high |
| [12] Rouco 2020 | described as Nb/BFO/Nb | p. 3 | matches | high (description) |
| [13] Bégon-Lours 2017 | weak links | p. 3 | matches | low |
| [22] Müller and Burkard 1979 | cited with [23] for BNT-YBCO lattice matching | p. 3 | matches | high (wrong subject; bears on Fig. 2a) |
| [23] Lee et al. 2015 | cited for BNT-YBCO lattice matching | p. 3 | matches | medium |
| [51] Gross et al. 1997 (listed as 2002) | long-range transport across complex barriers | p. 20 | year mismatch (1997) | high |
| [89] Fischer et al. 2007 | pseudogap/gap at Tc | p. 33 | matches | high (gap size) |
| [29] Li et al. 2019 | THz control | p. 4 | matches; listed twice as [29] and [30] | low |
| [57], [66], [72], [81] | model and background | | match | low |

Other references ([1]-[10], [14]-[21], [24]-[28], [31]-[50], [52]-[88]): background, low priority, records not checked (no DOI or arXiv identifier given).

Incomplete or duplicated citations: [29] = [30]; [28] = [69]; [24] = [70]; text cites Figs. 9 and 10, which do not exist.

Relevant work not cited: Delin and Kleinsasser, Supercond. Sci. Technol. 9, 227 (1996), doi:10.1088/0953-2048/9/4/001, a review of whether high-Tc junctions with thick barriers show a genuine proximity effect.
