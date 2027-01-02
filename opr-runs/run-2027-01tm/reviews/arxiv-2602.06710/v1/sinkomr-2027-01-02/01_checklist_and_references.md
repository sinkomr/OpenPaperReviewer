# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: (a) polarization-resolved THz photocurrent measurement with a λ/4 plate; (b) grating-gate ratchet devices on a 2D conductor; (c) Boltzmann kinetic modelling. Ad hoc items were written for all three.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Do fitted quantities (J_circ, J0, J_L, µ, Ps) carry uncertainties, carried into derived ratios? | C-UNCERTAINTY | Figs. 4, S4-S6 |
| P-3 | Is the power on the device calibrated and the calibration described? | C-UNCERTAINTY | Sec. II |
| P-4 | Is there a control in which the effect should be absent, shown to be absent on the same footing? | C-CONTROLS | Fig. S1 |
| P-5 | Are ordinary alternatives for each headline interpretation tested by measurement? | C-CONTROLS | Secs. III-IV |
| P-6 | Is each processing step (fit, normalization, guide curves) described? | C-PROCESSING | Figs. 2-5 |
| P-7 | Is the evidence proportionate, and do conclusions match results? | C-EVIDENCE | Abstract, Sec. V |
| P-8 | Do values and statements agree across text, figures, equations and SI? | C-CONSISTENCY | whole paper |
| P-9 | Can quoted numbers (n, Ps, τ, r) be recomputed? | C-CONSISTENCY | Secs. II, IV, SI |
| P-10 | How many devices, and what is replicated? | C-STATISTICS | Sec. II |
| P-11 | Does the geometry (1D grating, contact axis) allow a circular current in the measured direction, and what sets the required asymmetry component? Benchmark: Nalitov et al. [C-002], Eq. (1). | ad hoc | Eq. (5), Fig. 1 |
| P-12 | Is the grating asymmetry varied (e.g. TG1/TG2 bias, mirrored or symmetric grating) to test the ratchet origin? Benchmark: gate-controlled asymmetry in Yahniuk et al. [C-004]. | ad hoc | Sec. II, III |
| P-13 | Is the intrinsic helicity-dependent current of unpatterned tellurene measured or bounded under the same conditions? Benchmark: Mönch et al. [C-001]. | ad hoc | Fig. S1 |
| P-14 | Is theory compared with data quantitatively, including magnitude ratios and sign, with the regime (degeneracy, dispersion) established? Benchmark: Nalitov et al. [C-002]; Qiu et al. [C-003]. | ad hoc | Sec. IV, Figs. 4, 6 |
| P-15 | Does a comparison between two frequencies account for the frequency dependence of the near field? Benchmark: unverified judgement (follows from Eq. (4) of the paper, where E(x) is set by diffraction). | ad hoc | Eq. (13) |

No core card was dropped. There are no user concerns.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on 2027-01-02 on references with identifiers that I supplied from the printed citation.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [28] Nalitov 2012 | theoretical basis of γ; symmetry | Eq. (S2)-(S11) | matches | none in lookup | high |
| [23] Qiu 2020 | growth; Weyl fermions; m_n | Sec. II, S1 | matches | none in lookup | high |
| [13] Mönch 2025 | prior CPGE in 2D Te | Intro | matches | none in lookup | high (bears on the grating-free control) |
| [27] Yahniuk 2024 | source of Eq. (S2) | SI | matches | none in lookup | medium |
| [12] Niu 2023 | prior CPGE in 2D Te | Intro | matches | none in lookup | medium |
| [24] Niu 2023 | ambipolar gating | Sec. II | matches | none in lookup | medium |
| [26] Couder 1969 | hole mass 0.19 m0 | S1 | matches | none in lookup | medium |

Background, low priority: [1]-[11], [14]-[22], [25], [29]. Records checked for [1], [5], [6], [9], [11], [17], [25], [29] (all match). [2] not checked (the DOI I supplied did not resolve and the paper prints none); [3], [4], [7], [8], [10], [14]-[16], [18]-[22] not checked (no identifier printed).

Incomplete citations: none found. The SI refers to a "Fig. 7" and to "insets in Fig. S2" that do not exist.

Relevant work not cited: none named. [13] is cited but its finding of helicity-dependent current in unpatterned tellurene is not discussed in connection with the control.
