# Phase 1: Checklist and reference triage

## Part A: Checklist

### Core cards

All seven core cards apply: the paper is empirical, reports measured and derived quantities, and shows processed data (fits in Fig. 2d, line traces in Fig. 6).

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data statement, p. 15; Figs. 2, 6 |
| P-2 | Is the analysis (fits, extraction of H_EB, line traces) available or described well enough to repeat? | C-AVAILABILITY 2 | Fig. 2(d) fits; Fig. 6 traces |
| P-3 | Does each reported quantity carry an uncertainty? | C-UNCERTAINTY 1 | H_EB, T_B, a, α, n, E, E_in, E_k, ΔR |
| P-4 | Are uncertainties carried into derived quantities (E_in, E_k, ratio of ΔR)? | C-UNCERTAINTY 2 | p. 6, p. 9 |
| P-5 | Is calibration described (field offset of the magnet, thermometry, resistance standard, film thickness)? | C-UNCERTAINTY 3 | Figs. 1–4, 6 |
| P-6 | Is there a control in which the claimed oscillation should be absent (sample without IrMn₃; reversed current; zero current), and is it absent there? | C-CONTROLS 1 | Fig. 6; Conclusion |
| P-7 | Were steps taken against expectation bias (choice of "typical"/"representative" samples)? | C-CONTROLS 2 | Figs. 4, 6 captions |
| P-8 | Is each ordinary alternative to the SHE-driven oscillation tested by a measurement (instrumental periodicity, temperature drift, magnon MR, sample-to-sample variation)? | C-CONTROLS 3 | Figs. 4, 6 |
| P-9 | Is each processing step between raw data and plotted curves described (Fig. 6 traces, Fig. 2d normalisation)? | C-PROCESSING 1 | Figs. 2(d), 6 |
| P-10 | Are unprocessed data shown alongside processed ones for the headline? | C-PROCESSING 2 | Fig. 6 |
| P-11 | Do the features survive reasonable processing changes? | C-PROCESSING 3 | Fig. 6 |
| P-12 | For the tier-3 claims, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Abstract; Conclusion |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Fig. 6 |
| P-14 | Does each concluding statement correspond to a specific result, no more strongly stated? | C-EVIDENCE 3 | Abstract; Conclusion |
| P-15 | Does any value lie beyond an established limit (critical exponents, Py magnetization, current-density thresholds)? | C-EVIDENCE 4 | p. 5–6; Fig. 2(d); Fig. 6 |
| P-16 | Are the same samples and values used everywhere (ΔR, H_C, current, resistances)? | C-CONSISTENCY 1 | pp. 5, 9, 10, 14; Figs. 3, 4, 6 |
| P-17 | Can derived numbers be recomputed from the values given (E/k_B, E_in, E_k, ΔR ratio, a)? | C-CONSISTENCY 2 | pp. 3, 6, 9 |
| P-18 | Does each figure show what the text says it shows, with readable axes and labels? | C-CONSISTENCY 3 | Figs. 2(d), 3(b), 4, 6 |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 3, 4, 6 |
| P-20 | Is the number of independent samples stated for each result? | C-STATISTICS 1 | Figs. 4, 6 ("typical", "representative") |
| P-21 | Are effects given with sizes and uncertainties, not only described? | C-STATISTICS 2 | Fig. 6 oscillation amplitude and period |
| P-22 | Are analysis choices disclosed (fixed fit parameters, fit ranges, choice of representative data)? | C-STATISTICS 3 | Fig. 2(d); Fig. 6 |
| P-23 | Does the scatter match the measurement noise? | C-STATISTICS 4 | Figs. 3(f), 6(d)–(f) |

No core item was dropped. Randomization and blinding (P-7) are rarely applicable to thin-film transport; the item is kept only for the choice of "representative" data.

### Techniques and ad hoc items

Techniques the paper uses: magnetron sputtering of epitaxial films; θ–2θ XRD and XRR; SQUID magnetometry with field cooling (exchange bias); DC magnetotransport (R versus field and angle); model fitting of M(T). Ad hoc items were written for DC magnetotransport as a detector of spin-torque oscillations (the headline technique), for exchange-bias magnetometry and its analysis, and for XRD of IrMn₃ chemical order. None were written for XRR or sputtering, which no headline claim depends on.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-24 | Is the oscillation detected in the time or frequency domain (microwave spectrum, linewidth, frequency versus field and current), as is standard for spin-torque and spin Hall oscillators? | ad hoc; benchmark C-001, C-002, C-004 | Fig. 6 |
| P-25 | Is the current density stated, and is it in the range at which spin-torque or spin Hall auto-oscillations have been reported? | ad hoc; benchmark C-001 | Figs. 4, 6; p. 14 |
| P-26 | Is the device geometry one in which auto-oscillation can occur (nanoscale confinement of the spin current), given that uniform torque on extended films does not produce auto-oscillation? | ad hoc; benchmark C-001 | Figs. 3(a), 5, 6 |
| P-27 | Is the oscillation's dependence on current magnitude and polarity, and on field magnitude, shown and compared with the expected threshold behaviour? | ad hoc; benchmark C-001, C-002 | Figs. 4, 6; Conclusion |
| P-28 | Are field-linear magnetoresistance backgrounds (magnon MR) separated from features attributed to dynamics? | ad hoc; benchmark C-011 | Figs. 4(e)–(f), 6 |
| P-29 | Is the chemical order (L1₂ versus disordered fcc) of IrMn₃ established, since only L1₂ order gives the triangular structure? | ad hoc; benchmark C-007 | Fig. 1(b); title |
| P-30 | Are fitted temperature laws used with physically admissible parameters (critical exponents, Bloch exponent and coefficient for Py)? | ad hoc; benchmark C-005, C-006 | pp. 5–6; Fig. 2(d) |
| P-31 | Is the remanent field of the superconducting magnet after ±70 kOe excursions corrected in loops whose shifts are a few to tens of Oe? | ad hoc; benchmark not verified (unverified judgement; instrument-maker application notes on low-field use of SQUID magnets were not opened) | Figs. 1(d)–(e), 2(a)–(c) |

## Part B: Reference triage

The reference list has 47 entries and no DOIs. Records were found by bibliographic search on Crossref and then checked with `verify_citations.py` on the DOIs found (46 records; [9] has no DOI). The script reported 45 matches and one mismatch ([18], year missing in the reference). It compares only first author, year and title words; the hand comparison below found more mismatches. Five entries are duplicates of others: [14]=[23], [16]=[21], [17]=[39], [20]=[35], [24]=[37].

### References that claims, numbers or the argument lean on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [8] Kimata et al., Nature 565, 627 (2019) | theoretical and experimental basis of the MSHE concept | Intro pp. 2–3; p. 8 | matches | none found | high |
| [31] Holanda, Applied Physics A (2025) | source of T_N = 100 K and of the statement that interfacial Mn order below 100 K | p. 5 | mismatch: cited "Applied Physics A 11, 1267 (2025)"; record is Applied Physics A 131, 440 (2025), doi:10.1007/s00339-025-08502-1; preprint arXiv:2411.16708 | none found | high |
| [32] Tsunoda et al., APL 84, 5222 (2004) | source of β = 2 | p. 5 | matches | none found | high |
| [20] = [35] Mendes, Rezende, Holanda, PRB 104, 014408 (2021) | cited for T_B of IrMn₃(10 nm)/Py and for the order of magnitude of E_k | pp. 3, 5, 6, 8 | matches | none found | high |
| [4] Kohn et al., Sci. Rep. 3, 2412 (2013) | background on IrMn₃ structure; benchmark for chemical order | p. 2 | mismatch: article number "7" as cited, 2412 in record | none found | medium |
| [3] Zhang et al., Sci. Adv. 2, e1600759 (2016) | source of θ_SH ≈ 0.35 | p. 2 | mismatch: title as cited ("Spin Hall effect emerging from a noncollinear magnetic lattice without spin–orbit coupling") is that of Y. Zhang et al., New J. Phys. 20, 073028 (2018); the Sci. Adv. record is "Giant facet-dependent spin-orbit torque and spin Hall conductivity in the triangular antiferromagnet IrMn3"; first author spelled "Zang" | none found | medium |
| [2] Szunyogh et al., PRB 79, 020403(R) (2009) | source of MAE ≈ 10 meV per formula unit | p. 2 | mismatch: page "1" as cited, 020403 in record | none found | low |
| [1] Shick et al., PRB 81, 212409 (2010) | source of MAE ≈ 10 µeV for Mn₂Au | p. 2 | matches | none found | low |
| [33] Shull and Wilkinson, Rev. Mod. Phys. 25, 100 (1953) | cited for the exponential thermal-stability law | p. 6 | mismatch: page "1" as cited, 100 in record | none found | medium |
| [34] Hatherly et al., JAP 35, 802 (1964) | source of M_S = 776 G | p. 6 | mismatch: page "3" as cited, 802 in record | none found | medium |
| [36] Argyle and Charap, JAP 35, 802 (1964) | cited for the modified Bloch law | p. 6 | matches | none found | medium |
| [40] Hoffmann et al., PRB 65, 024428 (2001) | sole support for "the critical current ... in antiferromagnets can be lower" | p. 8 | matches (title concerns proximity magnetism in NiO/Pd) | none found | medium |
| [41] Železný et al., Nat. Phys. 14, 220 (2018) | cited for the AMR contribution of permalloy | p. 9 | matches; author list printed with "A. Hoffmann and H. Ohno" after the title | correction: doi:10.1038/s41567-018-0402-7 (reported by the record lookup; not opened) | low |
| [42] Gomonay and Loktev, Low Temp. Phys. 40, 17 (2014) | cited for AMR from rotation of AFM surface spins | p. 9 | matches | none found | low |
| [43] Zhou, Liu and Chien, PRB 58, R14717 (1998) | cited for Pt being nearly ferromagnetic (Stoner criterion) | p. 9 | matches (title concerns a permalloy/FeMn wedge) | none found | low |
| [45] "L. Xiao and L. Wang, DFT Studies of Pt/Au Bimetallic Clusters ..., J. Phys. Chem. A 108, 8605 (2004)" | cited for exchange coupling controlling spin transport | p. 10 | mismatch: J. Phys. Chem. A 108, 8605 (2004) by Xiao and Wang is "Structures of Platinum Clusters: Planar or Spherical?"; the cited title belongs to Song, Ge and Wang, J. Phys. Chem. B 109, 22341 (2005) | none found | low |
| [30] "Migliorini et al., Ubiquitous formation of bulk Dirac cones ..., Nat. Mater. 17, 28 (2018)" | cited for pinning of interfacial coupling by the bulk AFM domain | p. 5 | mismatch: Nat. Mater. 17, 28 (2018) by Migliorini et al. is "Spontaneous exchange bias formation driven by a structural phase transition in the antiferromagnetic material"; the cited title is not that article's | none found | low |
| [29] van Driel et al., JAP 88, 975 (2000) | cited with [30] | p. 5 | mismatch: title as cited ("Temporal evolution of exchange bias in spin-valve nanowires ...") differs from record ("Exchange biasing by Ir19Mn81: Dependence on temperature, microstructure and antiferromagnetic layer thickness") | none found | low |
| [38] "U. Kobler, A. Hoser, Multiple incommensurate magnetic states in the kagome antiferromagnet Na2Mn3Cl8, Physica B 238, 276 (2003)" | cited for IrMn₃ interface properties differing from collinear AFMs | p. 7 | not found as cited; the nearest record is Köbler, Hoser and Hupfeld, Physica B 328, 276 (2003), "A complete description of the order parameter of Heisenberg-type magnets for 0<T<Tc" (volume and title differ) | none found | low |
| [39] = [17] Hildever et al., J. Mater. Sci. Technol. Res. 11, 68 (2024) | cited with [38]; and [17] for current-induced spin polarization | pp. 2, 7 | matches (title concerns magneto-optics) | none found | low |
| [18] Hildever et al., Next Materials 4, 100209 (2024) | cited for spin-transfer-torque applications | p. 2 | mismatch: year missing in reference | none found | low |
| [19] Silva et al., J. Supercond. Nov. Magn. 36, 951 (2023) | cited for the lattice parameter of IrMn₃ | p. 3 | matches (title concerns magneto-optics) | none found | low |
| [13] "A. S. Nunez, R. A. Duine and A. H. MacDonald, Antiferromagnetic metal spintronics, Phil. Trans. R. Soc. A 369, 3098 (2011)" | background | p. 2 | mismatch: authors are A. H. MacDonald and M. Tsoi | none found | low |
| [15] "Y.-W. Oh et al., Asymmetric current-driven switching of synthetic antiferromagnets with Pt insert layers, Nat. Nanotechnol. 11, 878 (2016)" | background | p. 2 | mismatch: the record at that location is "Field-free switching of perpendicular magnetization through spin–orbit torque in antiferromagnet/ferromagnet/oxide structures" | none found | low |
| [14] = [23] Silva, Degiorgi, Holanda, Adv. Mater. Interfaces (2023) | background; cited for pinning of uncompensated spins | pp. 2, 5 | mismatch: volume "1" as cited, 10 in record | none found | low |

### Background references

Background, low priority, record checked: [5], [6], [7], [10], [11], [12], [16]/[21], [22], [24]/[37], [25], [26], [27], [28], [44], [46], [47] (all match). [9] Dyakonov and Perel, JETP Lett. 13, 467 (1971): no DOI, not checked. References [46] and [47] (exchange-bias reviews) are cited on p. 12 for "Electrical manipulation in antiferromagnetic spintronics", which their titles do not concern.

### Incomplete or placeholder citations

- No "[ref]" placeholders. Duplicated entries listed above.
- p. 3: "consistent with the value reported in Ref. [19]" cites a magneto-optics paper for the IrMn₃ lattice parameter.
- p. 8: "see the inset of Fig. 2(b)" for the maximum DC current points to a dM/dH inset; the V–I data are in the inset of Fig. 3(b).
- The statement that "reported values of β include 9/2, 2, 3, 3/2, and 5/2" (p. 5) carries no citation.

### Relevant work not cited

- Electrical detection of spin-torque and spin Hall driven oscillations through magnetoresistance: Kiselev et al., Nature 425, 380 (2003) [C-002]; Liu, Pai, Ralph and Buhrman, PRL 109, 186602 (2012) [C-004]; Demidov et al., Nat. Mater. 11, 1028 (2012) [C-003]; review by Chen et al., Proc. IEEE 104, 1919 (2016) [C-001]. A reader would expect these because the paper presents magnetoresistive detection of spin-Hall-driven oscillations as a new method.
- Field-linear magnon magnetoresistance in NiFe at room temperature: Nguyen et al., PRL 107, 136605 (2011) [C-011]. A reader would expect it because the field-linear background in Figs. 4 and 6 and the "distinct shifts" of Fig. 4(f) are of this kind.
- Critical exponents of the Heisenberg universality class: Campostrini et al., PRB 65, 144520 (2002) [C-005], for the statement on β.
