# Phase 1: Checklist and reference triage

## Checklist

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties, carried into derived values and calibrations? | C-UNCERTAINTY | Figs. 1d, 2e–f, 4 |
| P-3 | Is there a condition in which the gate effect should be absent, shown to be absent? | C-CONTROLS | Fig. 2 |
| P-4 | Is each ordinary alternative for the headline interpretation tested by measurement? | C-CONTROLS | Floquet / Berry attribution |
| P-5 | Is every processing step (peak-to-peak, FFT phase, normalisation, time alignment) described and robust? | C-PROCESSING | Figs. 2–4, S2 |
| P-6 | Is the evidence in proportion, with independent lines for headline claims? | C-EVIDENCE | claims C, D, E |
| P-7 | Do values agree across abstract, text, figures and SI, and can derived numbers be recomputed? | C-CONSISTENCY | throughout |
| P-8 | Do separate measurements show separate data, and is reuse stated? | C-CONSISTENCY | Figs. 2, S2–S4, ref. [20] |
| P-9 | Are the numbers of devices, sweeps and repeats stated, and is the scatter plausible? | C-STATISTICS | Figs. 2, 4 |
| P-10 | Is the polarisation state obtained from E_x(t) and E_y(t) on a common time base, with calibrated polarisers and resolved in frequency? | ad hoc (THz polarimetry); unverified judgement, plus the elementary definition of elliptical polarisation | Figs. 2–4, S5 |
| P-11 | Is the helicity and incidence-angle dependence of both components measured before assigning each to one mechanism? | ad hoc; benchmark Cheng et al., Sci. Adv. 9, eadd7856 (2023) | Figs. 2, S3 |
| P-12 | Are photothermal and other thermal currents separated from the claimed coherent mechanism, by pump polarisation and fluence, under bias? | ad hoc; benchmark Lu et al., Nat. Commun. 13, 1623 (2022) | Fig. S2, gate data |
| P-13 | Is a Floquet origin distinguished from photocarrier and field-assisted mechanisms under resonant pumping? | ad hoc; benchmark Murotani et al., Phys. Rev. Lett. 131, 096901 (2023) | introduction, Section "Result and Discussion" |
| P-14 | Is the Fermi level, and its change with gate voltage, measured (gated transport or optics)? | ad hoc (gated-film practice); unverified judgement | Figs. 1d, SI S2, S7 |

Dropped: none of the core cards; the blinding part of C-CONTROLS does not apply. Techniques used: THz time-domain emission with polarisation analysis, electrostatic gating, MBE growth. Ad hoc items were written for the first two.

## Reference triage

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [5–7] | support for anomalous Hall effect from Berry curvature; [7] on light-induced AHE in Cd3As2 | p. 2 | matches | none reported by lookup | high ([7]) |
| [9, 29] | basis of the anomalous photocurrent, Eq. (1) | p. 4 | matches | none reported | medium |
| [10, 21] | Berry monopole form | pp. 3–4 | matches | none reported | medium |
| [12, 13] | responses said to share one integral | p. 2 | matches | none reported | medium ([12]) |
| [18, 19] | Floquet–Weyl splitting | p. 3 | matches | none reported | medium |
| [20] | mechanism, helicity disentanglement | pp. 4–5 | matches (arXiv) | none reported | high |
| [22, 23] | gate tuning of E_F | p. 3 | matches | none reported | medium |
| [24, 25, 30] | circular photon drag | pp. 3, 5 | matches | none reported | high ([25]) |
| SI 5 | photothermal term | SI S3 | matches (doi:10.1038/s41467-022-29168-w) | none reported | high |
| SI 1 | dielectric constant | SI S2 | matches (doi:10.1016/0038-1098(77)91149-8) | none reported | medium |

Background, low priority, records checked by lookup and matching: [1–4], [6], [8], [11], [14–16], [26–28], [31], SI 3, SI 4. [17] has no identifier in the list; a Crossref title search found it (doi:10.1063/5.0313752).

Incomplete citations: none; the phrase "this expression" (p. 5) refers to an expression that is not given.

Relevant work not cited: A. A. Burkov, "Anomalous Hall Effect in Weyl Metals", Phys. Rev. Lett. 113, 187202 (2014), which treats the dependence of the anomalous Hall effect on the Fermi level in a Weyl metal.
