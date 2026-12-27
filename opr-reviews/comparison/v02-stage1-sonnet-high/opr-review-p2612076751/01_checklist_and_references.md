# Phase 1: Checklist and reference triage

## Part A: Checklist

### Core cards (all seven cards in `references/checklists/INDEX.md` apply)

| Id | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, with a stated place? | C-AVAILABILITY.1 | whole paper; data statement |
| P-2 | Is the analysis described precisely enough to repeat (fit protocols, extrapolations, DFT set-up)? | C-AVAILABILITY.2 | Secs. II, III B-D, IV; SI S2-S4 |
| P-3 | Does each reported quantity carry an uncertainty and a stated way of getting it? | C-UNCERTAINTY.1 | T_N, mu_eff, theta_P, n, mu, omega_p, gamma, gaps, rho values |
| P-4 | Are uncertainties carried into derived quantities (Drude parameters, Hall fit parameters, sigma_dc)? | C-UNCERTAINTY.2 | Figs. 5, S3; Eqs. 2-4 |
| P-5 | Is calibration described (thermometry, field, reflectance reference, geometry factor)? | C-UNCERTAINTY.3 | Sec. II A; Figs. 2, 4 |
| P-6 | Is there a control or comparison in which the claimed effect should be absent? | C-CONTROLS.1 | AMR 2 K vs 4 K; MR above T_N; Hall |
| P-7 | Is each interpretation tested by a measurement, not only argued against? | C-CONTROLS.3 | FS reconstruction; chiral anomaly; Dirac/Weyl; WAL |
| P-8 | Is each processing step (symmetrization, KK, Drude-Lorentz, harmonic fits) described to be repeatable? | C-PROCESSING.1 | Secs. II A, III C-D |
| P-9 | Is unprocessed data shown next to processed data for headline results? | C-PROCESSING.2 | Figs. 2, 3, S4, 4 |
| P-10 | Do the features survive reasonable changes of the processing/fit choices (fit range, band number, oscillator set)? | C-PROCESSING.3 | Hall three-band vs two-band; Eq. 2 fits; Drude-Lorentz |
| P-11 | For tier-3 claims, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE.1 | FS reconstruction; transport governed by combined mechanisms; anisotropy explained by bands |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE.2 | all headline claims |
| P-13 | Does each conclusion in abstract/conclusion correspond to a result stated no more strongly? | C-EVIDENCE.3 | abstract; Sec. V |
| P-14 | Does any value lie beyond established limits or best values of others, unremarked? | C-EVIDENCE.4 | omega_p vs GdPtBi; narrow-gap values; alpha of HLN |
| P-15 | Does each quantity have one value in abstract, text, captions, SI? | C-CONSISTENCY.1 | 4 T scale; T_N; gap values; (001)/(100) faces |
| P-16 | Can derived numbers be recomputed from the reported inputs? | C-CONSISTENCY.2 | Hall fit vs rho(2 K); sigma_dc from omega_p, gamma; eps_inf; 3nR; mu_eff |
| P-17 | Do figures show what the text says (axes, panels, captions)? | C-CONSISTENCY.3 | Figs. 2-5, S4, S5 vs text |
| P-18 | Where panels are separate measurements, do they show different data? | C-CONSISTENCY.4 | Fig. 3 (b)-(m); Fig. 4a spectra; Fig. S3 |
| P-19 | Is the number of independent samples stated, and what counts as one? | C-STATISTICS.1 | all measurements |
| P-20 | Are conclusions based on effect sizes with uncertainties, not only thresholds? | C-STATISTICS.2 | sign changes of C2, C4; Hall parameters |
| P-21 | Are analysis choices (which data shown, models selected) disclosed? | C-STATISTICS.3 | selection of band number; temperatures shown |
| P-22 | Is scatter consistent with the stated measurement (not too smooth or too noisy)? | C-STATISTICS.4 | Fig. S2 (four points per curve), Fig. S3 fits |

Dropped: C-CONTROLS.2 (randomization and blinding), since these are single-crystal physical measurements with no allocation or observer-dependent scoring.

### User concerns

None (standard review).

### Ad hoc items (techniques that matter to the headline)

Techniques used: flux crystal growth with EDS/Laue characterisation; SQUID magnetometry; relaxation calorimetry; four-probe magnetotransport (MR, Hall, angular MR); semiclassical multi-band Hall fitting; HLN weak-antilocalization fitting; infrared reflectivity with Kramers-Kronig and Drude-Lorentz analysis; DFT (VASP, GGA, MBJGGA, GGA+U) band-structure calculations. Ad hoc items were written for the four techniques on which headline claims rest (Hall fitting, optics, DFT, plus HLN and AMR as supporting analyses). Standard magnetometry and calorimetry, and the crystal growth, got none: the thermodynamic claims are routine.

| Id | Question | Technique | Benchmark | Applies to |
|---|---|---|---|---|
| P-23 | Is the number of carrier bands in a Hall fit justified, and are the parameters constrained by more than sigma_xy alone (for instance sum e n_i mu_i reproducing the zero-field sigma_xx, and rho_xx(B) fitted together)? | multi-band Hall analysis | C-016 (Beck and Anderson 1987, field-dependent Hall analysis); unverified judgement, record only | Fig. S3; Sec. III B |
| P-24 | Do fitted carrier densities and mobilities evolve continuously with temperature, and is a change of model order (two to three bands) shown to be required, not merely allowed? | multi-band Hall analysis | C-016; unverified judgement | Fig. S3(f); S3 text |
| P-25 | Is the HLN expression applied in its regime of validity (2D sheet conductance, prefactor alpha of order 1/2 per channel, fit over a field window with enough points and uncertainties), and are magnetic-order and classical orbital contributions excluded? | HLN fitting | C-014 (Hikami, Larkin, Nagaoka 1980, title: "...in the Two Dimensional Random System"); unverified judgement, record only | Fig. S2; Sec. III B |
| P-26 | Is the lowest measured frequency small compared with the Drude scattering rate, and is the below-range extrapolation stated and tested? | IR reflectivity, KK, Drude-Lorentz | C-001 (a comparable study of a half-Heusler measured to 20 cm^-1 with Lorentz-fit extrapolation) | Sec. II A; Fig. 4 |
| P-27 | Is the optical dc conductivity compared with measured dc on the same sample, with differences accounted for, and are epsilon_inf and the full oscillator parameters given? | IR reflectivity analysis | C-001 | Fig. 5; Eq. 3 |
| P-28 | Is a null result (no linear sigma_1) tested over the same frequency window, sample surface and temperature at which the comparison work saw the feature, with free-carrier masking considered? | IR comparison with GdPtBi | C-001 | Sec. III D |
| P-29 | Is a temperature trend of the Drude weight compared with a model valid in that regime (mu relative to k_B T), with chemical-potential shifts considered? | Drude weight vs Dirac/Weyl models | C-002 | Eq. 4 discussion |
| P-30 | Do the DFT calculations model the actual magnetic state (AFM ground state; field-polarized state), and is the 4f occupation (initial moments, orbital occupation) converged and shown not to bias the band differences between magnetization directions? | DFT+U for 4f compounds | C-015 (Dudarev et al. 1998, rotationally invariant LSDA+U); unverified judgement, record only | Figs. 6-8 |
| P-31 | Is the dependence of band order on functional and lattice parameter shown, and is a measured lattice parameter used or compared? | MBJ / GGA half-Heusler calculations | C-008 (full text) | Fig. 6, S7 |
| P-32 | In an angular MR harmonic fit, are the geometry, angle origin, phases and sign convention defined, and is the fit quality shown across the whole field range so that sign changes of C2 and C4 can be read? | AMR analysis | none available; unverified judgement | Eq. 2; Fig. S4 |

## Part B: Reference triage

Method: every reference was matched to a bibliographic record through Crossref (bibliographic query by author, title, venue and year, since the paper prints no DOIs); `scripts/verify_citations.py` was then run on the 62 records found, which compared first author, year and title (62 matches). Volume, page and journal were compared by hand from the Crossref lookup. References [35] (SuppMat placeholder) and [55] (a textbook) were not checked.

Record findings:
- [32] mismatch: printed "J. Phys. Commun. 6, 346 (2023)"; the Crossref record is Communications Physics 6, 346 (2023) (DOI 10.1038/s42005-023-01469-6).
- [11] mismatch in venue form only: printed "Phys.B:Condens.Matter. 80, 353 (1990)"; the record is Z. Phys. B Condensed Matter 80, 353 (1990) (DOI 10.1007/BF01323516).
- [48] Hosur et al. and [59] Tabert et al.: records match, and each has an erratum on record (PRL 123, 079901 (2019), DOI 10.1103/PhysRevLett.123.079901; PRB 94, 039901 (2016), DOI 10.1103/PhysRevB.94.039901). The erratum texts could not be opened.
- [27] DyPdBi, PRB 113, 104401 (2026) matches (DOI 10.1103/g6yk-bz3k). [31] and [34] and [30] match (PRB 112, 184433; PRMaterials 10, 064407; PRB 112, 134431 (DOI 10.1103/29bg-k9vh)).
- All other records match: first author, year, volume, page, title.
- Notices: none found on any other record from the Crossref metadata returned (no update-to entries).

### Reading-list candidates (role, where cited, priority)

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [46] Hutt et al., PRL 121, 176601 | comparison benchmark for the optical null result; "isostructural GdPtBi"; plasma-frequency comparison | p. 6, p. 7, p. 9; claims on sigma_1, omega_p | matches | none | high |
| [59] Tabert et al., PRB 93, 085426 | theoretical basis of W_D ~ T^2 argument (with [57], [58]) | p. 8 | matches | erratum on record, not opened | high |
| [52] Xu et al., PRB 93, 121110 | experimental support for Weyl W_D scaling | p. 8 | matches | none | medium |
| [51] Chorsi et al., Adv. Opt. Mater. 8, 1901192 | experimental support for Dirac W_D ~ T^2 | p. 8 | matches | none | medium |
| [56] Liu et al., PRB 96, 235412 | basis for n(T) ~ T^3 | p. 8 | matches | none | medium |
| [60] Rodionov and Syzranov, PRB 91, 195107 | support for "shifting chemical potential ... may renormalize apparent Drude weight" | p. 8 | matches | none | medium |
| [43] Dhital et al., PRB 107, 224414; [44] Malick et al., PRB 110, 165149 | sole cited support for "modification of Fermi surface in the AFM state under an applied magnetic field, as previously discussed" | p. 5 | match | none | high (support for a tier-3 headline claim) |
| [16] Al-Sawai et al., PRB 82, 125208 | theory basis: Sb-based HH near trivial/inverted boundary; "findings for LuPtSb" | p. 1, p. 8 | matches | none | high |
| [62] Feng et al., PRB 82, 235121 | basis for MBJ band-order sensitivity | p. 8 | matches | none | medium |
| [53] Joshi et al., Heliyon 5, e01155; [54] Mansur et al., RSC Adv. 15, 38562 | sole support for "comparable optical responses ... predicted for related narrow-gap half-Heusler compounds" | p. 6-7, p. 8 | match | none | medium |
| [25] Zhang et al.; [33] Ueda et al.; [64] Suzuki et al. | cited for "field-induced changes in electronic structure" as a mechanism; [32-34] for sensitivity to magnetic polarization | p. 1, p. 10 | match | none | low |
| [6], [29] Pavlosiuk; Dan et al. | prior use of HLN fits in rare-earth HH | SI S2 | match | none | low |
| [36] Tanner; [37] Kuzmenko; [38]-[42] VASP, PBE, MBJ | basis of methods | p. 2 | match | none | low (standard method papers) |
| [3], [17]-[24], [26]-[31], [34], [45], [47]-[50], [55]-[58], [61], [63] | background or comparison | various | match, [55] book not checked | none | low |
| [1], [2], [4], [5], [7]-[15] | background | p. 1 | match | none | low |

Not checked: [35] (placeholder), [55] (textbook, Fox, Optical Properties of Solids, no identifier).

### Incomplete or placeholder citations

- [35] "Supplemental Material at [URL will be inserted by publisher]" (placeholder); the same entry says the supplement also contains "Ref. [6, 29]".
- Stray bracket in text, p. 5: "[see Fig. S4](c) [35]]".
- The Fig. 2 caption describes panels a-c only; panel d (Hall resistivity) has no caption entry. The Fig. S5 caption cites panels (c), (d), the figure has (b), (c). In Fig. 4a's legend "200K" appears twice.

### Relevant work not cited

- Ciesielski et al., "Structural, thermodynamic and magnetotransport properties of half-Heusler compound HoPtSb", J. Alloys Compd. 829, 154467 (2020), DOI 10.1016/j.jallcom.2020.154467 (C-013; abstract read). It is a direct member of the RPtSb family, reports atomic disorder by HRTEM and a disorder-affected resistivity with an upturn in strong field; a reader would expect it in a paper that says antimonides "have received much less attention" and that attributes MR features to intrinsic Fermi-surface changes.
- Crossref/OpenAlex searches (2026-12-16) for "DyPtSb" return only this paper and a 1974 structure paper; this is consistent with the paper's statement that DyPtSb single crystals are largely unexplored; no earlier transport study of DyPtSb appeared in these searches (the 1974 hit is a crystal-structure paper and was not opened).
