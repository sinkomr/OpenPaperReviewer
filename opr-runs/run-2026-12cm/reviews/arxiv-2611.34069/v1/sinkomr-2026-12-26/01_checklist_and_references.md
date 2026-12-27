# Checklist and reference triage

## Part A: Checklist

Core cards used: all seven. Core-card item dropped: C-CONSISTENCY 4 as a duplicate-panel test (no two panels present separate measurements that look alike; folded into P-9). Protection against expectation (randomisation, blinding) is kept only as selection of operating point (P-4).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data and code available? | C-AVAILABILITY | p. 8 |
| P-2 | Does each headline number carry a combined uncertainty with its components and evaluation method? | C-UNCERTAINTY | p. 3, Fig. 3 |
| P-3 | Are the bridge, standard resistor and their calibrations described? | C-UNCERTAINTY | p. 2-3, Fig. 2 |
| P-4 | Are operating-point selection, data exclusion and stopping rules disclosed? | C-STATISTICS | p. 3-4 |
| P-5 | Is there a control or null in which quantization should fail, and are alternatives tested? | C-CONTROLS | Fig. 3 |
| P-6 | Are unit of replication (devices, contact pairs, cooldowns) and independent evidence stated? | C-STATISTICS, C-EVIDENCE | p. 2-5 |
| P-7 | Is the scatter across conditions consistent with the quoted error bars? | C-STATISTICS | Fig. 3d |
| P-8 | Is each processing step (current reversal, averaging, filtering) described and raw data shown? | C-PROCESSING | p. 2, Fig. 2 |
| P-9 | Do abstract, text, figures and captions give the same values, and do numbers recompute? | C-CONSISTENCY | whole paper |
| P-10 | Is the strength of evidence in proportion to a tier-3 claim, and are conclusions stated no more strongly than results? | C-EVIDENCE | abstract, p. 6 |
| P-11 | Is Rxx measured at the operating point and temperature, on both sides, and is any finite value corrected through the Hall-longitudinal coupling factor s? | ad hoc (QHR metrology), benchmark [B1], [B2] | p. 2, Figs. 1, 3 |
| P-12 | Are contact resistances measured under operating conditions and below about 10 Ω? | ad hoc (QHR metrology), benchmark [B1], [B2] | p. 2 |
| P-13 | Is RH independent of current, field/gate position and contact pair? | ad hoc (QHR metrology), benchmark [B1], [B2] | Figs. 1, 3 |
| P-14 | Is leakage resistance or current bounded at the level the target uncertainty needs? | ad hoc (QHR metrology), benchmark [B2] | Fig. 3b,c |
| P-15 | For DCC readings, is the Type A uncertainty evaluated with autocorrelation accounted for? | ad hoc (DCC bridge), benchmark [B1] | Figs. 2c,d, 3 |

Techniques: (i) precision QHR measurement with a DCC bridge (items P-11 to P-15); (ii) dual-gate magnetotransport of graphene/CrOCl (covered by P-11, P-13).

Benchmarks: [B1] Companion guide to the revised technical guidelines for reliable dc measurements of the QHR for graphene-based devices, Metrologia 63, 039001 (2026), doi:10.1088/1681-7575/ae6c09 (read at PMC13417957). [B2] F. Delahaye and B. Jeckelmann, revised technical guidelines, Metrologia 40, 217 (2003), doi:10.1088/0026-1394/40/5/302 (read as the BIPM working draft of 17 July 2002; published version not opened).

## Part B: Reference triage

The paper's list gives no DOIs or arXiv identifiers; identifiers were supplied from the records and checked with `verify_citations.py`. No correction or retraction notice was reported for any record found.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| 22 Wang 2022 | main support: CrOCl coupling, enhanced vF, m* | p. 3, 4 | matches | high |
| 25 Lu 2023 | support: numerical simulation of vF | p. 4 | matches (published DOI ends -8; arXiv:2206.05659) | high |
| 34 Poirier 2019 | theoretical basis: gap of 100 kBT | p. 4 | matches | high |
| 31 Ribeiro-Palau 2015 | comparison: SiC graphene benchmark | p. 2 | matches | medium |
| 29 Tzalenchuk 2010 | SiC graphene accuracy | p. 2 | matches | medium |
| 30 Lafont 2015 | SiC graphene accuracy | p. 2 | matches | medium |
| 32 Couëdo 2026 | SiC graphene accuracy | p. 2 | not checked (no identifier given) | low |
| 9 Patel 2024 | QAHE comparison | p. 2 | matches | medium |
| 8, 10, 11 | QAHE background | p. 2 | match | low |
| 18 Delahaye 2003 | cited as an example of systems manifesting QHE | p. 2 | matches | medium (used as benchmark) |
| 33 Companion guide 2026 | SiC graphene in QHR applications | p. 2 | mismatch: authors printed as "for Electricity, C. C. et al.", pages "10–1088" for article 039001 | low |

Background, low priority: 1-7, 12-17, 19-21, 23, 24, 26-28. Record notes: 12 repeats 1; 2 flagged by the script only for the particle "v." in the first author; 3 has a garbled author field ("& G, E."); 3, 6, 12, 21, 24, 26-28 not checked.

Placeholder citations: none. Uncited work a reader would expect: the paper does cite the QHR guidelines (18, 33) but does not apply their tests; no further uncited source is raised.
