# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: solution synthesis; TEM/SAED/EDS and AFM; magnetic force microscopy (MFM); interpretation in terms of 2D topological-insulator edge states. Ad hoc items were written for MFM and for the edge-state interpretation. No core card was dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data available? | C-AVAILABILITY 1 | p. 6 |
| P-2 | Is the analysis (edge-value extraction) described enough to repeat? | C-AVAILABILITY 2 | p. 5 |
| P-3 | Do edge values carry uncertainties, with their origin stated? | C-UNCERTAINTY 1–2 | Figs. 2f, 4c |
| P-4 | Is the MFM phase calibrated (units, zero), with instrument, tip and cantilever stated? | C-UNCERTAINTY 3 | pp. 3–5 |
| P-5 | Is there a comparison in which the effect should be absent (non-magnetic tip, trivial plate, reversed tip magnetisation)? | C-CONTROLS 1 | pp. 3–5 |
| P-6 | Were choices of plates and values protected against expectation? | C-CONTROLS 2 | Fig. 4 |
| P-7 | Is each ordinary alternative (electrostatic, topographic, tapping/stiction, defects) tested by a measurement? | C-CONTROLS 3 | p. 4 |
| P-8 | Are the raw images and the processing (background, flattening, averaging) given? | C-PROCESSING 1–3 | Figs. 2, 4 |
| P-9 | Is the evidence strong enough for an edge-state and edge-coupling claim? | C-EVIDENCE 1–2 | abstract |
| P-10 | Do abstract and conclusions match the results? | C-EVIDENCE 3 | pp. 1, 6 |
| P-11 | Do plotted values lie beyond what established physics allows? | C-EVIDENCE 4 | Figs. 2f, 4c |
| P-12 | Are samples, values and figure references consistent? | C-CONSISTENCY 1–2 | all |
| P-13 | Do figures show what the text says, with scales and labels? | C-CONSISTENCY 3 | Figs. 2–4 |
| P-14 | Do panels presented as separate measurements show separate data? | C-CONSISTENCY 4 | Figs. 2, 4 |
| P-15 | Is the number of plates and the unit of replication stated? | C-STATISTICS 1 | Fig. 4c |
| P-16 | Is the trend supported by an effect size with uncertainty? | C-STATISTICS 2 | Fig. 4c |
| P-17 | Are exclusions and representative choices disclosed? | C-STATISTICS 3 | Figs. 2, 4 |
| P-18 | Does the scatter fit the quoted precision and the claimed law? | C-STATISTICS 4 | Fig. 4c |
| P-19 | Are electrostatic forces measured or compensated (e.g. KPFM, bias), not only argued from lift height? | ad hoc (MFM): Jaafar et al., Beilstein J. Nanotechnol. 2, 552 (2011), doi:10.3762/bjnano.2.59 (abstract only in Phase 1; full text in Phase 7) | p. 3 |
| P-20 | Is the MFM interpreted quantitatively only with a characterised tip? | ad hoc (MFM): Kazakova et al., J. Appl. Phys. 125, 060901 (2019), doi:10.1063/1.5050712 (abstract only) | p. 3 |
| P-21 | Is there an external field or flux, given that time-reversal-symmetric helical edges carry no net equilibrium current? | ad hoc (edge states): Michetti & Recher, doi:10.1103/physrevb.83.125420 (read) | pp. 1–2, 5 |
| P-22 | Is the film in a thickness and temperature regime where a 2D-TI gap protects edge states? | ad hoc (edge states): Liu et al., Phys. Rev. B 81, 041307 (2010), doi:10.1103/PhysRevB.81.041307 (read) | p. 3 |
| P-23 | Are the ring widths within the edge-state overlap length? | ad hoc (edge states): same sources as P-21, P-22 | Fig. 4 |

## Part B: Reference triage

Record checks: Crossref lookup plus `verify_citations.py` on all 50. 49 match; [15] differs only because the paper gives no year or venue (record: Research Square, 2026, doi:10.21203/rs.3.rs-9021159/v1). Notices: [32] has an erratum (doi:10.1038/nphys1779); it is background here. Crossref also returned errata when searching [39] and [46]; the script reported no notice on the original records.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [15] | companion MFM work by overlapping authors; basis of MFM optimisation | pp. 1, 3, 4 | mismatch (no year/venue in paper) | high |
| [14] | theory basis for ring coupling | pp. 1, 4, 5, 6 | matches | high |
| [4] | cited for hybridisation theory | pp. 1, 4, 5 | matches | high |
| [12] | cited for synthesis and for hybridisation theory | pp. 1, 4, 5 | matches | high |
| [13] | as [12] | pp. 1, 4, 5 | matches | medium |
| [11] | solution growth and pores | pp. 1, 4 | matches | medium |
| [7] | cited for hybridisation theory and defect magnetism | pp. 1, 5 | matches | medium |
| [8] | cited for hybridisation theory and magnetic origin | pp. 1, 4 | matches | medium |
| [23], [24] | cited for ring contrast meaning field gradients | p. 4 | matches | medium |
| [21] | MFM optimisation practice | p. 3 | matches | medium |
| [27] | cited for defect/strain magnetism | p. 5 | matches | medium |
| [16] | crystal structure / TI | pp. 3, 6 | matches | low |

Background, low priority, record matches, no notice other than [32]: [1]–[3], [5], [6], [9], [10], [17]–[20], [22], [25], [26], [28]–[31], [32], [33]–[50].

Incomplete citations: [15] has no venue or year. Figures S2 and S3 are cited but not supplied. The text cites "Figure 3(a–l)" for what is Fig. 2.

Relevant work not cited: Nowack et al., Nat. Mater. 12, 787 (2013) (doi:10.1038/nmat3682), which images QSH edge currents under applied current; a reader would expect it for real-space magnetic detection of edge channels.
