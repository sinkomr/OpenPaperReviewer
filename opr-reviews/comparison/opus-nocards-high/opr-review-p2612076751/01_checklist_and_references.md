# Phase 1: Checklist and reference triage

## Part A: Checklist

Cards used: all seven core cards (C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS).

Technique and claim cards: no technique cards installed (ablation). Techniques used in the paper, all without a card: Bi-flux crystal growth; EDS and Laue characterization; SQUID magnetometry (Curie-Weiss analysis); relaxation heat capacity; four-probe magnetotransport (TMR, LMR, Hall, angular MR with a rotator); semiclassical multiband Hall-conductivity fitting; HLN weak-antilocalization fitting; FTIR reflectivity with Kramers-Kronig analysis and Drude-Lorentz fitting; DFT band-structure calculations (VASP, GGA, MBJ, GGA+U, SOC).

User concerns: none (standard review).

Dropped card item: C-STATISTICS item 2 (effect sizes, not only significance thresholds), because the paper performs no significance test and draws no conclusion from one.

### Core items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is analysis code available, or the analysis described well enough to redo it (Hall fits, AMR fits, Drude-Lorentz fits, DFT inputs)? | C-AVAILABILITY 2 | Secs. II, III.B-D, IV; SI S2-S4 |
| P-3 | Does each reported quantity carry an uncertainty (TN, mu_eff, theta_P, carrier densities and mobilities, C2, C4, alpha, L_phi, omega_p, gamma, gaps)? | C-UNCERTAINTY 1 | Secs. III.A-D; SI S2-S4 |
| P-4 | Are uncertainties carried into derived quantities (sigma_dc from omega_p and gamma; n and mu from fits)? | C-UNCERTAINTY 2 | Eq. 3, Fig. 5; SI S3 |
| P-5 | Is calibration described (thermometry, field, gold reference for reflectivity, geometric factors for resistivity)? | C-UNCERTAINTY 3 | Sec. II.A |
| P-6 | Is there a comparison in which a claimed effect should be absent (for example a nonmagnetic analogue, or a second current/field geometry) and is it shown absent? | C-CONTROLS 1 | AMR (Fig. 3, S5), Schottky, MR origin |
| P-7 | Were steps taken to stop expectations shaping analysis choices (model selection for Hall fits, harmonic fit forms), or is it stated that none were? | C-CONTROLS 2 | SI S3, S4 |
| P-8 | For each headline interpretation, is every ordinary alternative tested by a measurement, not only argued against? | C-CONTROLS 3 | MR upturn, AMR symmetry change, nonlinear Hall, absence of linear sigma1 |
| P-9 | Is every processing step described (symmetrization, KK extrapolations, sigma_xy conversion, fitting ranges, phases in Eq. 2)? | C-PROCESSING 1 | Secs. II.A, III.B-D; SI |
| P-10 | Are the unprocessed data shown or available alongside processed versions? | C-PROCESSING 2 | Figs. 2-5, S3, S4 |
| P-11 | Do the features the claims rest on survive reasonable changes to processing choices (number of carriers in fits, number of harmonics, number of Lorentz oscillators)? | C-PROCESSING 3 | SI S3, S4; Fig. 4(b) |
| P-12 | For any tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | none of the claims is tier 3; checked in Phase 2 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | all headline claims |
| P-14 | Does each conclusion in the abstract and Sec. V match a specific result, no more strongly stated? | C-EVIDENCE 3 | Abstract; Sec. V |
| P-15 | Does any value lie beyond an established limit or reference value without comment (free-ion moment, saturation moment, Dulong-Petit)? | C-EVIDENCE 4 | Sec. III.A |
| P-16 | Does each quantity have the same value throughout (characteristic field, temperature above which Hall is linear, AMR geometry, gap)? | C-CONSISTENCY 1 | Abstract, Secs. III-V, SI |
| P-17 | Can derived numbers be recomputed from the values given (mu_eff from Fig. 1(b), sigma_dc from omega_p and gamma, sigma_xx(0) from fitted n and mu, unit conversions)? | C-CONSISTENCY 2 | Figs. 1, 2, 5; SI S3 |
| P-18 | Does each figure show what the text says (C2 sign, Fig. 3 caption, Fig. S5 panel labels, Fig. S6)? | C-CONSISTENCY 3 | Figs. 2-5, S3-S6 |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 2, 3, S4 |
| P-20 | Is the number of independent samples stated for each result, and what counts as one? | C-STATISTICS 1 | whole paper |
| P-21 | Are analysis choices disclosed (fit ranges, which temperatures and fields were shown, which model was retained and why)? | C-STATISTICS 3 | SI S2-S4; Fig. 4(b) |
| P-22 | Is the scatter in the data what the measurement should give, and are calculated curves marked as such? | C-STATISTICS 4 | Figs. 1-5, S2-S4 |

### Ad hoc items for headline techniques with no card

| Item | Question | Source | Benchmark | Where it applies |
|---|---|---|---|---|
| P-23 | For I along a cube axis and B rotating in the plane perpendicular to it, cubic (Td) symmetry makes B along [001] and B along [100] equivalent, so a two-fold term is not allowed in the paramagnetic phase to second order. Does the paper identify the source of its two-fold component (misalignment, sample shape and demagnetization, strain, magnetic domains) before interpreting it? | ad hoc | Limmer et al., PRB 74, 205205 (2006) [C-011] | Sec. III.C, Figs. 3, S4 |
| P-24 | In a magnetic compound, is an anomalous Hall term (rho_xy = R0 B + Rs M) included in, or excluded from, the multiband Hall analysis? | ad hoc | Nagaosa et al., Rev. Mod. Phys. 82, 1539 (2010) [C-012] | Sec. III.B, SI S3 |
| P-25 | Are multiband fits constrained by the zero-field conductivity sigma_xx(0) = e sum(n_i mu_i) (or fitted jointly with sigma_xx(B)), is model selection (two vs three bands) justified by more than fit quality, and are parameter uncertainties given? | ad hoc | No outside benchmark: this follows from the same Drude model as SI Eq. 2; unverified judgement | SI S3 |
| P-26 | Are quantities obtained near or beyond the measured spectral range (Drude parameters below 130 cm^-1; the 2.4 eV band above 2.23 eV) identified as depending on KK extrapolations, and are the extrapolations described? | ad hoc | Practice described in Hütt et al., PRL 121, 176601 (2018) [C-001] | Sec. III.D, Fig. 5, Fig. S6 |
| P-27 | For half-Heusler band inversion, is the lattice parameter used stated and compared with experiment, is the functional dependence reported, and is the treatment of the 4f shell in the nonmagnetic calculation stated? | ad hoc | Feng et al., PRB 82, 235121 (2010) [C-007] | Secs. II.B, IV |
| P-28 | Is the HLN formula, derived for two-dimensional systems, applicable to the bulk data and to the four field points fitted, and is a magnetic origin of the low-field MR cusp excluded? | ad hoc | Dan et al., Adv. Funct. Mater. 34, 2402415 (2024) [C-004]; Pavlosiuk et al., Sci. Rep. 6, 18797 (2016) [C-003] | Sec. III.B, SI S2 |
| P-29 | Are the Curie-Weiss parameters consistent with the plotted fit, and are the measured moments compared with the correct free-ion values (mu_eff = 10.65 muB, gJ*J = 10 muB for Dy3+)? | ad hoc | Agarwal et al., PRB 112, 184433 (2025) [C-010] (the paper's ref. [31]) | Sec. III.A, Fig. 1 |

## Part B: Reference triage

Record checks were made by Crossref bibliographic search for every entry (DOIs were not given in the reference list), then by running `scripts/verify_citations.py` on the 62 entries for which a DOI was found (output: 61 matches, 1 flagged mismatch that is only a dropped diacritic in "Popović", ref. [45]). No correction, expression of concern or retraction was reported for any record.

| Ref | Short citation | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|---|
| [46] | Hütt et al., PRL 121, 176601 (2018), GdPtBi linear sigma1 | Comparison and benchmark; main outside support for the absence-of-linear-sigma1 argument and the plasma-frequency comparison | Sec. III.D (three places), Sec. IV | matches | none found | high |
| [56] | Liu et al., PRB 96, 235412 (2017), Na3Bi n-p transition | Theoretical basis of the n proportional to T^3 argument | Sec. III.D | matches | none found | high |
| [52] | Xu et al., PRB 93, 121110(R) (2016), TaAs optics | Benchmark: cited as experimental observation of Drude weight scaling as T^2 | Sec. III.D | matches | none found | medium |
| [51] | Chorsi et al., Adv. Opt. Mater. 8, 1901192 (2020), Cd3As2 | Benchmark: cited as experimental observation of Drude weight scaling as T^2 | Sec. III.D | matches | none found | medium (not read) |
| [57]-[59] | Ashby & Carbotte; Tabert & Carbotte; Tabert, Carbotte & Nicol | Theoretical basis for W_D proportional to T^2 | Sec. III.D | matches | none found | medium (not read) |
| [62] | Feng et al., PRB 82, 235121 (2010), MBJ for half-Heuslers | Theoretical basis for functional dependence | Sec. IV | matches | none found | high |
| [16] | Al-Sawai et al., PRB 82, 125208 (2010) | Comparison: "similarly to the recent findings for LuPtSb"; background on Sb compounds near the boundary | Secs. I, IV | matches | none found | medium |
| [6] | Pavlosiuk et al., Sci. Rep. 6, 18797 (2016), HoPdBi | One of several supports (Schottky in RE half-Heuslers; HLN precedent; "similar behavior" of sigma_dc) | Secs. III.A, III.D; SI S2 | matches | none found | medium |
| [29] | Dan et al., Adv. Funct. Mater. 34, 2402415 (2024), TmPdSb | Precedent for HLN fitting and alpha of order 10^6 | SI S2; Sec. I | matches | none found | medium |
| [43] | Dhital et al., PRB 107, 224414 (2023), NdAlGe | Precedent for field-induced Fermi-surface modification in an AFM | Sec. III.B | matches | none found | medium |
| [44] | Malick et al., PRB 110, 165149 (2024), EuAg4Sb2 | Precedent for field-induced Fermi-surface modification in an AFM | Sec. III.B | matches | none found | medium |
| [36] | Tanner, PRB 91, 035123 (2015) | Basis of a method (KK analysis) | Sec. II.A | matches | none found | medium (not read) |
| [37] | Kuzmenko, Rev. Sci. Instrum. 76, 083108 (2005) | Basis of a method (RefFIT) | Sec. II.A | matches | none found | medium (not read) |
| [38]-[42] | Kresse & Hafner; Kresse & Furthmüller; Kresse & Joubert; Perdew, Burke & Ernzerhof; Tran & Blaha | Basis of the DFT method | Sec. II.B | matches | none found | low (standard methods) |
| [55] | M. Fox, Optical Properties of Solids (2001) | Source of Eq. 3 (textbook) | Sec. III.D | not checked (book; the Crossref hit was a book review) | not checked | low |
| [61] | Winiarski et al., J. Alloys Compd. 762, 901 (2018) | Comparison value (split-off band of ScPtSb) | Sec. IV | matches | none found | low |
| [45], [47] | Popović et al. (MeNiSn phonons); Hermet et al. (NiTiSn) | Cited with [46] for half-Heusler IR phonons "such as GdPtBi" | Sec. III.D | matches | none found | low |
| [53], [54] | Joshi et al. (MCoSb); Mansur et al. (LiSnAl, LiSiIn) | Comparison: theoretical optical spectra of "narrow-gap" half-Heuslers | Sec. III.D | matches | none found | low |

Background references, low priority, record checked: [1]-[5], [7]-[15], [17]-[28], [30]-[34], [48]-[50], [60], [63], [64]. Records that do not match as cited:

- [32] cited as "J. Phys. Commun. 6, 346 (2023)"; the record with this title, authors, volume and article number is in Communications Physics 6, 346 (2023), doi:10.1038/s42005-023-01469-6 (venue mismatch).
- [11] cited as "Phys.B:Condens.Matter. 80, 353 (1990)"; the record is Zeitschrift für Physik B Condensed Matter 80, 353 (1990), doi:10.1007/BF01323516 (venue abbreviation mismatch).
- Many APS and AIP article numbers are printed without their leading zero (for example [1] "96404" for 096404, [5] "35130" for 035130, [13] "60903", [14] "63001", [25] "94424", [33] "35140", [34] "64407", [36] "35123", [48] "46602", [58] "85442", [59] "85426"). The records are otherwise correct.
- [55] (textbook, no identifier) not checked.

### Incomplete or placeholder citations

- [35] "SuppMat, Supplemental Material at [URL will be inserted by publisher]" is a placeholder; the SI is appended to the PDF.
- The SI contents list announces "Sec. S6 Fermi surfaces", which does not exist in the SI.

### Relevant work not cited

- Nagaosa et al., Anomalous Hall effect, Rev. Mod. Phys. 82, 1539 (2010) [C-012]: a reader would expect the Hall analysis of a Dy compound with large, nonlinear magnetization to state whether a term proportional to M was included; the paper's own introduction cites large anomalous Hall effects in DyPtBi and DyPdBi.
- Limmer et al., PRB 74, 205205 (2006) [C-011], or any treatment of the symmetry-allowed angular terms in cubic crystals: a reader would expect the two-fold and four-fold AMR terms to be related to what the crystal symmetry allows in the stated geometry.
