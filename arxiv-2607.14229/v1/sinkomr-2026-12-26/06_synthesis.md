# Review of "Nonplanar qubit with tunable gauge symmetry"

| | |
|---|---|
| Paper | arXiv:2607.14229v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

Citation verification: all

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports microwave spectroscopy of a 3×3 crossbar Josephson array designed to have a Z3 combinatorial gauge symmetry (CGS) at one third of a flux quantum per loop. The measured spectrum follows the structure calculated for the ideal circuit: the softening with field, the dome, the merging of line families at flux 1/3, the two tunnel-split bands beyond it, and resonator doublets that close at the symmetric field. An independent exact diagonalization made for this review supports that reading. What is not established is how exact the symmetry is in the device. The junction energies and their spread are not measured, and agreement with theory is good in form but is not quantified and rests on a fitted Josephson energy. No finding is Critical.

**In plain language.** The team built a small superconducting circuit whose wires cross each other, so that at a particular magnetic field it should have six equally good resting states. The measured resonances behave much as theory predicts for such a circuit. The data do not show how nearly equal the six states really are, and ordinary manufacturing variation could make them noticeably unequal.

## 2. What the paper establishes

- The ideal circuit has the stated symmetry, star rule and capacitance condition (A-02 to A-04), and the simulated capacitances are symmetric to about 6% (A-05).
- The spectrum is periodic in field, featureless at zero field below 10 GHz, and reproduces the main structure of the calculation (B-01 to B-03, B-05).
- The sequence of one, four, six and two minima follows from the potential (C-01). The two bands beyond flux 1/3 are tunnel-split states, and both are observed (C-02, C-03). This review's exact diagonalization gives the same.
- Four resolved lines on one side and doublets on the other are clearly measured (C-05), with sizes compatible with tunneling and imperfections (C-08). Their size, about 31 MHz beyond flux 1/3, needs some symmetry breaking to appear, since the ideal circuit allows one line per band there.
- The resonator doublets arise from unequal couplings and close at the symmetric field (D-01, D-02).
- The multi-well landscape of the model is well supported (D-05). A-06, the hedged statement about spin liquids, stands.

The power-dependent spectroscopy and the use of the readout resonator as a second probe are done well.

## 3. Main problems

### 3.2 Major

#### I-1: The symmetry of the device is not shown to be exact (C-04, D-04)

The calculations use exactly equal junctions and a symmetrized capacitance matrix, and no alternative is compared with the data. Junction energies are not measured. A harmonic estimate made for this review (assumed independent Gaussian spread) gives a median spread of the six well depths at flux 1/3 of about 0.2 GHz for 0.1% junction spread and 2 GHz for 1%, compared with ground-state tunneling of a few MHz. The data set only a loose limit, which the paper does not draw: if the four lines of Fig. 4a (span 0.11 GHz) are the four wells, spread much above 1% is disfavoured. A spread of 1.8% within a chip has been reported for an optimized process [C-005]. "Faithfully realized" and "exact" symmetry should read "approximately realized"; junction statistics and a spectroscopic bound on the well offsets would settle it.

#### I-2: Agreement with theory is not quantified (B-04)

The Josephson energy was chosen by matching the data at zero field, theory is not overlaid on data, and no residuals are given. The paper notes quantitative discrepancies and once calls the agreement qualitative, but the abstract says "excellent". The flux dependence is still a real prediction, good to a few percent near the dome, but at B = −33.9 µT the lower line is at 4.83 GHz against about 4.4 GHz calculated, and near half flux the difference is up to about 0.5 GHz. An overlay with residuals and an independently measured EJ would settle how predictive the model is.

## 4. Minor and cosmetic points

- A-01: Josephson connectivity was not only planar before; the crossbar arrays of refs [29,30] are non-planar [C-001]. Restrict the statement to circuit-QED or qubit circuits.
- C-06, C-09: line counting supports six minima but does not confirm them. No count is possible at the CGS flux, and the four and two come from other fluxes. In the ideal circuit tunneling gives three groups near flux −0.32 and parity one line per band below CGS; the counts 4 and 2 need disorder-localized wells. Write "supports" for "confirms".
- D-03: the doublet closing follows from the symmetry of the potential; neither J nor A of Eq. 2 is measured. It is a consistency check.
- D-07: ref [15] finds the star term here inverted, leaving a massive degeneracy lifted only by dimerizing capacitances [C-002]. State that condition with the lattice outlook.
- B-06: "traditional methods cannot" is not so for this five-variable problem; sparse diagonalization solves it.
- B-07: the quoted 0.01 GHz is statistical; at flux 1/3 some NN-VMC points are up to about 0.2 GHz above the exact levels.
- B-08, C-10, C-11: EJ = 68 GHz is an effective fit value; Table S1 occupations at −0.331 and −0.335 do not follow from the potential at 50 mK; a bare tunnel rate does not give the hopping rate between offset wells.
- C-07: fine structure at the level of numerical accuracy cannot be counted.
- C-12 (cosmetic): the text exchanges the labels of Figs. S5c and S5d.
- D-06, D-09: the second device shows a faint dome and Rabi oscillations away from CGS; no qubit states or coherence are characterized.
- D-08: superconducting circuits had already been used to study lattice gauge invariance [C-004].

## 6. References

All 34 reference records match. Refs [30] and [16] were read and support their use in the text; ref [30] also shows that the abstract's priority statement needs a narrower scope. Ref [15] supports the single-waffle symmetry and, for the lattice, only with a condition the paper omits. Ref [14] supports the concept of combinatorial gauge symmetry. The preprint versions were read. The other references were checked by record only.

## 7. Methods

The spectroscopy is well designed, with power dependence and a second probe through the resonator. The gaps are: no junction characterization; theory and data not overlaid; no independent check of the neural-network solver (done here for selected fluxes, with good agreement apart from the CGS point); peak extraction, frequency uncertainties and NN-VMC settings not given; no data or code statement.

## 8. What would settle the open questions

1. Room-temperature resistances of the junctions or of co-fabricated ones, and a fit with free junction energies, giving a bound on the well offsets (I-1; smallest step for the symmetry claim).
2. A time-resolved or single-shot measurement that resolves the wells at the CGS flux (C-09).
3. Overlay of theory and data with residuals (I-2).
4. A measurement sensitive to the value of A or the energy 3J (D-03).
5. Exact diagonalization with disorder, compared line by line with Figs. 4 and S5.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: the crossbar gives tunable Z3 CGS | established |
| A-06: potential spin liquid when networked | established (as a hedged theoretical statement) |
| B-03: theory reproduces the major features | established |
| B-04: excellent agreement, predictive power | established in part |
| C-04: desired potential and symmetric capacitance realized | established in part |
| C-08: splittings compatible with tunneling or imperfections | established |
| D-02: restoration of symmetry observed | established |
| D-04: CGS faithfully realized | established in part |
| D-05: direct evidence for the landscape | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Connectivities so far planar | 2 | Partially Supported | Minor | Medium |
| A-02 | 3×3 crossbar gives tunable Z3 CGS | 2 | Supported | — | High |
| A-03 | Star-product rule and effective Hamiltonian | 1 | Supported | — | High |
| A-04 | Symmetry survives quantum fluctuations if C is symmetric | 1 | Supported | — | High |
| A-05 | Capacitance symmetry to 6% | 1 | Supported | — | High |
| A-06 | Potential to enable spin-liquid behavior | 2 | Supported | — | Medium |
| B-01 | Flux periodicity | 1 | Supported | — | High |
| B-02 | Featureless zero-flux spectrum | 1 | Supported | — | High |
| B-03 | NN-VMC reproduces the major features | 2 | Supported | — | High |
| B-04 | Excellent agreement and predictive power | 2 | Partially Supported | Major | Medium |
| B-05 | Origin of discrepancies | 1 | Supported | — | Medium |
| B-06 | Neural networks uniquely suited | 2 | Contradicted | Minor | High |
| B-07 | NN-VMC uncertainty of 0.01 GHz | 1 | Partially Supported | Minor | Medium |
| B-08 | 68 GHz estimates the experimental EJ | 1 | Partially Supported | Minor | Medium |
| C-01 | One, four, six, two minima | 1 | Supported | — | High |
| C-02 | Two bands below CGS come from tunneling | 2 | Supported | — | High |
| C-03 | Tunnel-split bands seen in experiment | 1 | Supported | — | High |
| C-04 | Desired potential and symmetric capacitance realized | 2 | Partially Supported | Major | Medium |
| C-05 | Quadruplet above, doublets below | 1 | Supported | — | High |
| C-06 | Multiplicity counts populated minima | 2 | Partially Supported | Minor | Medium |
| C-07 | Same counts visible in NN-VMC | 1 | Unsupported | Minor | High |
| C-08 | Splittings compatible with tunneling or imperfections | 1 | Supported | — | High |
| C-09 | Multiplets confirm six minima | 2 | Partially Supported | Minor | Medium |
| C-10 | Shallow local minima unpopulated | 1 | Partially Supported | Minor | Medium |
| C-11 | Hopping establishes equilibrium | 1 | Partially Supported | Minor | Medium |
| C-12 | Higher bands show fewer lines than predicted | 1 | Partially Supported | Cosmetic | High |
| D-01 | Doubling from unequal couplings | 2 | Supported | — | High |
| D-02 | Restoration of symmetry observed at CGS | 2 | Supported | — | Medium |
| D-03 | Restoration is a signature of the star Hamiltonian | 2 | Partially Supported | Minor | Medium |
| D-04 | CGS faithfully realized | 2 | Partially Supported | Major | Medium |
| D-05 | Spectrum gives direct evidence for the landscape | 2 | Supported | — | Medium |
| D-06 | Second device and Rabi oscillations | 1 | Partially Supported | Minor | High |
| D-07 | Tiling waffles gives a Z3 quantum double | 2 | Partially Supported | Minor | High |
| D-08 | Work initiates a program on lattice gauge theory | 2 | Partially Supported | Minor | Medium |
| D-09 | The device is a nonplanar qubit | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H. R. Shea and M. Tinkham, Transition temperature of Josephson junction arrays with long-range interaction, Phys. Rev. Lett. 79, 2324 (1997) | full_text | confirmed |
| C-002 | Z.-C. Yang, D. Green, H. Yu, C. Chamon, Z3 quantum double in a superconducting wire array, PRX Quantum 2, 030327 (2021) | full_text | confirmed |
| C-003 | D. Pfau, S. Axelrod, H. Sutterud, I. von Glehn, J. S. Spencer, Accurate computation of quantum excited states with neural networks, Science 385, eadn0137 (2024) | full_text | confirmed |
| C-004 | Z. Wang et al., Observation of emergent Z2 gauge invariance in a superconducting circuit, arXiv:2111.05048 | full_text | confirmed |
| C-005 | J. M. Kreikebaum, K. P. O'Brien, A. Morvan, I. Siddiqi, Improving wafer-scale Josephson junction resistance variation in superconducting quantum coherent circuits, arXiv:1909.09165 | full_text | confirmed |
| C-006 | C. Chamon, D. Green, Z.-C. Yang, Constructing quantum spin liquids using combinatorial gauge symmetry, Phys. Rev. Lett. 125, 067203 (2020) | full_text | confirmed |

## Appendix C: Limits of this review

- No raw data, extracted peaks or code are available; values were read from figures.
- NN-VMC was checked at selected fluxes only, with a truncated-basis solver; the fine structure was not computed with disorder or with the resonator.
- The junction-spread estimate is harmonic and classical in the well depths and assumes independent Gaussian spread.
- Sources were read as preprints where published. Ref [29] was not opened.
- The search for earlier non-planar qubit work was brief.
