# Checklist and reference triage

## Part A: Checklist

Techniques: thin-film growth and capping-free microfabrication; a.c. vector-current rectification; second-harmonic transport; pulsed d.c. BKT analysis; pulsed d.c. critical current. Ad hoc items are written for the last four.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | Data availability |
| P-2 | Do samples and values agree everywhere (device count, thickness, readouts)? | C-CONSISTENCY | whole paper |
| P-3 | Do recomputed numbers agree with the figures? | C-CONSISTENCY | Figs. 1-3 |
| P-4 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1-4 |
| P-5 | Is there a comparison where the effect should be absent? | C-CONTROLS | zero-field, normal state |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Sec. III |
| P-7 | Is evidence proportional to the tier-3 claims; independent lines? | C-EVIDENCE | Sec. II.C |
| P-8 | Are processing steps (envelope curves, projection, thresholds) described and robust? | C-PROCESSING | Figs. 2, 3 |
| P-9 | How many independent devices? | C-STATISTICS | Methods |
| P-10 | Do quantities carry uncertainties and calibration? | C-UNCERTAINTY | TBKT, Ic, Vd.c. |
| P-11 | Is TBKT supported by I-V power laws and consistent with R(T) (linear resistance vanishing)? Benchmark: universal-jump usage in ref. [22] [C-002] and the zero-resistance comparison in [C-001] | ad hoc (BKT) | Fig. 3b |
| P-12 | Is Ic shown to be depairing (current density against estimate, temperature scaling, direct jump to normal state)? Benchmark: the two tests in [C-001] | ad hoc (critical current) | Fig. 3d |
| P-13 | Is the rectified voltage consistent with the time average of the measured I-V for both polarities? Benchmark: d.c. I-V against a.c. rectification in [C-004] | ad hoc (rectification) | Figs. 1e, 2 |
| P-14 | Do 2ω and d.c. signals agree in magnitude when measured on the same drive? Benchmark: Eq. (1) of the paper and ordinary Fourier analysis (unverified as outside standard) | ad hoc (harmonics) | Fig. 1d,e |

No core card was dropped.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [22] Xu et al., Nat. Commun. 16, 6780 | basis of the TBKT/phase-stiffness method | pp. 2, 7, 14 | matches | none found in record lookup | high |
| [23] Zhang et al., Nat. Mater. 23, 356 | basis of angle-resolved nonreciprocity and its symmetry use | pp. 2, 3, 4, 6 | matches | none found | high |
| [33] Lyu et al., Nat. Commun. 12, 2703 | basis of the rectification readout | pp. 3, 4, 5 | matches | none found | high |
| [50] Grutter et al., PRB 114, 194505 | sole support for intrinsic magnetism in this compound (mechanism) | p. 12 | matches | none found | medium |
| [34] Gutfreund et al. | basis for vortex-asymmetry mechanism | pp. 3, 11, 12 | matches | none found | medium |
| [8], [14] Yuan & Fu; Daido et al. | theory of depairing nonreciprocity (finite momentum) | pp. 2, 12 | matches | none found | medium |
| [26] Chow et al. | Tc approaching 40 K | p. 2 | matches | none found | low |

Other references, background, low priority, record matches: [1]-[7], [9]-[12], [15], [16], [18]-[21], [24], [25], [27]-[32], [35]-[38], [41]-[46], [48]-[49], [52], [54]-[66] where they carry a DOI that was looked up ([48] and [17] and [43] and [51] found by title search; [13] found by title search). Not checked: [39], [40] (supplement placeholder), [47], [53].

**Placeholder citations.** [40]: "[URL will be inserted by publisher]". Refs [52]-[66] are cited only from the unavailable supplement.

**Relevant work not cited.** M. Xu et al., "Decoupled symmetries of phase coherence and pairing in Eu-doped infinite-layer nickelates", arXiv:2611.40196 (30 Nov 2026) [C-001]: same composition and the same d.c. vector-current quantities (TBKT(φ), Ic(φ), twofold against fourfold). A reader would expect it because it is the closest prior report of the paper's two benchmarks.
