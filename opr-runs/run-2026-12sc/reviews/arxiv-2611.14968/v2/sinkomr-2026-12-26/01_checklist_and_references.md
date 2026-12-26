# Checklist and reference triage

## Part A: Checklist

Techniques: MBE growth; structural characterization (XRD/XRR, RSM, STEM, SIMS, AFM); mesa junction fabrication; DC Josephson transport (voltage and current bias, dI/dV, temperature and field dependence). Ad hoc items are written for DC Josephson transport and tunnel-barrier analysis. No ad hoc items for growth or SIMS.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Is the data behind the figures available? | C-AVAILABILITY | p.8 |
| P-2 | Is the analysis (Ic, RN, Rsg, gap, fits) described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | Table S1, Figs. 4–6 |
| P-3 | Is each quantity the same in abstract, text, table, figure and SI? | C-CONSISTENCY | all |
| P-4 | Can quoted derived numbers be recomputed? | C-CONSISTENCY | Table S1, Eq. 1, SI |
| P-5 | Do figures show what the text says, with units and labels? | C-CONSISTENCY | Figs. 4–6, S3, S6 |
| P-6 | Do separately presented measurements show different data? | C-CONSISTENCY | Figs. 2, 4, 5, 6, S6 |
| P-7 | Are there controls for transport that bypasses the barrier (leak, thin spots, contacts)? | C-CONTROLS | p.6, S5 |
| P-8 | Were ordinary alternatives tested by measurement? | C-CONTROLS | MAR, VRH, Fraunhofer |
| P-9 | Do the headline claims have independent lines of evidence, and are abstract statements matched to results? | C-EVIDENCE | abstract |
| P-10 | Does any value exceed an established limit (IcRN against Ambegaokar–Baratoff, decay length against barrier height) without comment? | C-EVIDENCE | Table S1, Fig. 4c |
| P-11 | How many junctions, chips and wafers; what do error bars mean? | C-STATISTICS | Figs. 4, S4; Table S1 |
| P-12 | Are uncertainties given and propagated? | C-UNCERTAINTY | Jc, IcRN, λR, deff |
| P-13 | Is Ic taken from the measured supercurrent, and is any value inferred from the quasiparticle step labelled as such? Benchmark: Qiu and Terai, arXiv:2004.00922 (states when Ic is inferred from the gap current). | ad hoc | Table S1, abstract |
| P-14 | Is Rsg/RN quoted at one stated subgap bias? Benchmark: Honda et al., arXiv:2610.04820 (Rsg at 3 mV); Qiu and Terai, arXiv:2004.00922 (3 mV). | ad hoc | Table S1 |
| P-15 | Is the thickness dependence of Jc or RA consistent with tunnelling through the stated barrier? Benchmark: Honda et al., arXiv:2610.04820 (Jc ∝ exp(−9.84 d/nm), barrier ≈1 eV). | ad hoc | Fig. 4c |
| P-16 | Does the field pattern match the geometry in period, side-lobe height and field orientation? Benchmark: the Airy form for a uniform circular junction (the paper's Eq. 2; unverified judgement beyond that). | ad hoc | Fig. 6b |
| P-17 | Is the Tc used in any Δ(T) comparison measured and stated? Benchmark: BCS interpolation as quoted on p.7 (matter of arithmetic). | ad hoc | Fig. 5b |

No core card was dropped. C-CONTROLS item on randomization and blinding does not bear on this work.

## Part B: Reference triage

The paper gives no DOIs. Records marked "matches" were looked up in this run with identifiers found by search; arXiv:2608.08500 is the only identifier the paper prints.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [14] Wang 2013 | prior NbN/AlN/NbN work; "sputtering" | p.1 | matches (doi:10.1063/1.4801972) | high |
| [17] Supple 2024 | prior failed MBE junctions; thickness argument | p.1–2 | matches (doi:10.1116/6.0003518) | medium |
| [18] Lachowski 2025 | cited as prior attempt without SIS behaviour | p.1, p.3 | matches (doi:10.1038/s43246-025-00891-3) | high |
| [20] Li 2017 | cited among efforts that did not reach all three signatures | p.1 | matches (doi:10.1002/adem.201600792) | high |
| [23] Nakamura 2011 | NbN/AlN/NbN properties | p.2 | matches (doi:10.1063/1.3663539) | medium |
| [19] Knudsen 2026 | same list as [20] | p.1 | matches (arXiv:2608.08500) | medium |
| [40] Kihlstrom 1985 | NbN strong coupling | p.3 | matches (doi:10.1103/PhysRevB.32.1843) | medium |
| [42] Kleinsasser 1994 | subgap current and transparency | p.3, SI | matches (doi:10.1103/PhysRevLett.72.1738) | medium |
| [44] Ambegaokar–Baratoff 1963 | Eq. 1 | p.4, p.6 | matches (doi:10.1103/PhysRevLett.10.486) | low (textbook relation) |

Other references ([1]–[13], [15], [16], [21], [22], [24]–[39], [41], [43], [45]–[48] and SI [1]–[27]): background or low priority; records not checked (no identifiers printed).

Incomplete or placeholder citations: none seen. The SI repeats the SIMS figure reference as "Fig. 3 (e)" (p.16) where Fig. 3(h) is meant.

Relevant work not cited: Honda et al., arXiv:2610.04820 (NbN/AlN/NbN junctions, Vg ≈ 5.6 mV, Rsg/RN ≈ 100 at Jc 1–20 A cm⁻², thickness dependence of Jc); Qiu and Terai, arXiv:2004.00922. These are the closest benchmarks for Figs. 4c and Table S1. Both are by other groups on different growth methods and are not required citations.
