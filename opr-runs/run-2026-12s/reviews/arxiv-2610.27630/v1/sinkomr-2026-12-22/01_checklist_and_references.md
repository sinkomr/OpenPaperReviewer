# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: time-resolved XAS at the Fe L3 edge; time-resolved RIXS; optical pumping. Ad hoc items (P-11 to P-15) were written for these, with benchmarks from two pump-probe RIXS studies that the paper itself cites: Merzoni et al. (arXiv:2504.16653) [C-002] and Paris et al., npj Quantum Mater. 6, 51 (2021) [C-003]. The benchmarks are examples of practice, not a formal standard.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Is the evidence for each headline observation shown, with signal above scatter? | core: evidence | Figs. 1–3 |
| P-2 | Do numbers agree between abstract, text, captions and figures? | core: consistency | all |
| P-3 | Are uncertainties given, and do they describe counting noise? | core: uncertainty | Figs. 1, 3 |
| P-4 | Is significance judged and replication stated? | core: statistics | Figs. 1–3 |
| P-5 | Are processing steps (subtraction, windows, fits, normalization) described and robust? | core: processing | Figs. 1–3 |
| P-6 | Are ordinary explanations excluded by controls? | core: controls | interpretation |
| P-7 | Are data, code and supplementary material available? | core: availability | whole paper |
| P-11 | Is the pump energy density or temperature rise estimated, and thermal effects separated from electronic ones? | ad hoc: [C-002], [C-003] | pumped data |
| P-12 | Is a fluence dependence shown? | ad hoc: [C-002], [C-003] | pumped data |
| P-13 | Is recovery between pulses shown (negative delay vs. unpumped), with time resolution stated? | ad hoc: [C-002] | delay scans |
| P-14 | Is a RIXS intensity change separated from a change of XAS cross-section and self-absorption at the incident energy? | ad hoc: unverified judgement | Figs. 2, 3 |
| P-15 | Are static spectra and temperature dependence compared with the transient ones? | ad hoc: [C-003] | interpretation |

No core card was dropped.

## Part B: Reference triage

Records were checked with `verify_citations.py` (DOI or arXiv identifier; identifiers found by bibliographic search).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [17] Xu et al., arXiv:2605.30293 | basis for molecular-orbital assignment; fit guide; temperature and doping behaviour | pp. 1–4 | matches | none found | high |
| [27] Merzoni et al., arXiv:2504.16653 | sole support for "optical excitations typically weaken orbital excitations" | pp. 4–5 | matches | none found | high |
| [29] Paris et al. | comparison: pump suppression of ZRS in CuGeO3 | p. 4 | matches | none found | medium |
| [25] Homes et al. | pump photon energy near optical-conductivity peak | p. 2 | matches (arXiv version 1808.04786) | none found | medium |
| [30] Jost et al. | energy gain from collective excitations | p. 5 | arXiv:2511.22054 found; the journal volume and page given were not confirmed | none found | medium |
| [26] | Supplemental Materials placeholder | p. 4 | placeholder, no content | — | high (missing) |

Background, low priority (records match unless noted): [1] not checked (no identifier found), [2], [3], [4], [6], [7], [8], [9], [10], [11], [12], [13], [14], [15], [16], [18], [19], [20], [21], [22], [23], [24], [28], [31], [32], [33], [34], [35], [36]. [5]: the DOI 10.1038/s42254-020-0210-8 record gives volume 2, not 42 as printed, and carries a publisher correction (10.1038/s42254-020-0234-0); only background statements lean on it.

Incomplete citations: [26] ("link to be inserted by publisher").

Relevant work not cited: none named.
