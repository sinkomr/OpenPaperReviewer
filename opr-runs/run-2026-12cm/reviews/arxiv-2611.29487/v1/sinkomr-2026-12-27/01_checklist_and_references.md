# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply):

| Item | Source | Question | Where |
|---|---|---|---|
| P-1 | C-AVAILABILITY | Are data behind Figs. 3–8 available or their location stated? | whole paper |
| P-2 | C-AVAILABILITY | Is the analysis (background removal, FFT, two-carrier fit) described well enough to redo? | pp. 2–3 |
| P-3 | C-UNCERTAINTY | Do densities and mobilities carry stated uncertainties, and how were they obtained? | Figs. 3, 6, 8 |
| P-4 | C-UNCERTAINTY | Are uncertainties carried into sums n1+n2 and into comparisons with the model? | Figs. 3, 8 |
| P-5 | C-UNCERTAINTY | Is the gate capacitance calibration given? | p. 3 |
| P-6 | C-CONTROLS | Is there a comparison where a second branch should be absent? | Figs. 4, 7 |
| P-7 | C-CONTROLS | Are ordinary alternatives for two FFT peaks tested? | Fig. 7 |
| P-8 | C-PROCESSING | Is each step from raw Rxx(B) to the FFT peak described? | pp. 2, 4 |
| P-9 | C-PROCESSING | Do the peaks survive other field windows and backgrounds? | Fig. 7 |
| P-10 | C-EVIDENCE | Are abstract and conclusion statements no stronger than the results? | abstract, p. 4 |
| P-11 | C-EVIDENCE | Does more than one kind of measurement support each headline claim? | Figs. 3, 8 |
| P-12 | C-CONSISTENCY | Are gate voltages, values and labels the same across figures, captions and text? | Figs. 2–6, 8 |
| P-13 | C-CONSISTENCY | Can derived numbers be recomputed from the figures? | Figs. 3–8 |
| P-14 | C-STATISTICS | How many structures and samples carry the results? | p. 2 |
| P-15 | C-STATISTICS | Does the scatter match the stated errors? | Figs. 3, 6, 8 |

C-CONTROLS question 2 (blinding, randomisation) is dropped: it does not apply to this transport measurement. C-CONSISTENCY question 4 (separate data) found nothing to test beyond P-12.

Techniques central to the headline: SdH frequency analysis; two-carrier magnetotransport fitting; self-consistent kP calculation.

| Item | Source | Question | Benchmark |
|---|---|---|---|
| P-16 | ad hoc (SdH) | Does each FFT window in 1/B give a frequency resolution well below the peak separation? | Fourier resolution Δf = 1/Δ(1/B); mathematical identity, no source needed |
| P-17 | ad hoc (SdH) | Is the degeneracy of each peak established, so that n = f e/h applies? | unverified judgement; compare C-001 (degeneracy fixed against Hall density) |
| P-18 | ad hoc (two-carrier) | Do the fits reproduce ρxx and RH over the whole fit range, with stated parameter errors? | unverified judgement |
| P-19 | ad hoc (kP) | Are all inputs of the self-consistent calculation stated, and the dielectric constant justified independently of the data? | C-003 (same group's description of the method) |

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [1] | basis of the calculation (self-consistent kP) | p. 1, p. 2 | matches | none seen | high |
| [8] | sole support for earlier results on branch persistence and the 0.5×10^11 estimate | pp. 1–2 | not checked (no DOI or arXiv id) | not checked | high |
| [10] | one of several supports, dielectric constant | p. 4 | matches | none seen | medium |
| [11] | one of several supports, dielectric constant | p. 4 | matches | none seen | medium |
| [12] | one of several supports, dielectric constant | p. 4 | matches | none seen | medium |
| [4] | one of several supports, wide-well studies | p. 1 | matches | none seen | medium |

Background, low priority: [2], [3], [5], [6], [7] (DOI 10.1016/j.physe.2019.02.007), [9] match their records (the [9] title was not compared word for word). No notices were seen on the records checked.

Incomplete or placeholder citations: none. In the text, "d = dc) nm" on p. 1 lacks a number.

Relevant work not cited: G. M. Minkov et al., "Energy Spectrum of the Valence Band in HgTe Quantum Wells on the Way from a Two- to Three-Dimensional Topological Insulator", arXiv:2308.01745 [C-001]. It reports, for a 32 nm well in the hole regime, an SdH Fourier component attributed to electrons. It bears directly on the paper's novelty statement.
