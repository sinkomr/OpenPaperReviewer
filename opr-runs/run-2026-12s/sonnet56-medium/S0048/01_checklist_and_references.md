# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards: C-AVAILABILITY, C-CONTROLS, C-CONSISTENCY, C-EVIDENCE, C-PROCESSING, C-STATISTICS, C-UNCERTAINTY. Dropped: randomization and blinding (single-sample spectroscopy; the fixed-analysis part is kept in P-12).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | whole paper |
| P-2 | Is there a comparison where the effect should be absent, and is it absent? | C-CONTROLS | Figs. 7, 8 |
| P-3 | Is each ordinary alternative tested by measurement? | C-CONTROLS | Secs. 3-5 |
| P-4 | Are samples and values the same everywhere? | C-CONSISTENCY | T*, figures, methods |
| P-5 | Can derived numbers be recomputed from the given values? | C-CONSISTENCY | Table 1, chi, vibronic spacing |
| P-6 | Do figures show what the text says? | C-CONSISTENCY | all figures |
| P-7 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 2, 7, S4, S10, S11 |
| P-8 | Does evidence match the size of each claim, with independent lines? | C-EVIDENCE | headline claims |
| P-9 | Do conclusions go no further than results, and values stay within established limits? | C-EVIDENCE | Abstract, Sec. 6, chi, XAS |
| P-10 | Is every processing step described? | C-PROCESSING | peak fits, anharmonic fits, PL fits |
| P-11 | Do features survive other processing choices, and is raw data shown? | C-PROCESSING | T*, S, heterostructure |
| P-12 | Are sample numbers and analysis choices stated? | C-STATISTICS | all measurements |
| P-13 | Is the scatter consistent with the quoted error bars? | C-STATISTICS | Figs. 2, 3, 7, 8 |
| P-14 | Are uncertainties stated and propagated, instruments calibrated? | C-UNCERTAINTY | Table 1, T*, S, Raman, XAS |
| P-15 | Is the anharmonic baseline fitted on a stated window, with the same function for sample and control, and is quasi-harmonic (lattice) shift separated from spin shift? | ad hoc (Raman); benchmark: Fas et al., arXiv:2407.17912 [C-001] | Figs. 2, 7, S5 |
| P-16 | Are mode shifts attributed to spin only where Eq. 3 is defined, with a stated order parameter? | ad hoc (spin-phonon); unverified judgement | Table 1, Fig. S6 |
| P-17 | Is the Huang-Rhys factor taken from one resolved progression of one emitting state at all temperatures? | ad hoc (PL); benchmark: Kim et al., arXiv:2206.04194 [C-004] | Fig. 5 |
| P-18 | Is the XAS energy scale referenced to a known edge? | ad hoc (XAS); benchmark: Buccoliero et al., arXiv:2602.16083 [C-002] | Fig. S8 |
| P-19 | Is the Curie constant compared with the Cr3+ value and the fit window given? | ad hoc (magnetometry); benchmark: Pei et al., arXiv:1602.08174 [C-003] | Figs. 1f, S3 |

Techniques with ad hoc items: Raman, PL, XAS, magnetometry. No ad hoc items for transport, STEM or XRD.

## Part B: Reference triage

Record check: the references were looked up on Crossref or the arXiv API with `verify_citations.py` in this run (identifiers found by title search). No retraction or correction notice was reported. One mismatch: ref. 7 (first author differs from the record). Ref. 41 was matched to the article DOI rather than its supplement. Ref. 60 is cited as an arXiv preprint with "magnetoelectronic" in the title; the arXiv record reads "Magnetic".

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 29 (Fas) | b-lattice anomaly, T* motivation | Intro, Sec. 5 | matches | high |
| 30 (Budniak) | band-gap slope change, S enhancement near T* | Intro, Sec. 5 | matches | high |
| 31 (Kim) | PL assignment | Sec. 3D | matches | high |
| 28 (Pandey) | mode assignments, anomalies at TN | Sec. 3B, Table S1 | matches | high |
| 59 (Baral) | short-range correlations above TN | Sec. 5 | matches | high |
| 60 (Buccoliero) | XAS interpretation | Sec. 5 | matches (title word differs) | medium |
| 52 (Pei) | semiconducting resistance | Sec. 3C | matches | medium |
| 25 (Calder), 45 (Balkanski), 49 (Lockwood), 50, 51, 57, 58 | method and model basis | Secs. 3, 4 | matches | medium |

Background, low priority: refs. 1-24, 26, 27, 32-44, 46-48, 53-56, 61, 62 (ref. 7 first-author mismatch).

Incomplete citations: an empty "[ ]" before ref. 62 in Sec. 5; "[45,46]" stands after a finished sentence in Sec. 3B.

Relevant work the paper does not use: none added. Fas et al. is cited, but its conclusion that Raman shifts above TN are primarily structural is not discussed.
