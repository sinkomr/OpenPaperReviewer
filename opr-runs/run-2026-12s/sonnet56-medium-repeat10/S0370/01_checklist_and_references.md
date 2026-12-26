# Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply). Ad hoc items written for: powder XRD site disorder, DFT exchange mapping, ac-susceptibility glass analysis, magnetometry/relaxation, heat capacity.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties with a stated origin? | C-UNCERTAINTY | Table I, Secs. III C-F |
| P-3 | Are calibration and units described and right? | C-UNCERTAINTY | magnetometry |
| P-4 | Are alternatives to the glass interpretation tested by measurement? | C-CONTROLS | Secs. III D, E |
| P-5 | Are processing and fit choices described and robust? | C-PROCESSING | Figs. 4, 5, 6 |
| P-6 | Do independent lines of evidence support each headline? | C-EVIDENCE | abstract |
| P-7 | Do conclusions match results? | C-EVIDENCE | abstract, Sec. IV |
| P-8 | One value per quantity across text, figures, tables, SI? | C-CONSISTENCY | whole paper |
| P-9 | Can derived numbers be recomputed? | C-CONSISTENCY | Secs. III C-F |
| P-10 | Do figures show what the text says, with correct axes? | C-CONSISTENCY | Figs. 4-7 |
| P-11 | Number of samples and replication stated? | C-STATISTICS | Sec. II |
| P-12 | XRD: are site occupancies refined, with the superlattice intensity quantified against the noise? Benchmark: structure-factor arithmetic of Eqs. (1)-(3) (unverified judgement) | ad hoc | Sec. III A |
| P-13 | Exchange mapping: do symmetry-equivalent pairs give equal J, and is the Wannier/disorder model documented? Benchmark: He et al., TB2J (C-005) | ad hoc | Fig. 3 |
| P-14 | Glass dynamics: are power-law and Vogel-Fulcher fits shown with the chosen Tg or nu0, T0 < Tf, and parameter sensitivity? Benchmark: Souletie-type forms and the sensitivity analysis of arXiv:2310.13706 (C-003) | ad hoc | Sec. III D |
| P-15 | Relaxation: does the sign and protocol of M(t) match the description? Benchmark: ZFC protocol of Gupta et al. (C-001) | ad hoc | Sec. III E |
| P-16 | Heat capacity: is the Debye fit consistent with its own parameters, and is magnetic entropy estimated? Benchmark: Debye law (textbook; unverified judgement) | ad hoc | Fig. 4(d) |

No core item was dropped.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [12] Gupta et al., FeRuMnGa, PRB 107, 184408 | comparison values; sole support for series claims | Secs. I, III E-G, Table I | matches (arXiv:2305.03093) | none found | high |
| [9] Panda et al., FeRuMnSi, J. Alloys Compd. 1061, 187369 | comparison values; support for series claims | Secs. I, III, Table I | matches (DOI 10.1016/j.jallcom.2026.187369) | none found in the Crossref record | high |
| [25] He et al., TB2J | basis of exchange method | Sec. II | matches (arXiv:2009.01910) | none found | medium |
| [55] Shtrikman and Wohlfarth 1981 | T0 versus Ea criterion | Sec. III D | matches (doi:10.1016/0375-9601(81)90441-2) | none found in the Crossref record | medium |
| [56] Tholence 1984 | Tholence criterion | Sec. III D | matches (doi:10.1016/0378-4363(84)90159-1) | none found in the Crossref record | medium |
| [57] Banerjee 1964 | second-order criterion | Sec. III F | matches (doi:10.1016/0031-9163(64)91158-8) | none found in the Crossref record | low |

All other references ([1]-[8], [10], [11], [13]-[24], [26]-[54]) are background or method citations, low priority, not checked individually (no DOIs printed; records not looked up). This is a limit of the review.

- Incomplete citations: [47] (Mydosh) is listed with no publisher ("Spin Glasses: An Experimental Introduction, 280"); SI ref [3] likewise.
- Uncited relevant work: none named.
