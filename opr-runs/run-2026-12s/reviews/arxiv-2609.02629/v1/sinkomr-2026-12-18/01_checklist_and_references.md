# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses that matter to its headline: (1) plasma treatment with two-terminal I-V and Hall/R(T) transport; (2) iDPC-STEM identification of oxygen vacancies; (3) polarised Raman, SHG and PFM as symmetry probes; (4) XPS; (5) low-temperature transport analysis (power law, 2D Mott VRH, Hall density); (6) DFT. Ad hoc items were written for all six. Techniques with no ad hoc items: PL, XRD/RSM (routine; covered by core cards C-EVIDENCE and C-CONSISTENCY), PLD growth.

Dropped core items: C-CONTROLS 2 (randomisation and blinding), because the work is a physical measurement on a small number of samples where neither applies in a meaningful way.

### Core items

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results (I-V, R(T), Hall, STEM images, spectra) available, with a stated location? | C-AVAILABILITY 1 | whole paper (no statement given) |
| P-2 | Is the analysis described in enough detail to repeat it (DFT model, XPS fits, VRH fits, iDPC processing)? | C-AVAILABILITY 2 | Figs. 2-4; Methods |
| P-3 | Does each headline quantity carry an uncertainty and its origin (current ratio, n, μ, T0, ξ, exponent 0.30, XPS shift 0.6 eV)? | C-UNCERTAINTY 1 | Figs. 1c, 4; p. 11-12 |
| P-4 | Are uncertainties carried into derived quantities (n from Hall slope and thickness, ξ from T0 and N(EF))? | C-UNCERTAINTY 2 | p. 11-12 |
| P-5 | Is the calibration of instruments described (current floor of the analyzer, XPS binding energy scale, thermometry)? | C-UNCERTAINTY 3 | Methods |
| P-6 | Is there a control in which the effect should be absent (untreated film, treated bare substrate, film with an oxygen-only plasma history) and is it shown? | C-CONTROLS 1 | Figs. 1-5 |
| P-7 | For each headline interpretation (vacancy ordering as cause; symmetry increase; generality) is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | Claims A, D, F, J, K, L |
| P-8 | Is every processing step between raw data and plotted result described (iDPC filtering, Raman/PL/SHG normalisation, XPS background and fits, smoothing)? | C-PROCESSING 1 | Figs. 2, 4 |
| P-9 | Are unprocessed data shown or available for the headline results (raw XPS points, raw iDPC frames)? | C-PROCESSING 2 | Figs. 2, 4d-g |
| P-10 | Do the features claimed survive reasonable changes to processing (fit ranges for VRH and power law; XPS component model)? | C-PROCESSING 3 | Fig. 4b, c, f, g |
| P-11 | For the tier-3 claims (long-range vacancy order; vacancy order as cause; generality; bulk RT mechanism), is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Claims A, D, J, L |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | all headline claims |
| P-13 | Does each sentence of the abstract and conclusion trace to a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; Conclusion |
| P-14 | Does any value lie beyond established limits or far beyond other reports (nine to ten orders of modulation; Ioffe-Regel limit; PBE gap above experiment)? | C-EVIDENCE 4 | p. 4, 11-12, 9 |
| P-15 | Are samples and values the same everywhere (thickness 150/500/100 nm; "nine" vs "ten" orders; mobility; list of samples with data)? | C-CONSISTENCY 1 | whole paper |
| P-16 | Can derived numbers be recomputed from stated inputs (n, μ, ρ ratios, T0, ξ, percentages)? | C-CONSISTENCY 2 | p. 11-12 |
| P-17 | Does each figure show what the text says (Fig. 1g "dozens" vs ten cycles; Raman "absent" vs present in S4; Fig. 4c "confirms")? | C-CONSISTENCY 3 | Figs. 1g, 2g-h, 4c, S4 |
| P-18 | Are separate measurements really separate data (Fig. 1g bars; STEM panels; Fig. 2 vs S2/S3)? | C-CONSISTENCY 4 | Figs. 1g, 2, S2, S3 |
| P-19 | Is the number of independent samples stated, and what counts as a sample? | C-STATISTICS 1 | all measurements |
| P-20 | Are effect sizes given with uncertainties and conclusions worded to match? | C-STATISTICS 2 | Figs. 1c, 4 |
| P-21 | Are selection choices disclosed (which STEM regions shown, exclusions, "representative" images)? | C-STATISTICS 3 | Figs. 2, S2, S3 |
| P-22 | Is the scatter what the measurement should give (Fig. 1g identical bars; smooth XPS components; Hall points on a line)? | C-STATISTICS 4 | Figs. 1g, 4a, 4d-g |

### Ad hoc items

| Id | Technique | Question | Benchmark | Applies to |
|---|---|---|---|---|
| P-23 | Plasma / I-V | Is the quoted current ratio set by the analyzer's noise floor, with contact geometry stated, so that "more than nine orders" is demonstrably a lower bound? | JCGM 100:2008 (uncertainty), as for C-UNCERTAINTY | Fig. 1c, 5b |
| P-24 | Plasma / I-V | Was a bare substrate (SrTiO₃ or NdGaO₃), with no film, given the same plasma treatment and measured, given that oxygen loss from SrTiO₃ by ion etching makes a conducting surface layer, which an oxygen plasma can remove again? | Beekman et al., arXiv:0705.1962 (2007), read in this run | Figs. 1, 4, 5 |
| P-25 | Plasma / I-V | Are incorporation of hydrogen or nitrogen, and not only oxygen loss, excluded as the origin of the colour and conductivity (proton insertion into WO₃ gives a coloured, metallic phase under ambient conditions)? | Chen et al., Commun. Mater. 2, 34 (2021), doi:10.1038/s43246-021-00141-2, read in this run | Figs. 1, S9; p. 15 |
| P-26 | iDPC-STEM | Is vacancy identification quantitative (column intensities against image simulation, over many regions, with the same dose and thickness before and after), so that a missing oxygen column can be told from a displaced one and from a change of imaging conditions? | Lazić et al., Ultramicroscopy 160, 265 (2016), doi:10.1016/j.ultramic.2015.10.011 (paper's ref. 35) | Fig. 2a-f, S1-S3 |
| P-27 | iDPC-STEM | Is damage to the oxygen sublattice by the 300 kV beam and by ion milling excluded for both states? | Egerton et al., Micron 35, 399 (2004), doi:10.1016/j.micron.2004.02.003 | Methods; Fig. 2 |
| P-28 | Symmetry probes | Can the loss of SHG be separated from absorption of the 532 nm harmonic or of the 1064 nm fundamental by the black film (transmission or reflection data, power dependence)? | Denev et al., J. Am. Ceram. Soc. 94, 2699 (2011), doi:10.1111/j.1551-2916.2011.04740.x | Fig. 2i, 5d |
| P-29 | Symmetry probes | Can the loss of PFM contrast be separated from the effect of leakage, screening and tip-sample electrostatics in a conducting film? | Gruverman et al., Nat. Commun. 10, 1661 (2019), doi:10.1038/s41467-019-09650-8 | Fig. S5 |
| P-30 | Symmetry probes | Are the Raman polarisation axes defined relative to the crystal axes and fixed before and after treatment, and does the mode assignment come from a calculation or measurement on this phase? | Djani et al., J. Phys. Chem. C 118, 13514 (2014), arXiv:1403.4416 (paper's ref. 39), read in this run | Fig. 2g-h, S4 |
| P-31 | XPS | Is binding energy referenced reliably (not only to adventitious carbon, which differs between insulating and conducting films and after plasma), and is the sign of a Fermi-level shift consistent with the interpretation given? | Greczynski & Hultman, Prog. Mater. Sci. 107, 100591 (2020), doi:10.1016/j.pmatsci.2019.100591 | Fig. 4d-g; p. 12 |
| P-32 | XPS | Are the peak fits (components, widths, background) shown against raw data with uncertainties, and is the depth probed stated against the film thickness? | Greczynski & Hultman (as P-31) | Fig. 4d-g |
| P-33 | Transport | Is the hopping law identified by a logarithmic-derivative analysis over a wide range, with Mott, Efros-Shklovskii and other forms compared, and does the fit satisfy T0/T ≫ 1? | Rosenbaum, Phys. Rev. B 44, 3599 (1991), doi:10.1103/PhysRevB.44.3599 | Fig. 4b, c, S7 |
| P-34 | Transport | Is the Hall carrier density meaningful in the regime measured (mean free path against lattice spacing, Ioffe-Regel limit)? | Gunnarsson et al., Rev. Mod. Phys. 75, 1085 (2003), doi:10.1103/RevModPhys.75.1085 | Fig. 4a; p. 11-12 |
| P-35 | Transport | Is the formula for ξ applied with consistent units, cell and layer counting? | Ortuño et al., Phys. Status Solidi B 259, 2100340 (2022), doi:10.1002/pssb.202100340 (paper's ref. 42) | p. 12 |
| P-36 | DFT | Does the model (supercell, vacancy count and positions) correspond to the oxygen content seen experimentally, and is the comparison of a PBE gap with an optical gap meaningful? | Perdew et al., Proc. Natl. Acad. Sci. 114, 2801 (2017), doi:10.1073/pnas.1621352114 | Fig. 3; p. 9 |
| P-37 | DFT | Are vacancy formation and ordering energies actually computed where the text relies on them (Fermi-level dependence of formation energy; stability of the ordered arrangement)? | Freysoldt et al., Rev. Mod. Phys. 86, 253 (2014), doi:10.1103/RevModPhys.86.253 | p. 16 |

Benchmarks opened in this run (full text unless stated): Beekman et al. (P-24), Chen et al. (P-25), Gruverman et al. (P-29), Djani et al. (P-30), Gunnarsson et al. (P-34), Perdew et al. (P-36); Greczynski and Hultman (P-31, P-32) and Ortuño et al. (P-35) at abstract level only. Benchmarks whose text I could not open in this run, so that these items are my unverified judgement: JCGM 100:2008 (P-23, standard reference, not opened), Lazić et al. (P-26), Egerton et al. (P-27), Denev et al. (P-28), Rosenbaum (P-33), Freysoldt et al. (P-37). Their bibliographic records were confirmed (Crossref). No finding in the review rests on an unopened benchmark.

## Part B: Reference triage

Record check: all 43 references have a DOI. `verify_citations.py` was run once on all of them: 43 matches (first author, year and title agree; for 7 (refs 10, 11, 12, 23, 32, 34, 39) the title could not be compared automatically because of accents or markup in the record, and I compared those by hand against the record text shown: all agree). Notices on the records: reference 4 (Evans et al., Nat. Mater. 19, 1195) carries two corrections (doi:10.1038/s41563-020-00823-1, doi:10.1038/s41563-021-00956-x); no other record carries a notice. Reference 4 is cited only as background in a list for "electrical conductivity", so no claim leans on it.

### References the argument leans on

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 42 Ortuño et al. 2022 | theoretical basis and source of the constant 13.8 for the ξ calculation | p. 12 | matches | none | high |
| 21 Chen et al. 2025 | comparison: ordered vacancies in bulk oxides by electric-thermal treatment (novelty benchmark) | p. 2, 7 | matches | none | medium |
| 32 Zhang et al. 2024 (V₂O₃ on SiC) and 33 Hong et al. 2024 (SrNbO₃) | cited jointly for "among the most extreme cases of resistivity modulation reported to date" | p. 4 | matches | none | medium |
| 34 Liu et al. 2016 | source of the 2.75 eV optical gap | p. 4 | matches | none | medium |
| 43 Liu et al. 2020 | cited for BMO having a narrower gap than BWO | p. 15 | matches | none | medium |
| 35 Lazić et al. 2016 | basis of the iDPC method | p. 6 | matches | none | medium |
| 38 Maczka et al. 2008; 39 Djani et al. 2014 | cited for the 699 cm⁻¹ mode assignment (asymmetric WO₆ stretch) | p. 8 | matches | none | medium |
| 41 Corby et al. 2018 | cited for W⁵⁺ shoulder as evidence of electron transfer from vacancies | p. 11 | matches | none | medium |
| 31 Ferenc Segedin et al. 2026 | cited for "high susceptibility to oxygen content modulation" of BWO | p. 3 | matches | none | medium |
| 22 Yang et al. 2020; 23 Song et al. 2022; 24 Huo et al. 2026 | basis for perovskite blocks as transport pathways and [Bi₂O₂]²⁺ as charge reservoir | p. 3 | matches | none | low |
| 9 Yang et al. 2025 (CaTiO₃) and 36 Zhang et al. 2021 (LaCoO₂.₅) | comparison: vacancy ordering in thin films | p. 2, 7 | matches | none | low |

### Background, low priority

Refs 1-8, 10-20, 25-30, 37, 40: background, one line. All records match; none carries a notice. Ref 37 (Raman review) supports the general statement that polarised Raman is symmetry-sensitive. Refs 25 and 26 are cited for the phrase "chemical tweezer". Refs 27-30 are cited for structure and two-dimensional character. Ref 16-20 are cited together for conventional vacancy-engineering approaches having "limited uniformity, poor reversibility, or the introduction of additional disorder".

### Incomplete or placeholder citations

None found: every superscript in the text has an entry, and the list has no placeholders. Ref 26 is printed as "Advanced Materials n/a, e74389 (2026)" with the DOI "10.1002/adma.74389"; the record exists and matches the title, authors and year, so the incomplete volume field is a citation-form matter only.

### Relevant work not cited

- Proton insertion into tungsten oxide produces a coloured, metallic phase at room temperature under ambient conditions (Chen et al., Commun. Mater. 2, 34 (2021), doi:10.1038/s43246-021-00141-2; opened in this run, full text). A reader would expect it to be discussed, because the paper's own H₂- and NH₃-plasma films (Fig. S9) are made in hydrogen-containing plasmas, and the paper's W 4f data show W⁵⁺.
- Oxygen loss from SrTiO₃ makes a conducting surface layer that an oxygen plasma can remove (Beekman et al., arXiv:0705.1962, 2007; opened in this run, full text). A reader would expect a substrate control in a paper on plasma-induced conductivity of films on SrTiO₃.
- Established examples of larger resistivity changes, against which "among the most extreme cases" could be judged, are not discussed; I cannot name an opened source for this, so none is added.
