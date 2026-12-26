# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards applied: C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS. No user concerns (standard review).

Techniques the paper uses: (i) self-consistent Schroedinger-Poisson electrostatic simulation used as the forward model of an inverse (grid-search) localization; (ii) time-domain RF-reflectometry charge sensing of a two-level fluctuator, with a detailed-balance extraction of detuning lever arms (data taken from ref. [15]); (iii) point-charge / dipole model of the fluctuator. Ad hoc items were written for (i) and (ii). Technique (iii) is covered by P-25 and P-26. The ad hoc benchmarks are works opened in this run (Phase 3 and 4); they go through Phase 7 verification like any other citation.

### Core items

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where and in what form? | C-AVAILABILITY 1 | Data and code statement; refs. [15]; Fig. 2 to 8 |
| P-2 | Is the analysis code available, or is the analysis described well enough to write again (search grid, interpolation, acceptance rule, sign convention)? | C-AVAILABILITY 2 | pp. 2 to 3, App. B to C |
| P-3 | Does each headline quantity (position bounds, dipole 3 to 4 eÅ, sensor shift, lever arms) carry an uncertainty and a stated way of obtaining it? | C-UNCERTAINTY 1 | Abstract; pp. 3 to 4; App. B |
| P-4 | Are uncertainties (experimental, model inputs, numerical) carried through into the localization region? | C-UNCERTAINTY 2 | App. B; Fig. 2c |
| P-5 | Is the calibration of alpha_P, the sensor conversion and the lever arms described? | C-UNCERTAINTY 3 | p. 3 |
| P-6 | Is there a comparison in which the claimed effect should be absent and is shown to be absent (control, null or known-answer test)? | C-CONTROLS 1 | Fig. 3, Fig. 7 |
| P-7 | Was the analysis (search domain, acceptance rule, noise threshold) fixed before seeing the result, or are the choices disclosed? | C-CONTROLS 2 and C-STATISTICS 3 | pp. 2 to 4 |
| P-8 | Is each ordinary alternative to "TLF in oxide bulk" tested by a calculation, and not only argued (interface TLF, gate-metal or native-oxide TLF, tilted dipole, fractional charge, different permittivity)? | C-CONTROLS 3 | Abstract; Fig. 2; App. A |
| P-9 | Is every step from raw telegraph traces to the quoted lever arms and sensor shift described? | C-PROCESSING 1 | p. 3; ref. [15] |
| P-10 | Is the unprocessed or intermediate data shown or available (the raw experimental inputs, the simulated observable maps)? | C-PROCESSING 2 | p. 3; Fig. 2, 5, 6 |
| P-11 | Does the localization survive reasonable changes of the processing choices (grid pitch, interpolation, overlap rule, interval width)? | C-PROCESSING 3 | pp. 3 to 4; App. C |
| P-12 | For the tier-3 claims (1 nm lateral precision; identification of the host material) is the evidence stronger than for a routine result? | C-EVIDENCE 1 | Abstract; Fig. 2c |
| P-13 | Does more than one independent kind of measurement support the headline claims? | C-EVIDENCE 2 | Abstract |
| P-14 | Does each concluding statement match a result in the body at the same strength ("determined", "much more likely", "demonstrate the applicability")? | C-EVIDENCE 3 | pp. 4 to 5 |
| P-15 | Does any quoted value lie beyond an established limit or beyond what others report (dipole size 3 to 4 eÅ, trap-shift 2.4 mV, precision of 1 nm)? | C-EVIDENCE 4 | p. 4; App. A |
| P-16 | Does each quantity keep the same value everywhere (31 nm, 1 nm, 4 nm; 3 to 4 eÅ; 6 to 10 nm; 200 µV; lever arms)? | C-CONSISTENCY 1 | Abstract, Intro, Results, Conclusion, captions |
| P-17 | Can quoted numbers be recomputed (alpha_P to Delta mu; trap shift ratio; counts in Fig. 4d; order-of-magnitude of the sensor shift)? | C-CONSISTENCY 2 | p. 3; App. A; Fig. 4d |
| P-18 | Do the figures show what the text says (axes, units, labelled true positions)? | C-CONSISTENCY 3 | Figs. 2 to 8 |
| P-19 | Where panels are separate measurements or simulations, do they show different data? | C-CONSISTENCY 4 | Fig. 3 vs Fig. 7; Fig. 4a to c |
| P-20 | Is the number of independent units behind each result stated and its basis given (one TLF; five synthetic fluctuators)? | C-STATISTICS 1 | pp. 3 to 4 |
| P-21 | Are conclusions based on effect sizes with uncertainty and not on a threshold alone (the overlap pass/fail rule)? | C-STATISTICS 2 | p. 3 |
| P-22 | See P-7 (the C-STATISTICS 3 question is merged there). | C-STATISTICS 3 | pp. 2 to 4 |
| P-23 | Is the scatter in the data what the stated measurement should give (the experimental lever-arm intervals against the synthetic uncertainties used in Fig. 3)? | C-STATISTICS 4 | Fig. 3; p. 3 |

Items dropped: none of the core cards was dropped. P-7 and P-22 are merged (same question); C-CONTROLS 2 about randomization and blinding is asked in its analysis-fixed-in-advance form because the work is a simulation-based inference on previously published data.

### Ad hoc items

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-24 | Technique (i): does the paper show simulated versus measured values of all six observables at the surviving configuration, with a goodness-of-agreement and a probabilistic or confidence region of the location, as is done for other electrostatic triangulations? | ad hoc; benchmark: S. Asaad et al., Nature 579, 205 (2020), Extended Data Fig. 4 (least-squares probability density, 68 % and 95 % regions) | Fig. 2c; p. 3 |
| P-25 | Technique (iii): are the assumptions that control absolute localization (elementary charge or dipole, distance to the 2DEG and screening metal, dipole size and orientation) varied, or justified? | ad hoc; benchmark: J. S. Rojas-Arias et al., Phys. Rev. Lett. 136, 027001 (2026), discussion of modelling assumptions | pp. 2 to 3; App. B |
| P-26 | Technique (iii): is the searched dipole range consistent with measured defect dipoles in the host material? | ad hoc; benchmark: C.-C. Hung et al., Phys. Rev. Applied 17, 034025 (2022) | p. 2 |
| P-27 | Technique (ii): does the lever-arm extraction account for sensor-current heating (effective temperature), the tunnel coupling, model validity and the arbitrary sign of detuning? | ad hoc; benchmark: F. Ye et al., Phys. Rev. B 110, 235305 (2024) and its supplement | p. 3 |
| P-28 | Technique (ii): is the sensor-shift amplitude measured free of aliasing (sampling rate against switching rate) and thermal-broadening effects, and with a stated uncertainty? | ad hoc; benchmark: F. Ye et al., Phys. Rev. B 110, 235305 (2024), supplement, Fig. S14 | p. 3; App. A |
| P-29 | Technique (i): does the synthetic-data validation include model mismatch (data generated with a different geometry or permittivity from the one searched) and show the true location? | ad hoc; no verifiable benchmark source: unverified judgement | Fig. 3; App. D |

## Part B: Reference triage

Record check: `verify_citations.py` was run once on all 36 references that carry a DOI or arXiv identifier (identifiers found through Crossref and arXiv searches; the paper prints none). Output kept in the work folder. Result: all 36 records match first author and year; the title is not printed in the paper's reference list, so titles were compared by hand where it mattered (Phase 4).

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [15] Ye et al., Phys. Rev. B 110, 235305 (2024) | Source of every experimental input (sensor shift, alpha_P, five lever arms) and of the device; sole experimental basis of all claims | pp. 2 to 3, App. A | matches (doi:10.1103/PhysRevB.110.235305; read as arXiv:2401.14541v2) | none found | high |
| [3] Rojas-Arias et al., Phys. Rev. Lett. 136, 027001 (2026) | One of several supports for the gap statement in the introduction; comparison of approach | p. 1 | matches (doi:10.1103/glp5-bb5b; read as arXiv:2505.05875v2) | none found | medium |
| [16] Kepa et al., Appl. Phys. Lett. 123, 034005 (2023) | Comparison; support for the monopole-motion treatment | pp. 1, 2 | matches | none found | medium |
| [17] Sarabi et al., Phys. Rev. Lett. 116, 167002 (2016) | Support for the monopole-motion treatment | p. 2 | matches | none found | medium |
| [18] Hung et al., Phys. Rev. Applied 17, 034025 (2022) | Justifies the searched dipole range | p. 2 | matches | none found | medium |
| [14] Asaad et al., Nature 579, 205 (2020) | Precedent for electrostatic triangulation (donor) | p. 1 | matches | none found | medium |
| [2] Connors et al., Phys. Rev. B 100, 165305 (2019) | Support for the thinner-dielectric statement; sensor flank method | pp. 1, 3 | matches | erratum Phys. Rev. B 102, 039902 (2020) found by search (content not retrievable) | low |
| [9] Paquelet Wuetz et al., Nat. Commun. 14, 1385 (2023) | Support for the thin-quantum-well statement | p. 1 | matches | author correction doi:10.1038/s41467-023-37548-z (content read in Phase 7: adds an omitted author) | low |
| [8] Ye, Ellaboudy, Nichol, Phys. Rev. Appl. 23, 044063 (2025) | Background (stabilization of a TLF) and sensor flank method | pp. 1, 3 | matches | none found | low |

### Background references, low priority, one line

[1], [4] to [7], [10] to [13], [19] to [36]: records match. Notices on records: [31] Publisher Correction (doi:10.1038/s41598-020-61788-4); [33] Correction (Crossref update 2023-09-15). No record fails to match or cannot be found. [10] to [13] are cited only as "candidate locations for defect formation in these devices have been proposed" and not read. [19] to [36] have no citation in the text (see below).

### Incomplete or placeholder citations

- References [19] to [36] (eighteen entries) appear in the list but are never cited in the main text or appendices as extracted. Cosmetic.
- Reference [22] (arXiv:2311.00084, "NoMoPy: Noise Modeling in Python") is listed but not cited in the text.
- Reference [35] (JCGM 100:2008) and [36] (Kacker et al.) are on the list with no citation, though App. B concerns uncertainty.
- Fig. 7 caption and App. D point to Fig. 6(a) and 6(b) where Fig. 3(a) and Fig. 7(b) seem intended.

### Relevant uncited work

None named: this review did not search the literature for uncited work beyond what Phases 3 and 4 required.
