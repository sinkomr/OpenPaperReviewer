# Phase 1: Checklist and reference triage

Date: 2026-12-15. Run in a single agent (no sub-agent tool was available).

## Part A: Checklist

Sources: the seven core cards; no technique cards installed (ablation). No user concerns (standard review).

Techniques used in the paper, all without a card: pulsed laser deposition; X-ray diffraction (theta-2theta, rocking curve, phi scan, reciprocal space mapping); X-ray reflectometry; atomic force microscopy; field-emission SEM (named, no data shown); X-ray photoelectron spectroscopy with peak deconvolution; four-terminal resistivity in bar and van der Pauw geometry; magnetoresistance; Hall effect; Fermi-liquid fitting of rho(T); Hikami-Larkin-Nagaoka weak-antilocalization fitting; conversion of spin-orbit length to a Rashba parameter; three-carrier Drude fitting of the Hall resistance.

Ad hoc items were written for the two techniques the headline rests on: weak-antilocalization analysis (P-24 to P-26) and multi-carrier Hall analysis of a film on SrTiO3 (P-27, P-28).

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY.1 | Data statement, p. 10 |
| P-2 | Is the analysis code available, or described well enough to reimplement (HLN, three-carrier, Fermi-liquid fits)? | C-AVAILABILITY.2 | Sec. III.B, Eqs. 1-4 |
| P-3 | Does each reported quantity carry an uncertainty, with its origin stated? | C-UNCERTAINTY.1 | n, mu, B_phi, B_SO, l, alphaR, Ta4+ fraction, A, B |
| P-4 | Are uncertainties propagated into derived quantities (l_so to alphaR; fixed parameters into the three-carrier outputs)? | C-UNCERTAINTY.2 | Sec. III.B |
| P-5 | Is calibration described (thickness by XRR, XPS energy scale, geometry factors)? | C-UNCERTAINTY.3 | Sec. II, III.A |
| P-6 | Is there a control in which the claimed effect should be absent (e.g. STA on an insulating substrate, or bare STO processed identically)? | C-CONTROLS.1 | All transport claims |
| P-7 | Were steps taken against expectation bias (choice of representative samples, fixed analysis before seeing data)? | C-CONTROLS.2 | Selection of shown films and fits |
| P-8 | Is each ordinary alternative to the headline interpretations tested by a measurement? | C-CONTROLS.3 | WAL vs classical MR; Rashba vs Elliott-Yafet; interface vs substrate |
| P-9 | Is each processing step described (symmetrization, background, fit ranges, fixed parameters)? | C-PROCESSING.1 | Eqs. 2-4, XPS fits |
| P-10 | Are unprocessed data shown alongside processed results for the headline? | C-PROCESSING.2 | Figs. 4-6 |
| P-11 | Do the features survive reasonable changes in processing (fit range, fixed values)? | C-PROCESSING.3 | HLN fits to 5 T; three-carrier fixed values |
| P-12 | For tier-3 claims, is evidence strong enough to exclude ordinary explanations? | C-EVIDENCE.1 | Hole-like 2DEG claim |
| P-13 | Does more than one independent method support each headline claim? | C-EVIDENCE.2 | 2DEG, Rashba |
| P-14 | Does each abstract/conclusion statement match a result, no more strongly stated? | C-EVIDENCE.3 | Abstract, Sec. IV |
| P-15 | Does any value lie beyond an established limit or far beyond prior values without comment? | C-EVIDENCE.4 | rho(2 K) ~1e-8 Ohm cm, RRR ~3900, mobility, alpha ~1e6 |
| P-16 | Does each quantity have the same value everywhere? | C-CONSISTENCY.1 | Thickness labels, FL parameters, orders of magnitude |
| P-17 | Can derived numbers be recomputed from given inputs? | C-CONSISTENCY.2 | Strain, n, mu, l, alphaR, FL parameters |
| P-18 | Does each figure show what the text says? | C-CONSISTENCY.3 | Figs. 3-6, S4, S7 |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY.4 | Fig. 1(f) vs Fig. S4(c); MR and WAL panels |
| P-20 | Is the number of independent samples behind each result stated? | C-STATISTICS.1 | All conditions |
| P-21 | Were analysis choices (samples shown, exclusions, fit ranges) disclosed? | C-STATISTICS.3 | Which films get WAL/Hall analysis |
| P-22 | Is the scatter consistent with the measurement? | C-STATISTICS.4 | Fits in Figs. 5, 6, S7 |
| P-23 | Is the alphaR comparison drawn against all relevant benchmarks, including those in the paper's own Fig. 5(d)? | C-EVIDENCE.3 (applied to comparisons) | Abstract, Fig. 5(d) |
| P-24 | Is the fitted quantum correction of the size weak-antilocalization theory allows (of order e^2/(pi h) per phase-coherent 2D channel)? | ad hoc; benchmark C-004, C-001 | Eq. 2, alpha ~1e6 |
| P-25 | Are the WAL fits within the diffusive regime of the theory (fields and B_SO small compared with the transport field; l_so longer than the mean free path)? | ad hoc; benchmark C-004 | Fig. 5 |
| P-26 | Before converting l_so to alphaR, is the spin-relaxation mechanism identified (tau_so against tau_p, D'yakonov-Perel vs Elliott-Yafet), and are m* and kF stated? | ad hoc; benchmark C-004, C-003, C-001 | alphaR |
| P-27 | Is the multi-carrier model constrained by both rho_xx(B) and rho_xy(B) (or checked against the zero-field conductance), and are the fixed parameters valid at the fit temperature? | ad hoc; benchmark C-002 | Eqs. 3-4, Fig. 6 |
| P-28 | Is conduction through an oxygen-deficient STO substrate quantified or excluded by a control (film on an insulating substrate; bare substrate through the same growth)? | ad hoc; benchmark C-011, C-012, C-002, C-001 | All low-T transport |

Dropped: C-STATISTICS.2 (effect sizes versus significance thresholds): the paper makes no statistical significance tests.

Benchmarks for ad hoc items (citation ids are assigned here and verified in Phase 7): C-001 Okuma et al., Appl. Phys. Express 17, 093001 (2024) [paper's ref. 30]; C-002 J. Zhang et al., Small Science 2 (2021) [refs. 28/37]; C-003 Okuma et al., Phys. Rev. Materials 8, 015001 (2024) [ref. 59]; C-004 Caviglia et al., Phys. Rev. Lett. 104, 126803 (2010) [ref. 56]; C-011 Herranz et al., Phys. Rev. Lett. 98, 216803 (2007); C-012 Kalabukhov et al., Phys. Rev. B 75, 121404(R) (2007).

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on 62 references that have or were given a DOI (DOIs for references printed without one were found by Crossref bibliographic query). Result: 61 matches; [2] reported "not found" only because the DOI contains characters the script does not parse; the Crossref query returned the matching record (Levy, phys. stat. sol. (b) 233, 467, 2002), so it matches. [39] (Abrikosov, book), [40] (Landau 1956) and [44] (Kohler 1938) have no identifier and were not checked.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [28] = [37] J. Zhang et al., Small Science 2 (2021) | Theoretical basis of the 2DEG; basis of the three-carrier method and of mu_STO; comparison for RRR and rho(2 K) | Sec. I; III.B (RRR, 1e-8 Ohm cm, ohmic junction, n, three-carrier model, mu_STO, n_STO) | matches (listed twice, as [28] and [37]) | none found | high |
| [30] Okuma et al., Appl. Phys. Express 17, 093001 (2024) | Comparison/benchmark: critical thickness ~80 nm, rocking-curve width, alphaR, SNO alphaR, LAO/STO mobility, Fig. 5(d) | Sec. I, III.A, III.B, Fig. 5(d) | matches | none found | high |
| [45] Hikami, Larkin, Nagaoka, Prog. Theor. Phys. 63, 707 (1980) | Basis of the WAL method | Eq. 2 | matches | none found | high |
| [59] Okuma, Katayama, Ueno, Phys. Rev. Materials 8, 015001 (2024) | Comparison number (SNO alphaR = 1.0e-12 eV m) | Sec. III.B | matches | none found | high |
| [31] Ohtomo and Hwang, Nature 427, 423 (2004) | Benchmark for "order of magnitude higher than LAO/STO" | Sec. I, III.B, IV | matches | erratum/corrigendum doi:10.1038/nature04773 (axis units in Fig. 2a,b) | high |
| [29] X. Zhang et al., Phys. Rev. B 108, 235114 (2023) | Comparison for resistivity vs pO2, n and mobility | Sec. III.B | matches | none found | high |
| [62] Reagor and Butko, Nat. Mater. 4, 593 (2005) | Source of the fixed mu_STO ~1000 cm2/Vs | Sec. III.B | matches | none found | high |
| [63] Spinelli et al., Phys. Rev. B 81, 155110 (2010) | Source of the n_STO range | Sec. III.B | matches | none found | high |
| [49] Kwon et al., Sci. Rep. 13 (2023) | Benchmark in Fig. 5(d) (largest oxide value plotted) | Fig. 5(d) | matches | none found | high |
| [32], [46]-[48], [50]-[54] | Benchmarks in Fig. 5(d) | Fig. 5(d) | matches | none found | medium |
| [43] J. Zhang et al., Phys. Rev. B 104, L161404 (2021) | Comparison for MR | Sec. III.B | matches | none found | medium |
| [55]-[57] Hurand 2015, Caviglia 2010, Lin 2019 | Comparison for B_SO, B_phi ranges; T-independence of B_SO | Sec. III.B | matches | none found | medium ([56] also a standard-practice benchmark) |
| [33] Ali et al., Mater. Chem. Phys. 162, 308 (2015) | Source of the bulk lattice parameter 4.007 A (strain value) | Sec. III.A | matches; title "Theoretical studies of...": a calculation, cited as "previous structural studies" | none found | medium |
| [58] Lee and Ramakrishnan, Rev. Mod. Phys. 57, 287 (1985) | Basis of the dephasing-exponent interpretation | Sec. III.B | matches | none found | medium |
| [41] Oka et al., Phys. Rev. B 92, 205102 (2015) | Comparison for Fermi-liquid parameters | Sec. III.B | matches | none found | medium |
| [65] Fujioka et al., Nat. Commun. 10 (2019) | Comparison for mobility | Sec. III.B | matches | none found | medium |
| [44] Kohler (1938) | Background for Kohler's rule | Sec. III.B | not checked (no identifier) | not checked | low |
| [60], [61] Vurgaftman 1998; Dill 2025 | Background for multi-carrier fitting | Eq. 3 | matches | [61] carries a correction notice (doi:10.1063/5.0329983); no claim leans on [61] alone | low |

Background, low priority: [1]-[27], [34]-[36], [38]-[40], [42], [64]. All checked records match except [39] and [40], not checked (no identifier).

### Incomplete or placeholder citations

- [28] and [37] are the same work listed twice.
- "consistent with previously reported values for STA/STO heterostructures ... [28, 29]": [29] concerns SrTaO3/KTaO3, not STA/STO.
- "α (∼ 10^6) ... commonly observed in multi-channel 3D conductors": no citation.
- Table S1 discussion: "excellent agreement with those reported for ... SrNbO3, SrMoO3, and SrVO3": no citation.
- Fig. 5(d) cites [30, 32, 46-54] collectively; which reference supplies which point is not stated.

### Relevant work not cited

- G. Herranz et al., Phys. Rev. Lett. 98, 216803 (2007) and A. Kalabukhov et al., Phys. Rev. B 75, 121404(R) (2007): both report that growing oxide films on SrTiO3 at low oxygen pressure creates oxygen vacancies in the substrate that give high-mobility, three-dimensional conduction. A reader would expect them because the growth here (3e-5 Torr, 750 C) is in a comparable regime and the paper itself invokes an oxygen-deficient substrate channel.
