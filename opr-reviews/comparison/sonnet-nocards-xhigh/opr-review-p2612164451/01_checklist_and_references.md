# Phase 1: Checklist and reference triage

## Part A: Checklist

**Techniques in the paper:** pulsed laser deposition; XRD, XRR, rocking curves and reciprocal space mapping; AFM and (unshown) SEM/EDS; XPS of Ta 4f; temperature-dependent resistivity with RRR and polynomial fits; magnetoresistance; weak-antilocalization (HLN) analysis of magnetoconductance; single-band and three-carrier Hall analysis; derivation of a Rashba parameter from a spin-orbit length.

**Technique and claim cards:** no technique cards installed (ablation). All of the techniques above count as techniques with no card. The headline techniques (HLN analysis, multi-carrier Hall fitting, resistivity analysis of a film on a conducting substrate) get `ad hoc` items below, each with a benchmark source that is verified in Phase 7.

**User concerns:** none (standard review).

**Dropped card item:** the card item on randomization and blinding (controls, item 2) plainly does not apply to a measurement on a physical film; the part of it that matters here, analysis choices fixed in advance, is covered by P-21.

### Core card items

| # | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, with where and in what form? | core/availability 1 | Data availability statement; all figures |
| P-2 | Is the analysis code available, or the analysis described precisely enough to be repeated (HLN fit, three-carrier fit, FL fit, XPS fit)? | core/availability 2 | Eq. 1-4; Figs. 2, 3, 5, 6; Table S1 |
| P-3 | Does each reported quantity carry an uncertainty, and is its origin stated (Ta4+ fraction, RRR, MR, n, mu, B_phi, B_so, l_phi, l_so, alpha_R)? | core/uncertainty 1 | Figs. 2(d), 3, 5, 6; abstract values |
| P-4 | Are uncertainties carried into derived quantities (l from B, alpha_R from l_so and m, n_2DEG and mu_2DEG from a fit with fixed parameters)? | core/uncertainty 2 | Sec. III.B, WAL and Hall passages |
| P-5 | Is the calibration of each instrument and of the thickness (XRR against pulse count) described? | core/uncertainty 3 | Sec. II; thickness-dependent results |
| P-6 | Is there a comparison in which the claimed effect (interface 2DEG, Rashba WAL, high mobility) should be absent, shown to be absent (e.g. film on an insulating substrate, bare annealed STO)? | core/controls 1 | Figs. 3-6 |
| P-7 | For each headline interpretation (hole-like 2DEG; WAL; Rashba) is every ordinary alternative tested by a measurement, not only argued? | core/controls 3 | Sec. III.B |
| P-8 | Is every processing step between raw and plotted/quoted data described well enough to repeat (symmetrization, antisymmetrization, conversion to magnetoconductance, thickness scaling, fits)? | core/processing 1 | Sec. III.B; Figs. 3-6 |
| P-9 | Is unprocessed data shown or available next to the processed version for the headline results (Rxx, Rxy, raw MR)? | core/processing 2 | Figs. 4-6 |
| P-10 | Do the features the claims rest on (cusp, B_so spike, hole-like term) survive reasonable changes in fit range and constraints? | core/processing 3 | Figs. 5, 6 |
| P-11 | For each tier-3 claim (Rashba "giant", "ultra-high mobility", "among the highest"), is the evidence strong enough to exclude ordinary explanations? | core/evidence 1 | Abstract; Sec. III.B; Conclusions |
| P-12 | Does more than one independent kind of measurement support each headline claim (e.g. ARPES, gating, angle dependence, Shubnikov-de Haas)? | core/evidence 2 | Rashba and 2DEG claims |
| P-13 | Does each conclusion in the abstract and the final section correspond to a specific result, stated no more strongly than that result? | core/evidence 3 | Abstract; Sec. IV |
| P-14 | Does any quoted or plotted value lie beyond an established limit or far beyond the best values reported by others (RRR, rho(2 K), MR, mu, alpha), and does the paper say so? | core/evidence 4 | Figs. 3, 4, 5, 6 |
| P-15 | Does each quantity have the same value and units wherever it appears (A, B, rho0; thickness labels; orders of magnitude; fit ranges)? | core/consistency 1 | Text vs Table S1 vs captions |
| P-16 | Can the derived numbers be recomputed from the inputs (strain, n_theory, Ta4+ to n, alpha_R, l from B, sheet conductance)? | core/consistency 2 | Secs. III.A-B |
| P-17 | Does each figure show what the text says it shows, with readable axes and units? | core/consistency 3 | Figs. 1-6, S4 |
| P-18 | Where panels are presented as separate measurements, do they show different data? | core/consistency 4 | Figs. 3-6, S7-S9 |
| P-19 | Is the number of independent samples for each result stated, with the unit of replication? | core/statistics 1 | All results |
| P-20 | Are conclusions based on effect sizes with uncertainties (e.g. fit parameters with intervals)? | core/statistics 2 | Figs. 5, 6 |
| P-21 | Are the analysis choices (which films and temperatures to show, fit ranges, fixed parameters, exclusion of data) fixed in advance or disclosed? | core/statistics 3 | Figs. 3-6; Eq. 3-4 |
| P-22 | Is the scatter in the data what the stated measurement should give, and are calculated curves marked as such? | core/statistics 4 | Figs. 3-6 |

### Ad hoc items (no card for the technique)

| # | Question | Source and benchmark | Where it applies |
|---|---|---|---|
| P-23 | Is the HLN/Maekawa-Fukuyama form applied inside its regime: two-dimensional, diffusive (field well below the transport field), perturbative (the correction is a small fraction of sigma), with a single-channel prefactor of order one? | `ad hoc`; benchmark: Caviglia et al., PRL 104, 126803 (2010) and Hurand et al., Sci. Rep. 5, 12751 (2015), both opened (C-005, C-006) | Eq. 2; Fig. 5(a) |
| P-24 | Is alpha_R obtained from l_so by a stated mechanism (Dyakonov-Perel), with the effective mass and Fermi wavevector stated and checked against independent transport values (mean free path, diffusion constant)? | `ad hoc`; benchmark: Okuma et al., Phys. Rev. Mater. 8, 015001 (2024), opened (C-003) | Relation alpha_R = hbar^2/(2 m l_so); Fig. 5(c,d,f) |
| P-25 | Are the WAL fit parameters identifiable (parameters, ranges, uncertainties, residuals), and are classical or interaction contributions to the low-field MR separated rather than lumped into a -D B^2 term? | `ad hoc`; benchmark: Hurand et al. (C-006) and Caviglia et al. (C-005) | Eq. 2; Figs. 5, S8 |
| P-26 | Is the multi-carrier Hall fit identifiable: enough independent features, fixed parameters consistent with the same sample's other data, Rxx(B) and Rxy(B) fitted together, uncertainties reported? | `ad hoc`; benchmark: Dill et al., J. Appl. Phys. 137, 025702 (2025), opened (C-004) | Eqs. 3-4; Fig. 6; Sec. III.B |
| P-27 | Do the channels of the fitted model carry the measured zero-field conductance (a sum rule), and do they reproduce the measured MR? | `ad hoc`; benchmarks: C-004 and Zhang et al., Small Sci. 2, 2100087 (2021), opened (C-001) | Fig. 6; Figs. 3, 4 |
| P-28 | Is the film's own contribution separated from the interface and the doped substrate (a film on an insulating substrate, a bare annealed STO control), before RRR and rho(2 K) are read as film quality? | `ad hoc`; benchmark: C-001 (STA on GdScO3 versus STO) and Okuma et al., Appl. Phys. Express 17, 093001 (2024) (STA on LSAT), opened (C-002) | Fig. 3; Sec. III.B |
| P-29 | Is a T^2 term attributed to electron-electron scattering only after electron-phonon scattering is excluded as a source of quadratic resistivity? | `ad hoc`; benchmark: Coulter et al., Phys. Rev. Lett. 136 (2026), opened (C-007) | Eq. 1; Table S1 |
| P-30 | Are the properties of oxygen-deficient STO (mobility up to about 2e4 cm2/Vs, carrier density 1e15-1e20 cm-3) used consistently when the substrate channel is fixed in the Hall fit? | `ad hoc`; benchmark: Spinelli et al., Phys. Rev. B 81, 155110 (2010), abstract only (C-009) | Eq. 4; Fig. 6 |

## Part B: Reference triage

Record checks: the 38 references that carry a DOI were checked with `scripts/verify_citations.py` (all 38 records match; titles that the script flagged as not found contain MathML in the Crossref record and were compared by hand). References without a DOI were looked up in Crossref and OpenAlex. "Matches" below means first author, year, venue and title agree with the record.

### Priority references

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [28] and [37] (the same paper listed twice) Zhang et al., Small Sci. 2, 2100087 (2021) | Premise (STA/STO hosts a 2DEG), basis of the Hall method and mu_STO, benchmark for RRR and rho(2 K), band-alignment model | Intro; III.B (RRR, rho(2 K), band alignment, Hall fit, n_theory, n_STO) | matches (duplicate entry) | none found | high |
| [30] Okuma et al., Appl. Phys. Express 17, 093001 (2024) | Sole support for "critical thickness about 80 nm", benchmark for rocking curve and alpha_R, comparison for mobility | III.A, III.B, Fig. 5(d), Hall passage | matches | none found | high |
| [59] Okuma et al., Phys. Rev. Mater. 8, 015001 (2024) | Basis of the alpha_R method and SrNbO3 benchmark (1.0e-12 eV m) | III.B | matches | none found | high |
| [42] Coulter et al., Phys. Rev. Lett. 136 (2026) | Sole support for "mirroring the established behavior" of e-e scattering in SrMoO3, SrVO3, SrNbO3 | III.B after Eq. 1 | matches | none found | high |
| [61] Dill et al., J. Appl. Phys. 137, 025702 (2025) | Basis of the multi-carrier Hall method | III.B Hall | matches | Crossref shows a correction/erratum record (doi:10.1063/5.0329983, 2026-06-25), content not read | high |
| [45] Hikami, Larkin, Nagaoka, Prog. Theor. Phys. 63, 707 (1980) | Theoretical basis of the WAL headline | Eq. 2 | matches | none found | high (could not be read; see Phase 4) |
| [43] Zhang et al., Phys. Rev. B 104, L161404 (2021) | Sole support for "consistent with ... STA and SrNbO3" MR | Sec. III.B MR | matches | none found | high |
| [29] Zhang et al., Phys. Rev. B 108, 235114 (2023) | One of several supports: resistivity versus pO2, n_theory, mobility comparison | III.B, III.B Hall | matches | none found | medium |
| [55] Hurand et al., Sci. Rep. 5, 12751 (2015); [56] Caviglia et al., PRL 104, 126803 (2010); [57] Lin et al., Nat. Commun. 10, 3052 (2019) | Benchmarks for B_so, B_phi (LAO/STO); method regime | Sec. III.B WAL | match | none found | medium |
| [63] Spinelli et al., PRB 81, 155110 (2010); [62] Reagor and Butko, Nat. Mater. 4, 593 (2005); [64] Santander-Syro et al., Nature 469, 189 (2011) | Source of the fixed mu_STO and the n_STO "matches" statement | III.B Hall | match | none found | medium |
| [58] Lee and Ramakrishnan, Rev. Mod. Phys. 57, 287 (1985) | Theoretical basis for dephasing exponent p = 1/2 | III.B | matches | none found | medium |
| [60] Vurgaftman et al., J. Appl. Phys. 84, 4966 (1998) | Cited for the three-carrier model | III.B Hall | matches | none found | medium |
| [65] Fujioka et al., Nat. Commun. 10, 362 (2019) | Mobility comparison "other 5d TMOs" | III.B Hall | matches | none found | medium |
| [14] Ok et al., Sci. Adv. 7, eabf9631 (2021); [31] Ohtomo and Hwang, Nature 427, 423 (2004) | Mobility comparison with LAO/STO | III.B Hall | match | none found | medium |
| [41] Oka et al., PRB 92, 205102 (2015); [33] Ali et al., Mater. Chem. Phys. 162, 308 (2015) | Source of A, B comparison; source of a = 4.007 A | III.B; III.A | match | none found | medium |
| [50]-[54], [46]-[49], [32] | Source of the alpha_R points in Fig. 5(d) | Fig. 5(d) | match ([50] top Crossref hit was a different item; the OpenAlex record at the DOI matches) | none found | medium (not read; only needed if Fig. 5(d) values were disputed) |

### Background references (low priority)

[1]-[13], [15]-[27], [34]-[36], [38]-[40], [44]: background or growth precedents. Records match except where noted: [39] (a book) and [40] (a 1956 article without identifier) cannot be checked electronically and are marked not checked. [15] has an unusual DOI (10.1002/adfm.78127); Crossref matches it to the cited paper. No background reference was found with a mismatch, a missing record or a notice.

### Other findings of the triage

- **Duplicate entry:** [28] and [37] are the same paper.
- **Incomplete or placeholder citations:** none in the text. The citation "[28, 60, 61]" for the three-carrier model groups a mobility-spectrum paper ([60]) and a two-carrier GaN paper ([61]); this is reviewed in Phase 4.
- **Uncited relevant work I can name:** none added.
