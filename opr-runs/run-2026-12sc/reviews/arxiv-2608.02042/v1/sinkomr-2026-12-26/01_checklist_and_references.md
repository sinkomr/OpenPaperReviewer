# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: MBE growth and CaH2 reduction; θ–2θ XRD; membrane transfer; four-probe resistance in a diamond anvil cell (DAC) with silicone oil; diamond-Raman pressure; magnetotransport and Hc2. Ad hoc items are written for the DAC transport, pressure determination and Hc2.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and is the analysis described well enough to redo? | C-AVAILABILITY | whole paper |
| P-2 | Do pressure, onset Tc, midpoint and Hc2 carry uncertainties, and is the pressure calibration described? | C-UNCERTAINTY | Figs. 3–5, Methods |
| P-3 | Is there a test under which a non-superconducting cause of the resistance drop would behave differently, at every pressure where superconductivity is claimed? | C-CONTROLS | Figs. 2, 4 |
| P-4 | Are the Tc criteria defined well enough to repeat, and do the features survive the choice of criterion? | C-PROCESSING | pp. 4–6, Fig. 5 |
| P-5 | Do the tier-3 claims have evidence that excludes ordinary explanations, and do the conclusions match the results? | C-EVIDENCE | abstract, pp. 4–7 |
| P-6 | Do compositions, values and labels agree between text, figures, captions and cited works? | C-CONSISTENCY | whole paper |
| P-7 | How many independent samples carry each result, and does their scatter allow it? | C-STATISTICS | Figs. 3–5 |
| P-8 | Is zero resistance reached, and a field response shown, where superconductivity is asserted? (benchmark: transport and Meissner evidence in C-009; zero resistance tracked in C-001) | ad hoc: DAC transport | Fig. 2e–f |
| P-9 | Are the pressure medium, pressure gradient and measurement position stated, and their effect on transition width considered? (benchmark: C-001) | ad hoc: pressure determination | Methods |
| P-10 | Is the Hc2 criterion stated, and are Hc2 changes compared on a stated temperature scale? (benchmark: C-001) | ad hoc: Hc2 | Fig. 4 |

No core card was dropped. The checklist's own card benchmarks were not opened and no finding rests on them. There are no user concerns.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on the 62 references that have a DOI or arXiv identifier: all 62 matched. Ref. 48 carries a published correction (doi:10.1038/s41586-026-10335-8); it is background here and no claim rests on it. Ref. 11 has no identifier and was not checked. Ref. 63's record title on arXiv differs from the title as cited (same first author and year).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 2 | comparison and benchmark for the headline rise, the Nd–La comparison, Figs. 4b and 5 | throughout | matches | high |
| 1 | source of the original Tc value | p. 2 | matches | medium |
| 3–16 | support for the novelty statement and Fig. 5 data | abstract, pp. 13–14 | 3–10, 12–16 match; 11 not checked | high (8, 12, 16 opened); others medium |
| 60–62 | pressure response of other nickelate films | pp. 2, 7 | match | medium |
| 63 | PLCCO suppression pressure | p. 7 | matches (title differs) | medium |

Background, low priority (records match): refs 17–59.

Incomplete citations: the Fig. 5 caption gives no reference for the PLCCO data (the text cites Ref. 63).

Relevant work not cited: none that a finding rests on. The journal version of Ref. 2 (Nature, published 2026-12-09, after this preprint) exists [C-003].
