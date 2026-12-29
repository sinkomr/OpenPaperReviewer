# Checklist and reference triage

## Part A: Checklist
Core cards, all applied. Techniques: confocal particle tracking with two-particle correlation / conditional flow reconstruction; an fBM-forced Stokes model; Langevin dynamics. Ad hoc items written for all three. No core card was dropped; C-CONSISTENCY item 4 (duplicated panels) found nothing to compare beyond Fig. 1(b) main and inset.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Are uncertainties given and propagated (H, nu, exponent, field)? | C-UNCERTAINTY | Fig. 3, p. 5 |
| P-3 | Is there a control in which the effect should vanish? | C-CONTROLS | p. 5 |
| P-4 | Are ordinary alternatives tested by measurement? | C-CONTROLS | pp. 2-5 |
| P-5 | Are processing steps (rotation, binning, symmetrisation, differentiation) described and robust? | C-PROCESSING | pp. 7-8 |
| P-6 | Is the evidence proportionate for the tier-3 claims? | C-EVIDENCE | Abstract, Discussion |
| P-7 | Do the numbers agree across sections and can they be recomputed? | C-CONSISTENCY | whole paper |
| P-8 | Are sample size and replication stated? | C-STATISTICS | pp. 7-8 |
| P-9 | Are static and dynamic localization errors quantified and removed from the MSD? (benchmark: Savin and Doyle 2005, C-001) | ad hoc | p. 5, Fig. S5 |
| P-10 | Are two-particle correlations checked against the low-Reynolds pair prediction and its bound by single-particle motion? (benchmark: Crocker et al. 2000, C-002) | ad hoc | Fig. 1(b) |
| P-11 | Is memory shown with a time lag between source motion and response, beyond equal-window correlation? (unverified judgement) | ad hoc | Fig. 3(a) |
| P-12 | Does the model's prediction use independently fixed parameters and match absolute magnitudes? (unverified judgement) | ad hoc | Eqs. 6-7 |
| P-13 | Is the simulation control run with the stated density, and would a control with instantaneous hydrodynamic coupling separate memory from kinematics? (unverified judgement) | ad hoc | p. 8 |

## Part B: Reference triage
Records were checked with verify_citations.py on DOIs or arXiv ids supplied by the review. No correction or retraction notice was reported for any record looked up.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [16] Franosch 2011 | theoretical basis for long memory and for anti-persistence | pp. 1, 3, 4, 5 | matches | high |
| [20] Mandal 2019 | support for anti-persistent hydrodynamic memory | p. 4 | matches | high |
| [31] Viñales 2020 | same | pp. 4, 5 | matches | high |
| [18] Kheifets 2014 | long-time tail, memory | pp. 1, 3, 4 | matches | medium |
| [13] Keblinski 2006 | background on flow around a Brownian particle | p. 1 | matches | medium |
| [25] Delorme 2016 | fBM; also cited for the memory kernel | p. 4 | mismatch: year is 2015, printed as 2016 | medium |
| [15] Lukić 2005 | hydrodynamic memory | p. 1 | matches | medium |
| [29] Szymanski 2009 | fBM as description | p. 4 | matches | medium |
| [22] Segrè 2001 | entrainment by hydrodynamic interactions | p. 2 | matches | low |
| [33] Barbhuiya 2023 | Stokes-Einstein deviations | p. 6 | matches (doi:10.1038/s41467-023-40772-2) | low |
| [24] Batchelor 1976 | memory kernel | p. 4 | matches | low |

Background, record matches unless noted: [3]-[8], [11], [14], [17], [19], [26]-[28], [32], [34]-[42], [44]. [1], [2], [9], [10], [12], [23], [30], [43] are books or a thesis without identifiers: not checked.

Incomplete citations: [21] contains the placeholder "[URL]".

Relevant work not cited:
- Crocker et al., PRL 85, 888 (2000), C-002: the standard pair-displacement correlation method the paper's Fig. 1(b) and conditional fields are a form of.
- Atakhorrami et al., PRL 95, 208302 (2005), C-003: vortex flow around a Brownian or trapped bead resolved from pair correlations, with its diffusive propagation.
- Savin and Doyle, Biophys. J. 88, 623 (2005), C-001: localization errors can produce apparent subdiffusion.
