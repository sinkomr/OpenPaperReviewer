# Phase 1: Checklist and reference triage

## Part A: Checklist

### Techniques in the paper

1. Self-flux crystal growth, EDXS composition and mapping, out-of-plane XRD.
2. dc SQUID-VSM magnetometry: ZFC/FC M(T), M(H), Curie-Weiss analysis.
3. ac susceptibility with frequency-shift analysis (Mydosh parameter, power-law dynamic scaling, Vogel-Fulcher law).
4. Isothermal relaxation: ZFC aging and S(t), thermoremanent decay and the W(t) exponent.
5. Memory protocols: FC and ZFC memory, temperature-cycled relaxation.

Ad hoc items were written for techniques 2, 3, 4 and 5, which carry the headline. None were written for technique 1: the core cards cover what the paper claims from it.

### Core cards

Dropped as plainly not applicable: C-CONTROLS item 2 (randomization and blinding; there are no groups or allocations) and C-STATISTICS item 2 (effect sizes against significance thresholds; the paper makes no significance test).

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to write it again (fit ranges, fixed parameters, how Tf and S(t) were obtained)? | C-AVAILABILITY 2 | p. 4 to 6 |
| P-3 | Does each reported quantity carry an uncertainty, with how it was obtained? | C-UNCERTAINTY 1 | δTf, τ0, zν, T0, Ea, θCW, β, τ, n, x |
| P-4 | Are uncertainties carried into derived quantities (Ea/kBT0, α, δTf)? | C-UNCERTAINTY 2 | p. 4 |
| P-5 | Is the calibration of each quantitative measurement described (thermometry near Tf, field setting at 50 Oe, mass normalisation)? | C-UNCERTAINTY 3 | p. 3 to 9 |
| P-6 | Is there a comparison in which the claimed effect should be absent, and is it shown absent there? | C-CONTROLS 1 | memory and cycling, p. 7 to 9 |
| P-7 | Is every ordinary alternative to each headline interpretation tested by a measurement? | C-CONTROLS 3 | canonical against cluster or reentrant glass; hierarchical against droplet |
| P-8 | Is each step between raw data and the plotted or quoted result described? | C-PROCESSING 1 | Tf(f), S(t), W(t), ΔM |
| P-9 | Are unprocessed data shown beside processed ones for headline results? | C-PROCESSING 2 | Fig. 3, Fig. 5 |
| P-10 | Do the features a claim rests on survive reasonable changes of processing (TSG, f0, fit range)? | C-PROCESSING 3 | Fig. 3(b), 3(c) |
| P-11 | For any tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | no tier-3 claim was registered; kept for the close-out |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | headline claims 1, 7, 8 |
| P-13 | Does each conclusion in the abstract and final section match a result in the body, stated no more strongly? | C-EVIDENCE 3 | abstract, conclusion |
| P-14 | Does any quoted or plotted value lie beyond an established limit or far from values reported by others? | C-EVIDENCE 4 | τ0, χ at Tf |
| P-15 | Are the same samples, values and units given everywhere they appear? | C-CONSISTENCY 1 | composition; Tf; M at fixed T and H across Figs. 2 to 11 |
| P-16 | Can the derived numbers be reproduced from the values the paper gives? | C-CONSISTENCY 2 | x, δTf, τ0, zν, T0, Ea/kBT0, α |
| P-17 | Does each figure show what the text says, with axes that allow a check? | C-CONSISTENCY 3 | Figs. 3, 5 |
| P-18 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 2, 4, 7, 8 reference curves; Figs. 9 to 11 |
| P-19 | Is the number of independent samples stated for each result? | C-STATISTICS 1 | crystals measured |
| P-20 | Are the choices that affect the result (which crystal, which frequencies, which fit range) disclosed? | C-STATISTICS 3 | p. 3 to 6 |
| P-21 | Is the scatter in the data what the stated measurement should give? | C-STATISTICS 4 | Fig. 5(a) against Fig. 5(b) |

### Ad hoc items

| Item | Question | Source and benchmark | Where it applies |
|---|---|---|---|
| P-22 | Is the field direction relative to the c axis stated, and is the measured susceptibility corrected for, or shown to be insensitive to, demagnetization? | ad hoc; unverified judgement (standard magnetometry practice; no benchmark source was opened) | Figs. 2, 3; p. 3 |
| P-23 | In the dynamic-scaling fit, are Tf(f) uncertainties, the value of TSG and the sensitivity of τ0 and zν to TSG reported, and are the power-law and Vogel-Fulcher descriptions compared by a stated criterion? | ad hoc; benchmark [C-011] (abstract only), otherwise unverified judgement | Fig. 3(b), 3(c); p. 4 |
| P-24 | Are the windows used to call a glass "canonical" (δTf, τ0, zν, Ea/kBT0) taken from a source that states them, and does each fitted value fall inside its window? | ad hoc; benchmark [C-013] | p. 4 |
| P-25 | Is aging shown by a relaxation-rate maximum that moves with tw over several waiting times, from the measured data? | ad hoc; benchmark [C-005], [C-001] | Fig. 5; p. 5-6 |
| P-26 | Do M_ZFC(t) and M_TRM(t) at the same temperature add up to M_FC, as the sum rule for the three requires? | ad hoc; benchmark [C-001] | Figs. 2, 9, 11 |
| P-27 | Is the memory test one that a system of independent superparamagnetic moments fails (a ZFC stop), and not only FC memory or cycled relaxation? | ad hoc; benchmark [C-001], [C-002] | Figs. 7 to 11 |
| P-28 | Can the temperature-cycling protocol used discriminate between pictures of the spin-glass phase, given what non-interacting models reproduce? | ad hoc; benchmark [C-002], [C-003], [C-004], [C-005] | Figs. 9 to 11; p. 7 to 9 |
| P-29 | Is the TRM exponent n measured over the temperature range in which the cited comparison system showed it to vary, and what value of n does the cited model associate with spin-glass behaviour? | ad hoc; benchmark [C-006], [C-007] | Fig. 6; p. 6 |

## Part B: Reference triage

Record checks were made with `scripts/verify_citations.py` on 33 references for which a DOI or arXiv identifier could be assigned (the paper prints none): 32 matched on first author and year (title too where the record's title is plain text), and one differs in year only ([37], see below).

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [58] Sasaki et al., PRB 71, 104405 (2005) | sole support for reading ZFC memory as excluding superparamagnetism (headline 7) | p. 7 | matches | none found | high |
| [63] Sun et al., PRL 91, 167206 (2003) | basis of the temperature-cycling protocol and of the asymmetry argument (headline 8) | p. 8 | matches | none found on the record; two published Comments exist [C-002], [C-003] | high |
| [59] Fisher and Huse, PRB 38, 373 (1988); [60] Yoshino et al., EPJ B 20, 367 (2001) | theoretical basis: droplet model (headline 8) | p. 7 | [59] matches; [60] not checked | none found | high |
| [61] Dotsenko, J. Phys. C 18, 6023 (1985); [62] Lefloch et al., EPL 18, 647 (1992) | theoretical basis: hierarchical model (headline 8) | p. 7 | not checked (no identifier assigned) | not checked | high |
| [41] Mydosh, book (1993); [40] Mulder et al., PRB 25, 515 (1982); [42] Tien et al., PRB 61, 12151 (2000) | source of the δTf comparison values (headline 5) | p. 4 | [40], [42] match; [41] not checked (book) | none found | high |
| [19] Bag et al., PRB 98, 144436 (2018); [44]-[47] | source of the zν and τ0 windows for canonical and cluster glasses (headline 5); [19] also for Eq. 5 | p. 4, 5 | all match | none found | high ([19]); medium ([44]-[47]) |
| [51] Khan et al., J. Appl. Phys. 113 (2013); [52] Lago et al., PRB 86, 064412 (2012) | source of the "2-3" window for Ea/kBT0 (headline 5) | p. 4 | [52] matches; [51] not checked (the entry has no article number) | none found | medium |
| [55] Ulrich et al., PRB 67, 024416 (2003) | basis of the W(t) analysis | p. 6 | matches | none found | high |
| [56] Rivadulla et al., PRL 93, 167206 (2004) | sole support for "n independent of T and H is a signature of a canonical spin glass" | p. 6 | matches | none found | high |
| [35] Zhu et al., PRB 109, 104402 (2024) | prior report of spin-glass behaviour in Ni-doped Fe3GaTe2; basis of the novelty statement | p. 2 | matches | none found | medium |
| [37] Yuan et al., Nano Lett. 25, 4260 (2025) | source of the Ni site-occupancy sequence | p. 3 | preprint arXiv:2405.07156 matches on authors and title; its year is 2024, the journal article's 2025 | none found | medium |
| [48] Souletie and Tholence, PRB 32, 516 (1985) | basis of the Vogel-Fulcher description | p. 4 | matches | none found | medium |
| [49] Yeshurun et al., J. Phys. C 18, L483 (1985); [50] Tholence, Physica B+C 126, 157 (1984) | source of the expected range of α | p. 4 | not checked | not checked | medium |
| [39] Mugiraneza and Hallas, Commun. Phys. 5, 95 (2022) | basis of the Curie-Weiss analysis | p. 3-4 | matches | none found | medium |
| [43] Hohenberg and Halperin, RMP 49, 435 (1977) | basis of Eq. 2 | p. 4 | matches | none found | medium |
| [53] Chu et al., PRL 72, 3270 (1994); [54] Pakhira et al., PRB 94, 104414 (2016) | comparison values of β; [54] also for memory | p. 5, 7 | match | none found | medium |
| [57] Khan et al., PRB 90, 024421 (2014) | support for the description of the two models | p. 7 | matches | none found | medium |
| [36] Zhang et al., Nat. Commun. 13, 5067 (2022) | growth method and parent structure | p. 2, 3 | matches | none found | medium |
| [38] Gupta et al., PRB 107, 184408 (2023) | support for reading ZFC-FC irreversibility as spin-glass-like | p. 3 | matches | none found | low |

### Background

[1]-[18], [20]-[34] are background, low priority. Of these, [11], [16]-[18], [20]-[22], [27], [30], [34] were looked up and match; the others have no identifier in the paper and were not checked. [32] (Science 392, 624 (2026)) was not found by a title search of Crossref in this run and stays not checked. No notice was found on any record that was looked up.

### Incomplete or inconsistent citations

- [51] is printed as "Journal of Applied Physics 113 (2013)" with no article number.
- [44] has a garbled title in the reference list ("(0¡˜ x¡˜ 0. 1 5)").
- The text names "Parkin et al." for [32], "Kurebayashi et al." for [28], "Zhang et al." for [29] and "Chen et al." for [35]; the reference list gives B. Pal, S. Khan, X. Wang and K. Zhu as first authors of those entries. The named persons may be later authors (X. Chen is the last listed author of [35]; the lists of [28], [29], [32] are truncated with "et al."), so this is a matter of citation form.
- No placeholder citations were found.

### Relevant work the paper does not cite

- M. Sasaki, P. E. Jönsson, H. Takayama, P. Nordblad, Comment on "Memory Effects in an Interacting Magnetic Nanoparticle System", arXiv:cond-mat/0311264 [C-002], and R. K. Zheng and X. X. Zhang, Comment on the same Letter, arXiv:cond-mat/0403368 [C-003]. Both are Comments on [63], the Letter whose protocol and asymmetry argument the paper adopts, and both report that every curve of that protocol is reproduced by non-interacting particles. A reader would expect them wherever [63] is used to choose between pictures of the spin-glass phase.
- M. Bandyopadhyay and S. Dattagupta, Memory in nanomagnetic systems: superparamagnetism versus spinglass behavior, arXiv:cond-mat/0606233 [C-004], for the same reason.
- E. Vincent, Aging, rejuvenation and memory: the example of spin glasses, arXiv:cond-mat/0603583 [C-005], a review of how aging and temperature-cycling experiments are done and read in spin glasses.

## Citation ids assigned so far

| Id | Source | Paper's ref |
|---|---|---|
| C-001 | Sasaki, Jönsson, Takayama, Mamiya, PRB 71, 104405 (2005); arXiv:cond-mat/0406546 | [58] |
| C-002 | Sasaki, Jönsson, Takayama, Nordblad, Comment, arXiv:cond-mat/0311264 | not cited |
| C-003 | Zheng and Zhang, Comment, arXiv:cond-mat/0403368 | not cited |
| C-004 | Bandyopadhyay and Dattagupta, arXiv:cond-mat/0606233 | not cited |
| C-005 | Vincent, arXiv:cond-mat/0603583 | not cited |
| C-006 | Rivadulla, López-Quintela, Rivas, PRL 93, 167206 (2004); arXiv:cond-mat/0403686 | [56] |
| C-007 | Ulrich, García-Otero, Rivas, Bunde, PRB 67, 024416 (2003) | [55] |
| C-008 | Yuan et al., arXiv:2405.07156 | [37] |
| C-009 | Zhu et al., PRB 109, 104402 (2024) | [35] |
| C-010 | Sun, Salamon, Garnier, Averback, PRL 91, 167206 (2003) | [63] |
| C-011 | Souletie and Tholence, PRB 32, 516 (1985) | [48] |
| C-012 | Mydosh, Spin glasses: an experimental introduction (1993) | [41] |
| C-013 | Bag, Baral, Nath, PRB 98, 144436 (2018); arXiv:1810.03890 | [19] |
