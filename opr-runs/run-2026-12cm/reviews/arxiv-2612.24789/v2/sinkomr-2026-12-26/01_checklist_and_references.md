# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: matter-wave refocusing with side absorption imaging, clock sideband thermometry, fluorescence imaging with Raman sideband cooling near a magic angle, and neural-network occupation reconstruction. Ad hoc items are written for all four. All seven core cards apply; no core item is dropped except C-CONTROLS 2's allocation/blinding part, which does not apply to an instrument demonstration (kept as "analysis choices").

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available or described well enough? | C-AVAILABILITY | Data statement, SI |
| P-2 | Does each headline number carry an uncertainty with a stated method? | C-UNCERTAINTY | abstract numbers |
| P-3 | Are uncertainties carried into derived quantities (G, F, region size)? | C-UNCERTAINTY | SI S.V, S.VI |
| P-4 | Are calibrations (trap frequencies, magnification, camera gain) described? | C-UNCERTAINTY | SI |
| P-5 | Is there a comparison where the claimed effect should be absent? | C-CONTROLS | refocusing; near-magic vs non-magic |
| P-6 | Is each comparison changed in one variable only, and are alternatives tested by measurement? | C-CONTROLS | Sec. IV, Fig. 2 |
| P-7 | Are processing steps (fits, cuts, region definitions) stated? | C-PROCESSING | SI S.III, S.V |
| P-8 | Do the headline numbers survive other reasonable processing choices? | C-PROCESSING | central-layer fraction, region |
| P-9 | Is the evidence proportionate to each claim, and are conclusions no stronger than results? | C-EVIDENCE | abstract, Sec. V |
| P-10 | Is there a second independent line of evidence for headline numbers? | C-EVIDENCE | G, F, pinning |
| P-11 | Do values agree between text, figures, captions and SI, and can derived numbers be recomputed? | C-CONSISTENCY | throughout |
| P-12 | Are sample sizes and independent units stated per result? | C-STATISTICS | Figs. 2-4, S3, S4 |
| P-13 | Are exclusion rules disclosed (dropped layers, discarded networks, region cuts)? | C-STATISTICS | SI |
| P-14 | Refocusing: is the atom number measured before and after, so that transfer efficiency is separated from purity? Benchmark: the authors' own characterization of clock-sideband-cooling loss [Kroeze et al. 2025, doi:10.1103/dts5-kxsx], which reports about 30 % loss for ground-state cooling in 2D. | ad hoc | Sec. II |
| P-15 | Reconstruction: is the fidelity estimated with hopping and loss separated, at the filling used, and are errors that repeat between exposures addressed (ground truth or simulation)? Benchmark: Impertro et al. 2023 [doi:10.1038/s42005-023-01287-w]. | ad hoc | Sec. III B, SI S.V |
| P-16 | Sideband thermometry: does the line-shape model describe the spectrum, and is the sampled ensemble the one used for imaging? Benchmark: Kroeze et al. 2025 [doi:10.1103/dts5-kxsx]. | ad hoc | Fig. 2d, SI S.VI |
| P-17 | Magic-angle cooling: is the angle measured or calculated for this lattice, and the residual shift quantified? Benchmark: Lis et al. 2023 [doi:10.1103/PhysRevX.13.041035]. | ad hoc | Sec. IV |

## Part B: Reference triage

Record checks were run on all 94 references with a DOI or arXiv identifier (the two without are [59], the SI, and [92], a thesis). 92 matched. [88] and [95] were flagged only for the year: [88] because the string given to the script was cut before the year, [95] because the arXiv record is dated 2014 and the paper cites the 2017 revision. No correction or retraction notice was reported.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [56] Kroeze 2025 | basis of clock sideband cooling and thermometry analysis | Sec. II, SI | matches | none found | high |
| [57] Impertro 2023 | basis of reconstruction method and fidelity estimate | Sec. III B, SI | matches | none found | high |
| [58] Lis 2023 | source of the magic angle | Sec. I, IV | matches | none found | high |
| [45] Yamamoto 2016 | comparison (earlier Yb microscope) | Sec. I, III | matches | none found | medium |
| [46] Miranda 2015 | comparison (earlier Yb microscope) | Sec. I, III | matches | none found | medium |
| [35] Höhn 2026 | earlier work on the same lattice, triple-magic imaging | Sec. II, IV | matches | none found | medium |
| [42]-[44] | sole support that clock-magic microscopy exists only for Sr | Sec. I | matches | none found | medium |
| [52] Taie 2010 | sympathetic cooling of 171Yb | Sec. I | matches | none found | low |
| [53] Asteria 2021 | basis of magnification | Sec. II | matches | none found | low |

All other references are background, low priority; none has a mismatch other than [88] and [95] above.

- **Incomplete citations:** none found. [59] is the Supplemental Material.
- **Uncited work a reader would expect:** a source for the near-vanishing 171Yb scattering length (Kitagawa et al. 2008, doi:10.1103/PhysRevA.77.012719), which the introduction asserts without a reference.
