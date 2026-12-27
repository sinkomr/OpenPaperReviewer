# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used (all seven): core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md.
Technique and claim cards: no technique cards installed (ablation).
Techniques used in the paper, all counting as techniques with no card: SQUID magnetometry and Curie-Weiss analysis; heat capacity; four-probe resistivity, magnetoresistance and Hall effect with two- and three-band Drude fits; Hikami-Larkin-Nagaoka weak-antilocalization fit; angular magnetoresistance with a harmonic expansion; infrared reflectivity with Kramers-Kronig and Drude-Lorentz analysis; DFT band structure (VASP, GGA, MBJ, GGA+U); EDS and Laue characterization.
User concerns: none (standard review).

Items dropped as not applicable: C-CONTROLS item 2 (randomized allocation and blinding; not a feature of physical property measurements on a crystal, and a missing optional control is only a note); C-EVIDENCE item 1 (no tier-3 claim in the paper).

### Items from the core cards

| Item | Question (short) | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and is the place stated? | C-AVAILABILITY 1 | whole paper; data statement |
| P-2 | Is the analysis described precisely enough to repeat (fits, Kramers-Kronig extrapolations, DFT inputs)? | C-AVAILABILITY 2 | Secs. II, III.B-D, IV; Eqs. 1-4, S1, S2 |
| P-3 | Does each reported quantity carry an uncertainty, and how was it obtained? | C-UNCERTAINTY 1 | TN, mu_eff, theta_P, n, mu, omega_p, gamma, EDS composition, Bc |
| P-4 | Are uncertainties carried into derived quantities (n, mu, sigma_dc, C2, C4)? | C-UNCERTAINTY 2 | S3 parameters; Fig. 5; Fig. S4 |
| P-5 | Is the calibration of instruments and the sample geometry factor described? | C-UNCERTAINTY 3 | rho absolute values; optical reference; rotator alignment |
| P-6 | Is there a comparison in which the claimed effect should be absent? | C-CONTROLS 1 | non-magnetic analogue; T above TN; reference sample |
| P-7 | For each headline interpretation, is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | Hall nonlinearity (AHE), MR upturn, AMR harmonics, optics |
| P-8 | Is every processing step described (symmetrization, KK extrapolation, fits)? | C-PROCESSING 1 | Secs. II.A, III.D |
| P-9 | Are unprocessed data shown next to processed ones for key results? | C-PROCESSING 2 | MR/Hall raw data; R(omega) vs sigma1 |
| P-10 | Do the features survive reasonable changes in processing choices (fit ranges, harmonic truncation, Drude term count)? | C-PROCESSING 3 | Fig. S4 fits; Drude-Lorentz fit; HLN fit window |
| P-11 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | 4 T field scale; multiband picture; Fermi surface reconstruction |
| P-12 | Does each abstract and conclusion statement match a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; Sec. V |
| P-13 | Does any value lie beyond established limits or best values (free-ion moment, gap, mobility)? | C-EVIDENCE 4 | mu_eff, M(7 T), mobilities 4571 cm2/Vs, gap values |
| P-14 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | TN (chi vs C), field of order suppression, gaps (27 meV vs 2.5 eV), geometry labels |
| P-15 | Can derived numbers be recomputed from the inputs given? | C-CONSISTENCY 2 | Curie constant; sigma_dc from Eq. 3; three-band parameters vs rho(0) |
| P-16 | Does each figure show what the text says it shows, with readable axes? | C-CONSISTENCY 3 | Figs. 2, 3, S3, S4, S6 |
| P-17 | Where figures are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 3 polar plots vs Fig. S4 Cartesian plots; Fig. 2b vs 2c; S4 vs S5 |
| P-18 | Is the number of independent samples stated, and what is the unit of replication? | C-STATISTICS 1 | all transport, optics (crystals per measurement) |
| P-19 | Are conclusions based on effect sizes with uncertainties and not only thresholds or a good-looking fit? | C-STATISTICS 2 | two- versus three-band choice; HLN; sign change of C4 |
| P-20 | Are exclusions, choice of representative data, and every comparison made disclosed? | C-STATISTICS 3 | fields and temperatures shown in AMR; which fits were tried |
| P-21 | Is the scatter in the data consistent with the stated measurement? | C-STATISTICS 4 | S2 fits to four points; Hall fits; S4 fits |

### Ad hoc items for headline techniques (no card)

Each names a benchmark source. Items marked "unverified judgement" rest on the reviewer's own derivation or field practice and have no opened source.

| Item | Question | Source | Benchmark | Where it applies |
|---|---|---|---|---|
| P-22 | Multiband Hall analysis: is the carrier decomposition fitted to sigma_xx and sigma_xy together (or to rho_xx too), with the zero-field conductivity reproduced, and is an anomalous Hall term considered in a magnetic material? | ad hoc | unverified judgement | Sec. III.B, Fig. 2d, S3 |
| P-23 | Is the number of bands justified by a goodness-of-fit comparison, with parameter uncertainties and a check that fit parameters change smoothly with temperature? | ad hoc | unverified judgement | S3, Fig. S3(f) |
| P-24 | Angular MR: are the current direction, rotation plane and crystal axes stated unambiguously, and are symmetry-allowed harmonics for that geometry identified before interpreting each component? | ad hoc | unverified judgement (Neumann's principle applied by the reviewer) | Sec. III.C, Figs. 3, S4, S5 |
| P-25 | Optics versus Dirac/Weyl linear sigma1: does the window reach below the Pauli-blocking energy 2 mu and below the Drude width, and is a calculated sigma1 compared? | ad hoc | C-001 (a GdPtBi study) | Sec. III.D |
| P-26 | Dirac/Weyl scaling of the Drude weight (omega_p^2 proportional to T^2): is the test made in the regime T larger than the chemical potential where the scaling is expected? | ad hoc | C-002, C-003, C-004 | Sec. III.D, Eq. 4 |
| P-27 | DFT: is the functional dependence of the band order and gap treated as an uncertainty, is the magnetic state calculated the one measured, and is the Dy 4f treatment stated? | ad hoc | C-009, C-010 (abstracts) | Sec. IV, Figs. 6-8, S7 |

## Part B: Reference triage

The paper has 64 references. Record check: a DOI was found by bibliographic search for 55 references; 54 were run through scripts/verify_citations.py in one batch and ref. [54] in a second run. All 55 match first author, year and title, except as noted below (ref. [18] failed in the first batch because my own guessed DOI was wrong; the DOI found by a title search, 10.1073/pnas.1810842115, matches). References 11, 28, 35, 38-40, 45, 47 and 55 have no DOI found or are a book, a placeholder or a short-form entry and were not checked. No correction, retraction or expression of concern was reported for any record the script reached; the script's lookup of ref. 46 was rate limited once and repeated successfully.

### Reference list with a role in the argument

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [46] Hutt et al., PRL 121, 176601 (2018) | comparison or benchmark: the GdPtBi linear-in-frequency sigma1 and its plasma-frequency trend | Sec. III.D, IV, V | matches | none found | high |
| [16] Al-Sawai et al., PRB 82, 125208 (2010) | theoretical basis: weaker Bi-to-Sb inversion; trivial band order for LuPtSb | Sec. I, IV | matches | none found | high |
| [56] Liu et al., PRB 96, 235412 (2017) | source of the n(T) proportional to T^3 statement | Sec. III.D | matches | none found | high |
| [57-59] Ashby and Carbotte; Tabert and Carbotte; Tabert, Carbotte, Nicol | theoretical basis of W_D proportional to T^2 | Sec. III.D | match | none found | high ([59]); medium ([57], [58]) |
| [60] Rodionov and Syzranov, PRB 91, 195107 (2015) | caveat that apparent Drude weight can be renormalized | Sec. III.D | matches | none found | medium |
| [6] Pavlosiuk et al., Sci. Rep. 6, 18797 (2016) | one of several supports: Schottky anomaly; HLN/WAL precedent; "similar behavior" of omega_p and gamma | Sec. III.A, III.D, S2 | matches | none found | medium |
| [53] Joshi et al., Heliyon 5, e01155 (2019); [54] Mansur et al., RSC Adv. 15, 38562 (2025) | comparison: predicted optical responses of "related, narrow-gap" half-Heuslers | Sec. III.D | match | none found | medium |
| [62] Feng et al., PRB 82, 235121 (2010) | functional dependence of half-Heusler band structures | Sec. IV | matches | none found | medium |
| [43] Dhital et al.; [44] Malick et al. | precedents for Fermi-surface modification under field in AFM systems | Sec. III.B | match | none found | medium |
| [21], [25] DyPtBi; [26], [27] DyPdBi; [19], [20], [22], [23] RPtBi | background and precedents for anomalous Hall and negative MR in Dy and R-Pt-Bi compounds | Sec. I, V | match ([27] PRB 113, 104401 (2026) found as cited) | none found | medium ([21], [25], [27]); low (others) |
| [33] Ueda et al., PRB 111, 035140 (2025) | field-induced changes of electronic structure | Sec. I, V | matches | none found | medium |
| [36] Tanner, PRB 91, 035123 (2015); [37] Kuzmenko, RSI 76, 083108 (2005) | basis of Kramers-Kronig and fit method | Sec. II.A | match | none found | low |
| [41], [42] PBE and Tran-Blaha; [38-40] VASP | basis of DFT method | Sec. II.B | [41], [42] match; [38-40] not checked | none found | low |
| [48-52] | optical signatures in Dirac and Weyl semimetals | Sec. III.D | match | none found | low |
| [29]-[31], [34] same-group antimonide and plumbide papers | background | Sec. I | match | none found | low |

Background references checked and found to match, listed on one line, low priority: [1]-[5], [7]-[10], [12]-[15], [17], [18], [24], [47 not checked], [55 book, not checked], [61], [63], [64].

Record mismatch: [32] is cited as "J. Phys. Commun. 6, 346 (2023)"; the Crossref record for the DOI found by title search (10.1038/s42005-023-01469-6) is Communications Physics 6, 346 (2023); author list, year, title and article number agree. Venue differs.

### Incomplete or placeholder citations

- Ref. [35] (Supplemental Material) reads "[URL will be inserted by publisher]".
- Text in Sec. III.C reads "[see Fig. S4](c) [35]]" (malformed brackets); text in Sec. III.D calls ref. [16] (2010) "recent findings".
- The supplement contents list "Sec. S6 Fermi surfaces", but the section is titled "Electronic structure from GGA calculations" and shows no Fermi surface.
- Fig. S5's caption refers to panels (c) and (d); the figure labels them (b) and (c).

### Relevant work not cited

- Ciesielski et al., "Structural, thermodynamic and magnetotransport properties of half-Heusler compound HoPtSb", J. Alloys Compd. 829, 154467 (2020), doi:10.1016/j.jallcom.2020.154467 (C-008). It reports powder XRD, EDS, HRTEM, heat capacity, magnetization and magnetotransport on a closely related Pt-Sb half-Heusler and finds significant atomic disorder that affects electrical transport. A reader would expect it in the introduction's discussion of antimonides and in the discussion of crystal quality; the DyPtSb paper offers only Laue and EDS.

## Reading list for Phase 4 (fixed here, extended in Phase 2)

High: [46], [16], [56], [59]. Medium, read because a headline or Major verdict leans on them: [60], [6], [53], [54], [62]. Record-only note: [32]. Uncited: HoPtSb (C-008). Refs [43] and [44] (full text not obtained) are listed as not read.
