# Phase 1: Checklist and reference triage

## Part A: Checklist

### Techniques the paper uses

1. Powder X-ray diffraction with Pawley refinement (phase identification only).
2. SQUID magnetometry, ZFC/FC at 100 Oe, Curie–Weiss analysis (sample A).
3. Time-of-flight neutron powder diffraction (WISH) with Rietveld refinement of the nuclear structure and a refinement of the magnetic structure on temperature-subtracted data (the technique the headline rests on).
4. Metropolis Monte Carlo: a lattice-gas vacancy MC (from Ref. 27) and a classical Heisenberg spin MC with simulated annealing (the second headline).

Ad hoc items were written for 2 (the Curie–Weiss and T$_C$ analysis), 3 and 4. Technique 1 supports only phase identification; no item was written for it. Each ad hoc item names a benchmark source, listed in the table at the end of Part A (AC-n); the records of all of them were confirmed by identifier lookup in this phase, and the sources are opened in Phase 7 only where a finding rests on them. Until then, each is a recorded standard reference, and the items are marked "unverified judgement" where no source was read.

### Core-card items

| Item | Question (short) | Source | Applies at |
|---|---|---|---|
| P-1 | Are data behind the main results available, with an identifier? | C-AVAILABILITY 1 | Acknowledgements p. 8; SQUID and MC data |
| P-2 | Is the analysis code available, or the analysis described precisely enough to repeat? | C-AVAILABILITY 2 | Sec. 2.4 (subtraction, refinements), Sec. 2.5 (MC) |
| P-3 | Does each headline quantity carry an uncertainty and a stated way it was obtained? | C-UNCERTAINTY 1 | Table 2, Sec. 3.2.3 moments, T$_C$ values, MC results |
| P-4 | Are uncertainties carried into derived quantities (moment scale, molar mass, hydration)? | C-UNCERTAINTY 2 | C and $\Theta_{CW}$ (z = 5), moments (scale from a nuclear model without water) |
| P-5 | Is calibration of each instrument described? | C-UNCERTAINTY 3 | SQUID, WISH normalisation, PXRD |
| P-6 | Is there a control in which the claimed effect should be absent, and is it shown absent? | C-CONTROLS 1 | NPD: 40 K reference; no non-magnetic isostructural reference; MC: random-vacancy reference |
| P-7 | For each headline interpretation, is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | Sec. 3.2.3 (ferro vs ferri), Sec. 3.2.2 (magnetostriction), Sec. 3.3 (origin of (100) feature) |
| P-8 | Is each processing step from raw data to plotted result described (subtraction, scaling, fit)? | C-PROCESSING 1 | Sec. 2.4, Fig. 5b,c |
| P-9 | Is unprocessed data shown or available for the key results? | C-PROCESSING 2 | Fig. 3b,c (nuclear); Fig. 5b (only the difference pattern); raw data DOI |
| P-10 | Do the claimed features survive reasonable changes to processing choices? | C-PROCESSING 3 | T$_C$ fit range (Sec. 3.2.3), Curie–Weiss window (Sec. 3.2.1), subtraction reference (40 K) |
| P-11 | Is the evidence stronger for exceptional claims than routine ones? | C-EVIDENCE 1 | H-8 (the broadest generalisation, drawn from a simplified model) |
| P-12 | Does each headline claim rest on more than one independent measurement? | C-EVIDENCE 2 | H-1 (NPD + SQUID), H-3 (one technique), H-7 (MC only) |
| P-13 | Does each conclusion in the abstract and Sec. 4 correspond to a result in the body, no more strongly? | C-EVIDENCE 3 | Abstract; Sec. 4 |
| P-14 | Does any value lie beyond an established limit, and is it commented on? | C-EVIDENCE 4 | μ$_{Cr}$ = 3.13 μ$_B$ vs 3 μ$_B$ (p. 5); C-N bond at constraint limit (p. 4) |
| P-15 | Are the same samples and values stated consistently everywhere? | C-CONSISTENCY 1 | Samples A / A–E; z; lattice parameter (PXRD vs NPD); T$_C$ values; abstract vs PDF |
| P-16 | Can derived numbers be recomputed from the values given? | C-CONSISTENCY 2 | f, total moment, bond lengths, coordination number, percolation threshold |
| P-17 | Does each figure show what the text says, with labelled axes and units? | C-CONSISTENCY 3 | Fig. 3 (bank labels), Fig. 5c (√I vs "integrated intensity"), Fig. 6, Fig. 7 |
| P-18 | Where panels are separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 3b vs 3c; Fig. 5b vs Fig. 3b; Fig. 7 insets |
| P-19 | Is the number of independent samples stated, with the unit of replication? | C-STATISTICS 1 | One SQUID sample; combined A–E NPD sample; MC: 30 configurations |
| P-20 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | MC "very slightly", "minor", "small" with no number; T$_C$ comparisons |
| P-21 | Are analysis choices (data shown, ranges, exclusions) disclosed? | C-STATISTICS 3 | Which banks shown; T$_C$ fit points; choice of (A, logB); Curie–Weiss window |
| P-22 | Does the scatter fit the measurement (error bars vs spread, curve vs data)? | C-STATISTICS 4 | Fig. 5a (15 points, spread vs ±0.0005 Å), Fig. 5c, Fig. 7 |

**Dropped as not applicable:** C-CONTROLS 2 (randomisation and blinding of data collection and analysis) does not apply to a structural and magnetic characterisation of one powder sample. C-PROCESSING 1–3 are kept. All other card items are kept.

### Ad hoc items

| Item | Technique | Question | Where | Benchmark |
|---|---|---|---|---|
| P-23 | NPD | Is the magnetic intensity separated from temperature-dependent nuclear intensity (Debye–Waller change, adsorbed He, water order) with the subtraction scale stated? | Sec. 2.4, 3.2.3 | AC-1 |
| P-24 | NPD | Are alternative magnetic models (other irreps, antiparallel Co/Cr) fitted and compared with fit statistics, and is the quality of fit (R-factors, χ²) given for the magnetic refinement? | Sec. 3.2.3, Fig. 5b | AC-1, AC-2 |
| P-25 | NPD | Are Co and Cr moments separately determined by the reflections used, are form factors stated, and do the quoted uncertainties include systematic error from the nuclear scale? | Sec. 2.4, 3.2.3 | AC-1 |
| P-26 | NPD | Is the nuclear model adequate to set the absolute scale (interstitial water, H, constrained C–N, equal B$_{eq}$)? | Table 1, Sec. 3.1 | AC-2 (unverified judgement on the water omission) |
| P-27 | SQUID | Are the Curie–Weiss window, the T$_C$ criterion (derivative, Arrott plot) and the molar mass (hydration) stated with an uncertainty, and is a diamagnetic correction applied? | Sec. 3.2.1, Fig. 4 | AC-3 (Arrott), AC-4 (Pascal), and Ref. 46 |
| P-28 | MC | Is T$_C$ extracted from the simulations by finite-size analysis (e.g. Binder cumulant), so that differences between random and correlated vacancies are quantified against statistical error? | Sec. 3.3, Fig. 6–7 | AC-5 |
| P-29 | MC | Is the model checked against known results in a limit (clean simple-cubic Heisenberg, T$_C$ ≈ 1.44 J for unit spins)? | Fig. 6, x$_{vac}$ = 0 | AC-6 |
| P-30 | MC | Is the simulated vacancy structure validated against the sample's own data (here the NPD diffuse scattering) before its magnetic consequences are read? | Sec. 3.3.2 | Ref. 27 (opened at abstract level only; unverified judgement) |
| P-31 | MC | Is the real material's coupling structure represented (Co coordination near vacancies and hydration-dependent exchange) or is the limit stated and the conclusion scoped to it? | Sec. 4, p. 8 | Refs. 18, 29 (abstract level) |

### Benchmark sources for ad hoc items

| # | Reference | Identifier | Record check |
|---|---|---|---|
| AC-1 | J. Rodríguez-Carvajal, Recent advances in magnetic structure determination by neutron powder diffraction, Physica B 192, 55 (1993) | doi:10.1016/0921-4526(93)90108-I | matches |
| AC-2 | B. H. Toby, R factors in Rietveld analysis: How good is good enough?, Powder Diffraction 21, 67 (2006) | doi:10.1154/1.2179804 | matches |
| AC-3 | A. Arrott, Criterion for Ferromagnetism from Observations of Magnetic Isotherms, Phys. Rev. 108, 1394 (1957) | doi:10.1103/PhysRev.108.1394 | matches |
| AC-4 | G. A. Bain, J. F. Berry, Diamagnetic Corrections and Pascal's Constants, J. Chem. Educ. 85, 532 (2008) | doi:10.1021/ed085p532 | matches |
| AC-5 | K. Binder, Finite size scaling analysis of Ising model block distribution functions, Z. Phys. B 43, 119 (1981) | doi:10.1007/BF01293604 | matches |
| AC-6 | M. Holm, W. Janke, Critical exponents of the classical three-dimensional Heisenberg model: A single-cluster Monte Carlo study, Phys. Rev. B 48, 936 (1993) | doi:10.1103/PhysRevB.48.936 | matches |

Citation ids in `citations.json`: AC-1 = C-012, AC-2 = C-013, AC-3 = C-014, AC-4 = C-015, AC-5 = C-016, AC-6 = C-017; the Metropolis et al. (1953) paper named in Part B = C-018. Of these, C-013, C-014, C-015 and C-017 were read at abstract level and C-012 and C-016 at record level only (unverified); C-018's abstract was read in Phase 7. Phase 7 also added C-019 (Ref. 47, Ramirez), C-020 (Ref. 16), C-021 (Ref. 42) and C-022 (Ref. 38), all record level only (unverified).

## Part B: Reference triage

Record check was done by identifier lookup (`verify_citations.py`, Crossref) for every reference that has a DOI or could be given one by title search; all 48 paper references that were looked up match the reference text (first author, year and title agree; for a few the title could not be compared because the lookup returned markup). No correction, expression of concern or retraction was reported for any of them. Not checked (books, a software site, or reports without an identifier I could confirm): [16], [33], [34], [36], [45], [48].

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [25] Bhatt et al., J. Phys. Chem. C 117, 2676 (2013) | Sole support for "no magnetic Bragg peaks were observed" in prior NPD on Co[Cr]$_{2/3}$ and for the suggestion that this is due to diffuse scattering from disordered water and vacancies; also cited for the broad (100) feature | Sec. 1 p. 2 (twice); Sec. 3.1 p. 4; Sec. 4 p. 7 | matches | none | high |
| [26] Ohkoshi et al., J. Am. Chem. Soc. 132, 6620 (2010) | Sole support for V[Cr]$_{2/3}$ magnetostriction at T$_C$ = 313 K, the activation-energy change, the proposed Grotthuss mechanism, and the size of the effect against which the null result is compared | Sec. 1 p. 2; Sec. 3.2.2 p. 5; Sec. 4 p. 7 | matches | none | high |
| [27] Simonov et al., Nature 578, 256 (2020) | Theoretical basis and parameter source of the vacancy MC (A, B, Hamiltonian); source of A = 1, logB = 0.25 for Co[Co]$_{2/3}$; source of the statement that vacancy diffuse scattering is mostly hidden in powder data | Sec. 1; Sec. 2.5.1; Sec. 3.3, 3.3.2; Sec. 4 | matches | none | high |
| [18] Ohkoshi et al., Nat. Mater. 3, 857 (2004) | Source of numbers: T$_C$ 28 K (high hydration) and 22 K (low hydration), total moment 4.7 μ$_B$, the lattice parameter–hydration relation used to justify z = 5, the octahedral-FM/tetrahedral-AFM Co picture | Sec. 2.1; 3.2.1; 3.2.3; 4 | matches | none | high |
| [24] Kumar et al., Phys. Rev. Lett. 101, 207206 (2008) | Support for "One such broad feature was observed for Cu0.49 Mn0.51 [Fe(CN)6 ]2/3 , but magnetic Bragg peaks were still visible at low temperature"; negative magnetisation | Sec. 1 p. 2; Sec. 3.1 | matches | none | medium |
| [50] Gawron, Acta Phys. Pol. A 80, 461 (1991) | Source of the number 0.136 (FCC site percolation, NN + NNN) | Sec. 3.3.1 p. 6 | matches | none | medium |
| [41] DaSilva et al., J. Phys. Chem. C 116, 24752 (2012) | Basis of the Heisenberg form with first-neighbour J | Sec. 2.5.2 | matches | none | medium |
| [16] Verdaguer & Girolami, 2004 book chapter | Basis for the first-neighbour-only model, mean-field T$_C$ ∝ coordination, T$_C$ range 10–150 K | Sec. 1, 2.5.2, 3.3.1 | not checked (book chapter) | n/a | medium |
| [29] Sato et al., J. Am. Chem. Soc. 125, 14590 (2003) | Synthesis, colour, Co(II) Oh/Td coordination | Sec. 2.1; 3.1; 4 | matches | none | medium |
| [46] Mugiraneza & Hallas, Commun. Phys. 5, 95 (2022) | Basis of the statement that $\Theta_{CW}$ is often approximately equal to T$_C$ in unfrustrated ferromagnetic materials | Sec. 3.2.1 | matches | none | medium |
| [47] Ramirez, J. Appl. Phys. 70, 5952 (1991) | Basis of the frustration parameter | Sec. 3.2.1 | matches | none | low |
| [54] Bulled et al., J. Am. Chem. Soc. 146, 13714 (2024) and [53] Boström et al., J. Am. Chem. Soc. 141, 17978 (2019) | Contrast case: vacancy order changes the magnetic order of a formate perovskite | Sec. 4 p. 8 | matches | none | medium |
| [21] Pajerowski; [22] Mihalik; [23] Pajerowski; [43] Bhatt (review) | Examples of NPD on PBAs, (100) feature in earlier studies | Sec. 1; 3.1 | all match | none | low |
| [30] Boström 2019; [31] Reguera 2010; [32] Brown & Shriver 1969 | Synthesis protocol, linkage isomerism on heating | Sec. 2.1 | all match | none | low |

### Background

Low priority, one line: [1]–[15], [17], [19], [20], [28], [35]–[40], [42], [44], [51]–[52] — introductory, software or method-of-use citations; every record found matches. None carries a notice. The record of [38] (Metropolis & Ulam 1949) matches, but the standard citation for the Metropolis algorithm is Metropolis, Rosenbluth, Rosenbluth, Teller and Teller, J. Chem. Phys. 21, 1087 (1953) (record confirmed in this phase, doi:10.1063/1.1699114); Ref. 38 is the paper that named the "Monte Carlo method" and is not itself the algorithm: a point of citation form (Cosmetic).

### Incomplete or placeholder citations

None found. Every in-text number has an entry. Ref. 44 has no volume number (ACS Energy Lett. (2026) 3417–3426) and Ref. 33 and Ref. 36 are software with no DOI (normal for software). Ref. 52 is cited (p. 6) for "vacancy fractions exceeding one-third are theoretical rather than experimentally observed"; the record matches but the pressure-response paper's relevance is not obvious from its title (Phase 4 does not open it; recorded as a low-priority point).

### Relevant work not cited

None that can be named with confidence as an expected citation.
