# Reference [15]: Dong et al., npj Computational Materials 7, 74 (2021) (PQ-Net)

**Why it is on the reading list.** Basis of the method and the classical comparator named in the paper's scope statement; the review's timing comparison in C-03 and F-09, and checklist item P-24, rest on it.

## 1. Record

Record check: matches (H. Dong, K. T. Butler, et al., "A deep convolutional neural network for real-time full profile analysis of big powder diffraction data", npj Computational Materials 7, 74 (2021), doi:10.1038/s41524-021-00542-4).
Notices on the source: none found.

## 2. Access

Level reached: full text (open access). Read at: https://www.nature.com/articles/s41524-021-00542-4

## 3. What the source reports

- System, material or population: simulated and experimental powder patterns, the last an XRD-CT dataset of a five-phase Ni–Pd/CeO2–ZrO2/Al2O3 catalyst of about 20,000 patterns.
- Method: a regression convolutional network trained on simulated patterns, with deep ensembles for uncertainty; compared with Rietveld analysis in TOPAS v7.
- Conditions or regime: predicts scale factors, lattice parameters and crystallite sizes.
- Main results: maps comparable to Rietveld; ensemble results "with less than 2% difference in Rwp" from Rietveld; about 20,000 patterns analysed in about 10 s against about 4.4 h for 9,027 patterns by Rietveld.
- Limitations its authors state: the network "was not designed to replace the Rietveld method but to assist".

Supporting quotation: "These results were obtained (i.e. analysis of ca. 20 K XRD patterns) in ca. 10 s while the state-of-the-art Rietveld for 9 K XRD patterns required ca. 4.4 h." (Discussion)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "established classical GPU deep learning frameworks, such as PQ-Net [15]" (Introduction, p. 2) | That PQ-Net is an established classical framework the present work does not try to beat | F-09 |
| "our previous work on PQ-Net [15], which demonstrated that deep learning neural networks can be used as alternative tools to traditional iterative refinement to perform full-profile powder X-ray diffraction analysis" (Sec. 2.1, p. 2) | That networks can stand in for iterative refinement | F-01 |

## 5. Alignment

- Same system, material or population? Same technique (XRD-CT) and the same kind of task; different samples.
- Same regime? Yes for the task; the source uses the full pattern, the paper 64 bins of a narrow window.
- Same quantity? Scale factors in both; the source does not predict weight fractions directly.
- Experiment or theory, and does the paper treat it as the right one? Yes.
- Does the source report the opposite, or a null result? No.

## 6. Citation verdict

Supports: the source reports what the paper cites it for.

## 7. Consequence

None for the citation. The source's timing (about 0.5 ms per pattern) and its practice of reporting a quantitative figure of merit and an uncertainty map are used as the comparison points in C-03, F-04 and `05_methods.md`.

Citation id in the citations table: C-004
