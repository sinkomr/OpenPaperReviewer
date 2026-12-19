# Phase 1: Checklist and reference triage

## Part A: Checklist

No user concerns (standard review). Core cards from `references/checklists/INDEX.md` are applied in full except the items listed under "Dropped".

Techniques the paper uses: powder XRD with Rietveld refinement and Laue orientation; XPS; single-crystal dc magnetometry (χ(T), M(H), Curie–Weiss analysis); low-temperature heat capacity with lattice subtraction and entropy integration; dielectric capacitance versus field and temperature. Ad hoc items were written for the four techniques that bear on the headline claims: magnetometry, heat capacity, dielectric measurement, and the Rietveld/structure description. XPS, which supports only the Co2+ valence, got none.

### Core items

| Item | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper (no statement) |
| P-2 | Is the analysis described well enough to repeat (Curie–Weiss window, Debye fit, entropy integral, smoothing)? | C-AVAILABILITY 2 | Secs. II.C, III.B, III.C; Fig. 2c, Fig. 3 |
| P-3 | Does each reported quantity carry an uncertainty, and is its origin stated? | C-UNCERTAINTY 1 | θCW, μeff, Debye parameters, ΔS, Δε |
| P-4 | Are uncertainties propagated, including mass or mole normalization, fit window and model assumptions? | C-UNCERTAINTY 2 | μeff, M per Co, Cmag, ΔS |
| P-5 | Is the calibration of each instrument and the sample normalization described? | C-UNCERTAINTY 3 | PPMS-VSM, heat capacity, LCR meter |
| P-6 | Is there a control or comparison in which the effect should be absent? | C-CONTROLS 1 | magnetodielectric response (Fig. 4, S2); phonon reference for Cmag |
| P-7 | Is each ordinary alternative to each headline interpretation tested by a measurement? | C-CONTROLS 3 | short-range correlations vs order; frustration; magnetodielectric origin |
| P-8 | Is each step from raw data to plotted result described (Debye subtraction, smoothing, derivative, normalization)? | C-PROCESSING 1 | Figs. 2b, 3, 4, S2 |
| P-9 | Are unprocessed data shown or available for the key results? | C-PROCESSING 2 | Fig. 3, Fig. 4 |
| P-10 | Do the features claimed survive reasonable changes in processing (fit window, smoothing, lattice model)? | C-PROCESSING 3 | θCW, ΔS, Δε kinks |
| P-11 | Does more than one independent line of evidence support each headline claim? | C-EVIDENCE 2 | SRO, frustration, magnetodielectric coupling |
| P-12 | Does each conclusion in the abstract and Sec. III.E match a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; Sec. III.E |
| P-13 | Does any quoted value lie beyond an established limit, and is it accounted for? | C-EVIDENCE 4 | μeff, M(9 T), entropy relative to R ln 2 |
| P-14 | Are the same samples, values and units used everywhere (text, captions, abstract, supplement)? | C-CONSISTENCY 1 | 4 K vs maxima; 2.2 K; −21.2(14) vs −21.22(14); space group; Fig. S3 |
| P-15 | Can the derived numbers be recomputed from the reported inputs? | C-CONSISTENCY 2 | 84 % of R ln 2; N1 + N2; cell volume vs Table S1 |
| P-16 | Does each figure show what the text says, with labelled axes and units? | C-CONSISTENCY 3 | Figs. 2–4, S2 |
| P-17 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Fig. 2d–f, Fig. 3b–d, Fig. S2 |
| P-18 | Is the number of independent samples stated, and is the unit of replication named? | C-STATISTICS 1 | all measurements |
| P-19 | Are effect sizes given with uncertainty, not only a qualitative statement? | C-STATISTICS 2 | Δε, entropy reduction under field |
| P-20 | Are analysis choices (what is shown, fit ranges, smoothing windows) disclosed? | C-STATISTICS 3 | Figs. 2–4, S2 |
| P-21 | Is the scatter in the data what the measurement should give? | C-STATISTICS 4 | Fig. 2b, Fig. S2 |

### Ad hoc items

| Item | Question | Source | Benchmark | Applies to |
|---|---|---|---|---|
| P-22 | For effective-S = 1/2 Co2+ with spin–orbit coupling, is the Curie–Weiss fit window one where only the ground doublet is populated, is the sensitivity of θCW and μeff to the window shown, and is the sign and size of θCW interpreted as an exchange scale only with that caveat? | ad hoc | [32] (opened: its Curie–Weiss analysis notes dependence on the fit range and a large orbital contribution); otherwise unverified judgement | Sec. III.B; Fig. 2c; claim of frustration |
| P-23 | Is the absence of long-range order established by a probe that covers the anomaly: data below the heat-capacity maximum, or a diffraction or muon probe? | ad hoc | [29] (opened: short-range order established by neutron powder diffraction with correlation lengths) | Sec. III.C, III.E |
| P-24 | For the entropy, is the lattice term fixed independently (isostructural nonmagnetic reference or low-T fit), is the entropy below the lowest temperature extrapolated or bounded, and is the total compared with R ln 2 with the uncertainty? | ad hoc | [30] (opened: lattice from an isostructural nonmagnetic reference crystal; entropy compared with the expected total) | Fig. 3d; Sec. III.C |
| P-25 | For a small magnetodielectric effect: are dielectric loss, frequency dependence, a contact/magnetoresistance check and scaling with M or M² shown? | ad hoc | unverified judgement (no source opened) | Fig. 4; Sec. III.D |
| P-26 | For the Rietveld refinement: are agreement factors given, and are the refined coordinates consistent with the stated space group and with chemically sensible coordination? | ad hoc | unverified judgement (no source opened) | Fig. 1d; Table S1 |

### Dropped

- C-CONTROLS 2 (randomization and blinding): not applicable to these measurements.
- C-EVIDENCE 1 (tier-3 claims): the registry has no tier-3 claim.

## Part B: Reference triage

The paper lists 32 references. It gives no DOIs. Records of the ten that could be looked up by identifier (Crossref or the arXiv API, with `verify_citations.py`) all match first author, year and, where the paper gives one, the title. The remaining references are background and have no identifier in the paper; they are listed as not checked.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [22] Avdeev et al., Inorg. Chem. 58, 16823 (2019) | basis of the structure model refined here; source for the polymorphs | Sec. II.A, III.A | matches (doi:10.1021/acs.inorgchem.9b03014) | none found | high |
| [29] Nair et al., PRB 97, 134409 (2018) | comparison: "similar short-range-correlated magnetic ground state" | Sec. III.E | matches (doi:10.1103/PhysRevB.97.134409) | none found | medium |
| [32] Murasaki et al., arXiv:2108.00715 | comparison: ferromagnetic dimers, broad maxima above TN | Sec. III.E | matches (arXiv record) | none found | medium |
| [30] Yao and Li, PRB 101, 085120 (2020) | comparison: field-suppressed entropy in Na2Co2TeO6 | Sec. III.E | matches (doi:10.1103/PhysRevB.101.085120) | none found | medium |
| [31] Xu et al., PRB 108, 174432 (2023) | comparison: K2Co2TeO6 | Sec. III.E | matches (doi:10.1103/PhysRevB.108.174432) | none found | medium |
| [27] Saha et al., PRB 107, 155105 (2023) | precedent: magnetodielectric effect without long-range order | Sec. III.D | matches (doi:10.1103/PhysRevB.107.155105) | none found | medium |
| [28] Xu et al., Adv. Electron. Mater. 11, 2400308 (2025) | precedent: same | Sec. III.D | matches (doi:10.1002/aelm.202400308; record gives 2024 online) | none found | medium |
| [26] Gond et al., ACS Appl. Mater. Interfaces 14, 40761 (2022) | consistency of XPS | Sec. III.A | matches (doi:10.1021/acsami.2c06944) | none found | low |

Background, low priority: [1]–[11] (frustration and rare-earth background), [12]–[18] (Co2+ magnets), [19]–[20] (dimerized Co2+; not checked), [21] (matches, arXiv:2601.19882), [23] (Supplemental Material), [24] (FullProf; matches, doi:10.1016/0921-4526(93)90108-I), [25] (VESTA; not checked). Not checked for lack of an identifier: [1]–[20] and [25]. None has a record that fails to match, or a notice.

**Reading list for Phase 4.** [22] (high), [29], [32], [30], [27], [28] and [31] (each the only outside support the paper gives for a sentence in Sec. III.D or III.E that supports a headline claim).

**Incomplete or placeholder citations.** The main text cites "Fig. S3" (p. 6), which does not exist; the supplementary figure with the additional dielectric data is Fig. S2. Refs. [27] and [28] are cited in the text for the systems "Na5Co15.5Te6O36" and "K2Co2(SO4)3", while the records' titles do not name those formulas in full (the record for [28] is titled "Anomalous Magnetoelectric Coupling in the Paramagnetic State of a Chiral and Polar Magnet"); the compounds match the abstracts.

**Relevant work not cited.** No specific source that a reader would expect could be named from sources opened in this run.
