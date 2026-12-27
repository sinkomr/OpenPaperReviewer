# Phase 1: Checklist and reference triage

Intake: standard review (stated in the request; automated run). No user concerns, so no `user` items.

## Part A: Checklist

No technique cards installed (ablation). Only the seven core cards were used: core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md (paths relative to the skill folder, `references/checklists/`).

Techniques used in the paper (all count as techniques with no card): pulsed laser deposition from a Sr2Ta2O7 target; XRD, XRR, reciprocal space mapping; AFM/FESEM; XPS (Ta 4f valence analysis); four-terminal resistivity; magnetoresistance; Hall effect with a three-carrier fit; weak-antilocalization analysis with the Hikami-Larkin-Nagaoka (HLN) formula; conversion of a spin-orbit length to a Rashba parameter.

### Core items

| Item | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the main results available, with a stated location? | C-AVAILABILITY 1 | Data availability statement |
| P-2 | Is the analysis described precisely enough to redo it (HLN, three-carrier fit, XPS fits)? | C-AVAILABILITY 2 | Secs. III.A-B; Eqs. 1-4 |
| P-3 | Does every headline quantity carry an uncertainty and a stated way of getting it? | C-UNCERTAINTY 1 | alpha_R, mu_2DEG, MR, RRR, l_so, l_phi |
| P-4 | Are uncertainties carried into derived quantities (alpha_R from l_so and m; n, mu from Hall)? | C-UNCERTAINTY 2 | alpha_R; n_2DEG, mu_2DEG |
| P-5 | Is instrument and thickness calibration described (XRR thickness, PPMS, XPS)? | C-UNCERTAINTY 3 | Sec. II |
| P-6 | Is there a control in which the effect should be absent (e.g. insulating substrate, other thickness, SrNbO3/SrVO3)? | C-CONTROLS 1 | WAL, 2DEG, Rashba |
| P-7 | Were randomization, blinding or a pre-fixed analysis used? (probably not applicable to materials measurements; state) | C-CONTROLS 2 | all |
| P-8 | For each headline interpretation, is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | H3, H5, H6, H7 |
| P-9 | Is every processing step between raw data and plotted result described (symmetrization, sigma_xx conversion, HLN fit range, Hall fits, XPS fits)? | C-PROCESSING 1 | Figs. 4-6 |
| P-10 | Is unprocessed data shown alongside processed data for key results? | C-PROCESSING 2 | Figs. 4, 5a, 6a |
| P-11 | Do the features claimed survive reasonable changes to processing choices (fit range, fixed parameters)? | C-PROCESSING 3 | HLN and Hall fits |
| P-12 | Is the evidence for tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | H3, H4, H7, H8, H9 |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | all headline claims |
| P-14 | Is each abstract/conclusion statement traceable to a result, stated no more strongly? | C-EVIDENCE 3 | Abstract; Conclusions |
| P-15 | Does any quoted value lie beyond an established limit or far beyond best values from others? (e.g. HLN prefactor alpha ~ 1e6; 3000 cm2/Vs vs LAO/STO) | C-EVIDENCE 4 | Eq. 2; Fig. 6c |
| P-16 | Does each quantity keep one value and unit across abstract, text, tables, figures, supplement? | C-CONSISTENCY 1 | whole paper |
| P-17 | Can derived numbers be recomputed from the inputs given? | C-CONSISTENCY 2 | alpha_R, n_theory, orders of magnitude, MR ratios |
| P-18 | Does each figure show what the text says, with readable axes and units? | C-CONSISTENCY 3 | all figures |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 3, 4, 5, S8 |
| P-20 | Is the number of independent samples stated, with the unit of replication? | C-STATISTICS 1 | all |
| P-21 | Are effect sizes given with uncertainties and not only thresholds? | C-STATISTICS 2 | fit results |
| P-22 | Are analysis choices (which films shown, fit ranges, fixed parameters, exclusions) disclosed? | C-STATISTICS 3 | Figs. 4-6; S8 |
| P-23 | Does the scatter fit the measurement (too-smooth fits; selected data)? | C-STATISTICS 4 | Figs. 5, 6 |

### Ad hoc items (techniques with no card)

These come from standard practice in magnetotransport of oxide interfaces. Benchmarks are sources opened in this run (cited by id in the citations table) or are marked unverified judgement.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-24 | Is the WAL fit done on a sheet magnetoconductance in units of e^2/(pi h), with a prefactor of order one, after the classical magnetoresistance has been dealt with? Benchmark: Caviglia et al. 2010 normalize the magnetoconductance to e^2/(pi h) for a 2D layer (C-005); Okuma et al. 2024 do the same for SrTaO3 films (C-001). | ad hoc | Eq. 2; Fig. 5a; S8 |
| P-25 | Is the conversion from l_so to alpha_R given with an effective mass and a check that spin relaxation follows the D'yakonov-Perel mechanism (spin-orbit time inversely proportional to momentum scattering time)? Benchmark: C-005 (relation between tau_so and alpha), C-006 (Okuma SrNbO3 tests tau_so against tau). | ad hoc | alpha_R = hbar^2/(2 m l_SO) |
| P-26 | Are fit parameters reported with uncertainties, a fit range inside the validity of the HLN theory (field well below the transport field), and a test that alpha, B_so, B_phi and D are separately determined? Benchmark: none opened; unverified judgement (HLN original, ref. [45], not opened). | ad hoc | Eq. 2; Fig. 5b-f |
| P-27 | Is a multi-carrier Hall fit constrained by rho_xx(B) as well as rho_xy(B), and are the fitted channel conductances consistent with the measured zero-field sheet conductance? Benchmark: Zhang et al. 2021 call their multicarrier fit "semi-qualitative", with large errors (C-002). | ad hoc | Eqs. 3-4; Fig. 6 |
| P-28 | Is the interfacial origin of a WAL or Hall signal separated from the film by a control (insulating substrate, gating, field-angle dependence, thickness series scaled to the interface)? Benchmark: C-002 (STA on GdScO3 vs STO), C-001 (STA on insulating LSAT). | ad hoc | H3, H5, H7 |
| P-29 | Does the XPS Ta4+ fraction account for surface oxidation and probing depth, when films are exposed to air before analysis? Benchmark: none opened; unverified judgement. | ad hoc | Fig. 2 |

Card items dropped as not applicable: none dropped outright. P-7 (randomization/blinding) is retained and will be answered "not applicable" for materials measurements.

## Part B: Reference triage

Record checks were made with `scripts/verify_citations.py` on the 63 references that carry or were given an identifier (output kept in the work folder), plus Crossref bibliographic searches for those printed without a DOI. All records exist as cited, with the exceptions listed below. "matches" below means the first author, year and venue agree with the record found.

### Priority references

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [30] Okuma et al., Appl. Phys. Express 17, 093001 (2024) | Benchmark for alpha_R and l_so in STA; source for "critical thickness ~80 nm" and "best FWHM values"; sole prior experimental alpha_R for STA | Sec. I; Sec. III.A (twice); Sec. III.B; Fig. 5d | matches (Crossref 10.35848/1882-0786/ad7932) | none found | high |
| [28] Zhang et al., Small Sci. 2, 2100087 (2021) | Source of the 2DEG at STA/STO, of the three-carrier model, and of mu_STO; source for "ohmic junction" | Sec. I; III.B (Hall, mobility) | matches (10.1002/smsc.202100087) | none found | high |
| [37] same work as [28] | Cited for rho at 2 K, RRR, band-alignment models | Sec. III.B (3 times) | duplicate of [28] (same authors, title, venue, year, DOI) | none found | high (read with [28]) |
| [31] Ohtomo and Hwang, Nature 427, 423 (2004) | Benchmark for "conventional oxide 2DEGs" mobility | Sec. I; Sec. III.B | matches (10.1038/nature02308) | erratum on the record: doi:10.1038/nature04773 | high |
| [43] Zhang et al., Phys. Rev. B 104, L161404 (2021) | Cited for MR consistent with "high-purity STA and SrNbO3" | Sec. III.B | matches (10.1103/physrevb.104.l161404) | none found | high |
| [59] Okuma et al., Phys. Rev. Mater. 8, 015001 (2024) | Benchmark alpha_R for SrNbO3 | Sec. III.B | matches (10.1103/physrevmaterials.8.015001) | none found | high |
| [56] Caviglia et al., PRL 104, 126803 (2010) | Benchmark for B_so, B_phi at LAO/STO (with [55], [57]) | Sec. III.B | matches | none found | medium |
| [55] Hurand et al., Sci. Rep. 5, 12751 (2015); [57] Lin et al., Nat. Commun. 10 (2019) | Benchmarks for B_so, B_phi at LAO/STO | Sec. III.B | match | none found | medium |
| [29] Zhang et al., PRB 108, 235114 (2023) | STA/KTO transport; cited for high-resistivity oxygen-rich STA | Sec. I; III.B | matches | none found | medium |
| [41] Oka et al., PRB 92, 205102 (2015) | Cited for A and B values "consistent with SrNbO3" | Sec. III.B | matches | none found | medium |
| [45] Hikami, Larkin, Nagaoka, Prog. Theor. Phys. 63, 707 (1980) | Basis of the HLN fit | Sec. III.B | matches (10.1143/ptp.63.707) | none found | medium (method basis; not opened) |
| [60] Vurgaftman et al., JAP 84, 4966 (1998); [61] Dill et al., JAP 137 (2025) | Basis of the multi-carrier Hall approach | Sec. III.B | match | [61] has a correction on its record: doi:10.1063/5.0329983 (not read) | medium (not opened) |
| [46]-[54] | Sources of the alpha_R values plotted in Fig. 5d | Fig. 5d caption | match ([46],[47],[48],[49],[50],[51],[52],[53],[54]) | none found | medium (comparison data; not opened) |
| [33] Ali et al., Mater. Chem. Phys. 162, 308 (2015) | Source of a = 4.007 Angstrom (theory) | Sec. III.A | matches | none found | medium |
| [62]-[64], [65] | mu_STO and n_STO literature values; mobility in other 5d oxides | Sec. III.B | match | none found | medium |
| [34] Nanamatsu et al. (1975) | Sr2Ta2O7 insulating | Sec. III.A | matches | none found | low |

### Background references (low priority)

[1]-[27] (except [25], [28], [29]), [32], [35], [36], [38]-[40], [42], [44]: background or general reference for the introduction and for statements about other materials (SrNbO3, SrMoO3, SrVO3, SrIrO3, KTaO3, Kohler's rule, Fermi-liquid theory). All records match or exist. [2] has a DOI containing characters the lookup script could not pass; the record was found through a Crossref bibliographic search and agrees. [39] (a textbook) and [40] (Landau 1956) were not checked. [25] and [26] are background on KTaO3. No background record failed to match or carries a notice, except [31] and [61] noted above.

Record-form issues: [51] prints the first author's initial as "u." (apparently C.); [28] and [37] are the same work listed twice; [15] carries the DOI "10.1002/adfm.78127" (record found and matches).

### Incomplete or placeholder citations in the text

None found ("[ref]" style placeholders absent). The numbered citation [14], [30], [31] in "order of magnitude higher than ... LaAlO3/SrTiO3" and [55]-[57] in the B_so/B_phi comparison were checked against the reference list; all numbers resolve.

### Relevant work not cited

- Zhang et al., Small Sci. 2021 (ref. [28]) is cited, but its own report that STA grown on insulating GdScO3 has a far lower RRR than STA on STO (its SrTaO3/GdScO3 control) is not used in the interpretation of the RRR or the Fermi-liquid analysis here. (Source opened; see C-002.)
- Okuma et al. 2024 (ref. [30]) is cited for a critical-thickness statement, but its principal result (alpha_R of 8.8e-13 to 1.7e-12 eV m in STA on the insulating LSAT substrate, i.e. without an STO interface) is not placed beside the new value in Fig. 5d or in the text. (Source opened; see C-001.)

## Reading list for Phases 2-4 (from this triage)

High: [30], [28]/[37], [31], [43], [59]. Medium, to be read if a verdict turns on them: [56], [41]. Others medium or low: not read (will be marked unverified where used).
