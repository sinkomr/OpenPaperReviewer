# Phase 1: Checklist and reference triage

## Part A: Checklist

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data, and the supplementary items, available? | C-AVAILABILITY | p. 8 |
| P-2 | Is the analysis (Rietveld, Curie–Weiss, TC extraction) repeatable from the text? | C-AVAILABILITY | §2.2, §3.4 |
| P-3 | Are samples and values the same in text, tables and figures? | C-CONSISTENCY | throughout |
| P-4 | Do derived numbers recompute from the given inputs? | C-CONSISTENCY | Table 1, §3.4 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3, 7, 8, 9 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 6, 9 |
| P-7 | Is there a control in which the effect should be absent (x=1.05 magnetometry; blank)? | C-CONTROLS | Figs. 6, 9 |
| P-8 | Were steps taken against expectation-driven analysis? | C-CONTROLS | §2.2 |
| P-9 | Is each ordinary alternative tested by measurement? | C-CONTROLS | §3.4 |
| P-10 | Is the evidence for any tier-3 claim proportionate? | C-EVIDENCE | claims 7, 13 |
| P-11 | Is there more than one independent line for each headline claim? | C-EVIDENCE | §4 |
| P-12 | Does each conclusion match a result, no more strongly? | C-EVIDENCE | Abstract, §4 |
| P-13 | Are processing steps (derivatives, fits, background) described? | C-PROCESSING | Figs. 7–9 |
| P-14 | Are unprocessed data shown and features robust? | C-PROCESSING | Figs. S5, 9 |
| P-15 | Is the number of independent samples stated? | C-STATISTICS | §2 |
| P-16 | Are quantities given with uncertainties, carried through, and calibrated? | C-UNCERTAINTY | Table 1, Figs. 4, 7, 8 |
| P-17 | Are all phases checked by a Rietveld fit with reported residuals, including secondary phases? [C-006] | ad hoc: PXRD | Fig. 3 |
| P-18 | Is EDS quantification referenced to standards, so that a formula can be read from it? [C-007] | ad hoc: EDS | Table 1 |
| P-19 | Was the residual field of the superconducting magnet removed or measured before ZFC runs? [C-004] | ad hoc: SQUID magnetometry | Fig. 6 |
| P-20 | Do Curie–Weiss fits state range, χ0 and per-which-unit moments? [C-008] | ad hoc: SQUID magnetometry | Fig. 8 |
| P-21 | Are DTA temperatures given with uncertainty and thermograms? (unverified judgement: no benchmark source opened) | ad hoc: DTA | Fig. 5 |

Core cards: none dropped. Ad hoc items written for PXRD, EDS, SQUID magnetometry and DTA. Items on statistical thresholds are not applicable (no significance tests).

## Part B: Reference triage

Record checks were made with `verify_citations.py` on all references with an identifier; no notices were reported. The six year "mismatches" it first listed (5, 17, 20, 25, 57, 59) are long entries whose year fell outside the text submitted to the script.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| 22 Murakami | source of comparison values; antisite model of the magnetism; structure pattern | §1, §2.2, §3.4 | matches | high |
| 37 Sahoo | basis for the second transition | §3.4 | matches | high |
| 45 Lai | source of the 60 T number | §3.4 | matches | medium |
| 46 Zang | support for exchange bias | §3.4 | matches | medium |
| 26 Orujlu | 920 K invariant point of the end member | §3.3 | matches | medium |
| 41 Orujlu | GeSb2Te4 peritectic | §3.3 | matches | medium |
| 40 Johnston | MnTe–GeTe system | §3.3 | matches | low |
| 43, 44 | ferrimagnetism of MnSb2Te4 | §3.4 | matches | low |

Background (low), records match unless noted: 1–21, 23–25, 27, 30, 31, 33–36, 38, 39, 47–55, 57–59. Not checked (no DOI or arXiv id): 28, 29, 32, 42, 56.

**Incomplete citations:** none marked. Ref. 16's and others' entries are complete.

**Relevant work not cited:** a source on the trapped-field artefact in ZFC magnetization [C-004], because the paper's negative ZFC signal is the classic case in which it must be excluded.

**Reading list (Phase 4):** 22, 37, 45, 46, 26, 41.
