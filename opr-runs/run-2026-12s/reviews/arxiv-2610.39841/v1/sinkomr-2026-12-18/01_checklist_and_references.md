# Phase 1: Checklist and reference triage

## Part A: Checklist

Standard review: no user concerns, so no `user` items.

Techniques the paper uses: sputter growth and annealing; cross-sectional HAADF/EELS; VSM hysteresis loops; field-modulated FMR (damping); longitudinal spin Seebeck effect (SSE) in on-chip devices with Pt detector and Pt heater; temperature-dependent SSE; electrical resistance. Ad hoc items were written for the three that carry headline claims: FMR damping, SSE magnon-junction devices, and cross-sectional electron microscopy of epitaxy. Not written for VSM, resistance or growth (not carrying a headline by themselves).

Core-card items dropped: C-EVIDENCE item 4 (values beyond established limits): no quoted value lies beyond a limit; the damping of 2×10⁻³ is above the best YIG films, not below. Nothing else dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results (SSE loops, FMR spectra, VSM loops, TEM images) available, and does the paper say where? | C-AVAILABILITY 1 | whole paper; no statement given |
| P-2 | Is the analysis described well enough to redo it (MJR extraction, Hc extraction, FMR fits, Kittel/Gilbert fitting range)? | C-AVAILABILITY 2 | Figs. 3, 5, 6 |
| P-3 | Does each headline quantity carry an uncertainty, and is its origin stated (α, MJR, Hc, V_P, V_AP)? | C-UNCERTAINTY 1 | H3, H6, H7 |
| P-4 | Are uncertainties carried into derived quantities (22.5-fold ratio, MJR from V_P and V_AP)? | C-UNCERTAINTY 2 | H3, H6 |
| P-5 | Are calibrations described (field, voltage, temperature rise of the sample, film thickness after annealing)? | C-UNCERTAINTY 3 | Figs. 4-6 |
| P-6 | Is there a control in which the claimed effect should be absent (no Pt NPs, thick spacer, single-layer devices with the same spacer, non-magnetic spacer) and is it shown? | C-CONTROLS 1 | H2, H5, H6 |
| P-7 | Were randomization, blinding or a pre-fixed analysis rule used (here: a pre-fixed rule for V_AP and Hc)? | C-CONTROLS 2 | Fig. 6 |
| P-8 | For each headline interpretation (magnon transmission; coupling enhances MJR; epitaxy gives lower loss), is each ordinary alternative tested by measurement? | C-CONTROLS 3 | H5, H7, H8 |
| P-9 | Is every step from raw data to plotted number described (field-sweep offset removal in SSE, dV/dH differentiation and smoothing, Lorentzian fit)? | C-PROCESSING 1 | Figs. 3-6 |
| P-10 | Are unprocessed data shown next to processed for the key results (raw V_SSE against dV/dH)? | C-PROCESSING 2 | Figs. 4-6 |
| P-11 | Do the features the claims rest on (the dip in dV/dH, the position of V_AP) survive reasonable processing changes? | C-PROCESSING 3 | H6, H7 |
| P-12 | For each tier-3 claim, is the evidence exceptional? (No tier-3 claim: answer "not applicable".) | C-EVIDENCE 1 | all |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | H1-H8 |
| P-14 | Does each conclusion in the abstract and Conclusion trace to a result stated no more strongly than that result? | C-EVIDENCE 3 | abstract; Sec. 3 |
| P-15 | Are the same samples, compositions and values given everywhere (abstract, text, captions, SI)? | C-CONSISTENCY 1 | whole paper |
| P-16 | Can the quoted numbers be recomputed from the values given (22.5; 43%; lattice mismatch 0.057%)? | C-CONSISTENCY 2 | H3, H6 |
| P-17 | Do figures show what the text says (axes, units, labelled panels)? | C-CONSISTENCY 3 | Figs. 2-6, S3 |
| P-18 | Do separate measurements show different data (no repeated trace under two labels)? | C-CONSISTENCY 4 | Figs. 4e, 5, 6a |
| P-19 | Is the number of independent samples or devices stated for each result, and what counts as one? | C-STATISTICS 1 | all |
| P-20 | Are conclusions based on effect sizes with uncertainties, not on a threshold? | C-STATISTICS 2 | H3, H6, H7 |
| P-21 | Are analysis choices disclosed (which data points are shown; why no 5 nm MJR below 225 K; how the T-YIG Hc was read; the maximum over temperatures quoted as the headline)? | C-STATISTICS 3 | H6, H7 |
| P-22 | Does the scatter match the measurement (Fig. 3c linewidth points; MJR(T) points)? | C-STATISTICS 4 | Figs. 3c, 6b |
| P-23 | FMR damping (ad hoc): is α taken from a frequency range where linewidth against frequency is linear, with the zero-frequency intercept reported and non-Gilbert contributions considered? Benchmark: [28] Hauser et al. (abstract opened: reports α and linewidth at 9.6 GHz for epitaxial YIG); the practice that the item asks for (fit range, intercept, non-Gilbert terms) is standard FMR analysis recalled from the field, marked unverified judgement. | ad hoc | H3; Fig. 3c-d |
| P-24 | FMR damping (ad hoc): is the damping measured on the layer as it sits in the device stack (same layers below it), or on a stand-in? Benchmark: [8] Guo et al., where the junction stack itself was characterised. | ad hoc | H3, H4 |
| P-25 | FMR damping (ad hoc): is the comparison sample made like the thing it stands for (spacer, thickness, anneal), and do the comparisons carry uncertainties? Benchmark: [8] (NiO junction growth: YIG(100)/NiO(t)/YIG(60), oxygen anneal). | ad hoc | H3, H4 |
| P-26 | SSE magnon junction (ad hoc): are the switching peaks assigned to each layer by single-layer controls with the same spacer and detector, and a spacer that blocks magnons? Benchmark: [8] (controls YIG/NiO/Pt, NiO/YIG/Pt, YIG/Pt; MgO spacer). | ad hoc | H5 |
| P-27 | SSE magnon junction (ad hoc): is V_AP read at a plateau of a clean AP state, and is the ratio tied to a model of the two layers' contributions? Benchmarks: [8] Eq. 1, [16] MJR definition. | ad hoc | H5, H6, H9 |
| P-28 | SSE magnon junction (ad hoc): are the temperature dependences of the SSE coefficient of each YIG layer and of the spacer transport separated from the effect attributed to coupling? Benchmark: [8] Sec. 4-5 (T-dependent layer dominance, spacer decay). | ad hoc | H7 |
| P-29 | SSE magnon junction (ad hoc): is the SSE origin verified (I² dependence, angular dependence), with the temperature rise estimated, and is the ratio shown not to depend on the heating current? Benchmark: [8] Fig. 2. | ad hoc | H5, H6 |
| P-30 | Cross-sectional electron microscopy (ad hoc): is epitaxy shown over a representative area (large-area diffraction or XRD, Fourier transforms of each layer), not only atomic-resolution fields? Benchmark: [8] Fig. 1. | ad hoc | H1 |
| P-31 | Cross-sectional electron microscopy (ad hoc): is the composition of the spacer after annealing shown quantitatively, so that "paramagnetic GGG" can be asserted? Benchmark: [25] (spacer taken as GGG). | ad hoc | H1, H2, H7 |

Ad hoc benchmarks: [8] and [16] are opened in full text in this run; [25] and [28] at abstract level; P-23's practice standard is unverified judgement, as stated in the item.

## Part B: Reference triage

Record check: all 30 references with a DOI were looked up with `verify_citations.py` on 2026-12-18 (Crossref): every record matches the citation text (first author, year, title). Ref. [29] is a doctoral thesis without identifier: not checked. Notices: no correction, concern or retraction was reported for any record by the lookup.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [8] Guo et al., PRB 98, 134426 (2018) | comparison or benchmark (NiO magnon junction), basis of the junction concept and device | p. 3 intro; p. 10 | matches | high |
| [16] Zhang and Han, PRB 108, 104421 (2023) | theoretical basis of the near-100% magnon junction ratio prediction and the MJR definition | abstract; p. 3; p. 15 | matches | high |
| [17] Paladino and Maguire (1970) | sole support (with [18, 19]) for the statement about how coercivity differences arise in prior magnon valves and junctions | p. 3-4 | matches | high |
| [18] Rodziah et al. (2012) | same | p. 3-4 | matches | high |
| [19] Nazlan et al. (2014) | same | p. 3-4 | matches | high |
| [25] Zhu et al., Adv. Phys. Res. (2023) | basis of the GGG-spacer concept and of the GGG magnon transport length (7 nm) used for the thick-GGG control | p. 3; p. 7 | matches | high |
| [20] Wu et al. PRB 93, 060403(R); [21] Bhoi et al.; [22] Schmidt et al. | one of several supports for the statement that degraded crystalline quality hinders magnon transport by increasing damping | p. 3 | match | medium |
| [23] Onbasli et al.; [24] Aldosary et al. | source of the 0.057% lattice mismatch | p. 3 | match | medium |
| [26] Lee and Kim; [27] Ly et al. | basis of Pt dewetting during annealing | p. 3, 6 | match | medium |
| [28] Hauser et al.; [29] Woltersdorf thesis; [30] Ding et al. | basis of the FMR analysis (Kittel and Gilbert fits) | p. 8-9 | [28], [30] match; [29] not checked | medium |
| [31] Arsad and Ibrahim, JMMM 462, 70 (2018) | support for "coercivity of YIG films is expected to increase monotonically as temperature decreases" (baseline of the coupling argument); sol-gel YIG with grains under 12 nm | p. 13 | matches | medium |
| [5] Wu et al.; [6] Vilela et al.; [7] Truong et al.; [9] Guo et al.; [10] He et al.; [1]-[4]; [11]-[15] | background (magnonics, magnon valves, transistors) | pp. 3-4 | all match | low |

Background references with a record mismatch, not found or with a notice: none.

Incomplete or placeholder citations in the text: none found; every bracketed number maps to an entry. Ref. [28][30] is cited as "[28][30]" in one place and "[28–30]" elsewhere (form only).

Relevant work not cited, where a specific source can be named:

- Oyanagi et al., "Efficient spin transport in a paramagnetic insulator", arXiv:1811.11972 (abstract opened): spin transport in GGG over micrometres at low temperature, persisting to 100 K, with spin diffusion length 1.8 ± 0.2 µm at 5 K. A reader would expect it because the paper's T-dependent SSE runs from 325 K to 50 K through a GGG spacer, and the spacer's transport changes strongly with temperature. Goes through verification as C-005 (Phase 4).

## Reading list for Phase 4 (fixed here and extended after Phase 2)

[8], [16], [25] (full text or abstract opened), [17], [18], [19] (the prior-art statement; [17] abstract, [18] and [19] only titles reachable), and the uncited Oyanagi et al. (abstract). [31] is checked for access.
