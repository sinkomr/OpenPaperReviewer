# Phase 1: Checklist and reference triage

## Part A: Checklist

### Techniques the paper uses

Femtosecond Z-scan (open and closed aperture) at 1030 nm; saturable two-photon plus three-photon absorption fitting of OA data; closed-aperture n2 extraction; femtosecond transient absorption with a white-light probe (pump at 1030 nm); bi-exponential fitting of TA traces; UV-vis absorption and Tauc analysis; photoluminescence; thin-film XRD; SEM; stylus profilometry; identification of a Mott (exciton-to-plasma) transition from optical signatures.

Ad hoc items were written for: Z-scan (OA and CA), transient absorption, the Mott-transition identification, and the excitation/band-gap assignment. No ad hoc items for XRD, SEM, profilometry and PL, which carry no headline claim.

### Core-card items

| Id | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and is the place stated? | C-AVAILABILITY 1 | Data availability statement, p. 27 |
| P-2 | Is the analysis code available, or is the analysis described well enough to repeat (OA/CA fits, TA fits, n2 extraction)? | C-AVAILABILITY 2 | SI S5, S6; Figs. 2–4 |
| P-3 | Does each headline quantity carry an uncertainty, with its source stated (β, γ, n2, IP, t2, thickness)? | C-UNCERTAINTY 1 | SI Tables 1–2; Figs. 3b, 4 |
| P-4 | Are uncertainties carried into derived quantities (n2 from phase shift, intensity from energy and spot size, carrier density)? | C-UNCERTAINTY 2 | pp. 7–12 |
| P-5 | Are intensity (energy, spot size, pulse width) and delay calibrations described for the Z-scan and the TA setup? | C-UNCERTAINTY 3 | pp. 7, 18–19 |
| P-6 | Is there a comparison in which the claimed effect should be absent (bare substrate, reference material, film below IP) and shown absent? | C-CONTROLS 1 | pp. 7–12 |
| P-7 | Were order, repeat and blinding of the intensity series described (randomized or monotonic sweep, repeats, fresh spots)? | C-CONTROLS 2 | pp. 7, 18 |
| P-8 | For the Mott-like interpretation, is each ordinary alternative tested by a measurement (thermal, higher-order nonlinearity, free-carrier effects, damage)? | C-CONTROLS 3 | pp. 9–13 |
| P-9 | Is every processing step described (normalization, OA division, fits, FFT background removal)? | C-PROCESSING 1 | SI S5–S7 |
| P-10 | Are raw data shown next to processed data for the headline results? | C-PROCESSING 2 | Figs. 2–4 |
| P-11 | Do the features survive different fit models, windows and bounds (t2, A2, β, n2)? | C-PROCESSING 3 | Fig. 4b–c; SI Tables 1–2 |
| P-12 | For each tier-3 claim (Mott transition, very high β, free-carrier lifetime), is the evidence stronger than for a routine result? | C-EVIDENCE 1 | pp. 5, 8, 12, 13 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Abstract; pp. 5, 13 |
| P-14 | Does each conclusion in the abstract and conclusion match a specific result, at the same strength? | C-EVIDENCE 3 | Abstract; p. 13 |
| P-15 | Does any value lie beyond established limits or far beyond other reports (β ≈ 10⁶ cm/GW; n2 magnitude), and is it accounted for? | C-EVIDENCE 4 | p. 8; Fig. 3b; SI Table 3 |
| P-16 | Are the same samples, values and units used throughout (beam size, intensities, Z0, IP, spot sizes)? | C-CONSISTENCY 1 | Abstract; pp. 6–7, 11–12, 18–19 |
| P-17 | Can the quoted and derived numbers be recomputed from the inputs given (Z0, phase shift, β·I·L, carrier density)? | C-CONSISTENCY 2 | pp. 7–12; SI |
| P-18 | Does each figure show what the text says, with axes, scales and labels that allow checking (Fig. 1d, 2a, 3a)? | C-CONSISTENCY 3 | Figs. 1–4 |
| P-19 | Do separate panels show different data (checked for duplicated traces)? | C-CONSISTENCY 4 | Figs. 2a, 3a, 4a |
| P-20 | How many independent films, spots and scans stand behind each result? | C-STATISTICS 1 | all |
| P-21 | Are conclusions based on effect sizes with uncertainties and not only thresholds? | C-STATISTICS 2 | Figs. 1d, 3b, 4 |
| P-22 | Are analysis choices (choice of IP, which traces are shown, fit models) disclosed? | C-STATISTICS 3 | p. 6; SI S5 |
| P-23 | Is the scatter consistent with the measurement (fits to Fig. 2a, 3a; Fig. 3b points on a line)? | C-STATISTICS 4 | Figs. 2–4 |

No core item was dropped: all seven cards apply to an empirical paper with processed data.

### Ad hoc items

Each names a benchmark. A benchmark I did not open in this run is marked unverified judgement.

| Id | Question | Source | Applies to | Benchmark |
|---|---|---|---|---|
| P-24 | Is the Z-scan calibrated (reference material), and is the bare substrate scanned at the highest intensity? | ad hoc | Z-scan, pp. 7, 18 | M. Sheik-Bahae et al., IEEE J. Quantum Electron. 26, 760 (1990), doi:10.1109/3.53394 (not opened: unverified judgement) |
| P-25 | Is the on-axis phase shift Δφ0 implied by the reported n2, thickness and intensity within the small-phase regime where the CA formula (SI Eq. 16) holds? | ad hoc | Fig. 3; SI S6 | The paper's own SI statement of the validity of Eq. 16 (small phase change); Sheik-Bahae 1990 (unverified) |
| P-26 | For a 100 kHz train of 370 fs pulses, are cumulative thermal effects excluded by a repetition-rate or chopper test, and not only by trace symmetry? | ad hoc | p. 9 | Sheik-Bahae 1990 (unverified judgement) |
| P-27 | Is the OA model fully specified (α0 at 1030 nm, saturation intensity Is, uncertainties), so that β is a well-defined quantity? | ad hoc | SI S5, Table 1 | Equation set of the paper itself (SI Eq. 3–9); ref. SI-7, Gaur et al., JOSA B 35, 2906 (2018) (not opened: unverified judgement) |
| P-28 | Do the pump intensity and carrier density in the TA experiment correspond to those in the Z-scan (spot size, pulse width, intensity definition, absorbed fraction)? | ad hoc | Abstract; pp. 11–12, 19 | M. B. Price et al., Nat. Commun. 6, 8420 (2015), doi:10.1038/ncomms9420 (opened; derives carrier density from absorbed fluence and thickness, "excitation density N = 6.4 × 10¹⁸ cm⁻³") |
| P-29 | Does a Mott-transition assignment rest on carrier density plus a spectral signature (loss or broadening of the exciton resonance, free-pair signal, gap renormalization), and does it allow a gradual crossover? | ad hoc | pp. 5, 11–13 | L. Kappei et al., Phys. Rev. Lett. 94, 147403 (2005), doi:10.1103/physrevlett.94.147403 (abstract opened: transition "gradually between 1 × 10¹⁰ and 1 × 10¹¹ cm⁻²", coexistence of excitons and free pairs, redshift of the gap above the Mott density) |
| P-30 | Is the excitation channel consistent with selection rules (two-photon access to s-like versus p-like exciton states)? | ad hoc | pp. 1, 7 | K. R. Hansen et al., Adv. Opt. Mater. 12, 2301659 (2024), arXiv:2306.14036, Sec. 5.2 (opened) |
| P-31 | Does the reported "direct bandgap" exceed the 1s exciton energy by the exciton binding energy? | ad hoc | p. 6; SI S3 | J.-C. Blancon et al., Nat. Commun. 9, 2254 (2018), doi:10.1038/s41467-018-04659-x (opened: 467 meV for n = 1); Hansen 2024 (opened: table of BA2PbI4 binding energies) |
| P-32 | Is the reversibility of the "switchable" response and the absence of film damage after high-intensity exposure shown? | ad hoc | Abstract; p. 13 | none needed: matter of logic |
| P-33 | Are the multi-exponential TA fits stable with respect to the number of components, the fit window and bounds? | ad hoc | Fig. 4; SI Table 2 | none needed: matter of logic |

## Part B: Reference triage

Record checks were done by identifier lookup (Crossref) with `verify_citations.py` on a list of the paper's references that I could give an identifier to (49 entries; the paper prints no DOIs, so DOIs were found by title search and the match to the printed reference was then checked by the script and by hand). A "match" means first author, year, title and venue agree with the printed reference. "Not checked" means no record lookup was made (books, or no identifier found).

### References that carry the argument

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [14] Abdelwahab et al., Adv. Mater. 31, 1902685 (2019) | Basis for the Mott transition near the exciton resonance in (BA)2PbI4, for the anomalous dispersion, for Z-scan analysis and for the density-driven transition; cited 7 times | pp. 4, 6, 7, 8, 9, 10 | matches | none found | high |
| [24] Liang et al., Opt. Express 28, 24919 (2020) | Source of "−2.4 × 10⁵ cm/GW", wavelength-dependent SA→RSA in (BA)2PbI4; also the (BA)2PbI4 row of SI Table 3 | pp. 4, 6; SI Table 3 | matches | none found | high |
| [46] Ghosh et al., Adv. Opt. Mater. 14, e03689 (2026) | With [45], the sole support for the "estimated Mott density ... roughly 9 × 10¹⁸ cm⁻³" | p. 12 | matches | none found | high |
| [45] N. F. Mott, Metal–Insulator Transitions (1990) | Mott density | p. 12 | not checked (book) | – | medium |
| [7] Kumar et al., Appl. Phys. Lett. 95, 191911 (2009) | Graphene β (−90 cm/GW) used as benchmark | p. 4 | matches | none found | high |
| [26] Kappei et al., Phys. Rev. Lett. 94, 147403 (2005) | Basis for the statement that the Mott transition is exciton dissociation by screening | p. 4 | matches | none found | medium |
| [39] Gong et al., Nat. Commun. 15, 1893 (2024) | Cited with [14] for screening, phase-space filling and bandgap renormalization driving the Mott-like transition | p. 9 | matches | none found | medium |
| [43] Haug and Schmitt-Rink, JOSA B 2, 1135 (1985); [44] Price et al., Nat. Commun. 6, 8420 (2015) | Cited for the free-carrier and band-edge contributions that reverse the sign of n2 | p. 11 | both match | none found | medium |
| [40] Sheik-Bahae et al., IEEE J. Quantum Electron. 26, 760 (1990); [41] Seetharaman et al., J. Phys. Chem. C 121, 24192 (2017) | Basis of the Z-scan method and of the thermal-lens criterion (ΔZp−v = 1.7 Z0) | pp. 7, 9 | both match | none found | medium |
| [22] Blancon et al., Nat. Commun. 9, 2254 (2018); [23] Hansen et al., Adv. Opt. Mater. 12, 2301659 (2024) | Large oscillator strength and binding energy of excitons in (BA)2PbI4 | p. 4 | both match | none found | medium (opened for P-31) |
| [34] B. S. Kumar et al., Small 22, e09142 (2026); [35] Cao et al., JACS 137, 7843 (2015) | Reference diffraction patterns for the XRD claim | p. 6 | both match | none found | low |
| [38] Mondal et al., Opt. Lett. 46, 4879 (2021) | Slope rule for 2PA/3PA (ln|1 − T| vs ln I) | p. 8 | matches | none found | medium |
| SI ref. 7 Gaur et al., JOSA B 35, 2906 (2018); SI ref. 8 Fallah and Ajami, JOSA B 42, 2047 (2025) | OA model with saturated 2PA; CA asymmetry | SI S5–S6 | both match | none found | medium |
| SI Table 3 refs 9–17 | Source of the values in the comparison table | SI p. 14 | see below | see below | medium (as a group) |

### SI Table 3 reference records

| SI ref | As printed | Record found at the cited journal, volume and page | Check |
|---|---|---|---|
| 9 | Kumar, Kamaraju, Satyam, Guo, Kumar, "Large nonlinear absorption and refraction in graphene", APL 95, 191911 (2009) | Kumar, Anija, Kamaraju, Vasu, Subrahmanyam, Sood, Rao, "Femtosecond carrier dynamics and saturable absorption in graphene suspensions", APL 95, 191911 (2009) (the same record as main-text ref. 7) | mismatch: authors and title differ |
| 11 | Lu et al., Opt. Express 23, 11183 (2015) | agrees | matches |
| 12 | Wang et al., "Large nonlinear optical response of topological insulator Bi2Se3 and Bi2Te3 films", Sci. Rep. 6, 33070 (2016) | Wang, Liu, Yuan, Wang, Chen, Li, Xiao, Bao, Gao, He, "Ultra-broadband nonlinear saturable absorption for two-dimensional Bi2TexSe3−x nanosheets", Sci. Rep. 6, 33070 (2016) (found in Phase 7 by identifier lookup; Phase 1 reported "no record found by title search") | mismatch: authors and title differ |
| 13 | Zhang, Wang, Li, Huang, Sun, Wang, Wang, "Nonlinear optical properties of organometal halide perovskite CH3NH3PbI3 and CH3NH3PbI3−xClx thin films", ACS Photonics 3, 371 (2016) | Zhang, Fan, Zhang, Yu, Zhang, Mai, Xu, Wang, Snaith, "Nonlinear optical response of organic-inorganic halide perovskites", ACS Photonics 3, 371 (2016) (the same record as main-text ref. 18) | mismatch: authors and title differ |
| 14 | Guo, Li, Wang, Liu, Zhang, Zhao, "Ultrafast nonlinear optical properties of violet phosphorus nanosheets for broadband photonic applications", Materials 17, 2585 (2024) | Guo, Jia, Yao, Bai and 7 more, "Nonlinear optical saturable absorption properties of 2D VP nanosheets and application as SA in a passively Q-switched Nd:YVO4 laser", Materials 17, 2585 (2024) (found in Phase 7 by identifier lookup; Phase 1 had given a different paper, Ren et al., ACS Appl. Nano Mater. 8, 571, as the closest) | mismatch: authors and title differ |
| 15 | Mushtaq et al., "Nonlinear optical properties of quasi-two-dimensional (PEA)2Cs4Pb5Br16 perovskite films investigated by the Z-scan technique", Mater. Adv. 3, 8211 (2022) | Mushtaq et al., "Femtosecond induced third-order optical nonlinearity in quasi 2D Ruddlesden–Popper perovskite...", Mater. Adv. 3, 8211 (2022) | mismatch: title differs |
| 16 | Singh, Kumar, Gupta, Giri, "Ultrafast nonlinear optical response of Cs2NaBiI6 and Cs2KBiI6 inorganic double perovskite thin films", PCCP 24, 4065 (2022) | Singh et al., "Temperature-dependent excitonic emission characteristics of lead-free inorganic double perovskite...", PCCP 24, 4065 (2022) | mismatch: title differs |
| 17 | = main ref. 24 | agrees | matches |

### Other references

Background, low priority, record matches and no notice: [1]–[5], [8], [10]–[13], [15]–[19], [25], [27]–[33], [36], [37], [47], [48], SI refs 1–5, 10 (SI ref. 2, Tauc 1966, exists at the cited location). Not checked (book, or no identifier found): [6] Wu et al. 2021, [9] Hong et al. 1992, [21] Hanamura et al. 1988, [42] Boyd, [45] Mott, SI ref. 6 (Boyd). Notices: [20] Saouma et al., Nat. Commun. 8, 742 has a Publisher Correction (doi:10.1038/s41467-017-01766-z); [5] Lan and Bao, Phys. Rev. B 101, 195437 has an erratum (Phys. Rev. B 111, 039901, 2025); neither is leaned on by a claim (background).

### Incomplete or placeholder citations

None of the form "[ref]" and none missing from the list. Two SI items cite works under both titles (see SI refs 9 and 13 above). The main text cites [14] for "Z-scan technique" and for the Mott transition; the Z-scan method paper is [40]. The data availability statement is "upon reasonable request".

### Relevant work not cited

- Two-photon spectroscopy of (BA)2PbI4 that locates the p-type exciton states and shows that two-photon absorption of 2D perovskites addresses them (the review article Hansen et al. [23] describes such 2P-PLE work on BA2PbI4, citing Chen et al., Adv. Opt. Mater. 2020; I did not open the primary paper). A reader would expect it because the paper's excitation scheme is two-photon resonance with the 1s exciton.
- Density-dependent studies of the exciton Mott transition in a quantum well (Kappei et al. [26] is cited, but only as background; its finding of a gradual transition spanning a decade in density is not discussed).
