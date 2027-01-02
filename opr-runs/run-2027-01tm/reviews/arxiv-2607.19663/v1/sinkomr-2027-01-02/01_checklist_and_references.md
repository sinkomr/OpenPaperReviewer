# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: circular-polarization Raman spectroscopy (temperature and field dependence), phonon symmetry analysis with DFT. Ad hoc items are written for both.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2 | Figs. 4, 5 |
| P-3 | Are samples and values the same wherever they appear? | C-CONSISTENCY 1 | Figs. 1–5 |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | Fig. 4 γ, DCP |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2–5 |
| P-6 | Do separate panels show different data? | C-CONSISTENCY 4 | Figs. 3–5 |
| P-7 | Is there a condition where the effect should be absent, shown absent? | C-CONTROLS 1 | Fig. 5 (0 T, high T, Eg) |
| P-8 | Were steps taken against expectation bias? | C-CONTROLS 2 | Figs. 4, 5 |
| P-9 | Is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | H5, H7, H8 |
| P-10 | Is the evidence in proportion to tier-3 claims? | C-EVIDENCE 1 | H7 |
| P-11 | Do independent lines support each headline claim? | C-EVIDENCE 2 | H4–H8 |
| P-12 | Are conclusions no stronger than results? | C-EVIDENCE 3 | abstract, conclusion |
| P-13 | Is any value beyond established limits? | C-EVIDENCE 4 | γ, DCP |
| P-14 | Is every processing step described? | C-PROCESSING 1 | background, fits |
| P-15 | Are unprocessed data shown? | C-PROCESSING 2 | Figs. S10–S12 |
| P-16 | Do features survive other processing choices? | C-PROCESSING 3 | fits |
| P-17 | Is the number of samples stated? | C-STATISTICS 1 | flakes |
| P-18 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Fig. 5 |
| P-19 | Are data choices disclosed? | C-STATISTICS 3 | fits |
| P-20 | Does the scatter fit the quoted errors? | C-STATISTICS 4 | Figs. 4, 5 |
| P-21 | Does each quantity carry an uncertainty? | C-UNCERTAINTY 1 | Figs. 4, 5 |
| P-22 | Are uncertainties propagated, including systematic ones? | C-UNCERTAINTY 2 | DCP |
| P-23 | Is calibration described? | C-UNCERTAINTY 3 | spectrometer, polarization |
| P-24 | Do the mode eigenvectors and site symmetry permit the claimed phonon angular momentum? | ad hoc (chiral phonons); benchmark: Zhang et al., doi:10.1103/gmfc-gx4v | H7 |
| P-25 | Is a field-induced RR/LL difference distinguished from a magnetization-induced antisymmetric Raman tensor without phonon chirality? | ad hoc (magneto-Raman); benchmark: Huang et al., doi:10.1038/s41565-019-0598-4 | H6, H7 |
| P-26 | Is the DCP compared quantitatively with the magnetization in temperature and field? | ad hoc (magneto-Raman); benchmark: same | H8 |
| P-27 | Is a detection limit stated for zone-folded or soft modes? | ad hoc (CDW Raman); unverified judgement | H4, H5 |
| P-28 | Is the anharmonic baseline one that can separate phonon–phonon effects from other shifts? | ad hoc (phonon thermometry); unverified judgement | H3, Fig. 4 |

## Part B: Reference triage

Record checks: 59 references with identifiers were run through `verify_citations.py`; all 59 match. Notices: a correction (doi:10.1038/s41567-022-01915-2) on ref. [44] (Ishito et al.), background here. References 2, 21, 42, 45, 46, 47, 56–64 and 75 had no link in the PDF and were not batch-checked; [46] was looked up separately (doi:10.1103/gmfc-gx4v, matches). [61] is a placeholder: "[URL will be inserted by publisher]".

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [55] Okuma et al., arXiv:2405.16781 | source of transition temperatures, ARPES, susceptibility, magnetization | throughout | matches | high |
| [46] Zhang et al., PRB 113, 024302 | theoretical basis for phonon angular momentum | intro, p. 5 | matches | high |
| [54] Kaneko et al., PRB 113, 045156 | structure; prior GdGaI phonon calculation | intro | matches | medium |
| [48] Zhang & Niu, PRL 112, 085503 | theoretical basis: spin-phonon angular momentum | intro | matches | medium |
| [36] Huang et al. | magneto-Raman precedent | p. 5 | matches | medium |
| [34] Zhang et al. | magneto-Raman precedent | p. 5 | matches | medium |
| [38] Lyu et al. | tensor form | p. 5 | matches | medium (no open copy) |
| [25–29] | spin-phonon coupling precedents | p. 4 | match | low |
| others | background (EI, CDW, Raman, chirality reviews, methods) | — | as above | low |

Incomplete citations: [61] placeholder; [55] is cited as a 2024 preprint.

Relevant uncited work: none named.
