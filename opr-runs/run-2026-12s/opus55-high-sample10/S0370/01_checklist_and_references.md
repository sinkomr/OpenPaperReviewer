# Phase 1: Checklist and reference triage

## Part A: Checklist

No user concerns (standard review, automated run), so there are no `user` items.

### Core items

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results (XRD, M(T), M(H), ac χ, M(t), Cp, DFT outputs) available? | C-AVAILABILITY 1 | all figures; no statement in paper |
| P-2 | Is the analysis (Rietveld model, CW fit ranges, Tf extraction, power-law and VF fits, KWW fits, DFT supercells) described well enough to repeat? | C-AVAILABILITY 2 | Secs. II, III A–F; SI |
| P-3 | Does each headline quantity (a, TC, Tf, Tg, S, zν′, τ0, Ea/kB, T0, µeff, θP, Mmax, β, τr) carry an uncertainty with its origin? | C-UNCERTAINTY 1 | pp. 3, 6–10, Table I |
| P-4 | Are uncertainties carried into derived quantities (τ0 and zν′ given the choice of Tg; VF parameters given ν0)? | C-UNCERTAINTY 2 | pp. 8–9 |
| P-5 | Is magnetometer and temperature calibration, sample mass and demagnetization handling described? | C-UNCERTAINTY 3 | Figs. 4, 6, 7 |
| P-6 | Is there a measurement where the claimed glassy signature should be absent (e.g. relaxation above Tf, a field where freezing is suppressed) and is it shown absent? | C-CONTROLS 1 | Secs. III C–E |
| P-7 | Were analysis choices protected against expectation (fit ranges, Tg choice fixed beforehand)? | C-CONTROLS 2 | pp. 7–9 |
| P-8 | For the cluster-glass and disorder-driven interpretations, are the ordinary alternatives (domain-wall pinning/reorientation in a ferromagnet; off-stoichiometry; lattice-parameter change across the series) tested by a measurement? | C-CONTROLS 3 | H4, H5, H7, H8 |
| P-9 | Do the abstract and conclusion statements match specific results, with the same scope? | C-EVIDENCE 3 | abstract, Sec. IV |
| P-10 | Does more than one independent kind of measurement support each headline claim (e.g. disorder: XRD only?)? | C-EVIDENCE 2 | H1, H4, H8 |
| P-11 | Does any quoted value lie beyond an established limit (e.g. VF T0 above Tf; zν′ below the usual range; magnetization at 10 Oe beyond the demagnetization limit) without comment? | C-EVIDENCE 4 | pp. 8–9, Fig. 6 |
| P-12 | Are samples, values and units the same everywhere (TC 161/162 K; Tf 71/71.7/72.5/75 K; moments in Table S2 vs Fig. 7a; disorder model names main text vs SI)? | C-CONSISTENCY 1 | throughout |
| P-13 | Can derived numbers be recomputed from the values given (S, f = θP/TC, T0/Ea, Tholence ratio, µeff, unit conversions emu/g ↔ µB/f.u.)? | C-CONSISTENCY 2 | pp. 7–10, Table I |
| P-14 | Does each figure show what the text says, with correct axes and units (Fig. 4c axis; Fig. 5c,d abscissae; Fig. 7 M units; Fig. 6 direction of relaxation)? | C-CONSISTENCY 3 | Figs. 4–8 |
| P-15 | Is each step between raw data and quoted value described (Tf extraction from χ″, smoothing lines in Fig. 5, background in Rietveld)? | C-PROCESSING 1 | Figs. 1, 5 |
| P-16 | Are features robust to processing choices (Tg, ν0, CW fit window)? | C-PROCESSING 3 | pp. 7–9 |
| P-17 | Is the number of independent samples stated, and which sample each dataset comes from? | C-STATISTICS 1 | Sec. II |
| P-18 | Are fit uncertainties consistent with the scatter and the number of points (six Tf points over < 1 K with 1 K steps)? | C-STATISTICS 4 | Fig. 5 |

Dropped core items: C-STATISTICS 2 (no significance tests are used), C-STATISTICS 3 in its clinical sense (stopping rules) — its disclosure aspect is covered by P-7; C-PROCESSING 2 (raw vs processed side by side) is folded into P-1; C-CONSISTENCY 4 (duplicated panels): no two panels present the same-looking data as separate measurements, so not listed.

### Ad hoc items

Techniques used: powder XRD with superlattice-reflection analysis; EDX; DFT (VASP) with supercell antisite disorder and TB2J exchange; dc magnetization (ZFC/FC, Curie–Weiss, dM/dT, Arrott); ac susceptibility dynamics (Mydosh, power law, Arrhenius, Vogel–Fulcher, Tholence); magnetic relaxation (KWW); heat capacity. Ad hoc items were written for XRD disorder analysis, DFT disorder modelling, ac-susceptibility dynamics and glass-state tests, because the headline claims rest on them. None were written for EDX, Curie–Weiss or heat capacity; the core cards cover them.

| Id | Question | Benchmark | Applies to |
|---|---|---|---|
| P-19 | Is the degree of order quantified from superlattice intensity ratios (order parameters S and α from I200/I220 and I111/I220) or refined occupancies, and is the limited X-ray contrast of same-period elements addressed with a second technique (neutron, anomalous XRD, Mössbauer, EXAFS)? | ad hoc; Bainsla & Suresh, Appl. Phys. Rev. 3, 031101 (2016) [paper ref 5] | H1; Sec. III A |
| P-20 | Is Tf taken as a defined feature (e.g. the χ′ maximum) with an uncertainty, and is the Mydosh parameter compared with measured canonical (CuMn ≈ 0.005, AuMn ≈ 0.0045) and cluster-glass values? | ad hoc; Bag, Baral & Nath, PRB 98, 144436 (2018) [paper ref 34] | Sec. III D |
| P-21 | In the power-law fit, is Tg fixed independently (e.g. from dc data) or fitted with its uncertainty, given few points and a small Tf shift? | ad hoc; Malinowski et al., PRB 84, 024409 (2011) [paper ref 52] | Sec. III D; H9 |
| P-22 | Is the Vogel–Fulcher fit done in the form τ = τ0 exp[Ea/kB(Tf − T0)], with T0 < Tf, and are the parameters physically meaningful? | ad hoc; Topping & Blundell, J. Phys.: Condens. Matter 31, 013001 (2019) [paper ref 45]; Bag et al. [34] | Sec. III D; H9 |
| P-23 | Are glass-specific tests (memory/rejuvenation, aging with tw, dc-field dependence of Tf such as the AT line) used to separate a glass from domain dynamics in a ferromagnet or a re-entrant state? | ad hoc; Bag et al. [34] | H4, H5 |
| P-24 | Is random antisite disorder modelled by configurational averaging or a special quasirandom structure rather than a single ordered supercell? | ad hoc; Zunger, Wei, Ferreira & Bernard, PRL 65, 353 (1990), doi:10.1103/PhysRevLett.65.353 — unverified judgement (record only) | H2, H3, H10 |
| P-25 | Is the Heisenberg convention (spin normalization, double counting) stated for the Jij values? | ad hoc; He et al., Comput. Phys. Commun. 264, 107938 (2021) [paper ref 25] | Fig. 3 |

## Part B: Reference triage

The paper's 57 references were looked up with `verify_citations.py` (Crossref) after their DOIs were found by bibliographic search. Result: 54 records match; three flag a field. Ref. 1 is printed with year 2010, while the record gives 2011 (IEEE Trans. Magn. 47, 367; online 2010). Ref. 21's first-author check failed only on the accented "Rodríguez" in the extraction; the record agrees. Ref. 47, Mydosh's 1993 book, was matched to the 2014 CRC reprint. No record carries a correction, expression of concern or retraction notice.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [12] Gupta et al., PRB 107, 184408 (2023), FeRuMnGa | source of all FeRuMnGa numbers in Table I; comparison basis for H8 and Sec. G ranking of disorder | pp. 1–2, 4, 10–12, Table I | matches (doi:10.1103/physrevb.107.184408) | none | high |
| [9] Panda et al., J. Alloys Compd. 1061, 187369 (2026), FeRuMnSi | source of all FeRuMnSi numbers in Table I; "Fe–Fe interaction remains predominantly AFM"; site configuration | pp. 1–3, 6, 10–12, Table I | matches (doi:10.1016/j.jallcom.2026.187369) | none | high |
| [47] Mydosh, Spin Glasses (1993) | S ranges for spin glasses and superparamagnets | p. 8 | matches apart from edition year | none | medium |
| [51] Lago et al., PRB 86, 064412 (2012); [52] Malinowski et al., PRB 84, 024409 (2011) | canonical ranges zν′ 4–12, τ0 10⁻¹⁰–10⁻¹³ s | p. 8 | match | none | medium |
| [53] Kumar et al., PRB 103, 214427 (2021); [54] Paramanik et al., RSC Adv. 5, 47860 (2015) | cluster-glass τ0 range 10⁻⁷–10⁻¹⁰ s | p. 8 | match | none | medium |
| [55] Shtrikman & Wohlfarth, Phys. Lett. A 85, 467 (1981) | interpretation of T0 vs Ea/kB as coupling strength | p. 9 | matches | none | medium |
| [56] Tholence, Physica B+C 126, 157 (1984) | Tholence criterion | p. 9 | matches | none | medium |
| [34] Bag et al., PRB 98, 144436 (2018) | Tholence value for cluster glass; β | pp. 6, 9 | matches | none | medium |
| [45] Topping & Blundell, JPCM 31, 013001 (2019) | ac-susceptibility method | p. 7 | matches | none | medium |
| [5] Bainsla & Suresh, Appl. Phys. Rev. 3, 031101 (2016) | atomic radii Mn 127 pm, Ge 122 pm | p. 11 | matches | none | medium |
| [20] Varaprasad et al., Appl. Phys. Express 3, 023002 (2010) | "substitution of Ga in place of Ge tends to increase the degree of ordering" | p. 11 | matches | none | medium |
| [33] Gabay & Toulouse, PRL 47, 201 (1981) | coexistence of spin-glass and FM order | p. 6 | matches | none | medium |
| [57] Banerjee, Phys. Lett. 12, 16 (1964) | Arrott-slope criterion for second-order transition | p. 10 | matches | none | low |
| [25] He et al., TB2J (2021) | exchange-calculation method | p. 3 | matches | none | medium |
| [15] Şaşıoğlu et al., PRB 72, 184415 (2005) | TC tunable by field or pressure | p. 6 | matches | none | low |
| [40] Moriya (1985) | interpretation of µeff field dependence | p. 7 | matches (chapter DOI) | none | low |

Background, low priority, record checked: [1]–[4], [6]–[8], [10], [11], [13]–[19], [21]–[24], [26]–[32], [35]–[39], [41]–[44], [46], [48]–[50]. Only [1] (year 2010 vs 2011) differs from its record. [6] was found under a non-numeric PRB DOI (doi:10.1103/pfnb-pwmz) and matches.

### Incomplete or placeholder citations

- SI heat-capacity text cites "Fig. S1" for Cp(T); Fig. S1 is the crystal structures (SI p. 2, p. 4).
- Ref. [40] lists "T. Moriya et al." for a single-author monograph; cosmetic.
- Ref. [47] gives the book title twice and "280 (1993)" as a page; cosmetic.

### Relevant work not cited

- For VF and power-law analysis of the same data and the requirement that T0 lie below Tf, a reader would expect Souletie & Tholence, PRB 32, 516 (1985), which ref. [12] itself cites; record not opened in this run (unverified).
- For modelling random antisite disorder in DFT, special quasirandom structures (Zunger et al., PRL 65, 353 (1990)); record only in Phase 1, abstract reached and confirmed in Phase 7 [C-008].
