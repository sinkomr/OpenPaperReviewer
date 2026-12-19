# Reference [15]: Dong et al., PQ-Net

**Why it is on the reading list.** High priority in Phase 1: the basis of the method and the named classical comparison (F-09); also bears on B-07, E-03 and F-03.

## 1. Record

Record check: matches (npj Computational Materials 7, 74 (2021), doi:10.1038/s41524-021-00542-4).
Notices on the source: none found.

## 2. Access

Level reached: full text (Nature open-access PDF). Read at: https://www.nature.com/articles/s41524-021-00542-4

## 3. What the source reports

- System, material or population: simulated single- and multi-phase patterns, and an experimental XRD-CT dataset of a five-phase Ni-Pd/CeO2-ZrO2/Al2O3 catalyst (ca. 20,000 patterns).
- Method: a regression convolutional network (PQ-Net) trained on simulated patterns with Poisson noise and a Chebyshev background, with a deep ensemble for uncertainty.
- Conditions or regime: classical computation; full 1D patterns.
- Main results: scale-factor maps from a simulated phantom with relative error below 5 %; experimental maps comparable to Rietveld (R_wp within 2 %); about 10 s for ca. 20 K patterns against about 4.4 h for Rietveld on 9 K patterns.
- Limitations its authors state: it "was not designed to replace the Rietveld method"; it needs prior knowledge of the sample chemistry.

Supporting quotation: "analysis of ca. 20 K XRD patterns) in ca. 10 s while the state-of-the-art Rietveld for 9 K XRD patterns required ca. 4.4 h." (Discussion, p. 5)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 2: "established classical GPU deep learning frameworks, such as PQ-Net [15]" | PQ-Net is a classical GPU framework for the same task | F-09 |
| p. 2: "Inspired by our previous work on PQ-Net [15], which demonstrated that deep learning neural networks can be used as alternative tools to traditional iterative refinement to perform full-profile powder X-ray diffraction analysis" | a classical network does full-profile QPA without iterative refinement | B-07 |

## 5. Alignment

- Same system? A different sample; same technique (XRD-CT with Rietveld reference).
- Same regime? The classical network sees full-range patterns with background; the paper's HQNN sees 64 bins without a background term.
- Same quantity? Scale factors, lattice parameters, crystallite sizes (PQ-Net); weight fractions and scale factors (this paper).
- Experiment or theory? Experiment and simulation, treated correctly.
- Opposite or null result? No.

## 6. Citation verdict

Supports.

## 7. Consequence

None. Context for E-03, D-05 and F-03.

Citation id in the citations table: C-006
