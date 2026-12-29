# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: ultrafast (optical pump-probe) STM with delay-time modulation; STM/STS; optical pump-probe reflectance. Ad hoc items were written for ultrafast STM and for step-edge STS.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Do quantities carry uncertainties and calibrations? | C-UNCERTAINTY | ratios, τ, fluence |
| P-3 | Is there a control where the effect should be absent, shown absent? | C-CONTROLS | Fig. 3, Supp. Fig. 9 |
| P-4 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Figs. 3-5 |
| P-5 | Are fits, normalizations and region choices described and robust? | C-PROCESSING | Figs. 2h, 4 |
| P-6 | Is the evidence in proportion, and do conclusions match results? | C-EVIDENCE | abstract, summary |
| P-7 | Do values agree across figures, text and supplement? | C-CONSISTENCY | Figs. 2-4, Supp. Figs. |
| P-8 | Sample sizes, replication, disclosed choices | C-STATISTICS | steps and samples |
| P-9 | Is delay-time (not intensity) modulation used to suppress thermal expansion? Benchmark: Iwaya et al., Sci. Rep. 13, 818 (2023) | ad hoc | Methods 3, 4 |
| P-10 | Is the instrument response (pulse cross-correlation) measured and compared with the decay? Benchmark: Iwaya et al. (2023) | ad hoc | Fig. 2g,h |
| P-11 | Is the signal shown to be a tunnelling current that depends on bias and tip height as claimed (sign convention, negative delays, height dependence)? Benchmark: unverified judgement | ad hoc | Figs. 2, 4 |
| P-12 | Are step-edge states confirmed by dI/dV on the same samples and edges, for both TCI and trivial controls? Benchmark: Sessi et al., Science 354, 1269 (2016) | ad hoc | Figs. 1f, 3, 4 |

Dropped from the core cards: randomization and blinding (C-CONTROLS 2), not applicable to STM imaging.

## Part B: Reference triage

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 9 Sessi 2016 | sole support for trivial x=0.1 having no edge modes; even-step tight binding; odd-step states | abstract context, pp. 3, 5 | matches | none | high |
| 31 Iaia 2019 | basis of odd-step Jackiw-Rebbi mode | p. 3 | matches | none | high |
| 44 Sobota 2012 | timescale and mechanism of carrier relaxation | pp. 6-7 | matches | none | high |
| 45 Sobota 2014 | same | pp. 6-7 | matches | none | high |
| 46 Hedayat 2021 | same | pp. 6-7 | matches | none | high |
| 33 Bae 2025 | basis of the USTM method | p. 4, Methods 3-6 | matches | none | medium |
| 22 Agnihotri 1979 | source of the lattice parameter | p. 3 | mismatch in scope: the record is about Pb1-xSnxTe | none | medium |
| 21 Zeljkovic 2015 | value of xc | pp. 2, 3 | matches | none | medium |
| 23 Dziawa 2012 | TCI phase in (Pb,Sn)Se | p. 3 | matches | none | medium |
| 36 Iwaya 2023 | method background; benchmark here | Methods 4 | matches | none | medium |

Background, low priority (records checked, all match unless named): 1-8, 10-20, 24-30, 32, 34, 35, 37-43 and supplementary refs 1, 2, 7, 8. Refs 27 and 29 carry published corrections (doi:10.1038/ncomms2844, doi:10.1038/ncomms12505); both are background only. Refs 42 and 43 have no identifier in the list; Crossref records were found (10.1038/s41467-026-73191-0, 10.1103/hdd2-t4m4). Ref 34's repository copy could not be opened (host blocked); it is background.

- **Placeholders or incomplete citations:** none found.
- **Relevant work not cited where needed:** none beyond the paper's own list; ref 31 reports even-step states and is not cited for the even step.
