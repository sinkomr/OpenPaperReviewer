# Phase 1: Checklist and reference triage

## Part A: Checklist

No core card was dropped. Techniques with ad hoc items: fs-laser LIPSS processing, Hall/van der Pauw transport, four-point probing of anisotropic films, XRD. No items were written for RBS/NRA, EDX, SEM or spectrophotometry.

| Item | Source | Question | Where |
|---|---|---|---|
| P-1 | C-AVAILABILITY | Data for the main results available? | whole paper |
| P-2 | C-AVAILABILITY | Analysis and SIF described or supplied? | Sec. 2, 3 |
| P-3 | C-UNCERTAINTY | Uncertainties on reported quantities? | Tables 1, 2; p. 19 |
| P-4 | C-UNCERTAINTY | Uncertainty carried into derived values (ξ, fit)? | p. 16, 19 |
| P-5 | C-UNCERTAINTY | Calibrations described? | Sec. 2 |
| P-6 | C-CONTROLS | Control where the effect should be absent (undoped, matched conditions)? | Fig. 4d |
| P-7 | C-CONTROLS | Randomization or blinding? | — |
| P-8 | C-CONTROLS | Alternatives to carrier density, substrate κ, pulse duration tested? | Sec. 3.2, 3.3 |
| P-9 | C-PROCESSING | Processing steps (FFT, correction factor) described? | Sec. 2 |
| P-10 | C-PROCESSING | Unprocessed data (I–V) shown? | p. 19 |
| P-11 | C-PROCESSING | Results robust to processing choices? | p. 19 |
| P-12 | C-EVIDENCE | Evidence matched to claim size? | abstract, Sec. 4 |
| P-13 | C-EVIDENCE | Independent lines of evidence? | headline claims |
| P-14 | C-EVIDENCE | Conclusions traceable to results? | abstract, Sec. 4 |
| P-15 | C-EVIDENCE | Values beyond established limits? | Tables |
| P-16 | C-CONSISTENCY | Same samples and values everywhere? | whole paper |
| P-17 | C-CONSISTENCY | Derived numbers recomputable? | Table 1, p. 13, 16, 19 |
| P-18 | C-CONSISTENCY | Figures show what text says? | Figs. 1–8 |
| P-19 | C-CONSISTENCY | Separate panels show separate data? | Figs. 4, 5 |
| P-20 | C-STATISTICS | Number of independent samples stated? | all |
| P-21 | C-STATISTICS | Effect sizes with uncertainties? | p. 19 |
| P-22 | C-STATISTICS | Choice of representative images and fluences disclosed? | Figs. 4–8 |
| P-23 | C-STATISTICS | Scatter consistent with measurement? | p. 16 fit |
| P-24 | ad hoc (unverified judgement) | Is LIPSS comparison across samples made over matched fluence series relative to each threshold, with period from FFT? | Sec. 3.2, 3.3 |
| P-25 | ad hoc (Hall identity ρ = 1/(qnµ); no source needed) | Are Hall quantities mutually consistent? | Tables 1, 2 |
| P-26 | ad hoc (Miccoli et al. 2015, C-001) | Is the four-point method able to separate anisotropic sheet-resistance components? | p. 6, 19 |
| P-27 | ad hoc (unverified judgement) | Are XRD changes supported by peak positions and widths, with extinction rules applied correctly? | Fig. 3 |

## Part B: Reference triage

Records were checked with `verify_citations.py`: 51 of 52 match. Reference [27] was reported "not found" only because its DOI is split across a line in the PDF; the printed identifier reads 10.1557/s43577-024-00836-0. No notice was reported by the script.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [4] Gomez-Munoz 2026 | basis of anisotropy method; comparison for composition; ITO/FTO carriers | p. 2–3, 6, 18 | matches | high |
| [3] Lopez-Santos 2021 | comparison (In loss) | p. 2, 18 | matches | high |
| [50] Dufft 2009 | comparison and theoretical reading of LIPSS | p. 14, 18 | matches | high |
| [39] Ramos-Justicia 2026 | source of growth conditions | p. 6 | matches | medium |
| [52] Feng 2016 | comparison | p. 14, 18 | matches | medium |
| [43] Ruiz de la Cruz 2014 | justifies scan/polarization geometry | p. 11, 14 | matches | medium |
| [40] Perrière 2006 | oxygen control in PLD | p. 9, 16 | matches | medium |
| [41] Schou 2009 | explanation of Yb enrichment | p. 8 | matches | medium |
| [44] Anthrop 1964 | ZnO sublimation | p. 14 | matches | medium |
| [46]–[49], [6] | earlier ZnO LIPSS work | p. 14 | matches | low |

All other references are background, low priority; records match.

- Placeholder citation: "[**]" for the 16O(d,p)17O reaction (p. 5).
- Relevant work not cited: Miccoli et al., J. Phys.: Condens. Matter 27, 223201 (2015), on four-probe measurements of anisotropic sheets (C-001); a reader would expect it where anisotropic sheet resistances are reported from a probe array.
