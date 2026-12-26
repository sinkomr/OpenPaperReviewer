# Phase 1: Checklist and reference triage

## Part A: Checklist

No user concerns (standard review). Core cards used: all seven. Dropped items: C-CONTROLS item 2 (blinding and randomization) and C-STATISTICS items 2–3 in their group-comparison sense (no significance tests are used; analysis-choice disclosure is kept as P-12).

Ad hoc items were written for four techniques: single-crystal XRD site refinement, atomic-resolution STEM-EDS, crystal-chemical valence assignment, and magnetometry with heat capacity. Their benchmark sources carry citation ids used later.

| # | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the main results available (CIFs, raw magnetization, EDS spectra)? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | methods |
| P-3 | Do headline quantities carry uncertainties, propagated into derived ones? | C-UNCERTAINTY | Tables 1–2, Figs. 4b, 5c |
| P-4 | Are compositions measured and reported for every sample? | C-UNCERTAINTY | all x |
| P-5 | Is there a comparison in which the claimed effect should be absent (x = 0 measured the same way)? | C-CONTROLS | Figs. 2–5 |
| P-6 | Is each ordinary alternative for a headline interpretation tested by measurement? | C-CONTROLS | H1, H4, H6 |
| P-7 | Are processing steps (line-profile integration, background subtraction, offsets, Debye subtraction) stated? | C-PROCESSING | Figs. 2a, 4, 5 |
| P-8 | Do conclusions survive reasonable changes of processing (fit range, background)? | C-PROCESSING | Figs. 4b, 5 |
| P-9 | Is more than one independent measurement behind each headline claim? | C-EVIDENCE | H1–H6 |
| P-10 | Are abstract and conclusion statements no stronger than the results? | C-EVIDENCE | abstract, p. 13 |
| P-11 | Do sample lists and values agree across text, tables, figures, SI and the published parent study? | C-CONSISTENCY | x = 0; x = 6.67 % |
| P-12 | Can derived numbers be recomputed from the stated inputs? | C-CONSISTENCY | Tables 1–2, Fig. 3c, Fig. 4c |
| P-13 | Do figures show what the text says, with units and offsets? | C-CONSISTENCY | Figs. 2a, 4a, 4d, 5 |
| P-14 | How many independent samples, crystals and areas stand behind each result? | C-STATISTICS | TEM, XRD, magnetometry |
| P-15 | Is the scatter in trends compatible with the measurement uncertainty, and are trends larger than it? | C-STATISTICS | Figs. 3c, 4b, 4c, 5c |
| P-16 | Can the refinement distinguish the species and models in question (Cr/Mn by X-rays; vacancy against a lighter substituent; occupancy against displacement parameters)? | ad hoc (XRD); benchmark: neutron refinement used for Cr sites in SrFe12-xCrxO19 [C-006] | p. 5–8 |
| P-17 | Is atomic-resolution EDS interpreted with probe scattering, delocalization and column multiplicity taken into account, and are site fractions quantified with uncertainty? | ad hoc (STEM-EDS); benchmark [C-009] | Fig. 2a |
| P-18 | Are assigned oxidation states consistent with charge neutrality, bond lengths and bond-valence sums? | ad hoc (crystal chemistry); benchmarks [C-002, C-003, C-004] | p. 11; Table S2 |
| P-19 | Is a ferrimagnetic manganese-oxide impurity excluded quantitatively? | ad hoc (magnetometry); benchmark [C-008] | Figs. 4a, 4d, S4 |
| P-20 | Is a spin-glass state established by more than a shift of one AC peak (size of the shift per decade, comparison samples, FC/ZFC or relaxation)? | ad hoc (magnetometry); benchmark [C-010] | p. 12 |
| P-21 | Is the lattice background for magnetic entropy justified, and are Cp values mutually consistent across the series? | ad hoc (heat capacity); unverified judgement | p. 12–13, Fig. 5 |

## Part B: Reference triage

Records of 70 of the 71 references were looked up by title and author search and their DOIs checked with the citation script on 2026-12-23. All DOIs found matched first author and year (three lookups that had returned HTTP 429 were repeated in Phase 7), and no retraction or correction notice was reported. Reference 44 (a 1997 workshop proceedings) was not found as cited (the nearest record is a different conference paper): not checked.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [40] Chen et al. 2025, parent study | Source of x = 0 data, structure type, Sb2 mixing, exchange hierarchy, magnetic comparison | throughout | matches (arXiv:2412.05944 opened) | high |
| [65] Shannon & Prewitt 1970 | Source of radii 0.615 and 0.645 Å | p. 8 | matches | medium |
| [66–68] Cr spinel studies | Sole support for Cr3+–O range 1.98–2.09 Å | p. 9 | match | medium |
| [69] Bastien et al. 2019 | Comparison for spin-glass behaviour | p. 12 | matches | low |
| [55] Le Bail 1988 | Method | p. 5 | matches | low |
| [53, 54] Sheldrick 2015; Walker & Stuart 1983 | Structure solution method | p. 4 | match | low (see below) |
| [26–28] | Support that disorder obscures intrinsic response | p. 2 | match | low (see below) |
| [34–37], [44–49] | SrCr9pGa12-9pO19 spin glass background | p. 2 | match except [44] (not checked) | low |
| [38, 39, 41–43] | M-type structure and cation order background | p. 2 | match | low |

Background, low priority, records match: [1–25], [29–33], [50–52], [56–64], [70, 71].

Observations from triage:

- **[26]** (Struck et al., Science 2011) reports a simulation of classical magnetism with cold atoms in a triangular optical lattice (abstract opened). It does not concern cation disorder. The point it is cited for is carried by the other references of the same group.
- **[54]** (Walker & Stuart 1983) is an empirical absorption-correction method (abstract opened). It is cited for structure solution and least-squares refinement. No absorption correction is described in the methods.
- **Duplicate entries:** [7]/[31], [15]/[33], [25]/[32] are the same works listed twice.
- **Placeholder:** the supplementary-data link on p. 14 is "xxxxxxx". "SCR_05124" is printed as the facility identifier.
- **Relevant work not cited:**
  - The 1984 neutron, Mössbauer and magnetization study of SrFe12-xCrxO19 (IEEE Trans. Magn., doi:10.1109/tmag.1984.1063553), which reports Cr3+ on the octahedral sites of the M structure. It is the direct precedent for H1 [C-006].
  - Dwight & Menyuk 1960 (doi:10.1103/PhysRev.119.1470): Mn3O4 orders ferrimagnetically at 41.9 K, close to the anomaly discussed on p. 10–12 [C-008].
