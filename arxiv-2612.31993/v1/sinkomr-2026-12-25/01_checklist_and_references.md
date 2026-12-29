# 01 Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply):

- P-1 (C-AVAILABILITY) Are M(H) data available? — whole paper.
- P-2 (C-AVAILABILITY) Can the detrending and Monte Carlo be rewritten from the description? — SI-6, SI-8.
- P-3 (C-UNCERTAINTY) Do λsm, n, H values and Jc carry propagated uncertainties? — pp. 3-8, SI-7.
- P-4 (C-UNCERTAINTY) Is the magnetometer and its field calibration described? — p. 4.
- P-5 (C-CONTROLS) Is there a comparison where the matching peaks should be absent and are? — Y.
- P-6 (C-CONTROLS) Are ordinary alternatives (instrument steps, flux jumps, noise) tested? — Figs. 2, 3.
- P-7 (C-PROCESSING) Is the baseline procedure complete and does the result survive other choices? — SI-6.
- P-8 (C-PROCESSING) Are plotted model values processed (offsets, omitted points)? — Fig. 4a.
- P-9 (C-EVIDENCE) Is the tier-3 evidence strong enough (several crystals, predicted positions)? — abstract.
- P-10 (C-CONSISTENCY) Same samples and values everywhere? — Tc, phase, ratios, Hirr.
- P-11 (C-CONSISTENCY) Do derived numbers recompute? — n, f, XPS, Jc, dimensions.
- P-12 (C-CONSISTENCY) Do figures show what the text says? — Figs. 1-4, SI.
- P-13 (C-STATISTICS) How many crystals, loops and SAED areas? — whole paper.

No user concerns. Core-card items on randomisation/blinding were dropped.

Ad hoc items (techniques: bulk magnetometry/matching effect; electron diffraction; Bean and Dew-Hughes analysis; lattice Monte Carlo). Items are written for these four:

- P-14 Are matching fields predicted from an independently measured pinning-lattice density, H = kΦ0/area? Benchmark: C-001 (Field et al. 2002).
- P-15 Is the diffraction satellite spacing consistent with the real-space period? Benchmark: reciprocal-space definition (unverified judgement).
- P-16 Do magnetisation, sample volume and Bean-model Jc agree? Benchmark: C-005 (Bean 1964; abstract only).
- P-17 Are Fp scaling exponents reported with the scaling field? Benchmark: C-006 (Koblischka & Muralidhar 2016).
- P-18 Does the Monte Carlo output follow from the stated energy function? Benchmark: none needed (recomputation).

## Part B: Reference triage

Records were compared with Crossref through scripts/verify_citations.py (DOIs found by bibliographic search). No retraction or correction notice was reported for any record checked.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [40] Harada 1996 | matching / fractional filling basis | pp. 2, 7 | matches | high |
| [41] Field 2002 | matching; FK physics | pp. 2, 8 | matches | high |
| [59] Reichhardt 1998 | basis of model | p. 7 | matches | high |
| [58], [60]-[62] | basis of model | p. 7 | match | medium |
| [44] Fisher & Fisher 1982 | cited for SAED; FK physics | pp. 3, 8 | matches | medium |
| [45] O'Mahony 2022 | origin of modulation | p. 4 | matches | medium |
| [9]-[13] | gap modulation with structural period | p. 2 | match; [10] venue mismatch | medium |
| [49] Bean 1964 | Jc method | p. 4 | matches | medium |
| [55] Wördenweber 1999 | δl/δTc criterion | p. 5 | mismatch (author printed "W. Roger"; no title) | medium |
| [56] Koblischka 2016 | δl/δTc criterion | p. 5 | matches | medium |

Background, low priority: [1]-[8], [14]-[39], [42], [43], [46]-[48], [50]-[54], [57], [63], [64]. Problems: [10] is printed as Science 105, 3203 but is PNAS 105, 3203; [54] repeats [29] with another year; [46] and [47] were not checked (no record confirmed). The other records match or were found by title search.

Incomplete citations: none with placeholders.

Relevant work not cited: E. Giannini et al., IEEE Trans. Appl. Supercond. 15, 3102 (2005) (C-007), single-crystal Bi-2223 with Tc up to 111 K and its modulation; a reader would expect it for a claim about Bi-2223 crystals.

## Sources consulted by this review

| Id | Source | Identifier | URL read | Access |
|---|---|---|---|---|
| C-001 | Field et al., PRL 88, 067003 (2002) | doi:10.1103/PhysRevLett.88.067003 | https://arxiv.org/pdf/cond-mat/0003415 | full_text |
| C-002 | Reichhardt, Olson, Nori, PRB 57, 7937 (1998) | doi:10.1103/PhysRevB.57.7937 | https://arxiv.org/pdf/cond-mat/9801020 | full_text |
| C-003 | Andersen, Hirschfeld, Slezak, PRB 76, 020507 (2007) | doi:10.1103/PhysRevB.76.020507 | https://arxiv.org/pdf/0704.3673 | full_text |
| C-004 | Poccia et al., Phys. Rev. Materials 4, 114007 (2020) | doi:10.1103/PhysRevMaterials.4.114007 | https://arxiv.org/pdf/2007.13668 | full_text |
| C-005 | Bean, Rev. Mod. Phys. 36, 31 (1964) | doi:10.1103/RevModPhys.36.31 | https://api.openalex.org/works/doi:10.1103/revmodphys.36.31 | abstract |
| C-006 | Koblischka, Muralidhar, Int. J. Mod. Phys. B 30, 1630017 (2016) | doi:10.1142/S0217979216300176 | https://arxiv.org/pdf/1312.1056 | full_text |
| C-007 | Giannini et al., IEEE Trans. Appl. Supercond. 15, 3102 (2005) | doi:10.1109/TASC.2005.848968 | https://api.openalex.org/works/doi:10.1109/tasc.2005.848968 | abstract |
| C-008 | Harada et al., Science 274, 1167 (1996) | doi:10.1126/science.274.5290.1167 | https://api.openalex.org/works/doi:10.1126/science.274.5290.1167 | abstract |
| C-009 | O'Mahony et al., PNAS 119, e2207449119 (2022) | doi:10.1073/pnas.2207449119 | https://api.openalex.org/works/doi:10.1073/pnas.2207449119 | abstract |
| C-010 | Fisher, Fisher, PRB 25, 3192 (1982) | doi:10.1103/PhysRevB.25.3192 | https://api.openalex.org/works/doi:10.1103/physrevb.25.3192 | abstract |
| C-011 | Wördenweber, Rep. Prog. Phys. 62, 187 (1999) | doi:10.1088/0034-4885/62/2/003 | https://api.openalex.org/works/doi:10.1088/0034-4885/62/2/003 | abstract |
| C-012 | Slezak et al., PNAS 105, 3203 (2008) | doi:10.1073/pnas.0706795105 | https://api.openalex.org/works/doi:10.1073/pnas.0706795105 | abstract |

The checklist cards' own benchmark sources were not opened in this run and are not relied on for any finding.
