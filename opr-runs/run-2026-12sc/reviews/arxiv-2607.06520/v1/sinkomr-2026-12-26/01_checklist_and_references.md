# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: low-temperature magnetotransport for superconductivity; quantum oscillations; anomalous Hall measurement; a single-particle level model. Ad hoc items were written for the first three and the model. No core card was dropped.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, code and analysis detail available? | C-AVAILABILITY | whole paper |
| P-2 | Do Tc, critical fields, densities and Hall values carry uncertainties, criteria and calibration? | C-UNCERTAINTY | Figs. 1–4 |
| P-3 | Is there a control in which the effect is absent, and are alternatives tested by measurement? | C-CONTROLS | Figs. 2, 3 |
| P-4 | Are processing steps (AHE separation, FFT, background) described and raw data shown? | C-PROCESSING | Fig. 3 |
| P-5 | Is the evidence proportionate to the tier-3 claims (new state, quartet, four flavours)? | C-EVIDENCE | abstract |
| P-6 | Are text, captions and figures consistent? | C-CONSISTENCY | whole paper |
| P-7 | How many devices and sweeps stand behind each result? | C-STATISTICS | whole paper |
| P-8 | Is superconductivity shown by zero resistance plus current and temperature dependence with a stated Tc criterion? | ad hoc (benchmark: Han et al., arXiv:2408.15233) | Figs. 1, 2 |
| P-9 | Is time-reversal breaking shown in the superconductor itself (hysteresis) for every state called chiral? | ad hoc (benchmark: Han et al., arXiv:2408.15233) | Figs. 1e,f, 2 |
| P-10 | Do quantum-oscillation data used for a parent state cover the n, D region of the superconductor, with frequency normalized to density? | ad hoc (benchmark: Zhou et al., arXiv:2104.00653) | Fig. 3b,c |
| P-11 | Is the anomalous Hall signal separated from the ordinary one reproducibly, ideally with hysteresis or field antisymmetry? | ad hoc (benchmark: Nagaosa et al., arXiv:0904.4154) | Fig. 3e |
| P-12 | Are the level model's parameters consistent with independent values of the spin-orbit gap and orbital moment? | ad hoc (benchmark: Sichau et al., arXiv:1709.05705; Banszerus et al., arXiv:2103.04825) | Fig. 4a,b |

## Part B: Reference triage

Record checks were run with `verify_citations.py` on 36 references with a DOI or arXiv identifier added by the reviewer (the paper prints identifiers for few). 31 matched; refs 5, 7, 41, 53, 55 differ only in year between the arXiv record and the printed venue year. Ref 16 carries a publisher correction (doi:10.1038/s41586-021-04181-z) and ref 18 one (doi:10.1038/s41565-024-01604-6); neither is leaned on for a number.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 4 Han et al. | comparison (CSC, critical field); basis of the CSC notion | abstract, pp. 3–7 | matches | high |
| 39 Dutta et al. | number (moment per carrier); comparison (domains) | pp. 12, 15 | matches | high |
| 40 Sheekey et al. | number (moment per carrier); comparison | pp. 12, 15 | matches | high |
| 38 Sichau et al. | theoretical basis (small SOC) | p. 11 | matches | high |
| 35 Banszerus et al. | theoretical basis (small SOC) | p. 11 | matches | high |
| 5–8 | theoretical basis (chiral p±ip from quarter metal) | pp. 2, 14 | 5, 7: year differs | medium |
| 19 Han et al. | support for "theory ... enhanced density of states" | p. 5 | matches | medium |
| 53 Phong et al. | support for domain-wall proposals | pp. 13–15 | year differs | medium |
| 55 Wang et al. | support for braiding and quantum computing | p. 15 | year differs | medium |
| 10, 11, 54 | theoretical basis (Majorana, domain walls) | abstract, pp. 14–15 | 10, 11, 54 match | medium |

Background, low priority: 1–3, 9, 12–18, 20–34, 36, 37, 41–52. Refs 23–28, 30, 32, 42–52 were not record-checked. No record that was checked failed to be found.

Incomplete citations: none; no placeholders seen.

Relevant work not cited:
- Seo et al., "Family of Unconventional Superconductivities in Crystalline Graphene", arXiv:2509.03295: reports a superconductor in pentalayer rhombohedral graphene boosted by a small out-of-plane field.
- Deng et al., "Magnetic-field-induced superconductivity in hexalayer rhombohedral graphene", arXiv:2603.13498: in-plane-field-induced superconductivity in the same material.

Neither reports the out-of-plane-field-induced, quarter-metal-descended state claimed here.
