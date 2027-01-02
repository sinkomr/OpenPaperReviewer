# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: nonlinear (second-harmonic) Hall transport; gate-hysteresis memory protocols; linear transport; Raman spectroscopy; STM (no data supplied, no items written). Ad hoc items written for the nonlinear Hall effect, memory protocols, Raman and superlattice identification.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, with an identifier? | C-AVAILABILITY | Data statement |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY | Methods |
| P-3 | Do headline quantities carry uncertainties and calibration? | C-UNCERTAINTY | ne, nh, TX, cell area |
| P-4 | Is there a control in which the effect is absent, and is it absent? | C-CONTROLS | OFF states |
| P-5 | Is each ordinary alternative for the headline interpretation tested by measurement? | C-CONTROLS | Mechanism |
| P-6 | Are processing steps (offsets, symmetrization, fits) stated? | C-PROCESSING | V2ω, Raman fits |
| P-7 | Is the evidence for tier-3 claims strong enough to exclude ordinary explanations, with independent methods? | C-EVIDENCE | Abstract |
| P-8 | Do the abstract and discussion stay within the results? | C-EVIDENCE | Abstract, Discussion |
| P-9 | Do values, samples and descriptions agree across text, figures, captions and methods? | C-CONSISTENCY | All |
| P-10 | Do panels presented as separate measurements show different data? | C-CONSISTENCY | Figures |
| P-11 | Are the number of devices and cycles, and any selection, stated? | C-STATISTICS | All |
| P-12 | Does the scatter fit the stated measurement? | C-STATISTICS | Raman, V2ω |
| P-13 | Does the crystal symmetry allow the Berry-curvature-dipole signal claimed, and if inversion must be broken, how? | ad hoc: Sodemann & Fu, arXiv:1508.00571 | V2ω interpretation |
| P-14 | Is V2ω shown quadratic in current, sign-reversing and angle-dependent for the signal used? | ad hoc: Kang et al., arXiv:1809.08744 | V2ω, especially at nh |
| P-15 | Is the scaling of the nonlinear response with conductivity consistent with the mechanism claimed? | ad hoc: Kang et al., arXiv:1809.08744 | ED1d,g |
| P-16 | Is the superlattice and its period detected by a probe sensitive to periodicity (STM, diffraction)? | ad hoc: ref. [7] (arXiv:2403.15912), which names STM for this | Superlattice claims |
| P-17 | Are write/erase cycling, sweep-rate and history dependence reported for the memory? | ad hoc: unverified judgement | Figs. 3, 4 |
| P-18 | Is the Raman comparison made at identical doping and temperature, repeated, with fit parameters given? | ad hoc: unverified judgement | Fig. 5 |

No core card was dropped.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [7] Tang et al., Nature 2024 | Basis of the dual-QSH baseline, VHS/electronic order | pp. 3, 6, 8, 23 | matches | none found | high |
| [11] Sodemann & Fu 2015 | Theoretical basis of the V2ω probe | p. 4 | matches | none found | high |
| [55] Lai et al., PRB 2024 | Theory: Berry hot spots near QSH gaps; hole-side VHS | pp. 4, 22, 26 | matches | none found | high |
| [66] Li et al., arXiv 2025 | Hole-side VHS; strain | pp. 22, 26 | matches | none found | high |
| [10] Jiang et al., Nat. Commun. 2025 | Comparison (CDW in few-layer) | pp. 4, 9 | matches | none found | medium |
| [12] Ma et al., Nature 2019 | One of several supports for NLHE | p. 3 | matches | none found | low |
| [4] Liu et al. 2017; [6] Guo et al. 2020 | Prediction of QSH monolayer | p. 3 | matches (title of [6] compared by hand) | none found | low |
| [35] Wang et al., Nature 2017 | Background (gate-driven structural transition) | p. 2 | matches | none found | low |

Background references, low priority, not checked (no identifier given in the paper): [1]–[3], [5], [8], [9], [13]–[34], [36]–[54], [56]–[65].

Incomplete or placeholder citations: none found in the text.

Relevant work not cited: none named beyond what the paper cites. The omission found is within cited work: refs. [7] and [66] propose a 15×1 superlattice at ne, which the paper does not mention.
