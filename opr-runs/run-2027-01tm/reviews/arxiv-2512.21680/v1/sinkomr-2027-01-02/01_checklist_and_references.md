# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: DFT of defective supercells, magnetometry, magnetotransport (Hall, SdH, AHE), ARPES. Ad hoc items were written for the first four; the ARPES result is covered by core items.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, and unprocessed data, available? | C-AVAILABILITY | Data availability |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | Methods, Figs. 6, 7 |
| P-3 | Does each headline number carry an uncertainty, carried through? | C-UNCERTAINTY | Table 1, Table 2, m* |
| P-4 | Is calibration described? | C-UNCERTAINTY | EDX, VSM |
| P-5 | Is there a control or reference comparison (same method, other growth)? | C-CONTROLS | Figs. 4, 6 |
| P-6 | Is each ordinary alternative tested by measurement? | C-CONTROLS | AHE, CNP shift |
| P-7 | Do features survive processing choices? | C-PROCESSING | AHE subtraction, SdH FFT |
| P-8 | Is the evidence strong enough for the record and "confirms" claims? | C-EVIDENCE | mobility, type-II |
| P-9 | Do independent methods support each headline claim? | C-EVIDENCE | all |
| P-10 | Are conclusions stated no more strongly than results? | C-EVIDENCE | abstract, conclusion |
| P-11 | Values beyond established limits (e.g. Fermi surface larger than the zone)? | C-EVIDENCE | Fig. 7c |
| P-12 | Same samples and values everywhere? | C-CONSISTENCY | x = 0.20 / 0.21, n |
| P-13 | Can derived numbers be recomputed? | C-CONSISTENCY | Table 1, gamma, mu |
| P-14 | Do figures show what the text says? | C-CONSISTENCY | Figs. 6e, 7 |
| P-15 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 3, 5, 7 |
| P-16 | Number of samples and unit of replication stated; all data shown? | C-STATISTICS | Figs. 6d, 7g |
| P-17 | Is scatter in keeping with the quoted trend? | C-STATISTICS | Fig. 7c |
| P-18 | Are topology changes established by an invariant or full-zone node search, not a band path? | ad hoc (DFT); benchmark: Weyl nodes need a pair of momenta to annihilate, not a symmetry line; unverified judgement | Fig. 1 |
| P-19 | Are defect models sampled over configurations, and magnetic and lattice effects separated? | ad hoc (DFT); benchmark ref. 6 (lattice-constant sensitivity) | Fig. 1 |
| P-20 | Do magnetization-derived antisite levels use a measured saturated moment and match a direct probe? | ad hoc (magnetometry); benchmark ref. 26 | Table 1 |
| P-21 | Is mobility computed from R_H and rho in the same state, with two-band treatment where needed? | ad hoc (transport); benchmark ref. 8 (mobility in the paramagnetic state) | Fig. 6d |
| P-22 | Do the SdH window and period count support the quoted frequencies? | ad hoc (SdH); unverified judgement (standard Fourier resolution) | Fig. 7 |
| P-23 | Is the intrinsic AHE separated from skew and two-band contributions (scaling, conductivity tensor)? | ad hoc (AHE); benchmark refs. 55, 56 | Fig. 7 |

No core card was dropped.

## Part B: Reference triage

Record check: all 71 entries were looked up (66 by DOI or arXiv id from the published version's reference list, whose numbering matches v1; refs. 8, 22, 27, 32, 33 by DOI added by hand). Records agree. Notice: ref. 67 carries a correction (doi:10.1038/s41467-022-29127-5); only background leans on it. For refs. 8, 22, 27, 32, 33 the automated comparison was run without the reference text, so their fields were compared by eye.

| Ref | Role | Cited | Record | Priority |
|---|---|---|---|---|
| 6 | theoretical basis: topological sensitivity | Results, Discussion | matches | high |
| 7 | prior type-II demonstration, AHE criterion, mobility 1250 | AHE section, Table 2 | matches | high |
| 8 | AHE criterion, mobility, CNP, magnetization | Figs. 4, 6, Table 2 | matches | high |
| 26 | source of M0 = 4.6 muB and ferrimagnetism | Eq. 2 | matches | high |
| 29 | CNP x = 0.30, topological transition x > 0.55 | Discussion, Fig. 6e | matches | medium |
| 34 | CNP, TN, lattice trend | Results | matches | medium |
| 39 | CVT MnBi2Te4; prior growth and antisites | OCVT, Figs. 4 | matches | high (bears on record mobility) |
| 42 | CVT gives more defects in Sb-doped | OCVT | matches | medium |
| 49 | surface gap 104 meV | ARPES | matches | low |
| 55 | type-I AHE independent of E_F | AHE | matches | high |
| 56 | type-II AHE | AHE | matches | high |
| 10 | CNP x = 0.35, SdH | Results | matches | medium |
| 18 | defect donor/acceptor roles | Introduction | matches | medium |

Background, low priority (records match): 1-5, 9, 11-17, 19-25, 27, 28, 30-33, 35-38, 40, 41, 43-48, 50-54, 57-71.

Incomplete citations: none found. Relevant work not cited: none that a finding depends on.
