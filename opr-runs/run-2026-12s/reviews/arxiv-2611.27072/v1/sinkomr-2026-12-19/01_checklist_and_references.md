# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (1) crystal growth by Sb flux, Bi flux and CVT, with a comparison across the three; (2) single-crystal X-ray diffraction; (3) electron microscopy (HAADF-STEM, SAED, SEM-EDX); (4) SQUID magnetometry; (5) anisotropic electrical transport (ρ(T), MR, Hall) on crystals and on one FIB-made device. Ad hoc items are written for growth comparison (1), SC-XRD (2), magnetometry (4) and anisotropic transport (5). No items for electron microscopy: its results carry no headline claim beyond "same structure", which the SC-XRD items cover.

No core item was dropped. C-PROCESSING applies (symmetrisation of MR and Hall data, normalisation to formula unit, derived ρ and nH).

### Core items (source: card id)

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | whole paper; no statement given |
| P-2 | Is the analysis described precisely enough to repeat (geometry factors, normalisation, SXRD refinement, field sweeps)? | C-AVAILABILITY 2 | Secs. II, III |
| P-3 | Does each headline quantity (lattice parameters, RRR, MR, nH, ρ) carry an uncertainty and its origin? | C-UNCERTAINTY 1 | Tables I, III; Figs. 4-6; text pp. 5, 7-8 |
| P-4 | Are uncertainties carried into derived quantities (ρ from A and l, nH from t and slope, RRR, c-axis variation)? | C-UNCERTAINTY 2 | pp. 3, 7-8; Table III |
| P-5 | Is the calibration of each instrument described (field, temperature, magnetometer moment, dimensions)? | C-UNCERTAINTY 3 | Sec. II |
| P-6 | Is there a control comparison in which the claimed growth dependence should be absent (same method, repeat crystal)? | C-CONTROLS 1 | Secs. III C, IV |
| P-7 | Were measures taken to avoid expectation effects (which crystals were shown, blind analysis)? | C-CONTROLS 2 | Figs. 3-7 |
| P-8 | For each headline interpretation (scattering, intrinsic Hall polarity, c-axis sensitivity), is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | pp. 5, 7-9 |
| P-9 | Is each processing step described (symmetrisation, normalisation, polishing, FIB, image filtering)? | C-PROCESSING 1 | Sec. II; Fig. 2 |
| P-10 | Is unprocessed data shown or available for key results? | C-PROCESSING 2 | Figs. 5, 6 |
| P-11 | Do the reported features survive reasonable processing choices (field-segment symmetrisation, slope range for RH)? | C-PROCESSING 3 | Table III; Fig. 6 |
| P-12 | Is the evidence for exceptional claims stronger than for routine ones (no tier-3 claim identified)? | C-EVIDENCE 1 | whole paper |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Secs. III A-C |
| P-14 | Does each conclusion in the abstract and conclusion match a result in the body at the same strength? | C-EVIDENCE 3 | Abstract; Sec. IV |
| P-15 | Does any value lie beyond an established limit or far beyond other reports (MR, RRR, resistivity, nH)? | C-EVIDENCE 4 | Figs. 4-7; Table III |
| P-16 | Are the same samples and values given consistently everywhere (temperatures, RRR, MR, lattice parameters, sample lists)? | C-CONSISTENCY 1 | Abstract, Secs. II-IV, Tables, Figs. |
| P-17 | Can quoted numbers be recomputed from the inputs (percentages, RRR, nH, bond lengths)? | C-CONSISTENCY 2 | pp. 5, 7-8; Tables I-XI |
| P-18 | Does each figure show what the text says, with labelled axes, units and legible curves? | C-CONSISTENCY 3 | Figs. 2-7 |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 3, 5, 6 |
| P-20 | Is the number of independent crystals per result stated? | C-STATISTICS 1 | all transport and magnetic results |
| P-21 | Are conclusions based on effect sizes with uncertainties, not only qualitative differences? | C-STATISTICS 2 | pp. 7-9 |
| P-22 | Are choices of which crystals and curves to show disclosed? | C-STATISTICS 3 | Figs. 4-7 |
| P-23 | Does the scatter and noise in the data fit the stated measurement? | C-STATISTICS 4 | Figs. 5, 6 |

### User concerns

None: standard review (the run is automated).

### Ad hoc items (benchmark sources are listed in Part C)

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-24 | Growth comparison: is the within-method spread of RRR, MR and ρ(300 K), over several crystals, reported, so that between-method differences can be judged against it? Published CrSb crystals show RRR from 3.7 to 11 and MR from 15% to 80% [C-001, C-002, C-005]. | ad hoc; benchmark C-001 | pp. 7-9; Fig. 7 |
| P-25 | Growth comparison: is the composition of each crystal (Cr:Sb, Bi inclusions or incorporation, secondary phases) measured and shown, given that stoichiometry, defects or flux inclusions are offered as causes? | ad hoc; benchmark C-001 (composition and phase check in its Sec. on growth) | pp. 2, 5, 7 |
| P-26 | SC-XRD: are the comparisons of lattice parameters at the 0.1% level made at one temperature, with refinement indicators close to the expected values (goodness of fit near 1) and with site occupancies refined? Lattice parameters of CrSb depend on temperature [C-006]. | ad hoc; benchmark C-006 (temperature dependence), C-008 (refinement practice, record only) | Table I; p. 5 |
| P-27 | Magnetometry: are sample mass, normalisation, holder and varnish background and the origin of a low-temperature upturn (Curie-type impurity fraction) stated? | ad hoc; unverified judgement (no citable benchmark opened) | Fig. 3; p. 6 |
| P-28 | Transport: are the geometric factors (A, l, t) given with their uncertainty for each sample, and is resistivity anisotropy confirmed by a method that is independent of contact placement (several samples, or an anisotropic van der Pauw method)? | ad hoc; benchmark C-007 (record only) | pp. 3-4, 7; Fig. 4 |
| P-29 | Transport: for a multicarrier nonlinear Hall effect, is the sign (polarity) defined by a stated criterion (low-field slope, high-field slope), at the temperatures that matter, and is a multicarrier fit shown? | ad hoc; benchmark C-002, C-003 | Fig. 6; Table III; p. 9 |
| P-30 | Transport: is the MR compared across samples with Kohler scaling (MR against B/ρ0), so that differences in MR can be separated from differences in ρ0? | ad hoc; benchmark C-001, C-004 | Fig. 5; p. 8 |
| P-31 | Transport: is an anomalous Hall contribution excluded for the nonlinear ρyx, given the collinear Néel vector along c? | ad hoc; benchmark C-002, C-003 | p. 9 |

### Part C: Benchmark sources for the ad hoc items

Phase 1 ids; each goes through verification in Phase 7. Access levels are those reached in this run so far.

| Id | Source | Identifier | Access reached |
|---|---|---|---|
| C-001 | S. Paul, A. Ikeda, G. Mattoni, S. Yonezawa, C. Sow, Thermodynamic and transport properties of high-quality single crystals of the altermagnet CrSb, arXiv:2603.02835v2 (2026) | arXiv:2603.02835 | full text |
| C-002 | B. Rai et al., Direction-dependent conduction polarity in altermagnetic CrSb, Adv. Sci. 12, 2502226 (2025) (the paper's ref. [31]) | arXiv:2502.02231 | full text (arXiv v2) |
| C-003 | T. Urata, W. Hattori, H. Ikuta, High mobility charge transport in a multicarrier altermagnet CrSb, arXiv:2403.19233 (the paper's ref. [29]) | arXiv:2403.19233 | full text |
| C-004 | Y. Bai et al., Nonlinear field dependence of Hall effect and high-mobility multi-carrier transport in an altermagnet CrSb, Appl. Phys. Lett. 126 (2025) (the paper's ref. [28]) | arXiv:2409.14855 | full text (arXiv version) |
| C-005 | X. Peng et al., Scaling behavior of magnetoresistance and Hall resistivity in the altermagnet CrSb, Phys. Rev. B 111, 144402 (2025) (the paper's ref. [30]) | arXiv:2412.12263 | full text (arXiv version) |
| C-006 | J. Yuan, Y. Song, X. Xing, J. Chen, Magnetic structure and uniaxial negative thermal expansion in antiferromagnetic CrSb, Dalton Trans. 49, 17605 (2020) (the paper's ref. [37]) | doi:10.1039/d0dt03277h | abstract (Crossref record) |
| C-007 | H. C. Montgomery, Method for measuring electrical resistivity of anisotropic materials, J. Appl. Phys. 42, 2971 (1971) | doi:10.1063/1.1660656 | metadata only, to be confirmed in Phase 7 |
| C-008 | G. M. Sheldrick, Crystal structure refinement with SHELXL, Acta Cryst. C 71, 3 (2015) | doi:10.1107/S2053229614024218 | metadata only, to be confirmed in Phase 7 |

## Part B: Reference triage

Record check: identifier lookup (Crossref and arXiv, `verify_citations.py`) run on the 15 references with an arXiv id or DOI that I could attach to the paper's entries; the year "mismatches" reported for [28], [30], [19] are only the difference between arXiv year and journal year and are not citation errors. Titles of arXiv records for [11] and [23] differ from the paper's in the current arXiv version (later titles); the paper's titles match earlier versions. None of the 15 carries a correction or retraction notice in the registry records.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [31] Rai et al., Adv. Sci. 12, 2502226 (2025) | theoretical basis and benchmark for the direction-dependent Hall polarity; sole outside support for "intrinsic" interpretation | p. 9 (twice), claim 10 | matches (arXiv:2502.02231) | none found | high |
| [29] Urata et al., arXiv:2403.19233 (2024) | support for "multicarrier conduction previously established"; MR comparison | p. 8 | matches | none found | high |
| [28] Bai et al., APL 126 (2025) | MR comparison; source of nonlinear Hall and the characteristic antiferromagnetic response | pp. 5, 8 | matches (arXiv:2409.14855); published-version record not separately opened | none found | high |
| [30] Peng et al., PRB 111, 144402 (2025) | MR theory ("analyzed theoretically in Ref. [30]") | p. 8 | matches (arXiv:2412.12263) | none found | high |
| [37] Yuan et al., Dalton Trans. 49, 17605 (2020) | source for the moment orientation along c ("established by neutron diffraction experiments [37]"); also bears on temperature dependence of c | p. 5 | matches | none found | medium |
| [35] Snow, Phys. Rev. 85, 365 (1952); [36] Takei, Cox, Shirane, Phys. Rev. 129, 2008 (1963) | TN ≈ 700 K from neutron diffraction | p. 5 | not checked (no identifier given; not opened) | not checked | medium |
| [38] Haraldsen, Rosenqvist, Grønvold (1946) | TN ≈ 700 K in the transport section | p. 7 | not checked (book, no identifier) | not checked | low |
| [18] Regus et al., J. Solid State Chem. 196, 100 (2012) | TN ≈ 700 K and A-type order | p. 1 | not checked (no identifier) | not checked | low |
| [20] Li et al., PRB 112, L100401 (2025) | growth in Bi and Sn flux; needle-like crystals along c | pp. 1-2 | matches (Crossref 10.1103/7f46-nhcg, title and year agree) | none found | medium |
| [25] Yang et al.; [26] Lu et al.; [27] Li et al.; [23] Singh et al. | growth routes (Sb-flux, I2 and CrCl3 CVT) | p. 1 | [23] matches arXiv:2511.16086 (title changed later); [25-27] not checked | none found | low |
| [19] Yu et al., npj Quantum Mater. 10, 47 (2025) | Néel-vector-dependent anomalous transport | p. 1 | matches (arXiv:2412.12882) | none found | low |

### Background references

[1]-[17], [21], [22], [24], [32]-[34]: background or software/method references, low priority. Record checks made: [1], [6], [9], [11], [12], [17], [34] match; [16] has a mistyped DOI in the paper's list ("10.1038/s41567-024 02409-y", a space replaces the hyphen); [33] is listed as "Journal of applied crystallography, Journal of Applied Crystallography 48, 3 (2015)" without a title (an incomplete record). [34] is SHELXT; no reference to SHELXL (used for refinement according to the text) is given. Not checked (no identifier): [2]-[5], [7], [8], [10], [13]-[15], [21], [22], [24], [32].

### Incomplete or placeholder citations

- [33] has no title (journal name repeated); [16]'s DOI has a space; [32] is a software reference (APEX-4) with no version detail beyond the year.
- Sec. III A refers to "Table I-XI (excluding III)"; Table III is the Hall table, which is in the main text; the reference is understood.
- Text on p. 7: "(for simplicity b is used for [001])" is a typo for c.
- Every citation number in the text has an entry in the list.

### Relevant uncited work

- Paul et al., arXiv:2603.02835 (2026), growth of CrSb by Sb self-flux with the same 45:55 starting ratio, RRR ≈ 11, MR up to 80% at 3.5 K, and a table of RRR against MR for earlier CrSb crystals and films. A reader would expect it because the paper claims that a systematic comparison of growth methods is missing and reports Sb-flux crystals (opened in this run: C-001; the benchmark for P-24, P-25, P-30).
