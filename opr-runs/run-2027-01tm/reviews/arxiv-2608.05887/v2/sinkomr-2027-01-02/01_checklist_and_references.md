# Phase 1: Checklist and reference triage

Techniques central to the headline: synchrotron XRD with CDFS/CHOD; DFT slab and Wannier-centre analysis; DFT+DMFT; ionic-liquid gating; second-harmonic nonreciprocal transport; Hall/AHE. Ad hoc items are written for Wannier/Zak analysis, gating, second-harmonic transport, and AHE. No core card was dropped.

## A. Checklist

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, code and supplement available? | C-AVAILABILITY | whole paper |
| P-2 | Are uncertainties given, including systematic ones? | C-UNCERTAINTY | Figs. 3d, 4, 5 |
| P-3 | Are there controls and nulls that could falsify each effect? | C-CONTROLS | Figs. 4, 5 |
| P-4 | Are background subtraction and processing steps shown and justified? | C-PROCESSING | Figs. 3, 5d–f |
| P-5 | Is the evidence proportionate to the tier? | C-EVIDENCE | headline claims |
| P-6 | Do text, figures and methods agree? | C-CONSISTENCY | whole paper |
| P-7 | Are sample numbers and replication stated? | C-STATISTICS | films, crystals |
| P-8 | Is the bulk Zak phase (sum over all occupied bands) computed and reported? Benchmark: Hirayama et al. 2017 [C-002] | ad hoc | Fig. 2i |
| P-9 | Is electrostatic (not electrochemical) gating shown by reversibility and leakage? Benchmark: Leighton et al. 2022 [C-008] | ad hoc | Figs. 4, 5 |
| P-10 | Is a thermoelectric second harmonic from an out-of-plane gradient excluded? Benchmarks: Roschewsky et al. [C-007]; Sun et al. on FeSb2 Nernst [C-006] | ad hoc | Fig. 4d,e |
| P-11 | Is the nonreciprocal signal assigned to a specific interface (any inversion asymmetry allows it)? Benchmark: Tokura & Nagaosa [C-014] | ad hoc | Fig. 4 |
| P-12 | Is ferromagnetism shown by hysteresis above noise and separated from multicarrier Hall nonlinearity? Benchmark: unverified judgement | ad hoc | Fig. 5 |

## B. Reference triage

Record checks by `verify_citations.py` on the references with identifiers: 29 match, 1 flagged ([49], first-author diacritic "Grønbech" only). No notices were reported.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [22] Hirayama 2017 | basis of Zak-phase method | II | matches | high |
| [30] Xu et al. OAI | comparison; supports WCC placement; candidate list | II, III A, IV | matches | high |
| [24] Ohtsuka FeSi | analogue surface state | IV | matches | medium |
| [37] Xu ARPES | prior metallic surface states | III A | matches | medium |
| [38] Eo | prior surface conduction | III A | matches | medium |
| [35] Petrovic | c-axis thermal expansion | III B | matches | medium |
| [55]–[57] Hu | bulk doping threshold 0.2 e/f.u. | III D | matches | high |
| [50] Aoyagi | CHOD method | III B | matches | high |
| [45] Tomczak FeSi | correlation picture | III A, B | matches | medium |
| [60] Mazin | altermagnetism in FeSb2 | III D | matches | medium |
| [54] Tokura | nonreciprocity formula | III C | matches | medium |

Other references (background, low priority): [1], [2], [4], [18], [20], [21], [23], [32], [33], [44], [46], [49], [51]–[53], [59], [63] match; the rest were not checked (no identifier given in the reference list).

Placeholder citations: data-availability URL "https://...".

Relevant work not cited: Duong et al., Appl. Phys. Lett. 106, 032106 (2015), which reports anomalous Hall effect, negative magnetoresistance and MR hysteresis in ungated FeSb2 films on MgO [C-004]; a reader would expect it for any claim of gate-induced magnetism in such films.
