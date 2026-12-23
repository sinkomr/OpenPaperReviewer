# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: thin-film sputtering with XRD/XRR; SQUID magnetometry and exchange bias; model fits to temperature data; DC magnetoresistance (field and angle sweeps); spin Hall / spin-torque interpretation. Ad hoc items were written for magnetometry, magnetoresistance and current-driven oscillations.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data or code available in a usable form? | C-AVAILABILITY | p. 15 |
| P-2 | Do headline and derived quantities carry uncertainties? | C-UNCERTAINTY | Figs. 2, 3, 6 |
| P-3 | Are instrument calibrations described? | C-UNCERTAINTY | Methods |
| P-4 | Is there a control where the oscillation should be absent, shown at the same sensitivity? | C-CONTROLS | Fig. 6 |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Figs. 4, 6 |
| P-6 | Is every processing step described (fits, 1 − m, offset copies)? | C-PROCESSING | Figs. 2d, 6 |
| P-7 | Is the strength of evidence proportionate to tier-3 claims, with more than one independent line? | C-EVIDENCE | Fig. 6 |
| P-8 | Does each abstract and conclusion statement rest on a result? | C-EVIDENCE | Abstract, Conclusion |
| P-9 | Do any quoted values exceed established limits? | C-EVIDENCE | Fig. 2d, p. 8 |
| P-10 | Are values the same everywhere and recomputable? | C-CONSISTENCY | text vs figures |
| P-11 | Do figures show what the text says, and do separate panels show separate data? | C-CONSISTENCY | all |
| P-12 | Are sample and sweep numbers stated, with replication? | C-STATISTICS | all |
| P-13 | Is the scatter consistent with the measurement? | C-STATISTICS | Figs. 3–6 |
| P-14 | For exchange bias of a few Oe, is the magnet's residual field measured or corrected? (benchmark: Kulkarni et al., arXiv:1008.3779, who correct with a Pd standard to 2 Oe) | ad hoc: magnetometry | Figs. 1, 2 |
| P-15 | Is the high-field magnetoresistance background (magnon MR) separated from the signal of interest? (benchmark: Raquet et al., Phys. Rev. B 66, 024433 (2002)) | ad hoc: magnetoresistance | Figs. 4, 6 |
| P-16 | Are current density and device geometry given and compared with known spin-torque thresholds? (benchmarks: Dvornik et al., arXiv:1702.04155; Takeuchi et al., Nat. Mater. 20, 1364 (2021)) | ad hoc: current-driven dynamics | pp. 14–15 |
| P-17 | Is self-oscillation shown by a time- or frequency-resolved signal, with onset at a threshold current? (benchmark: Liu et al., Phys. Rev. Lett. 109, 186602 (2012)) | ad hoc: current-driven dynamics | Fig. 6 |
| P-18 | Are MSHE and SHE contributions separated, e.g. by reversing the magnetic order? (benchmark: Kimata et al., Nature 565, 627 (2019)) | ad hoc: spin Hall | pp. 12–15 |

No core card was dropped.

## Part B: Reference triage

Page numbers are PDF page numbers (the preprint prints none).

Record checks by `verify_citations.py` (Crossref) plus hand searches. "Title differs" means the title printed with the authors and venue is not the title on the record.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 1 | source of a number (Mn2Au MAE) | p. 2 | matches | none found | low |
| 2 | source of a number (IrMn3 MAE) | p. 2 | matches | none found | medium |
| 3 | source of a number (spin Hall angle) | p. 2 | mismatch: title differs (record: "Giant facet-dependent spin-orbit torque and spin Hall conductivity in the triangular antiferromagnet IrMn3"); first author Zhang, printed "Zang" | none found | medium |
| 4 | structure of IrMn3 | p. 2 | matches | none found | low |
| 7 | support: interfacial local ferromagnetism | p. 2 | matches | none found | medium |
| 8 | theoretical basis of MSHE; electrical detection | pp. 2, 7 | matches | publisher correction (notation only) | high |
| 19 | comparison: lattice parameter | p. 3 | matches | none found | medium |
| 20, 35 | support: T_B of IrMn3/Py; E_k comparison | pp. 3, 5, 6, 8 | matches (same paper listed twice) | none found | high |
| 29 | support: pinning direction | p. 5 | mismatch: title differs (record: "Exchange biasing by Ir19Mn81: …") | none found | medium |
| 30 | support: pinning direction | p. 5 | mismatch: title differs (the printed title belongs to Nat. Mater. 17, 21) | none found | medium |
| 31 | source of T_N = 100 K and ordering below 100 K | p. 5 | mismatch: venue printed "Applied Physics A 11, 1267"; record Appl. Phys. A 131, 440 | none found | high |
| 32 | source of β = 2 | p. 5 | matches | none found | high |
| 33 | support: exponential stability | p. 6 | mismatch: page printed 1, record 100 | none found | medium |
| 34 | source of M_S = 776 G | p. 6 | matches | none found | medium |
| 36, 37 | basis: modified Bloch law | p. 6 | matches | none found | medium |
| 38 | support: interface differs from other AFMs | pp. 7–8 | mismatch: title differs (record: "A complete description of the order parameter of Heisenberg-type magnets for 0<T<Tc") | none found | medium |
| 40 | support: critical current in AFMs | p. 8 | matches | none found | medium |
| 41 | support: Py AMR | p. 9 | matches | publisher correction (affiliations) | medium |
| 42 | support: rotation of AFM spins | p. 9 | matches | none found | medium |
| 43 | support: Pt nearly ferromagnetic | p. 9 | matches | none found | high |
| 45 | support: spin transport at AFM interface | p. 10 | mismatch: title differs (record: "Structures of Platinum Clusters: Planar or Spherical?") | none found | medium |
| 15 | background | p. 2 | mismatch: title differs (record: "Field-free switching of perpendicular magnetization through spin–orbit torque in antiferromagnet/ferromagnet/oxide structures") | none found | low |

Background, low priority: 5, 6, 10–14, 16–18, 21–28, 39, 44, 46, 47 (records match; 22 is the support cited for the transport exchange-bias field). Reference 9 (no DOI printed) not checked: the search returned only related works.

Duplicated entries (same work under two numbers): 14=23, 16=21, 17=39, 20=35, 24=37.

**Incomplete citations in the text.** None missing from the list. p. 8 points to "the inset of Fig. 2(b)" for the maximum current, which is a dM/dH inset.

**Relevant work not cited.**
- Takeuchi et al., Nat. Mater. 20, 1364 (2021): DC-current-driven rotation of a non-collinear antiferromagnet detected electrically (bears on the novelty claims).
- Liu et al., Phys. Rev. Lett. 109, 186602 (2012): DC spin Hall torque oscillations detected electrically.
- Raquet et al., Phys. Rev. B 66, 024433 (2002): linear negative high-field MR from magnons in 3d ferromagnets (the background in Figs. 4 and 6a–c).
