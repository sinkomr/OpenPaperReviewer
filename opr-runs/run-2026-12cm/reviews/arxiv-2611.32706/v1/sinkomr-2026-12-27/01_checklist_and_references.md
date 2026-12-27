# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that carry the headline: LEED, P 2p XPS (static and temperature ramp), RT-STM, ARPES, DFT slab calculation. Ad hoc items were written for all five. Benchmarks that could not be opened are marked "unverified judgement".

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data for the main results deposited? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis (fits, PED simulation, DFT inputs) reproducible? | C-AVAILABILITY | Methods |
| P-3 | Do measured quantities carry uncertainties? | C-UNCERTAINTY | Figs. 1–3 |
| P-4 | Are calibrations (LEED scale, E_F, STM scale) described? | C-UNCERTAINTY | Methods |
| P-5 | Is there a comparison where the effect should be absent? | C-CONTROLS | whole paper |
| P-6 | Are alternative structural models tested? | C-CONTROLS | Fig. 1b |
| P-7 | Are processing steps (backgrounds, fits, image processing) described? | C-PROCESSING | Figs. 1–3 |
| P-8 | Are exceptional claims backed by stronger evidence than routine ones? | C-EVIDENCE | abstract |
| P-9 | Does more than one independent method support each headline? | C-EVIDENCE | whole paper |
| P-10 | Do abstract and conclusions stay within the results? | C-EVIDENCE | abstract, conclusions |
| P-11 | Are values, labels and samples consistent everywhere? | C-CONSISTENCY | whole paper |
| P-12 | Do quoted derived numbers recompute from their inputs? | C-CONSISTENCY | pp. 5–12 |
| P-13 | Is the number of independent preparations stated? | C-STATISTICS | Methods |
| P-14 | LEED: does the stated matrix and period follow from the pattern with a calibrated scale, and does the moiré agree with it? | ad hoc: LEED; Hermann 2012 [C-007], abstract | Fig. 1a, d |
| P-15 | XPS: are line-shape parameters given and coverage quantified against a reference? | ad hoc: XPS; Major et al. 2020 [C-008], unverified judgement | Fig. 2 |
| P-16 | STM: are lattice and moiré measurements drift-corrected, with line profiles? | ad hoc: STM; unverified judgement | Fig. 1d |
| P-17 | ARPES: are selection-rule assignments made in a valid geometry, and Fermi crossings shown by EDCs/MDCs? | ad hoc: ARPES; Damascelli et al. 2003 [C-001] | Fig. 3 |
| P-18 | DFT: is a large-supercell band structure unfolded or layer-projected before comparison with ARPES? | ad hoc: DFT; Popescu and Zunger 2012 [C-009], abstract | Fig. 3c |

Dropped: none of the core cards. The scatter and duplicate-data questions of C-CONSISTENCY and C-STATISTICS are folded into P-11 and P-13.

## Part B: Reference triage

All 19 references were checked in one run of `verify_citations.py` by DOI: all 19 records match; no notice was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [5] | prior work by overlapping authors; Cu(513) square P phase | Introduction | matches | medium |
| [6], [7] | analogue: square reconstructions on Ni(111); mechanism | Introduction | matches | medium |
| [9] | analogue on Cu(111); "pseudosquare" contrast | Introduction, p. 4 | matches | low |
| [15] | Ir–P bonding and Ir squares in REIr2P2 (plausibility of the model) | Introduction | matches ([15] is printed as J. Chem. Soc. Dalton Trans.; the record says Dalton Transactions) | medium |

Background, low priority, records match: [1], [2], [3], [4], [8], [10], [11], [12], [13], [14], [16], [17], [18], [19].

No reference is the sole support of a headline claim; the headline rests on the paper's own data.

Placeholder citations: none. The Acknowledgments section is empty.

Relevant work not cited: bulk Ir2P, reported as a CaF2-type (antifluorite) phosphide (Wang et al., Sci. Rep. 6, 21787, 2016 [C-003]). Not opened in this run: the fetch was refused by a permission check, and by instruction the paper was not sought another way. The point is therefore unverified.
