# Checklist and reference triage

## Part A: Checklist

Techniques: high-pressure diamond-anvil-cell work; low-temperature polarization-resolved electronic Raman; spectral fitting; spectral-weight analysis for a transition temperature. Ad hoc items written for the first three.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Is each result's number of samples and runs stated? | C-STATISTICS | p. 2 |
| P-2 | Are trends judged by size and uncertainty, with a test against a constant? | C-STATISTICS | Figs. 1, 3 |
| P-3 | Does scatter match the quoted error bars? | C-STATISTICS | Figs. 1, 3 |
| P-4 | Are uncertainties defined and carried into the ratio? | C-UNCERTAINTY | Figs. 1, 3 |
| P-5 | Is each calibration (pressure, temperature) described? | C-UNCERTAINTY | p. 2 |
| P-6 | Are values the same across text and figures, and can derived numbers be recomputed? | C-CONSISTENCY | Figs. 1–3 |
| P-7 | Do figures show what the text says? | C-CONSISTENCY | Fig. 2 |
| P-8 | Are processing steps described and robust? | C-PROCESSING | fits, TSDW |
| P-9 | Are alternative assignments tested by measurement? | C-CONTROLS | peak assignment, linewidth |
| P-10 | Do conclusions match results in strength? | C-EVIDENCE | abstract, discussion |
| P-11 | Is there a second, independent line of evidence? | C-EVIDENCE | TSDW, Δ |
| P-12 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-13 | Is pressure non-hydrostaticity of the medium quantified, especially for linewidths? Benchmark: Tateiwa and Haga, arXiv:1001.0454 [C-007] | ad hoc | p. 2, Fig. 3c |
| P-14 | Is a two-magnon origin discriminated from a pair-breaking/interband gap feature (polarization, temperature)? Benchmark: Devereaux and Hackl, arXiv:cond-mat/0607554 [C-011] | ad hoc | Fig. 2 |
| P-15 | Are results compared with independent high-pressure probes of the same quantity? Benchmarks: Khasanov et al. [C-001], Meng et al. [C-003] | ad hoc | p. 1, 4–5 |

Dropped: the blinding/randomization part of C-CONTROLS (not applicable to a pressure series); image-duplication item of C-CONSISTENCY (no images).

## Part B: Reference triage

Record checks by `verify_citations.py`. Mismatches it reported were year differences or truncated reference strings on records that otherwise match, except [43].

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [13] He et al. | basis of assignment and fit method; B2g | p. 1–3 | no identifier in list; found as arXiv:2602.07998 | none seen | high |
| [19] Zhao et al. (NMR) | TSDW under pressure | p. 1–2, Fig. 1 | matches | none | high |
| [20] Khasanov et al. (µSR) | TSDW under pressure | p. 1–2, Fig. 1 | matches | none | high |
| [21] Shi et al. | TSDW to 13 GPa in La5Ni3O11 | p. 1 | matches | none | medium |
| [23] Meng et al. | cited among phase-boundary studies | p. 1 | matches | none | high (bears on headline) |
| [34] Gim et al. | alternative two-magnon assignment | p. 1–3 | matches | none | high |
| [49], [50] | theory: fluctuations under pressure | p. 5 | match | none | medium |
| [9], [18], [27], [37]–[40], [41] | theoretical basis and linewidth argument | p. 4 | [9], [27], [37], [39], [41] match; [18], [38] not checked | none | medium |
| [4], [5], [22] | Tc data | Fig. 1 | match | none | medium |

Background, low priority: all other references. Flags: [43] the DOI first tried did not resolve, the correct record (doi:10.1126/science.1150124) matches the reference; [10], [14], [46] carry published corrections (background uses); [13], [15], [18], [26], [33], [36], [38] have no identifier in the list and only [13] was looked up further.

Incomplete citations: [36] is a note pointing to Supplemental Material that is not available.

Relevant uncited work: none named. (The paper cites [23] but does not discuss its result.)
