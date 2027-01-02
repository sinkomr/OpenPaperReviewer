# 01 Checklist and reference triage

## Part A: Checklist

Core cards applied: consistency, evidence, controls, processing, statistics, uncertainty, availability. Dropped: C-CONTROLS 2 (randomization/blinding; not applicable to single-device transport), C-AVAILABILITY 2 (no analysis code of consequence).

Techniques: MBE heterostructure growth, magnetotransport with gating, current-pulse SOT switching. Ad hoc items are written for current-pulse SOT switching only.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Same samples and values everywhere? | C-CONSISTENCY 1 | p.4-10, SI |
| P-2 | Do derived numbers recompute? | C-CONSISTENCY 2 | p.4-7 |
| P-3 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 1-4 |
| P-4 | Do separate panels show different data? | C-CONSISTENCY 4 | Figs. 1-4, S1-S7 |
| P-5 | More than one line of evidence per headline claim? | C-EVIDENCE 2 | mechanism |
| P-6 | Conclusions no stronger than results? | C-EVIDENCE 3 | abstract, p.10-11 |
| P-7 | Values beyond established limits? | C-EVIDENCE 4 | Fig. 1 |
| P-8 | A control where the effect should be absent, shown absent? | C-CONTROLS 1 | SI Fig. S3 |
| P-9 | Alternatives tested by measurement? | C-CONTROLS 3 | mechanism |
| P-10 | Processing steps described; raw data available? | C-PROCESSING 1, 2 | Figs. 1-4 |
| P-11 | Number of devices and unit of replication stated? | C-STATISTICS 1 | all |
| P-12 | Effect sizes with uncertainty, scatter consistent? | C-STATISTICS 2, 4 | Fig. 4f-i |
| P-13 | All analysis and selection choices disclosed? | C-STATISTICS 3 | Fig. 3, 4 |
| P-14 | Uncertainties stated and carried through? | C-UNCERTAINTY 1-3 | all values |
| P-15 | Data available in a repository? | C-AVAILABILITY 1 | p.11 |
| P-16 | Is the switching symmetric as SOT requires (odd in current and in-plane field, none at zero field), with thermal effects assessed? | ad hoc; benchmark Manchon et al., Rev. Mod. Phys. 91, 035004 (2019) | Figs. 2, 3; SI 5 |
| P-17 | Are current density or torque efficiency reported before a switching is called efficient? | ad hoc; benchmark Yasuda et al., Phys. Rev. Lett. 119, 137204 (2017) | title, abstract |
| P-18 | Is the switched fraction defined against a stated, field-trained reference state? | ad hoc; benchmark Yuan et al., Nat. Mater. 23, 58 (2024) | p.6-7 |
| P-19 | Is the gate or asymmetry dependence of the torque measured with the gate value stated? | ad hoc; benchmark Fan et al., Nat. Nanotechnol. 11, 352 (2016) | Fig. 4 |

## Part B: Reference triage

Record check of the 44 references by DOI (verify_citations.py, DOIs taken from the published version's reference list): 43 match, 1 mismatch; no retraction or correction notice reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 6 (Yuan 2024) | prior demonstration; basis of the chirality-switching claim | p.3, 10 | matches | high |
| 36 (Zhao 2020) | basis for "trivial ferromagnetic insulator" layers | p.3, 5 | matches | medium |
| 42 (Chang 2016) | support for STO charging hysteresis | p.6 | matches | medium |
| 43 (Kou 2013) | support for gate-dependent ferromagnetism | p.9 | matches | medium |
| 44 (Yoshimi 2015) | source of the growth-order alternative | p.9 | matches | high |
| 35 (Chen 2010) | one of several supports for the STO charging effect | p.3 | matches | medium |

Reference 7 (mismatch): given and family names are swapped ("Evgeny, Y. T.; Oleg, N. M.; Patrick, R. L." for Tsymbal, Mryasov, LeClair). Background.

Background, low priority, records match: 1-5, 8-34 (27-29 are QAH growth and observation papers), 37-41.

Incomplete or placeholder citations: none found.

Relevant work not cited:
- Yasuda et al., PRL 119, 137204 (2017): pulse SOT switching in a Cr-doped TI bilayer on InP, without SrTiO3; bears on whether substrate charging is needed. (The published version adds this citation.)
- Fan et al., Nat. Nanotechnol. 11, 352 (2016): gate control of SOT in a Cr-doped TI; bears on the gate-tuning claim.
