# Checklist and reference triage

## Part A: Checklist
Techniques: FeFET transfer/output characteristics, P-V hysteresis, pulsed programming/retention/endurance, XPS/Raman. Ad hoc items written for the first three (XPS/Raman only support sample description).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline values carry uncertainties and calibration? | C-UNCERTAINTY | Figs 5-7 |
| P-3 | Is there a non-ferroelectric control (dielectric-only gate, unwoken or unannealed reference under equal protocol)? | C-CONTROLS | Figs 2, 4 |
| P-4 | Is each alternative (trapping, drain-bias effects, contact switching, leakage) tested by measurement? | C-CONTROLS | p11-15 |
| P-5 | Are extraction procedures (MW, ON/OFF, SS, conductivity) described? | C-PROCESSING | Figs 5, 6 |
| P-6 | Is tier-3 evidence strong enough; conclusions no stronger than results? | C-EVIDENCE | abstract, conclusion |
| P-7 | Do values exceed established limits without comment? | C-EVIDENCE | MW, Fig. 6f |
| P-8 | Do values agree between text, captions, figures and table? | C-CONSISTENCY | whole paper |
| P-9 | Is the unit of replication stated, and are exclusion/selection rules given? | C-STATISTICS | Figs 6, 7 |
| P-10 | Is the memory window compared with 2·Ec·t and measured at stated sweep rate and drain bias? | ad hoc (Toprasertpong et al. [C-001]) | Figs 1, 4-6 |
| P-11 | Is the window's independence of drain bias shown? | ad hoc (unverified judgement) | Fig. 4 |
| P-12 | Is the counterclockwise/clockwise sense consistent with ferroelectric rather than trap switching, with rate dependence shown? | ad hoc (Yap et al. [C-006] report both senses) | Figs 4, S4 |
| P-13 | Are retention, endurance (with window after cycling) and multilevel margins shown over relevant time, devices and cycles? | ad hoc (unverified judgement) | Fig. 7 |
| P-14 | Is pulse timing verified at the device? | ad hoc (unverified judgement) | Fig. 7f |

No core card dropped.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 16 | benchmark for MW and Table 1 | p5, p22 | matches | none seen | high |
| 58 | benchmark; intro statement | p5, p22 | matches | none seen | high |
| 59 | support for p-type origin | p7 | matches | none seen | high |
| 60 | support for p-type origin | p7, p15 | matches (online 2021, issue 2022) | none seen | high |
| 61 | support for p-type origin | p7 | matches | none seen | medium |
| 91 | basis of XRD statement | p24 | matches | none seen | medium |
| 87 | fatigue mechanism | p20 | matches | none seen | medium |
| 15 | benchmark | p5, p18, p22 | matches | none seen | medium |
| 88, 89 | Table 1 | p22 | matches | none seen | low |

All other references (1-14, 17-57, 62-86, 90, IDs not given in the paper): background or table entries, low priority, not checked (no DOI or arXiv identifier given).

Incomplete citations: ref 39 ("2015 IEEE International ; IEEE, Geneva, 2015", no title or venue); ref 43 (no volume or article number).

Relevant work not cited: K. Toprasertpong, M. Takenaka, S. Takagi, "Memory window in ferroelectric field-effect transistors: analytical approach", arXiv:2211.01584 [C-001], which gives the ferroelectric-only bound on the memory window that the headline value should be compared with.
