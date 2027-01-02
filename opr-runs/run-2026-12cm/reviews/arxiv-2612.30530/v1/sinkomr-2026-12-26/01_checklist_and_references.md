# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: magneto-optical diffraction with azimuthal harmonic analysis (ad hoc items written), Kerr microscopy with bond-orientational analysis (ad hoc item), lithographic reference calibration (ad hoc item).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | p. 12 |
| P-2 | Does each quantity carry an uncertainty, carried through calibrations? | C-UNCERTAINTY | Figs. 2-5, equations |
| P-3 | Is calibration (field, length, order parameter) described? | C-UNCERTAINTY | pp. 3-6, S4 |
| P-4 | Is there a null where sixfold signal should be absent, with a noise floor? | C-CONTROLS | Fig. 3b, S3 |
| P-5 | Are ordinary alternatives (speckle, noise, centring, illumination) tested by measurement? | C-CONTROLS | Figs. 3, 4 |
| P-6 | Are analysis choices (shift, representative states, metric) disclosed and fixed? | C-CONTROLS, C-STATISTICS | pp. 7, 10-11 |
| P-7 | Is each processing step described and robust? | C-PROCESSING | S3 |
| P-8 | Are raw frames shown or available? | C-PROCESSING | Fig. 1b, S3 |
| P-9 | Is the evidence sized to the claims, with independent support? | C-EVIDENCE | abstract, conclusion |
| P-10 | Do text, figures and captions agree? | C-CONSISTENCY | whole paper |
| P-11 | Do quoted numbers recompute from the paper's own values? | C-CONSISTENCY | equations, maps |
| P-12 | Are sample sizes (skyrmions, frames, preparations) stated, and scatter consistent with noise? | C-STATISTICS | Figs. 2, 4, 5 |
| P-13 | Does the harmonic metric respond to local order or only to net orientation of the illuminated area? Benchmark: Garanin and Chudnovsky, doi:10.1103/PhysRevB.107.014419 (random crystallites have no global orientational order). | ad hoc | p. 6, S3 |
| P-14 | Is each C_n compared with a noise or speckle floor? Benchmark: unverified judgement. | ad hoc | S3 |
| P-15 | Is ⟨\|ψ6\|⟩ computed as the reference procedure does, and compared with its hexatic threshold? Benchmark: Zázvorka et al., doi:10.1002/adfm.202004037. | ad hoc | S2 |
| P-16 | Does the diffraction signal relate to magnetization Fourier components, as diffracted MOKE does? Benchmark: Grimsditch and Vavassori, doi:10.1088/0953-8984/16/9/R01. | ad hoc | pp. 3-5 |
| P-17 | Do the reference samples match the sample in contrast mechanism, signal-to-noise and grain statistics? Benchmark: unverified judgement. | ad hoc | S4 |

No core card was dropped.

## Part B: Reference triage

Records were looked up by DOI. The paper gives no DOIs; identifiers were supplied by this review and confirmed against registry records (verify_citations.py).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [9] | method and comparison for ⟨\|ψ6\|⟩; sample analogue | pp. 2, 4, 5, 7, S2 | matches | none found | high |
| [14] | basis of multigrain and 30° argument | pp. 2, 5, 8 | matches | none found | high |
| [31] | reciprocal-space precedent; 30° argument | pp. 2, 8 | matches | none found | high |
| [30] | support for lensless collection and use cases | pp. 3, 12 | matches | none found | high |
| [20] | Kerr imaging of skyrmion lattices | p. 2 | matches | none found | medium |
| [32]-[34] | topological charge condenses on cooling | p. 4 | matches | none found | medium |
| [35] | no angular order near zero field | p. 6 | matches | none found | medium |
| [11] | hexatic phase | pp. 2, 5 | matches | publisher correction (doi:10.1038/s41565-020-00774-3) | medium |
| [23], [24] | ring intensity and radius vary with state | p. 5 | matches | none found | medium |
| [29] | diffraction as domain-wall probe | p. 2 | matches | none found | low |

Background, low priority (records match, no notices): [1]-[8], [10], [12], [13], [15]-[19], [21], [22], [25]-[28], supplement [2], [3].

- Placeholder or incomplete citations: none. Several entries lack article numbers (for example [1], [3], [9]).
- Uncited relevant work: none that this review can name with confidence. Two searches for earlier visible-light diffraction measurements of skyrmion-lattice order found none.
