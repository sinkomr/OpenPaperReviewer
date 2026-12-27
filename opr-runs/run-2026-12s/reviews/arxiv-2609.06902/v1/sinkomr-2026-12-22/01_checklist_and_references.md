# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: powder XRD/Rietveld, transport on pellets, heat capacity, magnetometry, DFT+SOC+U. Ad hoc items are written for all five.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis inputs deposited and reachable? | C-AVAILABILITY | data statement |
| P-2 | Are analysis and computation described well enough to repeat? | C-AVAILABILITY | methods |
| P-3 | Do reported quantities carry uncertainties and say how obtained? | C-UNCERTAINTY | Tables 1, S1; Figs. 2–4 |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY | BVS, σ², θD, RW |
| P-5 | Are instruments and backgrounds calibrated or corrected? | C-UNCERTAINTY | MPMS, PPMS, resistivity |
| P-6 | Is there a reference measurement or calculation where the effect should be absent? | C-CONTROLS | SOC-off series; phonon reference |
| P-7 | Is each alternative explanation tested, not only argued? | C-CONTROLS | Secs. C.2, C.4, D |
| P-8 | Is every processing step described? | C-PROCESSING | Curie subtraction, fits |
| P-9 | Do headline features survive other processing choices and show in raw data? | C-PROCESSING | Fig. 4 |
| P-10 | Does each headline claim have evidence matched to its strength? | C-EVIDENCE | abstract |
| P-11 | Is more than one independent line behind each headline claim? | C-EVIDENCE | gap; metal instability |
| P-12 | Are conclusions no stronger than the results? | C-EVIDENCE | Secs. D, E |
| P-13 | Are any values beyond established limits? | C-EVIDENCE | RW, θD |
| P-14 | Are values the same everywhere? | C-CONSISTENCY | whole paper |
| P-15 | Can quoted numbers be recomputed? | C-CONSISTENCY | θD, BVS, RW, impurity fraction |
| P-16 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–4 |
| P-17 | Are panels presented as separate measurements distinct data? | C-CONSISTENCY | Figs. 1–4 |
| P-18 | Are numbers of independent samples stated? | C-STATISTICS | all measurements |
| P-19 | Is the scatter consistent with the measurement? | C-STATISTICS | Fig. 2 |
| P-20 | Are exclusions and fit windows disclosed? | C-STATISTICS | 20 K fit window |
| P-21 | Rietveld: are all observed reflections indexed or assigned to an impurity phase? Unverified judgement (benchmark not opened). | ad hoc | Fig. 1a |
| P-22 | Rietveld: was a lower-symmetry model compared, and are light-atom positions given with realistic uncertainty? Unverified judgement. | ad hoc | Table 1 |
| P-23 | Magnetometry: are Curie tail, core diamagnetism and Van Vleck terms separated consistently, and do χ(T) and M(H) agree? Benchmark: Mugiraneza and Hallas tutorial, arXiv:2205.07107. | ad hoc | Fig. 4 |
| P-24 | Pellet transport: is grain-boundary dominance separated from bulk behaviour? Benchmark: Veiga et al., arXiv:2009.07105. | ad hoc | Fig. 2a |
| P-25 | Heat capacity: are field dependence and fit range examined before γ is interpreted? Unverified judgement. | ad hoc | Fig. 2b |
| P-26 | DFT+U: is U determined or bracketed, and is the sensitivity to U shown? Benchmark: Himmetoglu et al., arXiv:1309.3355. | ad hoc | Fig. 3 |
| P-27 | DFT: is sensitivity to the input structure and to magnetic or lower-symmetry solutions tested? Unverified judgement. | ad hoc | Fig. 3 |

No core-card item was dropped. Blinding and randomization (part of C-CONTROLS) do not apply to these measurements and were not listed.

## Part B: Reference triage

Record checks by `verify_citations.py` (Crossref) on 2026-12-22.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 13 (Jang, Motome) | the prediction the paper tests; theoretical basis | Intro, C.3, D | checked by hand against Crossref and arXiv:2306.11542: matches | high |
| 8 (Takayama, Ag3LiRu2O6) | non-dimerized comparison; support for defect Curie tails | Intro, C.4 | matches (published record) | high |
| 10 (Veiga, Na2RuO3) | correlated-metal interpretation of the sister compound | Intro | matches | high (bears on the transport conclusion) |
| 9 (Wang) | insulating report on Na2RuO3 | Intro | matches | medium |
| 2 (Khaliullin) | basis of the singlet / Van Vleck picture | Intro | matches | medium |
| 5 (Miura 2009) | 2.57 Å dimer length | C.1 | matches | medium |
| 14, 15 | bond-valence parameters | B | match | medium |
| 21 | DFT+U scheme | B | matches | medium |
| 27 (Van Vleck) | Van Vleck paramagnetism | C.4 | automated lookup of this DOI returned a different title (a 1937 Van Vleck paper on anisotropy of cubic ferromagnets) | background; see below |
| 28 | data deposit | Data availability | not a Crossref DOI; doi.org redirects to Zenodo | medium |

Background, low priority: 1, 3, 4, 6, 7, 11, 12, 16–20, 22–26. Records found where a DOI exists; 25 (book) and 26 were not checked (no DOI in the publisher's reference list).

Ref. 27: the paper prints the title "The Puzzle of Rare-earth Spectra in Solids, Phys. Rev. 52, 1178"; Crossref's record for doi:10.1103/PhysRev.52.1178 is "On the Anisotropy of Cubic Ferromagnetic Crystals". The printed title does not match the volume and page given. It is cited only for the existence of Van Vleck paramagnetism.

- **Incomplete citations:** none found.
- **Relevant uncited work:** the meeting report on metallic MgRuO3 that ref. [13] cites (not opened; recorded only through ref. [13]); Liu et al., Phys. Rev. Lett. 101, 026408 (2008), arXiv:0804.0762, on Coulomb enhancement of spin-orbit splitting in a 4d oxide, the established form of the mechanism named in the title.
