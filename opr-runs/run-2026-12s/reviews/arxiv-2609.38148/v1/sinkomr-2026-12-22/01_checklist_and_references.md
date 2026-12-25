# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques with ad hoc items: (i) tunnel-diode-resonator penetration depth on thin films; (ii) gap-structure inference from λ(T); (iii) BKT / phase-stiffness analysis. Dropped core items: C-CONTROLS 2 (blinding/randomization, not applicable), C-STATISTICS 2 (no significance tests), C-CONSISTENCY 4 is kept.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data available, with identifier or reason? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2 | Sec. III |
| P-3 | Are uncertainties stated on λ, n, Tc? | C-UNCERTAINTY 1 | Figs. 3–6 |
| P-4 | Are calibration uncertainties carried into derived values? | C-UNCERTAINTY 2 | λ(T), ρs |
| P-5 | Is the calibration of f TDR (scale, offset, geometry) described? | C-UNCERTAINTY 3 | Sec. III, VII |
| P-6 | Is there a control where the effect should be absent (bare substrate, bare FeTe, Te-free cap)? | C-CONTROLS 1 | interface origin |
| P-7 | Are ordinary alternatives to each headline interpretation tested? | C-CONTROLS 3 | gap, breadth |
| P-8 | Is every processing step (background, normalization, fitting) described? | C-PROCESSING 1 | Δf→χ→λ |
| P-9 | Are raw data shown for headline results? | C-PROCESSING 2 | Fig. 1 |
| P-10 | Do results survive reasonable processing choices? | C-PROCESSING 3 | χ0, fit window |
| P-11 | Is evidence in proportion to tier? | C-EVIDENCE 1 | headline claims |
| P-12 | More than one independent line per headline claim? | C-EVIDENCE 2 | headline claims |
| P-13 | Do conclusions match results? | C-EVIDENCE 3 | abstract, Sec. VI |
| P-14 | Do values conflict with established limits or other measurements? | C-EVIDENCE 4 | λ(0) |
| P-15 | Are samples and values the same everywhere? | C-CONSISTENCY 1 | throughout |
| P-16 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | Tables I, II, Eqs. |
| P-17 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 3–6 |
| P-18 | Do separate panels show different data? | C-CONSISTENCY 4 | Figs. 1, 5, 6 |
| P-19 | Is the number of independent samples per conclusion stated? | C-STATISTICS 1 | overlayer comparison |
| P-20 | Are analysis choices (fit window, χ0 per sample) disclosed? | C-STATISTICS 3 | Figs. 4, 6 |
| P-21 | Does scatter fit the measurement? | C-STATISTICS 4 | Fig. 4a |
| P-22 | Is the TDR frequency shift separated from non-superconducting background and calibrated against the geometry, including a reference response? (benchmark: Prozorov & Kogan, Rep. Prog. Phys. 74, 124505 (2011), not opened: unverified judgement) | ad hoc (i) | Sec. III |
| P-23 | Is the absolute λ(0) fixed by a measurement rather than assumed? (benchmark: independent λ(0) measurement, C-001) | ad hoc (i) | Sec. III |
| P-24 | Are the gap conclusions drawn with fit uncertainty, down to low enough t, and with alternatives (inhomogeneity, multigap, phase fluctuations) modelled? (benchmark: C-001) | ad hoc (ii) | Sec. IV |
| P-25 | Is the BKT estimate consistent with the thickness and λ used elsewhere, with a universal-jump or I–V test? (benchmark: C-003) | ad hoc (iii) | Sec. V |

## Part B: Reference triage
Record checks used Crossref and the arXiv API in this run. Crossref search replies were partly rate limited.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [30] Li et al., arXiv:2609.08116 | sole/main support for FeTe exponent, inhomogeneity; comparison | Secs. I, IV, VI | matches | none | high |
| [29] Yan et al., Nature 652, 342 (2026) | FeTe superconducts, 13.5 K | I, IV, VI | matches | none found | high |
| [27] Yan et al., Adv. Mater. 38, e20598 (arXiv:2412.09354) | sample basis, CrTe2/FeTe | I, II, VI | arXiv version found; journal record not checked | none found | high |
| [26] Yan et al., arXiv:2607.17539 | background list | I | matches | none | medium |
| [82] Kogan et al., PRB 88, 224508 (arXiv:1310.6970) | theory basis for Born argument | IV | matches | none | high |
| [79] Hirschfeld & Goldenfeld, PRB 48, 4219 | theory basis, Eqs. 1–2 | IV | matches | none | high |
| [18] He et al., Nat. Commun. 5, 4247 (arXiv:1309.6040) | BKT comparison number | V | matches | none found | high |
| [56] Lin et al. (arXiv:2503.22888) | m* = 46 in Table I | Table I | arXiv version found; journal fields not checked | none found | high |
| [57] Tamai et al., PRL 104, 097002 | m* support | Table I | matches | none found | medium |
| [58] Tsukada et al., JPSJ 80, 023712 | n for FeTe | Table I | matches | none found | medium |
| [61] Kamenskyi et al., Crystals 10, 722 | m* Bi2Te3 | Table I | matches | none found | low |
| [86] Shi et al., PRMaterials 8, 024802 | "cuprates" broad transitions | VI | record matches; title is on infinite-layer nickelates | publisher correction (Crossref updated-by) | medium |
| [90] Chen et al., Sci. Adv. 4, eaat1084 | twofold symmetry | VI | matches | none found | low |
| [83] Tkáč et al., npj 2D Mater. Appl. 8, 52 | inhomogeneity at interface | IV, VI | matches | none found | low |
| [84] Nelson & Kosterlitz, PRL 39, 1201 | universal jump | V | matches | none found | low |
| [28] Yao et al., APL Mater. 13, 011116 | Te stoichiometry | I, VI | matches | none found | medium |

Background, low priority, record not individually checked (no identifier printed): [1–17], [19–25], [31–55], [59], [60], [62–78], [80], [81], [85], [87–89]. No mismatch was found among those looked up.

Incomplete citations: none seen. [56] is listed as "Nature Communications (2025)" without volume or article number.

Relevant work not used: the measured λ(0) in [30] is cited but not compared with the calibration input; the double-coil mutual-inductance stiffness measurements on FeTe bilayers in [26] are not discussed.
