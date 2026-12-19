# Phase 1: Checklist and reference triage

## Part A: Checklist

Sources: the seven core cards in `references/checklists/INDEX.md` (ids C-...), and ad hoc items (tag `ad hoc`) for techniques that matter to the headline. No concerns were given (standard review), so there are no `user` items.

Techniques the paper uses: SQUID magnetometry; relaxation calorimetry; dc four-probe transport (rho(T), magnetoresistance, Hall); angular magnetoresistance with a sample rotator; infrared reflectivity with Kramers-Kronig analysis and Drude-Lorentz fitting; weak-antilocalization (HLN) fitting; semiclassical multi-band Hall analysis; VASP density-functional calculations (GGA, MBJ-GGA, +U). Ad hoc items were written for the multi-band Hall analysis, the optical analysis, the HLN fit, the angular magnetoresistance fit and the band-structure calculations, which carry the headline. None was written for magnetometry and calorimetry, which are routine here and covered by the core items.

Core items dropped as not applicable: C-CONTROLS item 2 (randomization and blinding of subjects or analysts), which does not apply to a physical measurement on a single crystal. All other core items are kept.

### Core items

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, with a stated place? | C-AVAILABILITY 1 | whole paper; Data and code statement |
| P-2 | Is the analysis described precisely enough to repeat it (fit ranges, constraints, KK extrapolations, k-mesh, structure)? | C-AVAILABILITY 2 | Secs. II-IV, SI S2-S4 |
| P-3 | Does each reported quantity carry an uncertainty with a stated origin (T_N, mu_eff, theta_P, n_i, mu_i, C_2, C_4, L_phi, omega_p, gamma, gaps)? | C-UNCERTAINTY 1 | Figs. 1-5, S2-S4 |
| P-4 | Are uncertainties propagated into derived quantities (Hall parameters, omega_p, sigma_dc, epsilon_inf)? | C-UNCERTAINTY 2 | Secs. III B, III D, S3 |
| P-5 | Are calibrations described (temperature near 2 K, field, rotator angle, reflectivity reference)? | C-UNCERTAINTY 3 | Sec. II A |
| P-6 | Is there a control or comparison in which the claimed effect should be absent (for example the same measurements on a reference sample or in the paramagnetic regime)? | C-CONTROLS 1 | Secs. III B-D |
| P-7 | For each headline interpretation (Fermi-surface reconstruction near 4 T; multiband transport; absence of Dirac physics), is every ordinary alternative tested by a measurement and not only argued against? | C-CONTROLS 3 | Secs. III B, III C, V |
| P-8 | Is each processing step between raw and plotted data described (symmetrization, Kramers-Kronig, fits, AMR Fourier fit, contour maps)? | C-PROCESSING 1 | Sec. II A, III C, III D |
| P-9 | Are unprocessed data shown or available alongside processed ones for the headline results? | C-PROCESSING 2 | Figs. 2-4, S4 |
| P-10 | Do the features that claims rest on survive reasonable changes to the processing (fit function, extrapolation, parameter ranges)? | C-PROCESSING 3 | Figs. 3, S3, S4, 4(b) |
| P-11 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | H5, H9 |
| P-12 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | all headline claims |
| P-13 | Does each conclusion in the abstract and Sec. V trace to a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; Sec. V |
| P-14 | Does any quoted value lie beyond an established limit or far beyond others' best values, and is that accounted for (for example Dirac/Weyl scaling thresholds, gap, plasma frequency against GdPtBi)? | C-EVIDENCE 4 | Secs. III D, IV |
| P-15 | Does each quantity have the same value and units wherever it appears (T_N, 4 T, mu_eff, geometry, crystal face)? | C-CONSISTENCY 1 | whole paper |
| P-16 | Can derived numbers be recomputed from the reported inputs (Curie-Weiss constants, sigma_dc, epsilon_inf, Hall parameters against rho_xx)? | C-CONSISTENCY 2 | Figs. 1, 5, S3 |
| P-17 | Does each figure show what the text says (quantities, axes, signs of C_2 and C_4, MR values)? | C-CONSISTENCY 3 | Figs. 2, 3, S4 |
| P-18 | Where panels are presented as separate measurements, do they show different data (including the 2 K and 4 K sets, and Figs. S4 and S5)? | C-CONSISTENCY 4 | Figs. 2, 3, S4, S5 |
| P-19 | Is the number of independent samples stated, with the unit of replication? | C-STATISTICS 1 | Sec. II A |
| P-20 | Are conclusions based on effect sizes with uncertainties, not only thresholds (sign changes, "coincide")? | C-STATISTICS 2 | Secs. III B, III C |
| P-21 | Are analysis choices disclosed (which data are shown, fit windows, which temperatures get which model)? | C-STATISTICS 3 | Secs. III B, III C, S2, S3 |
| P-22 | Is the spread of the data what the measurement should give; are fits better or worse than the data allow? | C-STATISTICS 4 | Figs. 1(b), S2, S3, S4 |

### Ad hoc items

Benchmark sources were opened at the record level only; they go through verification in Phase 7 and stay marked as unverified judgement where they cannot be read.

| Id | Technique | Question | Benchmark | Applies to |
|---|---|---|---|---|
| P-23 | Multi-band Hall | Do the carrier densities and mobilities fitted to sigma_xy also reproduce the measured zero-field conductivity sum n_i e mu_i and the sign and size of the magnetoresistance? | W. A. Beck and J. R. Anderson, J. Appl. Phys. 62, 541 (1987), doi:10.1063/1.339780 | Sec. III B, S3 |
| P-24 | Multi-band Hall | Is the number of carrier species justified (uncertainties, comparison of models with the same number of parameters), and are the parameters consistent across temperature? | same | Sec. III B, S3(f) |
| P-25 | Optics | Are the Kramers-Kronig extrapolations, Drude-Lorentz parameters with uncertainties and the measured range sufficient for each feature interpreted (low-energy Drude, 2.4 eV band)? | M. Dressel and G. Gruner, Electrodynamics of Solids (Cambridge, 2002), doi:10.1017/CBO9780511606168 | Sec. III D, S6 |
| P-26 | Optics | Do the dc conductivity and carrier density from the Drude fit agree with transport and Hall within the expected error, and is any discrepancy explained? | same | Sec. III D, Fig. 5 |
| P-27 | Weak antilocalization | Is the HLN form used where it applies (field range, dimensionality, number of free parameters against data points, unit of the prefactor, no competing magnetic contribution)? | S. Hikami, A. I. Larkin and Y. Nagaoka, Prog. Theor. Phys. 63, 707 (1980), doi:10.1143/PTP.63.707 | Sec. III B, S2 |
| P-28 | Band structure | Does the calculation treat the measured magnetic state (antiferromagnetic) and the 4f electrons, and are the gap and band order shown to be robust to the functional and lattice parameter? | W. Feng, D. Xiao, Y. Zhang and Y. Yao, Phys. Rev. B 82, 235121 (2010), doi:10.1103/PhysRevB.82.235121 (cited by the paper as [62]) | Sec. IV, Figs. 6-8, S7 |
| P-29 | Band structure and optics | Is the calculated quantity compared with experiment like for like (calculated sigma_1 against measured sigma_1)? | F. Hutt et al., Phys. Rev. Lett. 121, 176601 (2018), doi:10.1103/PhysRevLett.121.176601 (cited as [46]; the source computes sigma_1 from the band structure) | Secs. III D, IV |
| P-30 | Angular magnetoresistance | Are the fit phases fixed or reported and the uncertainties on C_2 and C_4 given, so that a sign change is meaningful; is the measurement geometry stated unambiguously? | JCGM 100:2008 (uncertainty of fitted parameters), doi:10.59161/JCGM100-2008E | Sec. III C, Fig. 3, S4 |

## Part B: Reference triage

Record check: every reference with a DOI-resolvable record was looked up. The reference list carries no DOIs, so I resolved each entry through a Crossref bibliographic query (api.crossref.org, opened in this run), then ran `scripts/verify_citations.py` on the resulting DOI list with the paper's own reference text: 61 of 63 records match, and 2 flagged as mismatching (details below). No retraction, correction or expression of concern was reported for any record. Ref. [35] is the Supplemental Material placeholder and has no record to check. Access in this phase is to bibliographic records only; any content reading is recorded in Phase 4.

### Reference table (references that a claim, number, method or the theoretical argument leans on)

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [46] Hutt et al., PRL 121, 176601 (2018) | comparison or benchmark for H7; basis of the "no triple points" argument | Sec. III D, p. 6, 7, 8; Sec. IV p. 9 | matches | none found | high |
| [52] Xu et al., PRB 93, 121110(R) (2016) | source of "W_D proportional to T^2 observed in TaAs" | Sec. III D p. 8 | matches (the OSTI record returned first for the title lists "Dai"; the PRB record matches) | none found | high |
| [51] Chorsi et al., Adv. Opt. Mater. 8, 1901192 (2020) | source of "W_D proportional to T^2 observed in Cd3As2" | p. 8 | matches | none found | high |
| [56] Liu et al., PRB 96, 235412 (2017) | source of n(T) proportional to T^3 for 3D Dirac semimetals | p. 8 | matches | none found | high |
| [16] Al-Sawai et al., PRB 82, 125208 (2010) | theoretical basis: Sb weakens band inversion; "LuPtSb" trivial order; functional dependence | Sec. I p. 1; Sec. IV p. 8 | matches | none found | high |
| [43] Dhital et al., PRB 107, 224414 (2023) | main outside support for "modification of Fermi surface in the AFM state" (H5) | p. 5 | matches | none found | high |
| [44] Malick et al., PRB 110, 165149 (2024) | same | p. 5 | matches | none found | high |
| [62] Feng et al., PRB 82, 235121 (2010) | theoretical basis: MBJ for half-Heuslers | p. 8 | matches | none found | medium |
| [42] Tran and Blaha, PRL 102, 226401 (2009) | basis of the MBJ method | p. 2 | matches | none found | medium |
| [21] Chen et al., Adv. Funct. Mater. 32, 2107526 (2021); [25] Zhang et al., PRB 102, 094424 (2020) | DyPtBi comparison (AFM, AHE) | p. 1 | match | none found | medium |
| [26] Pavlosiuk et al., PRB 99, 125142 (2019); [27] Zhu et al., PRB 113, 104401 (2026) | DyPdBi comparison | p. 1 | match | none found | medium |
| [6] Pavlosiuk et al., Sci. Rep. 6, 18797 (2016); [29] Dan et al., Adv. Funct. Mater. 34, 2402415 (2024) | HoPdBi: Schottky, sigma_dc trend; HLN analysis precedent | pp. 3, 7; SI S2 | match | none found | medium |
| [53] Joshi et al. (2019); [54] Mansur et al. (2025) | theory papers cited for "comparable optical responses have been predicted for narrow-gap half-Heusler" | p. 6-7, 8 | match | none found | medium |
| [57]-[59] Ashby-Carbotte; Tabert-Carbotte | theoretical basis of W_D proportional to T^2 | p. 8 | match | none found | medium |
| [60] Rodionov and Syzranov, PRB 91, 195107 (2015) | basis for "multiband, shifting chemical potential ... may renormalize Drude weight" | p. 8 | matches | none found | medium |
| [36] Tanner (2015); [37] Kuzmenko (2005) | basis of Kramers-Kronig and Drude-Lorentz methods | p. 2 | match | none found | medium |
| [55] Fox, Optical Properties of Solids | basis of Eq. 3 | p. 7 | mismatch: the Crossref record that resolves for this entry is a 2002 American Journal of Physics review (vol. 70) of the book; the entry gives "Vol. 70 (2001)" with no publisher | none found | low (standard textbook formula) |
| [32]-[34] Zhu et al. (2023); Ueda et al. (2025); Agarwal et al. (2026) | theory/related experimental support for sensitivity of half-Heuslers to magnetic polarization | p. 2; p. 10 | match | none found | medium |
| [61] Winiarski et al. (2018) | split-off band comparison (Gamma_7 0.6 eV) | p. 8 | matches | none found | low |

Background references checked at record level and on one line (low priority): [1]-[5], [7]-[15], [17]-[20], [22]-[24], [28], [30], [31], [38]-[41], [47]-[50], [63], [64] all match their records, with one record-form difference: [11] is printed as "Phys. B: Condens. Matter 80, 353 (1990)" while the record is Zeitschrift fur Physik B 80, 353 (1990). [45] is flagged by the script for first-author spelling only because the printed name "Popovi" has lost a diacritic (record: Popovic); the record otherwise matches. [35] is a placeholder ("Supplemental Material at [URL will be inserted by publisher]"); the paper had already been published in Phys. Rev. B when v1 was posted.

### Incomplete or placeholder citations

- [35] is a placeholder with no URL; the supplement is bound into the arXiv PDF.
- "[see Fig. S4](c) [35]]" (p. 5) has a bracket typo. "temperatures ranging from 450 K" (p. 5) is garbled.
- The claim at p. 4 that the low-field magnetoconductivity "is similar to that reported in several rare-earth HHs" has no reference at the sentence; the fit is attributed to refs [6, 29] only in the SI.
- The claim in SI S2 that alpha of order 10^6 is "consistent with the value reported for other bulk materials" has no reference.
- Every number [1]-[64] cited in the text has an entry in the list.

### Relevant work the paper does not cite (named only where verifiable)

- An existing single-crystal study of a neighbouring Pt-antimonide half-Heusler, HoPtSb: "Structural, thermodynamic and magnetotransport properties of half-Heusler compound HoPtSb", J. Alloys Compd. (2020), doi:10.1016/j.jallcom.2020.154467 (record found through Crossref in this run; content not opened). A reader would expect it in a paragraph that says the antimonides are much less studied than the bismuthides and that single-crystal DyPtSb is "largely unexplored".
- The multi-carrier Hall-analysis literature that the Hall analysis rests on, for example Beck and Anderson (above), which discusses what a single-field Hall data set can and cannot determine.

### Reading list for Phase 4 (fixed after Phase 2; see `02_claims_registry.md`)

[46], [52], [51], [56], [16], [43], [44]. Not planned for reading: [57]-[59] and [60] (theory background for T-scaling, medium), [53]-[54].
