# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards: all seven in `references/checklists/INDEX.md` apply. C-PROCESSING applies in a limited way (the plotted resistances are converted from measured voltages and currents and normalised to h/e², and nothing says how), so its items are kept. No core item was dropped.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, with where and in what form? | C-AVAILABILITY 1 | Whole paper; no statement |
| P-2 | Is the analysis code available, or the analysis described precisely enough to repeat? | C-AVAILABILITY 2 | Eqs. S1-S15, Fig. 4 |
| P-3 | Does each reported quantity carry an uncertainty, with how it was obtained? | C-UNCERTAINTY 1 | 1.735 ± 0.001 (p. 7); Fig. 4 |
| P-4 | Are uncertainties carried through to derived quantities (contact resistance, normalisation)? | C-UNCERTAINTY 2 | p. 7; Fig. 4b scaling |
| P-5 | Is the calibration of each instrument described? | C-UNCERTAINTY 3 | Fig. 4; no Methods |
| P-6 | Is there a control in which the effect should be absent, and is it shown? | C-CONTROLS 1 | Hall-bar control (p. 7, Fig. 4b) |
| P-7 | Were steps taken against expectation (randomisation, blinding, pre-fixed analysis)? | C-CONTROLS 2 | Fig. 4 |
| P-8 | Is each ordinary alternative to the headline interpretation tested by measurement? | C-CONTROLS 3 | Contact resistance; "quantization" meaning |
| P-9 | Is each step from raw data to plotted value described? | C-PROCESSING 1 | Fig. 4, Fig. S1 |
| P-10 | Are unprocessed data shown or available for the headline results? | C-PROCESSING 2 | ν = 1 value; Fig. 4 |
| P-11 | Do the features survive reasonable changes in processing? | C-PROCESSING 3 | Plateau level, Fig. 4a |
| P-12 | Is the evidence for each tier-3 claim strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | H1, H7 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | H4-H7 |
| P-14 | Does each conclusion correspond to a specific result, no stronger than it? | C-EVIDENCE 3 | Abstract; pp. 8-9 |
| P-15 | Does any value lie beyond an established limit, and is it accounted for? | C-EVIDENCE 4 | 1.735 vs. √3; plateau levels |
| P-16 | Are the same samples and values given everywhere, and do all samples carrying data appear in every list? | C-CONSISTENCY 1 | Abstract, p. 7, Fig. 4, Fig. S1 |
| P-17 | Can the quoted statistics and derived numbers be recomputed from the inputs? | C-CONSISTENCY 2 | Eqs. S6, S11-S15, Table S1 |
| P-18 | Does each figure show what the text says, with axes and units that allow checking? | C-CONSISTENCY 3 | Fig. 4a, 4b, S1 |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 4a (three temperatures), Fig. 4b |
| P-20 | Is the number of independent samples stated, with what counts as one? | C-STATISTICS 1 | One device, one control |
| P-21 | Are conclusions based on effect sizes with uncertainties, not thresholds? | C-STATISTICS 2 | "consistent with", "deviate beyond uncertainty" |
| P-22 | Are analysis choices (data shown, exclusions, which traces) disclosed? | C-STATISTICS 3 | Fig. 4 |
| P-23 | Is the scatter what the measurement should give? | C-STATISTICS 4 | Fig. 4a plateau, Fig. 4b |
| P-24 | Is the electrical measurement configuration (two- or four-terminal, which contacts) and the treatment of contact and wiring resistance described, as in quantum Hall resistance networks? | ad hoc | pp. 6-7; Fig. 4 |
| P-25 | Is it shown that bars of quantum Hall gas between ohmic contacts act as the two-terminal resistors of the assumed network (R0 = h/(νe²)) and that the pattern realises the designed resistor values? | ad hoc | Fig. 3a, Fig. 4b inset; Eq. 2 |
| P-26 | Is the accuracy of the measurement system at the claimed ±0.001 level shown by the Hall-bar control on the same sample and conditions? | ad hoc | p. 7; Fig. 4b |
| P-27 | Is the claim that a number is "irrational" tested against the resolution of the measurement, given that every finite network of quantum Hall resistors gives a rational value? | ad hoc | Abstract; pp. 8-9 |

Techniques the paper uses: lattice Green's function calculation of network resistance (Eq. 1; reference 20); quantum Hall resistance measurement in a multi-terminal 2DEG device at low temperature (Fig. 4). Ad hoc items were written for both. P-24, P-25 and P-26 take as benchmark the multi-terminal quantum Hall network literature (Callegaro and Ortolano, arXiv:1310.5583, opened in this run, which shows QHE-element networks with rational values and describes rejection of contact resistance by multiple connections; C-001 in the citations table). P-27 is a matter of logic; no benchmark needed. P-25 additionally leans on reference 10 (Büttiker et al. 1985), for which only the bibliographic record was checked, so its benchmark for that point is an unverified judgement.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 20 Cserti, Széchenyi, Dávid, J. Phys. A 44, 215201 (2011) | Theoretical basis of the Fourier/Green's function method (Eq. 1) | p. 3 (Fourier modes) | matches (Crossref; arXiv:1102.4537) | none found | high |
| 21 Yan et al., Nat. Commun. 14, 1758 (2023) | Source for "density-mismatch junctions" as artificial contacts (outlook) | p. 9 | matches (Crossref DOI lookup; full text also read as arXiv:2207.06701) | none found | medium |
| 9, 10 Landauer 1957; Büttiker et al. 1985 | Basis of the treatment of ballistic or quantum Hall links as circuit elements and of Eq. 2 | pp. 2-3 | matches (both) | none found | medium |
| 1, 4 Klitzing et al. 1980; Tsui et al. 1982 | Source of the quantized IQH and FQH resistances used as building blocks | pp. 1, 3 | matches | none found | low (textbook) |
| 17 Chen et al., Natl. Sci. Rev. 13, nwag079 (2026) | Composite-fermion background | p. 2 | not checked (no identifier) | not checked | low |

Background references, low priority, record check:
- 2, 3, 5, 6, 11, 12, 13, 15, 18, 19: all matches (Crossref), no notices found.
- 7 (Lin, Du, Xie, Natl. Sci. Rev. 2014), 8 (Jiang and Wan, AAPPS Bull. 2019), 14 and 16 (books), 17: not checked, no identifier given in the paper.

Incomplete or placeholder citations: none. All of references 1-21 are cited in the text and appear in the list.

Relevant work the paper does not cite, with specific source and reason:
- L. Callegaro and M. Ortolano, "Bridge connection of quantum Hall elementary devices", arXiv:1310.5583 (2013). A reader would expect networks of quantum Hall elements, with rational resistance values such as 13/11 and with rejection of contact resistance, to be discussed, since the paper's central device is such a network and its main explanation for the deviation is contact resistance. Opened in this run.
- J. Cserti, "Application of the lattice Green's function for calculating the resistance of an infinite network of resistors", Am. J. Phys. 68, 896 (2000), arXiv:cond-mat/9909120 (posted 1999). The paper's Fig. 1 statement that square-lattice resistances are of the form (a + b/π)R0, and the value 2R0/π used in Eq. S6, are results of this work and its predecessors; the paper cites only the 2011 follow-up. Opened in this run.
