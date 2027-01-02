# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply). Dropped: C-CONTROLS 2 (blinding/randomization, not applicable to this kind of measurement).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to repeat; is the supplement available? | C-AVAILABILITY 2 | p. 2, ref. [45] |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY 1 | Figs. 3, 4; p. 5 |
| P-4 | Are uncertainties carried into Γ and δΓ? | C-UNCERTAINTY 2 | p. 5 |
| P-5 | Are energy, momentum and Fermi-edge calibrations described? | C-UNCERTAINTY 3 | p. 2 |
| P-6 | Is there a comparison in which the effect should be absent (reversibility, other temperature steps)? | C-CONTROLS 1 | Fig. 4 |
| P-7 | Are ordinary alternatives to hybridization tested by measurement? | C-CONTROLS 3 | Figs. 4a-f |
| P-8 | Is every processing step described (fits, normalisation, guides)? | C-PROCESSING 1 | Figs. 3b, 4b-f |
| P-9 | Are unprocessed spectra (EDC/MDC stacks) shown for headline results? | C-PROCESSING 2 | Figs. 3, 4 |
| P-10 | Do features survive other processing choices? | C-PROCESSING 3 | Figs. 3b, 4e |
| P-11 | Is the evidence proportionate to each claim? | C-EVIDENCE 1 | abstract |
| P-12 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | whole paper |
| P-13 | Do conclusions go no further than results? | C-EVIDENCE 3 | p. 5 |
| P-14 | Any value beyond established limits (gap size, width)? | C-EVIDENCE 4 | Figs. 1d, 3c, 4 |
| P-15 | Same samples and values everywhere? | C-CONSISTENCY 1 | Figs. 3c, 4f, p. 5 |
| P-16 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | p. 5 |
| P-17 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 3b, 4a, 4e |
| P-18 | Are separate measurements separate data? | C-CONSISTENCY 4 | Figs. 2-4 |
| P-19 | Are the number of samples and repeats stated? | C-STATISTICS 1 | p. 2 |
| P-20 | Are conclusions based on effect sizes with uncertainty? | C-STATISTICS 2 | Figs. 3, 4 |
| P-21 | Are choices of cuts, momenta and temperatures disclosed? | C-STATISTICS 3 | Fig. 4 |
| P-22 | Does the scatter fit the quoted error bars? | C-STATISTICS 4 | Figs. 3c, 4f |

Techniques: ARPES (temperature-dependent dispersions and linewidths; polarization-dependent selection). Ad hoc items written for ARPES. DFT is illustrative only and gets no separate items.

| Id | Question | Source | Where |
|---|---|---|---|
| P-23 | Are linewidths separated from instrumental, final-state and disorder contributions before being read as scattering rates? | ad hoc; benchmark Damascelli, Hussain, Shen, Rev. Mod. Phys. 75, 473 (2003) [C-010] | Figs. 3c, 4f |
| P-24 | Are momentum widths converted to energy with a stated velocity before two bands are compared? | ad hoc; same benchmark [C-010] | Fig. 4f, p. 5 |
| P-25 | Is a claimed gap compared with the expected gap size and the linewidth? | ad hoc; benchmark Feng et al., PRL 123, 116401 (2019) [C-001] for the expected SOC gap in GdAg2 | Fig. 1d |
| P-26 | Is the polarization purity of the He-lamp source stated? | ad hoc; unverified judgement | p. 2 |

## Part B: Reference triage

Record checks with `verify_citations.py` on 2027-01-02. No correction or retraction was reported for any record found.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [37] Feng 2019 | source of GdAg2 nodal lines and SOC gaps | pp. 1-3 | matches | high |
| [44] Ormaza 2016 | T_C ≈ 85 K; splitting above T_C | p. 1 | matches | high |
| [45] Supplemental Information | sample, DFT, LEED, subband, Fig. 4g | pp. 2-4 | placeholder "[url]"; not supplied | high (unavailable) |
| [46] Correa 2016 | moiré, formation | p. 2 | DOI guessed by the reviewer not found; content read from arXiv:1712.06974 | medium |
| [18] Ma 2019 | fluctuation-stabilized Weyl states above ordering | p. 1 | matches | medium |
| [19] Sprague 2024 | same | p. 1 | matches | medium |
| [48] Bentmann 2012 | effective Hamiltonian | p. 4 | matches | medium |
| [51] Kozii-Fu 2024 | non-Hermitian theory | pp. 4-5 | matches | high |
| [52] Jo 2021 | band-dependent damping in magnets | p. 5 | not found under the DOI tried (reviewer's guess); located by web search as doi:10.1038/s41467-021-27277-6 | medium |
| [53] Hahn 2021 | same | p. 5 | matches | medium |
| [3] Chang 2013 | background | p. 1 | mismatch: cited volume "15", registry volume 340; first author's initials printed "C." | low |

Background, low priority: [1], [2], [4]-[17], [20]-[36], [38]-[43], [47], [49], [50], [54]-[60]; those checked ([1], [21], [24], [28], [29], [49], [50]) match; [47] not found under the DOI tried; the rest not checked.

Incomplete citations: [45] ("See supplementary information at [url]").

Uncited work a reader would expect: none named beyond the reference list.
