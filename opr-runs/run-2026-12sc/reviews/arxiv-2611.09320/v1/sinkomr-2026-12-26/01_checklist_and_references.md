# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply; blinding/randomization, C-CONTROLS 2, is dropped as not applicable to these measurements).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available or described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties, carried through? | C-UNCERTAINTY | xc, Hc1, Hc2, Tc |
| P-3 | Are instruments and calibrations described? | C-UNCERTAINTY | EPMA, SQUID, resistance |
| P-4 | Is there a comparison in which the effect should be absent (end member)? | C-CONTROLS | composition series |
| P-5 | Is each ordinary alternative tested for headline interpretations? | C-CONTROLS | upturn, QCP, dome |
| P-6 | Is each processing step described, raw data shown, and robust to fit choices? | C-PROCESSING | Hc1, Hc2, demag |
| P-7 | Is evidence proportional to the claim, with independent lines? | C-EVIDENCE | dome, unified diagram |
| P-8 | Do abstract and conclusion match results? | C-EVIDENCE | abstract, Sec. 4 |
| P-9 | Do values beyond limits (shielding > 100%, Pauli) get accounted for? | C-EVIDENCE | Figs. 3, 8 |
| P-10 | Same samples and values everywhere, including cited work? | C-CONSISTENCY | xc, Tc, percentages |
| P-11 | Can derived numbers be recomputed? | C-CONSISTENCY | Nb, Br fraction, ξ, HP |
| P-12 | Do figures show what the text says? | C-CONSISTENCY | Figs. 6-10 |
| P-13 | Do separate panels show different data? | C-CONSISTENCY | Figs. 3-7 |
| P-14 | Is the number of independent crystals stated and adequate? | C-STATISTICS | all trends |
| P-15 | Does scatter fit the measurement, and are analysis choices disclosed? | C-STATISTICS | Figs. 5, 6, 8 |
| P-16 | Is the demagnetizing factor computed for the actual shape and field direction? Benchmark: Aharoni, J. Appl. Phys. 83, 3432 (1998) | ad hoc (magnetometry) | Sec. 2.2 |
| P-17 | Is Hc1 from √ΔM obtained with a stated, uniform window, and checked against surface/edge barriers? Benchmark: Naito et al., Phys. Rev. B 41, 4823 (1990) | ad hoc (Hc1) | Figs. 4-6 |
| P-18 | Does the composition analysis close (measured totals match stoichiometry)? Unverified judgement: standard microanalysis practice | ad hoc (EPMA) | Tables 1-5 |

Ad hoc items were written for SQUID magnetometry, Hc1 extraction and EPMA. Magnetoresistance is covered by P-6 and P-12.

## Part B: Reference triage

Records were looked up with verify_citations.py (Crossref). Two identifiers first tried by the reviewer for [1] and [16] were wrong and were replaced; see the citations table. No correction or retraction notice was returned for any record. Citation-form errors in the list: [1] prints "H. More" (record: H. Mori); [3], [4], [10] and [15] print DOI suffixes as page numbers.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [18] | resistivity data, compositions, basis of P-T diagram | Secs. 1-4 | matches | high |
| [14] | QCP, low-pressure data | Secs. 1, 3.3, 4 | matches | high |
| [13] | physical-pressure data | Secs. 1, 3.3, 4 | matches | high |
| [30] | Hc2 at x=0.63 | Sec. 3.2, Fig. 9 | matches | high |
| [27] | λ-STF data and correspondence | Sec. 3.3, Fig. 10 | matches | high |
| [15] | Tc(x), upturn history, Fig. 10 | Secs. 1, 3.2, 3.3 | matches | high |
| [20], [19] | xc(rf), EDX | Sec. 3.1 | not checked (submitted/accepted) | high, unavailable |
| [28] | Hc2 at x=0 | Sec. 3.2 | matches | medium |
| [23] | two-fluid method | Sec. 3.2 | matches | medium |
| [22], [25], [26], [32] | SDW / AF fluctuations | Secs. 3.2, 3.3 | matches | medium |
| [9] | κ-(ET)2X chemical pressure | Sec. 3.3 | matches | medium |
| [16], [17] | λ-ET / λ-STF mapping | Sec. 3.3 | [16] matches (DOI 10.1016/S0921-4534(01)00176-9) | medium |
| [24], [31] | charge fluctuations; FFLO | Secs. 3.2, 3.3 | matches | low |

Background, low priority: [1]-[8], [10]-[12], [21], [29] (records of [2]-[4], [10]-[12] match; [1] matches as H. Mori, DOI 10.1021/ja010567v; [5]-[8], [21], [29] not checked).

Incomplete citations: [19] "accepted", [20] "submitted". The x=0 values plotted in Fig. 9 (Hc1) have no citation.

Relevant work not cited: none that can be named beyond the above.
