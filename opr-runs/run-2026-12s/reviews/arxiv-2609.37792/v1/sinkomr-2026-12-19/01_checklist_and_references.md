# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: lab XRD with Rietveld; FESEM-EDS; XPS mapping; HAADF-STEM with EDS; Raman; field-cooled DC magnetization; soft-X-ray XAS and XMCD with sum rules; neutron powder diffraction (NPD) with magnetic refinement. Ad hoc items were written for the four that carry the headline claims: magnetometry and TC extraction, NPD, XMCD/XAS, and the TC–composition comparison itself. None was written for Raman, STEM, EDS or XPS, which support only the structural claims.

### Core cards

C-AVAILABILITY
- P-1 Are the data behind the main results available and is their location stated? (Whole paper; no statement.)
- P-2 Is the analysis described well enough to repeat it? (TC extraction, J, refinement strategy, sum-rule inputs.)

C-UNCERTAINTY
- P-3 Is an uncertainty stated for each headline quantity (TC, J, lattice constants, moments, occupancies)? (Figs. 2b, 5, Tables I and II.)
- P-4 Is uncertainty carried through to the comparison of measured TC with the averaged TC? (Fig. 5c.)
- P-5 Are calibration and measurement conditions described (field, temperature, XAS energy scale, neutron wavelength)? (Figs. 5–7.)

C-CONTROLS
- P-6 Is there a comparison in which the claimed effect should be absent? (The "averaging" and "disorder helps" claims.)
- P-7 Randomization or blinding: not applicable to a materials characterization paper; dropped.
- P-8 For each headline interpretation, is each ordinary alternative tested by a measurement? (Dilution, Fe-content, spin-glass freezing, local canting.)

C-PROCESSING
- P-9 Is every processing step described? (XAS normalization and background, sum-rule integration, Rietveld constraints, TC extraction.)
- P-10 Are unprocessed data available? (Not stated.)
- P-11 Is robustness to processing choices shown? (TC definition; the Nh and σ inputs of the sum rules.)

C-EVIDENCE
- P-12 Is evidence in proportion to each tier-3 claim? (Claims of causation by disorder, microscopic foundation, "predictive" design.)
- P-13 Does more than one independent line support each headline claim?
- P-14 Does each conclusion in the abstract and the conclusions correspond to a result in the body, stated no more strongly?
- P-15 Does any quoted value lie beyond an established limit? (Scattering lengths, moments, Nh.)

C-CONSISTENCY
- P-16 Same samples and values everywhere? (Captions of Figs. 2, 4, 5 vs panels; Mn site fractions XAS vs NPD; abstract vs text.)
- P-17 Can derived numbers be recomputed? (Arithmetic averages, J averages, moments, occupancy sums.)
- P-18 Do figures show what the text says? (Fig. 4b, Fig. 5b.)
- P-19 Are separate measurements separate data? (Panels in Figs. 3, 5, 6, 7 compared; Fig. 5a MnCrFe curve is stated to be reproduced from [16].)

C-STATISTICS
- P-20 Sample size and unit of replication (one sample per composition? repeat syntheses?).
- P-21 Effect sizes with uncertainty, not only a threshold or "closely match".
- P-22 Analysis choices disclosed (choice of the single-B end members, treatment of the Ti end member).
- P-23 Does the scatter fit the measurement? (Deviations in Fig. 5c vs the drawn error bars.)

### Ad hoc items

Magnetometry and the TC comparison:
- P-24 (ad hoc) How is TC defined (onset, inflection, slope extrapolation) and with what uncertainty? Benchmark: the slope-method definition and tabulated TC(x) in Johnstone et al. [14], arXiv:2211.15798 (C-003). Applies to Fig. 5.
- P-25 (ad hoc) Does the paper show that the transitions in the samples without neutron data are long-range ferrimagnetic (ZFC–FC splitting, M(H) loops, AC susceptibility, low-temperature behaviour) and not glassy freezing? Benchmark: [14] used susceptibility, NPD and XMCD together on each composition; [11] reports FC/ZFC irreversibility for its samples (C-002). Unverified judgement beyond that. Applies to Fig. 5a.
- P-26 (ad hoc) Is the averaging rule compared with a simple magnetic-dilution baseline (TC against the fraction of magnetic, mainly Fe, ions)? Benchmark: [14] reports TC falling approximately linearly with non-magnetic Ga content (403 K at 0% to 121 K at 40%) (C-003). Applies to Fig. 5c.

Neutron diffraction:
- P-27 (ad hoc) Are the neutron scattering lengths correct and the wavelength and refined-versus-fixed parameters stated? Benchmark: coherent scattering lengths O 5.803(4), Fe 9.45(2), Co 2.49(2) fm [C-005, Henry et al., after Sears 1992] and Ni 10.3 fm [C-006]. Applies to p.8–9, Table II.
- P-28 (ad hoc) Are refined sublattice moments compared with the expected ionic sum and with the bulk saturation magnetization? (No benchmark source beyond ionic spin-only values; unverified judgement.) Applies to Table II.

XAS/XMCD:
- P-29 (ad hoc) Are the sum-rule inputs (number of holes consistent with the assigned valence, polarization, saturation of the sample in the applied field, spin-correction terms) stated and consistent? Benchmark: Chen et al. 1995 [39], doi:10.1103/PhysRevLett.75.152 (C-007, record checked). The jj-mixing correction is a further point I know from the literature and did not open (unverified judgement). Applies to Table I, Eqs. 2–3.
- P-30 (ad hoc) Is the spectral evidence for each assigned site and valence shown, against appropriate reference spectra? (Mn and Ti spectra are in the SI.) Unverified judgement. Applies to p.7, Fig. 6.

Dropped: P-7 (randomization or blinding) does not apply.

## Part B: Reference triage

Record checks used the Crossref and arXiv APIs on the identifiers (script output: 6 matches; [11] year differs only because the arXiv preprint predates the journal version; one lookup failed with HTTP 429 and was not repeated). References with no DOI or arXiv identifier in the list were marked not checked.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [10] Sharma, Mandal, Marik, Ceram. Int. 50, 48200 (2024) | Source of a number (Mn, Ga, Al end-member TC); basis of Raman comparison | Fig. 1 caption, Fig. 5, p.4–5 | not checked (no identifier given); a search returned the record and abstract only | none seen | high |
| [11] Mandal et al., J. Alloys Compd. 1010, 177993 (2025) | Source of a number (Cr end member) | Fig. 1, Fig. 5, p.4–5 | matches (arXiv:2406.06276; year differs, preprint) | none seen | high |
| [12] Musicó et al., Phys. Rev. Mater. 3, 104416 (2019) | Source of a number (Fe end member, and possibly others) | Fig. 1, Fig. 5 captions | matches (doi:10.1103/PhysRevMaterials.3.104416) | none seen | high |
| [16] N. Sharma et al., Phys. Rev. B 110, 224432 (2024) | Theoretical basis (mean field) and source of the MnCrFe data | p.5–6, p.9 | matches (arXiv:2407.20393) | none seen | high |
| [41] Shen et al., Nat. Commun. 17, 3558 (2026) | One of two supports for a statement about "high-entropy alloys" | p.9 | matches (doi:10.1038/s41467-026-70184-x) | none seen | medium |
| [14] Johnstone et al., J. Am. Chem. Soc. 144, 20590 (2022) | Background, but the closest prior work on tunable TC in a spinel HEO | p.2 | matches (arXiv:2211.15798) | none seen | medium |
| [5] Aamlid et al., JACS 145, 5991 (2023) | Basis of a method (reference multiplet calculations) | p.7 | not checked (no identifier) | — | medium |
| [35]–[37] Wurmehl 2006; Winterlik 2008; Graf 2011 | Basis of a method (CTM4XAS; Mn2+/Mn3+ weights); titles concern Heusler compounds | p.7 | not checked | — | medium |
| [39] Chen et al., PRL 75, 152 (1995) | Basis of a method (sum rules) | p.7 | matches | none seen | medium |
| [9] Sarkar et al., Acta Mater. 226, 117581 (2022) | Source of the entropy formula and of the scattering-length argument | p.1, p.8 | not checked | — | medium |
| [40] Teillet et al., JMMM 123, 93 (1993) | Support for the (400) argument | p.9 | not checked | — | low |
| [2] Mathieu 2004 | Background | p.1 | matches (doi) | none seen | low |

Background references [1], [3]–[4], [6]–[8], [13], [15], [17]–[34], [38]: cited as background or for general statements, low priority. [25] could not be checked because the lookup was rate-limited (HTTP 429). [38] (Seong et al.) is in the list but I found no citation to it in the text.

Incomplete or placeholder citations: none seen. Citation oddities: [38] is not cited in the text; the CTM4XAS software is cited to [35], a paper whose title concerns Heusler compounds.

Relevant work not cited: none that I can name and open beyond what is already in the list. [14] is cited only as an example of magnetic properties, although it reports an approximately linear TC decrease with non-magnetic dilution in a spinel HEO (C-003); this is used in Phase 3.

## Reading list for Phase 4

[10], [11], [12], [16] (high); [41] and [14] (the review brings them in); the sources behind the neutron-scattering-length finding (C-005, C-006). [10] and [12] are not freely reachable here (paywalled, host not reachable); they will be recorded as unverified or abstract-level.
