# Phase 1: Checklist and reference triage

## Part A: Checklist

Review mode: standard (no user concerns, so no `user` items).

Cards selected: the seven core cards (core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md). Technique and claim cards: no technique cards installed (ablation).

Techniques used in the paper, all of which count as techniques with no card: flux growth with EDS and Laue characterization; DC magnetization (SQUID); heat capacity (relaxation method); four-probe resistivity, magnetoresistance and Hall effect; semiclassical multiband fitting of the Hall conductivity; angular magnetoresistance with a two-harmonic fit; weak-antilocalization (HLN) fitting; infrared reflectivity with Kramers-Kronig analysis and Drude-Lorentz fitting; density-functional calculations (GGA, MBJ-GGA, +U). The ones that carry headline claims are the Hall/multiband analysis, the magnetoresistance interpretation, the angular magnetoresistance, the optical analysis and the calculations; they get `ad hoc` items below, each with a benchmark source that is checked in Phase 7.

Card items dropped as not applying: C-CONTROLS-2 (randomization and blinding: no allocation or observer judgement in a series of physical measurements on one crystal) and C-STATISTICS-2 (effect sizes against significance thresholds: the paper draws no conclusion from a significance test; the missing uncertainties are covered by P-3, P-4 and P-20).

| ID | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results (magnetization, heat capacity, transport, angular MR, spectra, calculations) available, with where and in what form? | C-AVAILABILITY-1 | Whole paper; no availability statement |
| P-2 | Is the analysis described precisely enough to repeat: multiband Hall fits, angular fits, Drude-Lorentz fits, calculation inputs (lattice parameter, PAW set, magnetic configuration)? | C-AVAILABILITY-2 | Secs. II, III.B-D, IV; Secs. S2-S4 |
| P-3 | Does each reported quantity carry an uncertainty and a stated way of obtaining it (T_N, mu_eff, theta_P, B_c, carrier densities and mobilities, C_2 and C_4, omega_p, gamma, gap)? | C-UNCERTAINTY-1 | Secs. III.A-D, IV; Figs. 1-5, S3, S4 |
| P-4 | Are uncertainties carried into derived quantities (sigma_dc from omega_p and gamma, n from omega_p, Hall-fit parameters, HLN L_phi)? | C-UNCERTAINTY-2 | Eqs. 3, 4; Secs. S2, S3; Fig. 5 |
| P-5 | Is the calibration of each instrument described (thermometry, field, reflectivity reference, resistivity geometry factor)? | C-UNCERTAINTY-3 | Sec. II.A |
| P-6 | Is there a control in which the claimed effect should be absent (a non-magnetic analogue for the CEF/Schottky and magnetic-scattering contributions, a temperature above T_N for the 4 T feature, a second sample)? | C-CONTROLS-1 | Secs. III.A-C |
| P-7 | For each headline interpretation (multiband transport, field-induced Fermi-surface change, absence of Dirac/Weyl states, close to a topological boundary), is every ordinary alternative tested by a measurement and not only argued against? | C-CONTROLS-3 | Secs. III.B, III.C, III.D, V |
| P-8 | Is each step from raw data to the plotted or quoted result described: symmetrization, antisymmetrization, background and phonon subtraction, Kramers-Kronig extrapolation, fit ranges? | C-PROCESSING-1 | Secs. II.A, III.B-D; Figs. 2-5, S2-S4 |
| P-9 | Are the unprocessed data shown or available next to the processed ones for the headline results (Hall and MR before symmetrization, raw reflectivity, raw angular scans)? | C-PROCESSING-2 | Figs. 2, 3, 4, S4 |
| P-10 | Do the features the claims rest on survive reasonable changes in processing choices (fit range of HLN and Hall fits, number of harmonics in Eq. 2, Kramers-Kronig extrapolation, oscillator set)? | C-PROCESSING-3 | Figs. S2, S3, S4, 4, 5 |
| P-11 | For each tier-2 or tier-3 claim, is the evidence in proportion to the size of the claim (a field-induced Fermi-surface reconstruction is claimed on transport alone)? | C-EVIDENCE-1 | Abstract; Secs. III.B, III.C, V |
| P-12 | Does more than one independent kind of measurement support each headline claim, and are measurements presented as independent really independent? | C-EVIDENCE-2 | Sec. III.C; Sec. V ("two independent transport measurements") |
| P-13 | Does each conclusion in the abstract and Sec. V correspond to a result in the body, stated no more strongly than that result? | C-EVIDENCE-3 | Abstract; Sec. V |
| P-14 | Does any quoted or plotted value lie beyond a limit of established theory or far beyond values reported by others, with comment (HLN prefactor of order 10^6, scattering rate rising on cooling, omega_p against GdPtBi)? | C-EVIDENCE-4 | Secs. S2, III.D |
| P-15 | Does each quantity keep one value and unit everywhere (T_N, mu_eff, geometry labels, field of the feature, number of Lorentz oscillators, temperature range of the fits)? | C-CONSISTENCY-1 | Abstract, text, captions, supplement |
| P-16 | Can the quoted numbers be recomputed from the inputs (Curie-Weiss parameters from Fig. 1(b), free-ion moment, Dulong-Petit limit, sigma_dc from omega_p and gamma, zero-field conductivity from the Hall-fit parameters, unit conversions)? | C-CONSISTENCY-2 | Secs. III.A, III.B, III.D; Secs. S3, S4 |
| P-17 | Does each figure show what the text says, with labelled axes, units and legends (C_2 sign in Fig. S4(c), field positions of symbols, caption of Fig. 2, panel letters in Fig. S5)? | C-CONSISTENCY-3 | Figs. 2, 3, S4, S5 |
| P-18 | Where panels are presented as separate measurements (2 K and 4 K angular scans; TMR and LMR; Fig. 3 and Fig. S4 data), do they show different data, and are repeats stated? | C-CONSISTENCY-4 | Figs. 3, S4, S5, 2 |
| P-19 | Is the number of independent samples stated, with what counts as one and why that number (number of crystals, which crystal gave which figure)? | C-STATISTICS-1 | Secs. II.A, III |
| P-20 | Are the choices that affect the result disclosed: which curves and fields are shown, fit ranges, which temperatures were fitted with two or three bands, and why angular scans exist only at certain fields (2 to 9 T) and two temperatures? | C-STATISTICS-3 | Figs. 3, S2-S4; Sec. III.B |
| P-21 | Is the scatter in the data what the measurement should give, and are calculated or fitted curves marked as such? | C-STATISTICS-4 | Figs. 1(b), S2, S3, S4 |
| P-22 | ad hoc. Is the number of carrier species in the Hall analysis justified by a model-selection argument or a mobility-spectrum analysis, and do the fitted parameters also reproduce the zero-field resistivity and the magnetoresistance? Benchmark: Bryan's-algorithm mobility-spectrum analysis, J. Appl. Phys. 94, 6583 (2003), arXiv:cond-mat/0308429. | ad hoc | Sec. III.B; Sec. S3; Fig. S3 |
| P-23 | ad hoc. In a magnetic compound, is a magnetization-related (anomalous) Hall term separated from the ordinary Hall effect before a nonlinear Hall curve is read as multiple carrier types? Benchmark: Nagaosa et al., Rev. Mod. Phys. 82, 1539 (2010), arXiv:0904.4154. | ad hoc | Sec. III.B; Fig. 2(d) |
| P-24 | ad hoc. For negative or upturning longitudinal MR attributed to spin-disorder scattering, the chiral anomaly or electronic-structure change, are current-jetting and geometry artefacts excluded and are alternatives separated by measurement? Benchmark: Reis et al., New J. Phys. 18, 085006 (2016), arXiv:1606.03389. | ad hoc | Sec. III.B; Fig. 2(b, c) |
| P-25 | ad hoc. Is the weak-antilocalization (HLN) analysis appropriate to the dimensionality, with a fit window and parameter count that constrain the prefactor and L_phi? Benchmark: Lu and Shen, Phys. Rev. B 92, 035203 (2015), arXiv:1411.2686. | ad hoc | Sec. III.B; Sec. S2; Fig. S2 |
| P-26 | ad hoc. Is the angular-MR geometry stated unambiguously, and are the harmonics observed allowed by the crystal symmetry (including misalignment and magnetic order)? Benchmark: Limmer et al., Phys. Rev. B 74, 205205 (2006), arXiv:cond-mat/0607679 (symmetry expansion of the resistivity tensor of cubic crystals), together with the symmetry argument written out in 07_verification.md. | ad hoc | Sec. III.C; Figs. 3, S4, S5 |
| P-27 | ad hoc. Are the Kramers-Kronig extrapolations and the Drude-Lorentz parametrization described, the lowest measured frequency compared with the Drude width, and the fit parameters given with uncertainties and checked for degeneracy? Benchmark: Kuzmenko, Rev. Sci. Instrum. 76, 083108 (2005), arXiv:cond-mat/0503565 (the RefFIT method, ref. [37]). | ad hoc | Secs. II.A, III.D; Figs. 4, 5 |
| P-28 | ad hoc. Are optical parameters compared with literature values like for like (same quantity, temperature, definition), and are band-topology conclusions drawn only from features that are diagnostic in the measured window? Benchmark: Hutt et al., Phys. Rev. Lett. 121, 176601 (2018), arXiv:1803.00840 (ref. [46]). | ad hoc | Sec. III.D |
| P-29 | ad hoc. Are the functional, lattice parameter (against experiment), 4f treatment and magnetic configuration of the calculation stated, and is the sensitivity of the headline result (gap, band order) to them shown? Benchmark: Feng et al., Phys. Rev. B 82, 235121 (2010), arXiv:1010.2179 (ref. [62]). | ad hoc | Secs. II.B, IV; Figs. 6, 7, S7 |
| P-30 | ad hoc. Is the calculation connected to the measurement by calculating the measured quantity (sigma_1(omega), Fermi surface, conductivity tensor) or only by qualitative resemblance? Benchmark: Hutt et al. (ref. [46]), who compute the interband conductivity from the band structure to interpret the measured spectra. | ad hoc | Secs. III.D, IV; Figs. 6-8, S6 |

All benchmark sources named in P-22 to P-30 are opened (abstract level or full text) in Phase 7; any that cannot be opened is listed as unverified judgement in `05_methods.md`.

## Part B: Reference triage

The paper has 64 numbered references; [35] is the Supplementary Material (no identifier). The 63 others have a DOI. All 63 were looked up with `scripts/verify_citations.py` (run on 2026-12-15, output kept in the work folder): 62 match, 1 mismatch. No correction, expression of concern or retraction is attached to any record. For [22], [33], [43], [44], [49], [50], [51], [56] the script could not compare the title because of markup in the record title; first author and year agree, and the titles of [43], [44], [51], [56] were confirmed by hand on the opened full texts.

Reference texts with problems the script does not flag, found by hand: [11] is cited as "Phys. B: Condens. Matter" but the DOI record is Z. Phys. B (Zeitschrift fur Physik B), 1990; [32] is cited as "J. Phys. Commun." but the DOI record is Communications Physics 6, 346 (2023); [19] has a garbled author name ("Fa/at") in the text layer; [55] is cited only as "Optical Properties of Solids, Vol. 70 (2001)" (see below).

| Ref. | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [16] Al-Sawai et al., PRB 82, 125208 | Theoretical basis: Sb-based HH near the trivial/inverted boundary; band order of LuPtSb; functional dependence | Intro p. 1; Sec. IV p. 8 | matches (Crossref) | none | high |
| [43] Dhital et al., PRB 107, 224414 | One of two supports for "modification of Fermi surface in the AFM state" | Sec. III.B | matches | none | high |
| [44] Malick et al., PRB 110, 165149 | One of two supports for the same statement | Sec. III.B | matches | none | high |
| [46] Hutt et al., PRL 121, 176601 | Comparison and benchmark for sigma_1, plasma frequency, trend of omega_p; basis of the contrast with GdPtBi | Sec. III.D (five places), Sec. IV | matches | none | high |
| [52] Xu et al., PRB 93, 121110 | Sole experimental support for T^2 Drude weight in a Weyl semimetal (TaAs) | Sec. III.D | matches | none | high |
| [53] Joshi et al., Heliyon 5, e01155 | One of two supports for "comparable optical responses ... predicted" and for the low-carrier narrow-gap state | Sec. III.D (twice) | matches | none | high |
| [54] Mansur et al., RSC Adv. 15, 38562 | Same as [53] | Sec. III.D (twice) | matches | none | high |
| [51] Chorsi et al., Adv. Opt. Mater. | Experimental support for T^2 Drude weight in Cd3As2 | Sec. III.D | matches | none | medium |
| [56] Liu et al., PRB 96, 235412 | Source of n(T) proportional to T^3 in a Dirac semimetal | Sec. III.D | matches | none | medium |
| [57] Ashby and Carbotte, PRB 89, 245121 | Theoretical basis of the Drude spectral weight scaling | Sec. III.D | matches | none | medium |
| [58] Tabert and Carbotte, PRB 93, 085442 | Same | Sec. III.D | matches | none | medium |
| [59] Tabert, Carbotte and Nicol, PRB 93, 085426 | Same | Sec. III.D | matches | none | medium |
| [62] Feng et al., PRB 82, 235121 | Support for strong functional dependence of the band order | Sec. IV | matches | none | medium |
| [55] Fox, Optical Properties of Solids | Source of Eq. (3), sigma_dc = omega_p^2 epsilon_0 / gamma | Sec. III.D | mismatch: year. The DOI 10.1119/1.1691372 is a 2002 Am. J. Phys. 70 record (book review); the text gives "Vol. 70 (2001)", which is not a book citation | none | medium |
| [37] Kuzmenko (RefFIT) | Basis of the Drude-Lorentz fitting | Sec. II.A | matches | none | medium |
| [36] Tanner | Basis of the Kramers-Kronig routine | Sec. II.A | matches | none | medium |
| [60] Rodionov and Syzranov, PRB 91, 195107 | Supports the hedge that a shifting chemical potential and band nonlinearity may renormalize the Drude weight | Sec. III.D | matches | none | medium |
| [6] Pavlosiuk et al., Sci. Rep. 6, 18797 (HoPdBi) | Similar Schottky behaviour; similar sigma_dc behaviour; WAL precedent | Secs. III.A, III.D; Sec. S2 | matches | none | medium |
| [42] Tran and Blaha (TB-mBJ); [41] Perdew et al. (PBE) | Basis of the calculation | Sec. II.B | matches | none | low (method standard) |
| [38]-[40] Kresse et al. (VASP) | Basis of the calculation | Sec. II.B | matches | none | low |
| [61] Winiarski et al. (ScPtSb) | Source of a comparison number (split-off band position) | Sec. IV | matches | none | low |
| [29] Dan et al. (TmPdSb) | HLN precedent in an HH compound | Sec. S2 | matches | none | low |

Background references (low priority), checked for record and notices: [1]-[5], [7]-[10], [12]-[15], [17]-[28], [30], [31], [33]-[34], [45], [47]-[50], [63], [64] all match their DOI records; the venue slip in [11] and [32], noted above, is the only point to correct. [45] and [47] are cited for infrared-active phonon modes of half-Heusler compounds "such as GdPtBi"; by their titles (as listed in the paper's reference list, not opened) they concern MeNiSn and NiTiSn compounds and not GdPtBi (a minor citation looseness that I could not check beyond the titles; not a claim of the paper's argument).

Incomplete or placeholder citations in the text: [55] (book cited without publisher, edition or page; the volume number given belongs to a journal); no "[ref]" placeholders; every bracketed number in the text has an entry in the list.

Relevant work the paper does not cite, nameable and checkable: Reis et al., New J. Phys. 18, 085006 (2016) (arXiv:1606.03389), which shows that current jetting can produce an apparent negative longitudinal MR in high-mobility semimetals, relevant to the longitudinal-MR discussion in Sec. III.B; Lu and Shen, Phys. Rev. B 92, 035203 (2015) (arXiv:1411.2686), which gives the weak-antilocalization magnetoconductivity of a three-dimensional Weyl system (proportional to the square root of the field), relevant because the paper applies a two-dimensional HLN form to a bulk crystal in Sec. S2. Both are opened in Phase 7.
