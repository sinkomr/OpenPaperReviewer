# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: CVT crystal growth; powder XRD, TEM, EDS, XPS (composition and structure); dc and ac magnetometry, IRM relaxation; ESR (supplement only); zero-field resistivity; Hall effect; magnetoresistance with an s-d model fit; third-harmonic electrical signal; specific heat; Raman spectroscopy; DFT (HSE06); soft X-ray ARPES. Ad hoc items below cover the Hall effect, the third-harmonic signal, ac susceptibility (spin-glass test), MR comparison and fitting, and composition/incorporation. No ad hoc items were written for Raman, specific heat, ARPES, XPS or DFT: no headline claim depends on a technique-specific standard there that the core cards do not already ask for (the Raman, ARPES and heat-capacity claims are null or consistency statements, handled by P-12, P-13 and P-18). No core-card item was dropped: all seven cards apply.

### Core items

| # | Question | Source | Where in the paper |
|---|---|---|---|
| P-1 | Are the data behind the main results available, with an identifier or a stated reason? | C-AVAILABILITY 1 | whole paper; no availability statement |
| P-2 | Is the analysis described precisely enough to repeat (fit parameters, ranges, definitions)? | C-AVAILABILITY 2 | Eqs. 1-7, Fig. 4a fits, Curie-Weiss fit, Raman fits |
| P-3 | Does each headline quantity carry an uncertainty, and is its origin stated (T_N, T*, MR, n, theta_p, S, EDS ratio, d-spacings)? | C-UNCERTAINTY 1 | pp. 3-6 |
| P-4 | Are uncertainties carried into derived quantities (hole density, 8.33% iodine, Curie-Weiss theta_p)? | C-UNCERTAINTY 2 | pp. 3-5 |
| P-5 | Is the calibration of each quantitative instrument described (thermometry, sample geometry for rho, absolute C_p, mass for chi)? | C-UNCERTAINTY 3 | Methods pp. 2-3; Figs. 2, 5 |
| P-6 | Is there a control in which the claimed effect should be absent (a pristine crystal from the same growth route; a non-iodine reference)? | C-CONTROLS 1 | whole paper; no pristine sample measured |
| P-7 | Were steps taken against expectation effects (ordering, blinding, pre-fixed analysis)? | C-CONTROLS 2 | not stated |
| P-8 | Is each ordinary alternative to each headline interpretation tested by a measurement, not only argued against? | C-CONTROLS 3 | pp. 5-8 (WL, chiral anomaly, Kondo, Joule heating, contact effects, disorder) |
| P-9 | Is each processing step described (normalisation of rho and C_p, Hall antisymmetrisation, background subtraction, fits)? | C-PROCESSING 1 | pp. 4-6; Figs. 4-5 |
| P-10 | Are raw and processed data both shown for the key results (rho absolute, raw Hall, raw 3ω, raw C_p)? | C-PROCESSING 2 | Figs. 4, 5 |
| P-11 | Do the features survive reasonable changes of the processing (fit window for Eq. 4, Curie-Weiss window, choice of T* marker)? | C-PROCESSING 3 | pp. 4-6 |
| P-12 | Is the evidence for each tier-3 claim strong enough to exclude ordinary explanations (here the "tuning by anion incorporation" claim)? | C-EVIDENCE 1 | Abstract; Discussion |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | all headline claims |
| P-14 | Does each conclusion in the abstract and Discussion correspond to a result in the body, no more strongly stated? | C-EVIDENCE 3 | Abstract; pp. 7-8 |
| P-15 | Does any value lie beyond established limits or far beyond values of others (rho ≈ 1 µΩ cm; n ≈ 10^22 cm^-3; MR -78%)? | C-EVIDENCE 4 | pp. 5-6 |
| P-16 | Are the same samples and values given everywhere (abstract, text, captions, figures)? | C-CONSISTENCY 1 | T_N, T*, Raman range, Cp |
| P-17 | Can the quoted derived numbers be recomputed from reported inputs (8.33%, hole density, d-spacings, S)? | C-CONSISTENCY 2 | pp. 3-5 |
| P-18 | Does each figure show what the text says it shows, with units and labelled axes? | C-CONSISTENCY 3 | Figs. 3c, 5a, 5b, 5d |
| P-19 | Where panels are separate measurements, do they show separate data? | C-CONSISTENCY 4 | Figs. 2, 3, 4, 5 |
| P-20 | Is the number of independent samples behind each result stated, with the unit of replication? | C-STATISTICS 1 | whole paper |
| P-21 | Are conclusions based on effect sizes with uncertainties, not only on a threshold? | C-STATISTICS 2 | pp. 4-6 |
| P-22 | Are choices affecting the result (which curves are shown, fit windows, T* definition) disclosed? | C-STATISTICS 3 | Figs. 2, 4, 5 |
| P-23 | Is the scatter in keeping with the stated measurement (e.g. smooth fits, noise in 3ω and ac data)? | C-STATISTICS 4 | Figs. 3-5 |

### Ad hoc items (technique-specific)

| # | Question | Source and benchmark | Where |
|---|---|---|---|
| P-24 | Hall: is the ordinary Hall slope separated from an anomalous (magnetisation-driven) Hall term, and is a one-band carrier density quoted only where the Hall curve is linear, and checked for consistency with rho_xx and the band structure? | ad hoc; benchmark: Nagaosa et al., Rev. Mod. Phys. 82, 1539 (2010), doi:10.1103/RevModPhys.82.1539 | p. 5, Fig. 4b |
| P-25 | Third harmonic: is the V(3ω) signal shown not to be thermal (Joule heating gives V(3ω) ∝ I^3 dR/dT), by its current dependence, phase and relation to dρ/dT? | ad hoc; benchmark: Lu, Yi, Zhang, Rev. Sci. Instrum. 72, 2996 (2001), doi:10.1063/1.1378340 | p. 6, Fig. 5a inset |
| P-26 | ac susceptibility: is the frequency dependence tested where glassy freezing would occur (the ZFC cusp), and is the shift quantified? | ad hoc; benchmark: Binder and Young, Rev. Mod. Phys. 58, 801 (1986), doi:10.1103/RevModPhys.58.801 | p. 4, Fig. 3 |
| P-27 | MR size comparison: is a statement that the MR "surpasses" a benchmark material made with the same MR definition, field and temperature, citing the original report? | ad hoc; benchmark: Baibich et al., Phys. Rev. Lett. 61, 2472 (1988), doi:10.1103/PhysRevLett.61.2472 | p. 2 |
| P-28 | MR model fit: is the model used within the regime it was derived for, with the fit parameters and their uncertainties reported, and does the fit discriminate between mechanisms? | ad hoc; benchmark: Khosla and Fischer, Phys. Rev. B 2, 4084 (1970), doi:10.1103/PhysRevB.2.4084 | p. 5, Fig. 4a |
| P-29 | Incorporation: is the dopant shown to be in the bulk and in the lattice, by composition with uncertainty and maps, a lattice-parameter shift against a reference grown the same way, and a bulk-sensitive probe? | ad hoc; benchmark: Zhang et al., ACS Appl. Mater. Interfaces 13, 58949 (2021), doi:10.1021/acsami.1c18848 (EDS maps and XRD compared with stoichiometric Cr2Se3 for a CVT-grown doped crystal) | pp. 2-3, Fig. 1 |

The benchmark for P-24 to P-29 is the reference practice for this kind of claim; each goes through verification in Phase 7 like any citation.

## Part B: Reference triage

Record check: identifier lookups through `verify_citations.py` (Crossref and arXiv), run once on 62 of the 64 references (DOIs were found by a bibliographic search on the reference text; first author, year and title were compared with the printed reference). Result: 58 match; 1 lookup failed (HTTP 429), and re-run alone it matches ([30]); 3 report mismatches that are artefacts of the reprint or of how the entry was written ([54] Mott and Davis, a 2012 reprint of a 1971 book; [58] the arXiv preprint (2023), whose published version appeared in 2025; [63] Emin, record dated 2012 versus 2013 printed). Two references could not be found in Crossref or OpenAlex by title and venue: [4] and [62] (see below). One record carries a notice: [25].

### High priority

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [33] Zhang et al., ACS Appl. Mater. Interfaces 13, 58949 (2021) | comparison/benchmark for pristine and doped Cr2Se3: T_N and "close agreement" | p. 4 ("in close agreement with those reported for pristine Cr2Se3 and Ti@Cr2Se3 [16, 33]") | matches (doi:10.1021/acsami.1c18848); open-access arXiv:2307.13843 | none found | high |
| [16] Wu et al., J. Phys.: Condens. Matter 32, 475801 (2020) | comparison: pristine Cr2Se3 is metallic, T_N, anisotropy | pp. 4, 5 ("pure Cr2Se3 maintains complete metallic behavior throughout this entire temperature range [16]") | matches (doi:10.1088/1361-648x/abaeab); abstract reachable only | none found | high |
| [21] Gijs and Okada, Phys. Rev. B 46, 2908 (1992) | sole support for the comparison with the "initially reported" GMR material | p. 2 | matches (doi:10.1103/physrevb.46.2908); abstract reachable only | none found | high (sole support of a headline comparison) |
| [28] Burn et al., Sci. Rep. 9, 10793 (2019) | source of numbers: lattice constants, space group of Cr2Se3 | p. 3 ("a = 6.33 Å, and c = 17.66 Å. [28]"; "[15, 28]") | matches (doi:10.1038/s41598-019-47265-7); full text open access | none found | high (key numbers) |
| [43] Khosla and Fischer, Phys. Rev. B 2, 4084 (1970) | basis of the MR fitting model (Eq. 4) | p. 5 | matches (doi:10.1103/physrevb.2.4084); abstract reachable | none found | high (basis of a method) |
| [15] Gebredingle, Joe, Lee, ACS Appl. Nano Mater. 5, 10383 (2022) | theoretical basis: magnetic ground state, anisotropy trend, orbital character | pp. 3, 7 | matches (doi:10.1021/acsanm.2c01713); abstract reachable | none found | high (theoretical basis) |

### Medium priority

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [1] Guo et al., PRL 113, 157202 (2014) | one of several supports (doping; I 3d XPS assignment); a directly comparable I-doped system | pp. 1, 3 | matches | medium |
| [45] Yamada and Takada, JPSJ 34, 51 (1973) | theory behind the H^(2/3) MR near T_N | p. 5 | matches | medium |
| [41], [42] Yosida (1957), Toyozawa (1962) | s-d model, -H^2 MR | p. 5 | match | medium |
| [44] Zapata et al., J. Phys.: Condens. Matter 31, 345801 (2019) | source of Eqs. 5-6 | p. 5 | matches | medium |
| [46] Williams et al., PRB 92, 144404 (2015) | FM correlations in CrSiTe3 invoked for negative MR above T_N | p. 5 | matches | medium |
| [47]-[49] Qu 2024, Balduini 2024, Xue 2018 | examples of WL, chiral anomaly, Kondo-type negative MR used to "rule out" those mechanisms | p. 5 | match | medium |
| [55] Das et al., PRB 86, 184425 (2012) | basis for reading 3ω as electronic inhomogeneity | p. 6 | matches | medium |
| [39] Majumdar et al., J. Phys.: Condens. Matter 11, L329 (1999) | benchmark value of S for the "no spin glass" statement | p. 4 | matches | medium |
| [40] Foner, Phys. Rev. 130, 183 (1963) | AFMR signature used for ESR assignment | p. 4 | matches | medium |
| [17] Adachi et al., J. Magn. Magn. Mater. 310, 1849 (2007) | pristine Cr2Se3 properties; Te substitution | p. 2 | matches | medium |
| [62]-[64] Kasuya and Yanase; Emin; Holstein | theoretical basis of the magnetic-polaron scenario (offered as "one possible" scenario) | p. 8 | [62] not found as printed (see below); [63] mismatch artefact; [64] matches the 1959 original, printed as Ann. Phys. 281, 706 (2000), a later reprint (volume not checked) | medium |
| [3] Shang et al., PRL 134, 066401 (2025) | support for the statement that anion doping is energetically favoured | p. 1 | matches | medium |

### Low priority (background)

[2], [5]-[14], [18]-[20], [22]-[24], [26], [27], [29]-[32], [34]-[38], [48]-[54] except as listed above, [56]-[61] are background or instrument/software descriptions. Their records match except [4] and [62] (not found as printed), [54], [58], [63] (reprint/year artefacts, see above), and [25] (HSE06; the record carries an erratum, doi:10.1063/1.2204597, titled "Erratum: 'Hybrid functionals based on a screened Coulomb potential'"; its reason was not read; no claim of this paper leans on a number the erratum could change, so it stays low priority).

[4]: Zheng et al., "Boosting the ferromagnetic and spintronic properties of Cr2Ge2Te6 by V doping", Phys. Rev. B 101, 064404 (2020): not found by a title search in Crossref or OpenAlex, and the DOI that would correspond to the printed volume and page (10.1103/PhysRevB.101.064404) did not resolve in Crossref. Record: not found. It is background for the statement on cation intercalation (p. 2).
[62]: "Magnetic polarons in semiconductors, Rev. Mod. Phys. 42, 389 (1970)": not found. The closest record is Kasuya and Yanase, "Anomalous Transport Phenomena in Eu-Chalcogenide Alloys", Rev. Mod. Phys. 40, 684 (1968), doi:10.1103/revmodphys.40.684. Record: not found as printed.

### Incomplete or placeholder citations in the text

- p. 2: "suggesting doping-induced modulation of electronic states ." (Te-substituted Cr2Se3 sentence) ends with no citation, though it states a literature result ("Te-substituted Cr2Se3 manifests as an antiferromagnetic semiconductor, contrasting with the metallic nature of pure Cr2X3").
- p. 2: the sentence "Doping a divalent chalcogenide with a monovalent halogen together with intrinsic vacancies ... Mott-like or polaronic electronic behavior" has no citation.
- p. 3: "Theoretical calculations indicate that Cr2Se3 exhibits a fully compensated ferrimagnetic ground state, which can be transitioned to ferromagnetic by substituting Te or Se [15, 28]": [28] is a Cr2Te3 thin-film study.
- Figs. S1-S3 and the "supporting information file" are cited and were not supplied.
- No entry for the original GMR report (Baibich et al. 1988, see below) although the text names "the initially reported" GMR material.

### Relevant work not cited

- Baibich et al., Phys. Rev. Lett. 61, 2472 (1988), doi:10.1103/PhysRevLett.61.2472: the original report of giant magnetoresistance in Fe/Cr superlattices, which the paper's sentence "initially reported giant magnetoresistance (GMR) material, the Fe/Cr/Fe heterostructure" refers to; a reader would expect it in place of [21].
- Zhang et al. [33] is cited, but its main result (an MR of more than 16000% in the CMR convention in a Ti-doped crystal of the same host) is not mentioned in the context of the "giant" MR claim; a reader would expect the comparison.
