# Phase 1: Checklist and reference triage

## A. Checklist
Core cards applied: C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS. Dropped: C-CONTROLS §2 (blinding/randomisation is not practice for this kind of film study); C-CONSISTENCY §4 is applied only to Figs. 2 and 3.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | whole paper |
| P-2 | Do Qi, QTLS,0, nc and resistivities carry uncertainties and calibration? | C-UNCERTAINTY | §III, Fig. 2 |
| P-3 | Is there a comparison isolating the claimed interface effect, and are alternatives tested? | C-CONTROLS | §III.B–C |
| P-4 | Is every fit described well enough to repeat? | C-PROCESSING | Fig. 2, Eq. 1 |
| P-5 | Is the evidence proportionate and independent for each headline? | C-EVIDENCE | abstract, §IV |
| P-6 | Do values, images and scale bars agree with each other? | C-CONSISTENCY | Figs. 1–3 |
| P-7 | How many chips and resonators, and what spread? | C-STATISTICS | Fig. 2 |
| P-8 | Is the TLS fit reported with its full loss model (TLS plus power-independent term, filling factor)? | ad hoc (resonator loss); benchmark McRae et al. [31] | Eq. 1 |
| P-9 | Is loss assigned to an interface with participation ratios or a geometry series? | ad hoc (resonator loss); benchmark Wenner et al. [38] | §III.B |
| P-10 | Is Qi compared at stated photon number with the coupling Qc and resonator-to-resonator spread reported? | ad hoc (resonator loss); benchmark McRae et al. [31] | Fig. 2 |
| P-11 | Are compared HRTEM images taken along the same zone axis and conditions, over more than one field or lamella? | ad hoc (TEM); unverified judgement | Fig. 3 |
| P-12 | Is nitrogen's presence separated from structural disorder and phase (quantified profile, or a nitride/non-nitride control at the interface)? | ad hoc (EELS); unverified judgement | §III.C |

Techniques in the paper: sputtering, AFM, GI-XRD, four-point transport, CPW resonator loss, TEM, EELS. Ad hoc items were written for resonator loss, TEM and EELS.

## B. Reference triage
All 37 references with a DOI or arXiv identifier were checked with `verify_citations.py`: all match ([5] is a thesis without identifier, not checked). One carries a notice: [25], a publisher correction (2024-12-06, doi:10.1103/physrevresearch.6.013329); it is cited only for circle fitting.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [35] | comparison: Ta grown directly on Si; same group | §III.B | matches | high |
| [38] | theoretical basis for interface argument | §III.B | matches | high |
| [31] | basis of Eq. 1 | §III.B | matches | high |
| [36] | support for "strongly coupled TLS saturate with less power" | §III.B | matches | high |
| [37] | same | §III.B | matches | high |
| [24] | α-Ta on TaN seed | §I | matches | high |
| [30] | RRR < 1 in sputtered TaN on Si | §III.A | matches | medium |
| [28], [29] | TaN Tc values | §III.A | matches | medium |
| [23] | TaN as JJ barrier | §I | matches | low |

Background, low priority (record matches, no notice unless listed above): [1]–[4], [6]–[22], [25]–[27], [32]–[34].

**Incomplete citations in the text:** none found.

**Relevant work not cited:** none that can be named beyond the paper's own references. The relevant omission is in how [24] and [35] are used: both already report Ta on a TaN seed at Qi ≈ 1.3–1.4×10^5 (see Phase 4).
