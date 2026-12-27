# Phase 1: Checklist and reference triage

## Part A: Checklist

Every item of every core card is kept. None was dropped: the paper reports measured and derived quantities, processes its data by fitting, and makes mechanistic claims. User concerns: none, because this is a standard review.

### Core-card items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results (spectra, fits, Cp, R) available, and where? | C-AVAILABILITY 1 | whole paper; no statement found |
| P-2 | Is the analysis (peak fitting, model fits, DFT inputs) described well enough to repeat? | C-AVAILABILITY 2 | Sec. 2.5–2.6; SI I.F–G; Tables S2–S3 |
| P-3 | Does each reported quantity (TICDW, λ, δ, 1/\|q\|, ZF frequencies) carry an uncertainty, with its origin stated? | C-UNCERTAINTY 1 | p. 5; Tables S2–S3; Figs. 5–7 |
| P-4 | Are uncertainties carried into derived quantities, such as the λ and δ ratios quoted in the abstract? | C-UNCERTAINTY 2 | Abstract; p. 10 |
| P-5 | Are the instruments calibrated: Raman shift scale, sample temperature in the cryostat, thermometry for Cp and R? | C-UNCERTAINTY 3 | SI I.E–F |
| P-6 | Is there a comparison in which the claimed effect should be absent: modes that do not couple, the same mode in both orientations? | C-CONTROLS 1 | Figs. 6, 7, S4 |
| P-7 | Were analysis choices (fitting window, number of peaks) fixed before the results were seen? | C-CONTROLS 2 | Figs. 7, S5 |
| P-8 | Is each ordinary alternative to the headline interpretations tested by measurement or analysis? | C-CONTROLS 3 | Sec. 2.5–2.6; Conclusion |
| P-9 | Is each processing step described: normalization, baseline, fitting windows, peak models? | C-PROCESSING 1 | Figs. 5–7, S3–S5 |
| P-10 | Are unprocessed spectra shown next to the fitted quantities? | C-PROCESSING 2 | Figs. 4, 5a, S3, S5a |
| P-11 | Do the fitted λ, δ and q survive reasonable changes in the fit model or window? | C-PROCESSING 3 | Tables S2–S3; Fig. S5 |
| P-12 | Is the evidence for each tier-3 claim (mechanism, stabilization of the ICDW) strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Abstract; p. 10; Conclusion |
| P-13 | Does more than one independent technique support each headline claim? | C-EVIDENCE 2 | Raman, DFT, Cp, R |
| P-14 | Does each conclusion in the abstract and the Conclusion correspond to a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; Conclusion |
| P-15 | Does any value lie beyond an established limit, such as λ ~ 10 against the usual dimensionless e-ph λ of order 1? | C-EVIDENCE 4 | p. 10 |
| P-16 | Are the same values used throughout (mode frequencies, labels, TICDW marker lines, ratios)? | C-CONSISTENCY 1 | Abstract, p. 10, Tables S1–S3, figure labels |
| P-17 | Can the derived numbers be recomputed: λ and δ ratios, BCS ratios, fit curves from the tabulated parameters, mode counts? | C-CONSISTENCY 2 | p. 2; p. 6; p. 10; Tables S1–S3 |
| P-18 | Does each figure show what the text says: softening above TICDW, the 1/\|q\| maximum at TICDW, the disappearance of ZF modes? | C-CONSISTENCY 3 | Figs. 5c, 7a, S5b |
| P-19 | Do panels presented as separate measurements (HO and VO) show different data? | C-CONSISTENCY 4 | Figs. 5a, S3, S4 |
| P-20 | How many crystals and spots were measured, and is the unit of replication stated? | C-STATISTICS 1 | whole paper |
| P-21 | Are conclusions based on effect sizes with uncertainties: the λ ratio with its error, the size of the deviations from the fits? | C-STATISTICS 2 | p. 10; Fig. 6 |
| P-22 | Are choices disclosed: which modes were chosen for the λ analysis, and which temperatures were shown? | C-STATISTICS 3 | Sec. 2.6 |
| P-23 | Is the scatter about the fits consistent with the stated error bars? | C-STATISTICS 4 | Figs. 6, 7, S4d |

### Techniques and ad hoc items

The techniques the paper uses are: temperature-dependent polarized Raman spectroscopy with phonon line-shape fitting; DFT band structure, Fermi surface and phonon dispersion; PPMS heat capacity and four-probe resistance; powder XRD, HR-TEM and EDX. Ad hoc items were written for Raman (phonon-renormalization analysis, polarization selection rules, Fano analysis) and for the DFT phonon calculation, the two techniques the headline rests on. None were written for Cp, transport, XRD, TEM or EDX, which support only tier-1 claims.

| Item | Question | Source and benchmark | Where it applies |
|---|---|---|---|
| P-24 | Is the anharmonic model the standard cubic form, ω0 − A[1 + 2/(e^(ħω0/2kBT) − 1)], applied consistently, and is laser heating of the sample ruled out or corrected? | ad hoc; Kuiri et al. (ref [48]) as the statement of the standard form [C-002]; laser heating as unverified judgement | E1, E2; Figs. 6, 7 |
| P-25 | Is the e-ph term used for the λ fits physically appropriate to a metal with a CDW gap, and are the units and meaning of λ stated? | ad hoc; Kuiri et al. [C-002], the source of h(T, ω0) and its assumptions | Sec. 2.6; Tables S2–S3 |
| P-26 | Are the Raman selection rules for C2/m (Ag, Bg tensors) applied consistently to the HO and VO parallel-polarization geometries, and can the same phonon appear at different frequencies in the two geometries? | ad hoc; Raman tensor form as given in SI p. 5 (Loudon, Adv. Phys. 13, 423 (1964), unverified judgement) | Table S1; Fig. S2; Figs. 7, S4d |
| P-27 | Does the Fano (BWF) analysis exclude unresolved overlapping peaks and window truncation as causes of the asymmetry? | ad hoc; unverified judgement | Fig. S5 |
| P-28 | Does the DFT phonon calculation sample the q of interest (supercell commensurability), and are the structural and smearing settings that control imaginary modes in metals stated and tested? | ad hoc; Johannes & Mazin (ref [6]) on q-dependent e-ph coupling and susceptibility as the test of a CDW mechanism [C-003]; commensurability is a property of the supercell construction (unverified judgement) | Fig. 3; SI I.G |
| P-29 | Is an e-ph-driven mechanism tested against the electronic susceptibility χ(q) and against q-resolved e-ph coupling, as the field does? | ad hoc; Johannes & Mazin [C-003] | Abstract; Sec. 2.2–2.3 |

## Part B: Reference triage

Record checks were run with `verify_citations.py` on the 61 references for which a DOI could be found through Crossref. The output is kept in the work folder. Sixty records match and one does not. No correction, retraction or expression of concern was reported on any record.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [27] Yao et al., PRB 110, 165136 (2024) | sole support for "FSN is insufficient to solely drive CDW" and for "Ta2NiSe7 resides in a strong coupling limits"; also cited for the ICDW | p. 2, p. 3 | matches (doi:10.1103/PhysRevB.110.165136) | none found | high |
| [23] Dai et al., PRL 69, 1769 (1992) | source of the number Δ_CDW ~ 41 meV behind the strong-coupling ratio | p. 2 | matches (doi:10.1103/PhysRevLett.69.1769) | none found | high |
| [19] Fleming et al., PRB 42, 4954 (1990) | source of q_CDW = (0, 0.483, 0); support for "second-order superlattice reflections persisting up to T ~ 200 K" | p. 2, p. 6, p. 8 | matches (doi:10.1103/PhysRevB.42.4954) | none found | high |
| [20] Watson et al., Nat. Commun. 14, 3388 (2023) | support for ARPES finding no nesting at q_CDW; structure description | p. 2, p. 4 | matches (doi:10.1038/s41467-023-39114-z); the journal name is missing from the printed citation | none found | high |
| [48] Kuiri et al., Nanoscale 12, 8371 (2020) | basis of the e-ph fitting model (with [39]) | p. 10 | matches (doi:10.1039/c9nr10383j) | none found | high |
| [39] Rawat et al., PRB 110, 075155 (2024) | basis of the anharmonic and e-ph models; ZF-mode behaviour | pp. 8–10 | matches | none found | medium |
| [13] Liu et al., JPCL 14, 10736 (2023) | source of θD ~ 210 K; anisotropic ρb and ρc; transport comparison | pp. 2, 4, 5, 10 | matches | none found | medium |
| [28] Zhao et al., JPCC 126, 12635 (2022) | Raman mode assignment; axis identification; prior anisotropic e-ph in Ta2NiSe7 | pp. 3, 6, 7 | matches; listed twice, as [28] and [62] | none found | medium |
| [38] Chen & Sun, JMCC 9, 5162 (2021) | Raman mode assignment and group theory | pp. 6, 7 | matches | none found | medium |
| [49] Tediosi et al., PRB 80, 035107 (2009) | comparison for "comparable to the strongly coupled systems" | p. 10 | matches | none found | medium |
| [6] Johannes & Mazin, PRB 77, 165135 (2008) | background on nesting and CDW; used here as a benchmark | p. 1 | matches | none found | medium (benchmark) |
| [24] Spijkerman et al., PRB 52, 3892 (1995) | q and 2q modulations | p. 2 | matches | none found | low |
| [36] Sunshine & Ibers, Inorg. Chem. 25, 4355 | structure | p. 4 | matches, but the year is printed as 2002; the record gives 1986 (print) and 2002 (online) | none found | low |
| [2] Pandey & Soni, Phys. Rev. Research 2, 033118 | intensity analogy (1T-VSe2) | pp. 8–9 | **mismatch**: printed "2019, 3 (3)", record 2020, volume 2 | none found | low |
| [50] Song et al., PRB 113, 035430 (2026) | analogy for anharmonicity along a distorted direction | p. 10 | matches | none found | low |
| [52] Inglesfield, Physica B+C 99, 238 (1980) | sole support for anharmonicity stabilizing the ICDW | p. 10 | matches | none found | medium |

### Background references

[1], [3], [4], [5], [7]–[12], [14]–[18], [21], [22], [25], [26], [29]–[35], [37], [40]–[47], [51] and [53]–[61] are background, low priority. Records match, apart from: [53], a FULLPROF manual with no DOI (not checked); and [51] (a tubulin Fano paper), which matches but is an unusual source for the BWF function. No notices were found.

### Incomplete or placeholder citations

- [20] gives no journal name ("2023, 14 (1), 3388").
- [62] duplicates [28].
- The SI reference list ([1]–[14]) repeats main-text entries. In it, "[8] Togo & Tanaka" is cited for PHONOPY but does not appear in the main reference list, even though the main text says the SI references are [35, 36, 38, 53-62].
- The main-text bracket "[20]                                          [27]" on p. 2 has lost its layout but is still readable.
- No "[ref]" placeholders were found.

### Relevant work not cited

- Lüdecke, Schneider & van Smaalen (independent q and 2q distortions in Ta2NiSe7). Watson et al. [20] cite it as their ref. [16] for "the fluctuations associated with the 2q order persist up to 200 K". A reader would expect it beside the paper's own 200 K statement, which the paper attributes to [19]. Its record was not checked in this run, so it is unverified.
