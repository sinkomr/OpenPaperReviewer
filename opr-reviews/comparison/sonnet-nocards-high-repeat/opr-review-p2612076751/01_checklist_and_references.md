# Phase 1: Checklist and reference triage

Technique and claim cards: no technique cards installed (ablation). The techniques used in the paper, all without a card, are: SQUID magnetometry and relaxation calorimetry; four-probe DC transport with rotator (MR, Hall, angular MR); Hikami-Larkin-Nagaoka (HLN) analysis; semiclassical multiband Hall-conductivity fitting; infrared reflectivity with Kramers-Kronig analysis and Drude-Lorentz fitting; and DFT band-structure calculations (VASP, GGA, MBJGGA, GGA+U). Concerns from intake: none (standard review).

## Part A: Checklist

### Core cards (every item applies unless listed under "Dropped")

| Item | Question as applied to this paper | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 1-5 and S2-S4 (raw M, C, rho, rho_xy, R(omega), rho(theta)) available, and is a repository or reason given? | C-AVAILABILITY 1 | whole paper; no statement found |
| P-2 | Is the analysis described precisely enough to repeat: HLN fit, three-band Hall fit, AMR harmonic fit, Drude-Lorentz and KK analysis, DFT inputs? | C-AVAILABILITY 2 | Sec. II, III.B-D, S2-S4 |
| P-3 | Does each headline quantity (mu_eff, theta_P, TN, Bc, carrier densities and mobilities, omega_p, gamma, L_phi, alpha, C2, C4, the 4 T scale, gaps) carry an uncertainty and a stated way of getting it? | C-UNCERTAINTY 1 | Sec. III, S2-S4 |
| P-4 | Are uncertainties carried into derived quantities (sigma_dc from omega_p and gamma, n and mobility from fits, effective mass)? | C-UNCERTAINTY 2 | Eq. 3-4, Fig. 5, S3 |
| P-5 | Is calibration described: magnetometer, thermometry in PPMS with rotator (angle calibration, misalignment), reflectivity referencing against gold, absolute scale? | C-UNCERTAINTY 3 | Sec. II.A |
| P-6 | Is there a control comparison where the claimed effect should be absent (a non-magnetic or paramagnetic reference, T above TN, a sample with different orientation)? | C-CONTROLS 1 | AMR, MR, Hall |
| P-7 | For each headline interpretation (multiband transport, field-induced Fermi-surface reconstruction, non-Dirac optical response, band anisotropy explains AMR) is every ordinary alternative tested by a measurement and not only argued against? | C-CONTROLS 3 | H1-H9 |
| P-8 | Is each step from raw data to the plotted or quoted result described (symmetrization, AMR offset removal, Kramers-Kronig extrapolations, Drude-Lorentz parameterization, Hall to sigma_xy conversion)? | C-PROCESSING 1 | Sec. II, III.B-D |
| P-9 | Are unprocessed data shown next to processed data for the key results (raw R(omega) and dc rho_xy vs fitted curves; raw angular scans)? | C-PROCESSING 2 | Figs. 3, 4, S3, S4 |
| P-10 | Do the features claimed (sign change at 4 T, linear-in-omega absence, plasma-edge trends) survive changes of processing choices (fit model, number of oscillators, extrapolation, harmonic content of the fit)? | C-PROCESSING 3 | Secs. III.C, III.D |
| P-11 | For tier-3 claims (H3, H7, H9) is the evidence strong enough to exclude ordinary explanations, or is it routine-level evidence? | C-EVIDENCE 1 | H3, H7, H9 |
| P-12 | Does more than one independent kind of measurement support each headline claim (for the 4 T scale: M(B), C(T,B), MR, AMR, Hall)? | C-EVIDENCE 2 | H2, H3, H9 |
| P-13 | Does each sentence of the abstract and of Sec. V correspond to a specific result, stated no more strongly than that result? | C-EVIDENCE 3 | Abstract, Sec. V |
| P-14 | Does any plotted or quoted value lie beyond an established limit or far beyond values reported by others (for example, scattering rate rising on cooling, HLN alpha of order 10^6, optical gap vs calculated gap, omega_p vs GdPtBi)? | C-EVIDENCE 4 | Figs. 5, S2, S6 |
| P-15 | Does each quantity have the same value wherever it appears (TN, 4 T, 100 K vs 120 K, plane of rotation, mu_eff, Egap)? | C-CONSISTENCY 1 | whole paper |
| P-16 | Can derived numbers be recomputed from stated inputs (mu_eff and theta_P from Fig. 1b; sigma_dc from Eq. 3; sigma_0 and MR from the three-band parameters; HLN alpha)? | C-CONSISTENCY 2 | Fig. 1b, Fig. 5, S2, S3 |
| P-17 | Does each figure show what the text says it shows (Fig. S4c vs "both components change sign"; Fig. 3 caption vs text on rotation plane; Fig. 2b-c vs "comparable magnitude")? | C-CONSISTENCY 3 | Figs. 2, 3, S4, S5 |
| P-18 | Where two panels are separate measurements (Fig. 3 vs Fig. S4; Fig. S5 vs S4), do they show different data, and where one is a replot is it stated? | C-CONSISTENCY 4 | Figs. 3, S4, S5 |
| P-19 | Is the number of independent crystals behind each result stated, with the unit of replication (one crystal for all measurements?) | C-STATISTICS 1 | Sec. II |
| P-20 | Are analysis choices disclosed: choice of fit ranges (HLN B < 0.5 T), number of bands, how representative curves in Fig. 3 were chosen, exclusion of data? | C-STATISTICS 3 | S2, S3, S4 |
| P-21 | Is scatter consistent with the measurement (HLN fits to four points; harmonic fits to angular scans with visible residuals; smoothness of Hall curves)? | C-STATISTICS 4 | S2, S3, S4 |

### Ad hoc items (techniques with no card, headline-relevant)

| Item | Question | Source | Benchmark | Where |
|---|---|---|---|---|
| P-22 | Is the multiband Hall fit constrained by the measured rho_xx(B) and MR with the same parameters, and does it reproduce rho_xx(0)? | ad hoc | Schindler et al., PRB 101, 125119 (2020), who fit rho_xy and transverse MR with the same two-carrier parameters (C-001, full text opened) | S3, Sec. III.B |
| P-23 | In a magnetic compound whose relatives show large anomalous Hall effects, is an anomalous Hall contribution proportional to magnetization considered before the Hall nonlinearity is assigned to multiple carriers? | ad hoc | Zhang et al., PRB 102, 094424 (2020) on DyPtBi (C-008); Shekhar et al., PNAS 115, 9140 (2018) on GdPtBi/NdPtBi (C-011); both abstract-level | Fig. 2d, S3, Sec. III.B |
| P-24 | Are the angular components allowed by the crystal symmetry for the stated I and B geometry identified, and are phases and sign conventions of C2, C4 reported? | ad hoc | Symmetry argument; no source opened. Unverified judgement. | Sec. III.C, S4 |
| P-25 | Is the optical test for linear-in-omega sigma1 made over a frequency window and with a free-carrier subtraction comparable to the benchmark measurement on GdPtBi? | ad hoc | Hutt et al., PRL 121, 176601 (2018): linear sigma1 over 50-800 cm^-1 for T <= 50 K, measured from 20 cm^-1 (C-002, full text opened) | Sec. III.D, Fig. 4 |
| P-26 | Is the HLN fit justified for a bulk antiferromagnet, with alpha of the expected size and a field range free of magnetic transitions? | ad hoc | Pavlosiuk et al., Sci. Rep. 6, 18797 (2016), who obtained alpha of order 10^4 and note that 1/2 is expected for a 2D system (C-007, full text opened) | S2 |
| P-27 | Is the stated band order and gap checked against other functionals and published results for the same or neighbouring compounds? | ad hoc | Feng et al., PRB 82, 235121 (2010) (C-003, full text opened) | Sec. IV, Figs. 6, S7 |

### Dropped

- C-CONTROLS 2 (randomization, blinding): not a practice in this kind of condensed-matter measurement; the question of an analysis fixed in advance is covered by P-20.
- C-STATISTICS 2 (effect sizes versus significance thresholds): the paper draws no conclusion from a significance threshold; uncertainties are covered by P-3, P-4 and P-21.

## Part B: Reference triage

Record check: each of the 62 references that carry a DOI or are findable was looked up. The reference list itself gives no identifiers; the DOIs were found by a Crossref bibliographic search and then checked with `scripts/verify_citations.py` (62 of 62 records agree with the reference text on first author, year and title). Two references name a venue that differs from the record: see "Record mismatches" below. [35] is the Supplemental Material placeholder and [55] a textbook (not checked).

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [46] Hutt et al., PRL 121, 176601 | comparison benchmark; sole experimental comparator for the "no linear-in-frequency sigma1, no triple points" claim and for omega_p, plasma-edge trends | Sec. III.D (6 places), Sec. IV | matches | none found | high |
| [62] Feng et al., PRB 82, 235121 | basis of method choice (MBJ) and of band-order statements | Sec. IV | matches | none found | high |
| [16] Al-Sawai et al., PRB 82, 125208 | theoretical basis; Sb weakens inversion; "recent findings for LuPtSb" | Introduction; Sec. IV (2 places) | matches | none found | high |
| [52] Xu et al., PRB 93, 121110 | support for T^2 Drude-weight scaling in TaAs | Sec. III.D | matches | none found | high |
| [51] Chorsi et al., Adv. Opt. Mater. 8, 1901192 | support for T^2 scaling in Cd3As2; also cited for power-law sigma1 | Sec. III.D | matches | none found | high |
| [56] Liu et al., PRB 96, 235412 | basis of n(T) proportional to T^3 | Sec. III.D | matches | none found | high |
| [57] Ashby and Carbotte, PRB 89, 245121 | theory behind W_D proportional to T^2 | Sec. III.D | matches | none found | high |
| [58] Tabert and Carbotte, PRB 93, 085442 | theory behind W_D proportional to T^2 | Sec. III.D | matches | none found | high |
| [59] Tabert, Carbotte and Nicol, PRB 93, 085426 | theory behind W_D proportional to T^2 | Sec. III.D | matches | an erratum record exists (PRB 94, 039901 (2016)); contents not read | high |
| [6] Pavlosiuk et al., Sci. Rep. 6, 18797 | Schottky hump; HLN practice; "similar behavior" for sigma_dc | Sec. III.A, III.D, S2 | matches | none found | medium |
| [17] Schindler et al., PRB 101, 125119 | one of three supports for "multiband transport" | Sec. V | matches | none found | medium |
| [21] Chen et al., Adv. Funct. Mater. 32, 2107526 | DyPtBi; "magnetic scattering" | Introduction; Sec. V | matches | none found | medium |
| [25] Zhang et al., PRB 102, 094424 | DyPtBi; "field-induced changes in electronic structure" | Introduction; Sec. V | matches | none found | medium |
| [64] Suzuki et al., Nat. Phys. 12, 1119 | "field-induced changes in electronic structure" | Sec. V | matches | none found | medium |
| [33] Ueda et al., PRB 111, 035140 | "field-induced changes", "affect carrier velocities and scattering" | Introduction; Sec. V (2 places) | matches | none found | medium |
| [43] Dhital et al., PRB 107, 224414; [44] Malick et al., PRB 110, 165149 | support for "modification of Fermi surface in the AFM state under applied field" | Sec. III.B | match | none found | medium |
| [53] Joshi et al., Heliyon 5, e01155; [54] Mansur et al., RSC Adv. 15, 38562 | support that comparable optical responses are predicted for narrow-gap HH | Sec. III.D (2 places) | match | none found | medium |
| [60] Rodionov and Syzranov, PRB 91, 195107 | support that optical mass may renormalize the Drude weight | Sec. III.D | matches | none found | medium |
| [36] Tanner, PRB 91, 035123; [37] Kuzmenko, Rev. Sci. Instrum. 76, 083108 | basis of method (Kramers-Kronig, RefFIT) | Sec. II.A | match | none found | medium (standard tools) |
| [38]-[42] VASP, PBE, MBJ | basis of method | Sec. II.B | match | none found | low (standard) |
| [18] Shekhar et al.; [26] Pavlosiuk et al. | not cited for the points they bear on here (anomalous Hall; current jetting); read as alternatives sources | Introduction | match | none found | low |

### Background, low priority

[1]-[5], [7]-[15], [19], [20], [22]-[24], [27]-[32], [34], [45], [47]-[50], [55], [61], [63]: background or authors' own prior work. Records match for all that were looked up. [48] (Hosur et al., PRL 108, 046602) carries an erratum (PRL 123, 079901 (2019)) that corrects numerical factors in its Eqs. 1, 7, 8; the paper cites [48] only in a list for the general statement that power-law sigma1 is associated with topological materials, so no claim leans on the corrected equations. [55] is a textbook and was not checked.

### Record mismatches

- [11] is given as "Phys. B: Condens. Matter 80, 353 (1990)"; the record for the paper (Aliev et al., Narrow band in the intermetallic compounds MNiSn) is Z. Phys. B Condensed Matter 80, 353 (1990). Venue differs; nothing else.
- [32] is given as "J. Phys. Commun. 6, 346 (2023)"; the record (Zhu et al., Large anomalous Hall effect and negative magnetoresistance in half-topological semimetals) is Communications Physics 6, 346 (2023). Venue differs.

### Incomplete or placeholder citations

- [35] "Supplemental Material at [URL will be inserted by publisher]"; the supplement is included in the PDF supplied. Its description lists "Ref. [6, 29]" as supplement content.
- Citations of figures and panels that do not match: the Fig. 3 caption calls the rotation plane (001) while Sec. III.C says (010); the Fig. S5 caption refers to panels (c) and (d) where the panels are labelled (b) and (c); the Supplementary contents list names S6 "Fermi surfaces" while the section shows GGA band plots (no Fermi surface is shown).
- The text cites no source for the free-ion Dy3+ moment (10.48 mu_B), the 3nR limit or the WAL "bulk channel" argument.

### Relevant work not cited

- K. Ciesielski et al., Structural, thermodynamic and magnetotransport properties of half-Heusler compound HoPtSb, J. Alloys Compd. 829, 154467 (2020) (doi:10.1016/j.jallcom.2020.154467; abstract read, C-018): the abstract reports atomic disorder in HoPtSb and disorder-related transport, including a high-field resistivity upturn. A reader would expect it in a paper that says the antimonides have received "much less attention" and in a discussion of the origin of a high-field MR upturn in a rare-earth PtSb compound.

Citation ids used so far: C-001 Schindler [17]; C-002 Hutt [46]; C-003 Feng [62]; C-004 Al-Sawai [16]; C-005 Xu [52]; C-006 Liu [56]; C-007 Pavlosiuk HoPdBi [6]; C-008 Zhang [25]; C-009 Chen [21]; C-010 Suzuki [64]; C-011 Shekhar [18]; C-012 Joshi [53]; C-013 Mansur [54]; C-014 Chorsi [51]; C-015 Rodionov [60]; C-016 Tabert and Carbotte [58]; C-017 Tabert, Carbotte and Nicol [59]; C-018 Ciesielski HoPtSb; C-019 Dhital [43]; C-020 Malick [44]; C-021 Ueda [33]; C-022 Pavlosiuk DyPdBi [26]; C-023 Ashby and Carbotte [57]; C-024 Hosur erratum [48].
