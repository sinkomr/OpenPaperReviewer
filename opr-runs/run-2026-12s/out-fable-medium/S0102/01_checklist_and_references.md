# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: solid-state synthesis; zero-field and longitudinal-field µSR at a pulsed source (ISIS, EMU and HIFI); multi-component relaxation fits (WiMDA); Redfield analysis of LF relaxation; muon-site search and classical dipolar-field sums with the MEOWN code. Ad hoc items were written for three of them: µSR of a magnetically ordered powder at a pulsed source, the Redfield/LF analysis, and muon-site and dipolar-field calculation. No ad hoc items were written for synthesis, because the paper makes no claim about it beyond the route.

There are no user concerns (standard review).

### Core cards

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | whole paper; no statement found |
| P-2 | Is the analysis code available, or described well enough to repeat (fits, Redfield, MEOWN)? | C-AVAILABILITY 2 | pp. 3, 7, 9 |
| P-3 | Does each reported quantity carry an uncertainty, with its origin? | C-UNCERTAINTY 1 | α, Abg, Table I, calculated fields, TN values |
| P-4 | Are uncertainties carried into derived quantities (Hloc, τc, ν, A1/A2)? | C-UNCERTAINTY 2 | Table I, Fig. 4 |
| P-5 | Is the calibration described (α, background, full asymmetry)? | C-UNCERTAINTY 3 | p. 3; Abg values pp. 3–7 |
| P-6 | Is there a comparison in which the claimed effect should be absent, and is it absent there? | C-CONTROLS 1 | Gd compound as the "homogeneous" reference; paramagnetic regime as a reference for "inhomogeneity" |
| P-7 | For each headline interpretation, is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | inhomogeneity against multiple muon sites, unresolved precession, ordinary paramagnetic relaxation |
| P-8 | Is each processing step between raw counts and plotted parameters described (grouping, α, background, binning, fit range, fixed parameters)? | C-PROCESSING 1 | pp. 3–7 |
| P-9 | Are unprocessed spectra shown for the results that carry the headline? | C-PROCESSING 2 | Figs. 2, 5, 8a |
| P-10 | Do the features the claims rest on survive reasonable changes of the fit model? | C-PROCESSING 3 | two-exponential and exponential-plus-Gaussian models; A1/A2 |
| P-11 | Is the evidence for the strongest claims strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | inhomogeneity, tuning by the rare earth |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | µSR alone; neutron results taken from [18] |
| P-13 | Does each conclusion in the abstract and final section match a result in the body, no more strongly? | C-EVIDENCE 3 | abstract, Sec. IV |
| P-14 | Does any quoted value lie beyond an established limit, and is that addressed? | C-EVIDENCE 4 | Gd moment 7.94 µB; Table I against the Redfield validity limit |
| P-15 | Are the same samples, values and units given everywhere? | C-CONSISTENCY 1 | TN1 (46 K or 50 K), Abg, figure numbering |
| P-16 | Can the derived numbers be recomputed from the values given? | C-CONSISTENCY 2 | Table I against Eq. 4 and Fig. 7; ν = 1/τc |
| P-17 | Does each figure show what the text says it shows? | C-CONSISTENCY 3 | Figs. 3–8 against pp. 3–8 |
| P-18 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 2, 5, 8a |
| P-19 | Is the number of independent samples stated? | C-STATISTICS 1 | one sample per compound |
| P-20 | Are the choices that affect the result (fit model, which component to analyse, which temperatures to show) disclosed? | C-STATISTICS 3 | Redfield fit of λ2 only; fit-model choice |
| P-21 | Is the scatter of the fitted parameters what the measurement should give? | C-STATISTICS 4 | Figs. 3a, 6, 8b |

Dropped as plainly not applicable: C-CONTROLS 2 (randomization and blinding: a single-sample physical measurement with no allocation step); C-STATISTICS 2 (significance thresholds: the paper uses none).

### Ad hoc items

| Item | Question | Source (benchmark) | Where it applies |
|---|---|---|---|
| P-22 | In a powder with static order, one third of the polarization is longitudinal to the local field and does not precess. Is the ZF signal below TN treated as that "1/3 tail" plus a precessing or dephased 2/3, so that relaxation of the residual signal is read as dynamics and not as field width? | ad hoc; Blundell, Contemp. Phys. 40, 175 (1999), Eqs. 3–4 [C-003] | pp. 3–5, Figs. 2–4 |
| P-23 | At a pulsed source the pulse width sets an upper limit on resolvable precession frequency. Is a missing oscillation, or missing initial asymmetry, checked against that limit before it is read as a broad field distribution? | ad hoc; Blundell (1999), Sec. on pulsed beams [C-003] | p. 3 |
| P-24 | A Gaussian (Kubo-Toyabe-type) relaxation of rate σ corresponds to a static field width σ/γµ. Is the fitted σ of the size expected for the electronic moments it is attributed to? | ad hoc; Blundell (1999), Eq. 4 [C-003]; Hayano et al., Phys. Rev. B 20, 850 (1979) [C-006, abstract only] | pp. 4–5, 9 |
| P-25 | LF measurements separate static from dynamic relaxation only when the applied field is compared with the internal field: is the recovery of the longitudinal fraction in a powder with internal field Bint separated from field-dependent dynamic relaxation, and is the Redfield form used only where γµ Hloc τc < 1? | ad hoc; Blundell (1999), LF discussion [C-003]; Pratt, J. Phys.: Condens. Matter 19, 456207 (2007) [C-005, abstract only] | pp. 5–8, Table I |
| P-26 | Are muon sites established by a method validated for this class of material (for example DFT+µ with lattice relaxation), with site energies, the muon–oxygen distance and every magnetically inequivalent copy of each site reported, and are the dipolar fields computed with a stated magnetic structure and ordered moments? | ad hoc; Blundell and Lancaster, Appl. Phys. Rev. 10, 021316 (2023) [C-004, abstract only] | p. 9, Fig. 9 |

P-24 (Hayano part), P-25 (Pratt part) and P-26 rest partly on sources that were not read in full; where a verdict leans on them it is marked as unverified judgement and is given a basis in the paper as well.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on the references below for which a DOI or arXiv identifier could be assigned (the paper's reference list prints none).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [18] Basu et al., Phys. Rev. B 102, 020409 (2020) | Source of TN1, of the K1 and K2 magnetic structures and of the moments used in the dipolar calculation; main outside support for "phase coexistence" | pp. 2, 3, 5, 8, 9 | matches (doi:10.1103/PhysRevB.102.020409) | none found | high |
| [35] Pandey et al., arXiv:2609.17063 (2026) | Basis of the muon-site and dipolar-field method | pp. 3, 9, 11 | matches (arXiv record; v2 dated 9 Dec 2026) | none found | high |
| [36] Slichter, Principles of Magnetic Resonance (1990) | Basis of the Redfield formula, Eq. 4 | p. 7 | not checked (book; no lookup made) | — | medium |
| [21] Doi and Hinatsu, J. Mater. Chem. 12, 1792 (2002) | Source of the Gd ordering temperature and of the synthesis route | pp. 2, 5 | matches (doi:10.1039/b111504a) | none found | medium |
| [20] Kushwaha et al., Phys. Rev. B 109, 224418 (2024) | Support for two magnetic transitions and ferroelectricity in the Ho compound; "unique in its family" | pp. 2, 10 | matches (doi:10.1103/PhysRevB.109.224418) | none found | medium |
| [37] Jeevan et al., Phys. Rev. B 84, 184405 (2011); [38] Gill et al., Phys. Rev. B 106, 224410 (2022) | Support for the statement that anti-correlated fitted amplitudes are common | p. 8 | [37] matches; [38] matches (title given in MathML, compared by hand) | none found | medium |
| [41] Zorko et al., Nat. Commun. 5, 3222 (2014) | Comparison: frustration-induced inhomogeneity in α-NaMnO2 | p. 11 | matches (doi:10.1038/ncomms4222) | none found | medium |
| [22] Kumar et al., ACS Appl. Energy Mater. (2026) | Support for "4d-4f coupling plays the dominant role" | p. 10 | arXiv:2512.24758 found; year differs (arXiv record 2025, cited as 2026 journal); no volume or page in the citation | none found | medium |
| [31] Giblin et al., NIM A 751, 70 (2014); [32] Lord et al., Rev. Sci. Instrum. 82 (2011); [34] Pratt, Physica B 289, 710 (2000) | Instruments and software | pp. 2, 3 | all match | none found | low |
| [28] Hillier et al., Nat. Rev. Methods Primers 2, 4 (2022); [29], [30] | Background on the method; source of Eq. 1 | pp. 2, 3 | [28] matches; [29], [30] books, not checked | none found | low |
| [39], [40], [42]–[46] | Comparisons with other d–f systems | pp. 10, 11 | [40], [42], [43], [46] match; [39], [44], [45] not checked | none found | low |

All other references ([1]–[17], [19], [23]–[27], [33], [47], [48]) are background, low priority. [5] and [16] were looked up and match; the rest have no identifier in the paper and were not checked. None of the records that were looked up carries a correction or retraction notice.

### Incomplete or placeholder citations

- [6] and [22] are cited with a journal and year but no volume or page.
- [47] and [48] are beam-time proposals cited without a DOI or other identifier.
- [36] is cited as the source of "the Redfield theoretical model" without a page or equation.
- The abstract's TN1 = 46 K has no citation; the text attaches [18] to "the previously reported transition below 50 K".

### Relevant work not cited

- F. L. Pratt, "Field dependence of µSR signals in a polycrystalline magnet", J. Phys.: Condens. Matter 19, 456207 (2007) [C-005]: analytical expressions for the polarization components of a powder magnet in an applied field. A reader would expect it, or an equivalent, where LF "decoupling" in the ordered state of a powder is interpreted (pp. 5–8).
- S. J. Blundell and T. Lancaster, "DFT+µ: Density functional theory for muon site determination", Appl. Phys. Rev. 10, 021316 (2023) [C-004]: the review of the established approach to muon-site determination. A reader would expect the muon-site calculation (p. 9) to be set against it.
