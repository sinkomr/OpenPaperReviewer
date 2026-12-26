# 01 Checklist and reference triage

## Part A: Checklist

Core cards (C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS). Dropped: randomization/blinding (C-CONTROLS 2) and separate-sample counting beyond one device (C-STATISTICS 1 is kept only as "how many traces"); effect-size thresholds (C-STATISTICS 2), no significance tests are used.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available or analysis reproducible from the text? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties, propagated into derived ones? | C-UNCERTAINTY | RSQ, LSQ, Teff |
| P-3 | Is each calibration described (|dV/dΦ|, mutual inductances, thermometer)? | C-UNCERTAINTY | Table I, Eq. (4) |
| P-4 | Is there a control in which the effect should be absent, and are alternatives tested by measurement? | C-CONTROLS | flux dependence, back-action, EMI |
| P-5 | Are smoothing, rejection and fitting steps described, and is the result robust to them? | C-PROCESSING | Figs. 3–5 |
| P-6 | Do conclusions match results, with the same scope? | C-EVIDENCE | abstract, conclusion |
| P-7 | Does each headline claim rest on more than one kind of measurement? | C-EVIDENCE | Q, Teff |
| P-8 | Do values agree across text, table, figures and appendix, and recompute? | C-CONSISTENCY | all numbers |
| P-9 | Are trace numbers, exclusion rules and excluded counts stated? | C-STATISTICS | noise runs, ringdowns |
| P-10 | Is the scatter consistent with the measurement noise? | C-STATISTICS | Figs. 3, 4 |
| P-11 | Is noise temperature referred through a calibrated coupling and compared with the expected back-action of the SQUID used (S_J ≈ 11 kB T/R_shunt)? | ad hoc (SQUID noise; benchmark Ankel et al., J. Appl. Phys. 138, 094505, C-007) | Sec. III B |
| P-12 | Is dynamic input impedance separated from output-to-input feedback (sign against slope, parasitic coupling)? | ad hoc (SQUID input impedance; benchmark Falferi et al., APL 71, 956, C-008) | Sec. III A |
| P-13 | Is the reference (unbiased) state measured through the same chain as the biased state? | ad hoc (resonator metrology; unverified judgement) | Q0, fr,0 |
| P-14 | Is the model used to infer impedances checked against an independent change of circuit (e.g. added loss)? | ad hoc (resonator metrology; unverified judgement) | filter test |

Techniques with ad hoc items: dc SQUID noise/back-action; SQUID dynamic impedance; high-Q resonator ringdown and noise-peak metrology.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [14] Brouwer 2022 | source of the Q requirement; comparison for significance | p. 1, conclusion | matches (doi:10.1103/PhysRevD.106.112003) | none found | high |
| [28] Doriese 2016 | source of Min, Mfb, MSA,in; readout architecture | p. 2–3 | matches (doi:10.1007/s10909-015-1373-z) | correction on record (doi:10.1007/s10909-016-1608-7), content not read | high |
| [23] van Assendelft 2023 | basis of the impedance method; "previously observed damping" | p. 1, 5, 8 | not checked (no DOI found; open copy at OSTI) | none seen | high |
| [15] Hilbert & Clarke 1985 | premise of the ⟨LSQ⟩ range; back-action/damping | p. 5, 6, 8 | matches | none found | high |
| [27] Kolevatov 2026 | Q without SQUID; resonator design | p. 1–2 | matches (doi:10.1063/5.0311286) | none found | medium |
| [34] Tesche & Clarke 1979 | back-action noise | p. 6 | matches (title misprints "Clarket" in the list) | none found | medium |
| [35] Bardeen et al. 1959 | phonon-dominated transport | p. 6 | matches | none found | medium |
| [36] Flachbart 1978 | electronic contribution below 0.3 Tc | p. 6 | matches (doi:10.1002/pssb.2220850217) | none found | medium |
| [24] Vinante 2002 | comparison Q ≈ 1.1×10^6 at 1.6 kHz | p. 1 | matches (doi:10.1016/S0921-4534(01)01162-5) | none found | medium |
| [25] Falferi 1994 | Q degradation with f² | p. 1 | matches (doi:10.1063/1.1144639) | none found | medium |
| [26] Phipps 2020 | comparison Q ≈ 4×10^4 at 492 kHz | p. 1 | matches (read as arXiv:1906.08814) | none found | medium |
| [37] Rapidis 2022 | DMRadio-50L | conclusion | matches (arXiv:2210.07215) | none found | medium |

Background, low priority: [1]–[13], [16]–[22], [29]–[33], [38]–[40]. Records found for [1], [3]–[14], [20], [21], [29], [30], [35], [37], [39], [40] by identifier lookup; [6] (doi:10.1007/bf00119198), [16] (doi:10.1007/bf00684012), [17] (doi:10.1063/1.119700), [18] (doi:10.1063/1.122833), [22] (doi:10.1063/5.0280831) and [31] (doi:10.1016/j.cryogenics.2006.08.003) located by bibliographic search. [2], [19], [32], [33], [38] not checked.

Incomplete citations: [38] is "manuscript in preparation" and cannot be checked.
Possibly mismatched: [5] and [6], cited for resonators used in SQUID-based low-field MRI, are by their titles SQUID noise and optimization theory; not read, so not judged.
Relevant work not cited: none named.
