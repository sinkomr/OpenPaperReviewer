# Phase 1: Checklist and reference triage

## Part A: Checklist

### Core cards (all seven apply to this experimental paper; no core item was dropped)

| Id | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and is it said where? | C-AVAILABILITY | Data statement, p. 6 |
| P-2 | Is the analysis code available or the analysis described precisely enough to redo? | C-AVAILABILITY | Eq. (4), ratios, Wilson loops (SM) |
| P-3 | Does each reported quantity carry an uncertainty, and is its origin stated? | C-UNCERTAINTY | R = 6.61 mΩ; |Zi|; ratios 2.677, 7.671, 1.452, 3.870; 12.007 |
| P-4 | Are uncertainties carried into derived quantities (γ̄, ratios)? | C-UNCERTAINTY | γ̄ ≈ 2.3×10³, 1.5×10² |
| P-5 | Is the calibration of each instrument described? | C-UNCERTAINTY | TH2826A open/short calibration (p. 3) |
| P-6 | Is there a control in which the effect should be absent, and is it shown absent? | C-CONTROLS | Fig. 4(b) (γ̄ = 0, λ = 10); Fig. 4(a) |
| P-7 | Were steps taken against expectation (frequency choice, blind analysis)? | C-CONTROLS | Choice of 1.04 MHz in Fig. 3(c); ω = ωc in Fig. 4 |
| P-8 | Is every ordinary alternative to the headline interpretation tested by a measurement, not only argued? | C-CONTROLS | H1, H4 |
| P-9 | Is each processing step from raw data to plotted result described? | C-PROCESSING | Normalisation P̃; colour scales; Z(ω) sums |
| P-10 | Is the unprocessed data shown or available? | C-PROCESSING | SM Fig. S5; Code Ocean |
| P-11 | Do the features a claim rests on survive reasonable changes in processing? | C-PROCESSING | Corner ratio metric; frequency window |
| P-12 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE | None is tier 3 (answered for completeness) |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE | H1, H4 |
| P-14 | Does each conclusion in the abstract and the last section match a specific result, stated no more strongly? | C-EVIDENCE | Abstract; Conclusion |
| P-15 | Is any value beyond an established limit, and is it accounted for? | C-EVIDENCE | Measured |Zi| up to 900 Ω; corner ratios |
| P-16 | Are the same samples and values given everywhere, with data for each sample named? | C-CONSISTENCY | R and γ̄ values; fc; frequencies in captions |
| P-17 | Can quoted derived numbers be recomputed from the inputs? | C-CONSISTENCY | fc, γ̄, γ̄c, ratio of ratios |
| P-18 | Do figures show what the text says, with labelled axes and units? | C-CONSISTENCY | Figs. 1–4 |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY | Fig. 3(c) vs Fig. 4(d); Fig. 2(f) vs Fig. 4(a) |
| P-20 | Is the number of independent samples stated, and what counts as one? | C-STATISTICS | One board per configuration |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS | Fig. 4(c) vs (d) contrast |
| P-22 | Are analysis choices (frequency, window, node set) fixed in advance or disclosed? | C-STATISTICS | Corner-mode windows; 1.1 threshold |
| P-23 | Is scatter what the measurement should give? | C-STATISTICS | Maps: node-to-node variation of nominally equivalent nodes |

### Techniques and ad hoc items

Techniques the paper's headline depends on: (i) topolectrical node-to-ground impedance spectroscopy with an LCR meter; (ii) biorthogonal nested Wilson-loop and band-gap analysis (computation only, in the SM); (iii) mΩ-scale grounding resistors and the resulting γ̄; (iv) LTspice simulation and disorder simulation. Ad hoc items were written for (i), (ii) and (iii); none for (iv), which only supports a secondary claim.

| Id | Question | Source | Applies to | Benchmark |
|---|---|---|---|---|
| P-24 | Does the circuit set the Laplacian's diagonal to zero at ωc at every node, boundary nodes included (grounding at the termination), so that a corner resonance is not simply a detuned boundary node? | ad hoc | Fig. 2(b), Eq. (2), p. 2–3 | Imhof et al., Nat. Phys. 14, 925 (2018), Methods G on the grounding at the edge termination (full text opened) |
| P-25 | Are the measured corner resonance's frequency and height compared with theory that includes component tolerance and series resistance? | ad hoc | Fig. 2(c), 3(d), 4(a) | Imhof et al.: the absolute corner-resonance height is "limited by the DC-serial resistance (RDC) of the inductors" (full text opened) |
| P-26 | Does the experiment cross the predicted loss-driven transition (data on both sides, at least at nominal γ̄ below and above γ̄c, on the same lattice), and does the measured response change there? | ad hoc | H1, H2; Fig. 1(b) markers | Luo and Zhang, PRL 123, 073601 (2019): staggered on-site loss drives a trivial Hermitian system through a critical strength (abstract opened) |
| P-27 | Is the measurement of mΩ-scale grounding resistances and node impedances within the validated range of the instrument and fixture (residuals, 4-terminal use)? | ad hoc | R = 6.61 mΩ; lossy-node |Zi| | unverified judgement: no instrument manual or application note was opened |
| P-28 | Is the corner-response metric defined the same way in the text, the figure and the SM, and does it treat the grounded (low-|Zi|) nodes the same in every configuration? | ad hoc | Fig. 1(b) threshold; Fig. 4 ratios | unverified judgement (a matter of logic; no outside benchmark) |

## Part B: Reference triage

Record checks were run on 24 key references with the method's lookup script (Crossref); all 24 records match the reference text on first author and year. For reference [57] the first DOI guess was wrong; the record was resolved by a Crossref search (10.1038/s41467-021-22223-y) and its arXiv version (arXiv:2007.01041) was read in full. The references carry no DOIs in the paper, so identifiers were supplied by the reviewer; "matches" therefore means that the journal record at the identifier has the cited first author and year, not a match of titles (the paper gives none). No notice (correction, concern, retraction) was returned for any record.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [59] Tian et al., PRB 107, 094107 (2023) | Theoretical basis of the route ("a distinct route uses patterned on-site loss…") | p. 1 | matches (title: "Analogous quadrupole topology induced by non-Hermiticity"); abstract not reachable | none found | high |
| [52] Luo and Zhang, PRL 123, 073601 (2019) | Basis of the biorthogonal nested Wilson loops; theory of loss-induced corner states from a trivial phase | p. 1, 2 | matches | none found | high |
| [16] Benalcazar et al., PRB 96, 245115 (2017) | Basis of the model and of nested Wilson loops | p. 2 | matches | none found | high |
| [15] Benalcazar et al., Science 357, 61 (2017) | Basis of the quadrupole construction | p. 1, 2 | matches | none found | medium |
| [30] Imhof et al., Nat. Phys. 14, 925 (2018) | Basis of the circuit method (corner impedance) | p. 1, 2 | matches | none found | high |
| [66] Lee et al., Commun. Phys. 1, 39 (2018) | Basis of the circuit-Laplacian method | p. 2 | matches | none found | medium |
| [57] Gao et al., Nat. Commun. 12, 1888 (2021) | Prior experiment: loss-induced higher-order topology (comparison for novelty) | p. 1 | matches after DOI resolved | none found | medium |
| [58] Wu et al., PRB 105, 195127 (2022) | Prior experiment in electric circuits: "Non-Hermitian second-order topology induced by resistances in electric circuits" (same platform) | p. 1 | matches; abstract not reachable | none found | high (the closest prior work on the same platform; its content bears on how new this realization is) |
| [61] Wang et al., PRB 109, L020202 (2024) | Source for the disorder statement and for the IPR distinction | p. 5, 4 | matches; arXiv:2306.08813 abstract read | none found | medium |
| [75] Schomerus, PRR 2, 013058 (2020) | Source for the modal-weight impedance formula, Eq. (3) | p. 1–2 | matches | none found | medium |
| [55] Wetter et al., PRL 131, 083801 (2023) | Prior first-order observation | p. 1 | matches | none found | low |

Background references (low priority): [1]–[14], [17]–[29], [31]–[51], [53], [54], [56], [60], [62]–[65], [67]–[74]. Records for [1], [2], [36]–[38], [40]–[42], [49]–[51], [60], [67] were checked and match; the others were not checked (no identifier in the paper, and no lookup done). None is known to carry a notice or a mismatch. Only [60] and [61] are by authors of this paper, and priority does not depend on that.

Incomplete or placeholder citations in the text: [76] (the Supplemental Material) reads "[URL will be inserted by publisher]"; every SM section the paper cites sits behind it. All numbered citations in the text have list entries.

Relevant work not cited: none named. (A search for prior experiments on resistor-induced corner states in circuits was limited to [58], which is cited.)
