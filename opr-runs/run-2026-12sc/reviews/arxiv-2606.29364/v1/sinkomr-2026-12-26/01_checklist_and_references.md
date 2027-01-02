# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: dc magnetotransport on a Hall bridge; Fourier analysis of I-V structure; Fiske-step (cavity-resonance) spectroscopy. Ad hoc items are written for the last two.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available or fully described? | C-AVAILABILITY | all |
| P-2 | Do measured and derived numbers carry uncertainties? | C-UNCERTAINTY | Tables 1, 2, 4 |
| P-3 | Is there a control where the effect should be absent (above Tc, ab-plane bridge, repeat sweep)? | C-CONTROLS | Sec. 4 |
| P-4 | Are ordinary alternatives (noise, contact or thermal fluctuation, background subtraction) tested? | C-CONTROLS | Sec. 4 |
| P-5 | Is every processing step described and robust to reasonable choices? | C-PROCESSING | App. 2 |
| P-6 | Is the evidence proportionate to a claim of Fiske resonances in a 4.3 mm junction? | C-EVIDENCE | Concl. |
| P-7 | Do tables, figures and text agree; do derived numbers recompute? | C-CONSISTENCY | all |
| P-8 | Is a periodicity tested against a noise null, with number of sweeps stated? | C-STATISTICS | Sec. 4 |
| P-9 | Are the periods larger than the Fourier resolution and well below Nyquist, with several cycles in range? | ad hoc (basic Fourier sampling; unverified judgement) | Table 2 |
| P-10 | Are step positions fixed in voltage as B changes? | ad hoc, Latyshev et al. [C-002] | Table 4 |
| P-11 | Does step amplitude modulate periodically with B (period Phi0/Ls)? | ad hoc, Krasnov et al. 1999 [C-007], [C-002] | Sec. 4 |
| P-12 | Are the steps expected at the measured voltages (velocity matching, m* = 2 Phi/Phi0)? | ad hoc, Katterwe et al. [C-001] | Sec. 4 |
| P-13 | Are material parameters (lambda_ab, lambda_J) consistent with independent values? | ad hoc [C-004], [C-006] | Table 1 |

No core card dropped.

## Part B: Reference triage

Record check by `verify_citations.py` on 18 references with identifiers: all match; no notices reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [18] Krasnov 1999 | Fiske steps in Bi-2212; lowest mode | Sec. 2.2, Table 5 | matches | medium (abstract reached) |
| [21] Katterwe 2010 | mode formulas, cN, SL terminology | Sec. 2.2, 4.1, 4.2 | matches | high |
| [22] Krasnov 2001 | Bi-2212 cN estimate | p.10 | matches | medium |
| [27] Sakai 1998 | phase locking; Table 5 | Sec. 4.2 | matches | medium |
| [28] Kim 2005 | lowest-mode steps | Sec. 2.2 | matches | medium |
| [33] Latyshev 2001 | Table 5 | Sec. 4.2 | matches | medium |
| [19] Irie and Oya 2008; [29] Kakeya 2006 | simulations; steps in Bi-2212 | Sec. 2.2 | matches | medium (not opened) |
| [31], [32] | jc(B), Ryx, UR share | p.8, p.12, p.13 | not checked (Russian, one in press) | high; not available |

Background, low priority: [1]-[7], [8], [12], [13], [15], [17], [20], [23], [30] match or are books or Russian-journal items not checked ([2]-[5], [9]-[11], [14], [16], [24]-[26]).

Citation form: [8] and [16] are the same paper; [9], [14], [24] the same paper; [23] and [26] the same paper. Table 5 cites [29] (2005), [30] (2006) where the list has Kim 2005 as [28] and Kakeya 2006 as [29], and cites a [34] that is not listed.

Relevant work not cited: a preprint on Josephson vortices in an x = 0.145 Nd2-xCexCuO4 film (arXiv:2502.17127) [C-005], which uses lambda_ab ≈ 300 nm.
