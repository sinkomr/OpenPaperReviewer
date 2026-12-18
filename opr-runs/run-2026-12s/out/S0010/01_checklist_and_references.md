# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper's headline rests on: (1) magnetron-sputter growth and 800 °C annealing of YIG/GGG/Pt stacks; (2) cross-sectional HAADF-STEM and EELS; (3) VSM hysteresis; (4) field-modulated broadband FMR (Kittel and linewidth fits); (5) longitudinal spin Seebeck effect (SSE) in on-chip-heated Pt/YIG devices, with the magnon junction ratio (MJR) extracted from the loops. Ad hoc items below cover techniques 4 and 5 and the heterostructure's magnetic reversal (technique 3 as used to identify the AP state). STEM is covered by core items and by P-18. Growth and annealing are covered by core items.

### Core cards

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results (SSE loops, FMR fits, VSM loops, HAADF images) available, and is a data statement given? | C-AVAILABILITY 1 | whole paper, pp. 16-18 |
| P-2 | Is analysis detail enough to repeat: fit functions, field ranges, how V_AP is located in a noisy derivative? | C-AVAILABILITY 2 | MJR extraction p. 14, FMR p. 8 |
| P-3 | Does each headline quantity (alpha, MJR, Hc(T), linewidths) carry an uncertainty, with its origin stated? | C-UNCERTAINTY 1 | Figs. 3, 6 |
| P-4 | Are uncertainties propagated into derived quantities (alpha ratio 22.5, MJR)? | C-UNCERTAINTY 2 | p. 9, p. 15 |
| P-5 | Is calibration described: field calibration, heating power/thermal gradient, voltage offsets? | C-UNCERTAINTY 3 | Methods, p. 17 |
| P-6 | Is there a control in which the claimed effect is absent (an effect of Pt NPs or of the heater/detector rather than of transmission through the spacer)? | C-CONTROLS 1 | Figs. 2, 4, 6; Fig. S3 |
| P-7 | Were expectation-shaping steps taken (blind extraction of V_AP, fixed rules)? | C-CONTROLS 2 | p. 14 |
| P-8 | Is each ordinary alternative to the headline interpretations tested by a measurement rather than argued? | C-CONTROLS 3 | D-05, E-09 |
| P-9 | Is every processing step between raw data and plotted result described (derivative smoothing, offsets, symmetrisation, linewidth fit function)? | C-PROCESSING 1 | Figs. 3-6 |
| P-10 | Are raw data shown next to processed data for the MJR (raw V(H) vs derivative)? | C-PROCESSING 2 | Figs. 4-6 |
| P-11 | Do the features the claims rest on survive changes of processing parameters (derivative window, choice of V_AP field)? | C-PROCESSING 3 | Fig. 6 |
| P-12 | Is the strength of the evidence proportionate: the coupling mechanism claim is new (tier 3); is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | E-09 |
| P-13 | Does more than one independent measurement support each headline claim (e.g., coupling from SSE and independent magnetometry)? | C-EVIDENCE 2 | E-group |
| P-14 | Does each abstract/conclusion sentence trace to a result stated no more strongly than the result? | C-EVIDENCE 3 | Abstract (p. 2), Conclusion (p. 16) |
| P-15 | Does any plotted value lie beyond an established limit (e.g., gamma against ge, alpha against the best YIG)? | C-EVIDENCE 4 | Fig. 3 |
| P-16 | Are samples and values consistent across abstract, text, captions, supplement (Hc, MJR, thicknesses, interdiffusion description)? | C-CONSISTENCY 1 | Figs. 1, S2, 6; p. 5 |
| P-17 | Can the quoted numbers be recomputed (22.5, 43%, linewidth/alpha relation)? | C-CONSISTENCY 2 | pp. 9, 15 |
| P-18 | Do the figures show what the text says (e.g., "four peaks", "AP state" plateaus, scale bars, axes)? | C-CONSISTENCY 3 | Figs. 1, 4, 5 |
| P-19 | Where panels are separate measurements, do they show separate data? | C-CONSISTENCY 4 | Figs. 4e, 5 |
| P-20 | Is the number of independent samples/devices behind each result stated? | C-STATISTICS 1 | Figs. 4-6 |
| P-21 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | MJR, alpha |
| P-22 | Are analysis choices (selection of the "maximum" MJR, which T points are shown, handling of undefined MJR) disclosed? | C-STATISTICS 3 | p. 15 |
| P-23 | Is the scatter in the data compatible with the stated uncertainties (FMR linewidth vs f)? | C-STATISTICS 4 | Fig. 3c, d |

All seven core cards apply; no core item was dropped.

### Ad hoc items

| Id | Question | Source | Where |
|---|---|---|---|
| P-24 | FMR damping: is alpha extracted from a linewidth-vs-frequency fit over a range with reliably linear behaviour, with the inhomogeneous term separated, and is Gilbert damping (not the linewidth) the quantity compared? Benchmark: alpha of the best sputtered and PLD YIG films, e.g. 2.2e-4 (Onbasli) and 6e-5 (Hauser). | ad hoc; benchmark Hauser et al. Sci. Rep. 6, 20827 (2016); Onbasli et al. APL Mater. 2, 106102 (2014) | Fig. 3 |
| P-25 | Kittel analysis: are Ms - Ha (effective magnetization) and g reported and compared with bulk YIG (mu0Ms ≈ 175 mT) as a check on film composition and strain? | ad hoc; benchmark Onbasli et al. (near-bulk Ms of 135 emu/cm^3 reported in the abstract) | Fig. 3b |
| P-26 | SSE in magnon valve/junction geometry: does the paper separate the local SSE of the top layer from the transmitted contribution of the bottom layer (J_P/AP = J_T ± a J_B), so that the P/AP change can be assigned to the spacer? Benchmark: Guo et al. PRB 98, 134426 (2018), Eq. (1). | ad hoc; benchmark Guo et al. (opened) | Figs. 4-6 |
| P-27 | SSE signature checks: linear-in-power (I^2) heating, field-angle dependence, and absence of Joule heater-induced Nernst/ordinary Hall voltage. | ad hoc; benchmark Guo et al. PRB 98, 134426 (2018), Fig. 2(d) and text | Fig. 4c, d |
| P-28 | Magnetic reversal assignment: is the layer identity of each switching event in a two-step loop established (e.g. by reference films), and is the AP state shown to be a collinear antiparallel state (plateau in M) rather than a partial reversal? | ad hoc; judgement, no external benchmark (unverified judgement) | Figs. 2, 4, 5 |

## Part B: Reference triage

Records: all 30 references with a DOI (all except [29], a PhD thesis) were looked up with `scripts/verify_citations.py` on 2026-12-18. Result: 30 matches (first author, year, title). Notice found: [4] has a correction on its record (doi:10.1063/5.0231577). No other notice found.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [16] Zhang, Han, PRB 108, 104421 (2023) | theoretical basis of "near-100% MJR" and source of the MJR definition | Abstract; p. 3; p. 14 | matches | none | high |
| [8] Guo et al., PRB 98, 134426 (2018) | basis of the comparison with NiO junctions; basis of the SSE geometry and of "magnon junction"; benchmark for MJR | pp. 3, 10-11 | matches | none | high |
| [25] Zhu et al., Adv. Phys. Res. 3, 2300073 (2023) | sole support that paramagnetic GGG carries spin at room temperature; transport length | p. 4, p. 7 | matches | none | high |
| [17]-[19] Paladino & Maguire (1970); Rodziah et al. (2012); Nazlan et al. (2014) | sole support for the statement that in most previously reported magnon valves and magnon junctions the AP configuration "was realized by exploiting differences in coercivity arising from variations in crystalline quality induced by the lattice-mismatched spacer" | pp. 3-4 | matches | none | high (sole support for a premise of the abstract; read as one group) |
| [31] Arsad, Ibrahim, JMMM 462, 70 (2018) | support for "coercivity of YIG films is expected to increase monotonically as temperature decreases" | p. 12 | matches | none | medium |
| [24] Aldosary et al., APL 108, 242401 (2016) | lattice mismatch 0.057% (with [23]); precedent for YIG epitaxy over a Pt layer on GGG | p. 4 | matches | none | medium |
| [23] Onbasli et al., APL Mater. 2, 106102 (2014) | lattice mismatch 0.057%; benchmark for YIG damping | p. 4 | matches | none | medium |
| [28], [30] Hauser et al. (2016); Ding et al. (2020) | FMR methods and gamma, alpha reference values | p. 8 | matches | none | medium |
| [5], [8]-[10] | SSE characteristic (I^2, angle) comparison; magnon junction effect | pp. 10-11 | matches | none | medium |
| [26], [27] Lee & Kim (2007); Ly et al. (2023) | Pt dewetting into nanoparticles | pp. 4, 5 | matches | none | medium |
| [20]-[22] | "degraded crystalline quality severely hinders efficient magnon transport by increasing magnetic damping" | p. 4 | matches | none | medium |

Background, low priority, record matches and no notice: [1]-[3], [4] (record carries a correction, doi:10.1063/5.0231577, not relevant to any claim), [6], [7], [11]-[15]. [29] (PhD thesis, Woltersdorf) has no identifier: not checked.

### Incomplete or placeholder citations in the text

- pp. 3-4: "[17–19]" cited for a statement about magnon valves and junctions, but the reference list entries [17]-[19] concern polycrystalline YIG ceramics (see Phase 4).
- p. 8: gamma values said to be in "excellent agreement with previously reported values.[28][30]" with no values quoted.
- p. 9: [28]-[30] cited for the FMR relations; [29] is an unpublished-type thesis with no page.
- No missing-entry citations or "[ref]" placeholders found.

### Relevant work not cited

- Guo et al., Nat. Electron. 3, 304 (2020), is cited ([9]); Guo et al. [8] report junctions in which the AP-state voltage is cancelled to zero at a critical temperature (opened). The paper does not compare its MJR with these earlier results.
- No further uncited source is named here.

## Reading list for Phase 4 (fixed in Phase 2 to follow)

[16], [8], [25], [17]-[19], [31].
