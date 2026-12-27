# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: MBE growth with RHEED; SQUID magnetometry; Hall and planar-Hall magnetotransport with an anisotropy fit; pulsed-current SOT switching read through the Hall resistance; macrospin LLG simulation; a pulsed-current logic demonstration. Ad hoc items were written for the Hall-resistance switching readout, the macrospin model and the logic demonstration. None was written for MBE/RHEED or SQUID: the claims that depend on them are tier 1 and their evidence is shown. The anisotropy fit is covered by core items P-3, P-9 and P-23.

No core item was dropped. P-7 (protection against expectation) and P-20 (sample size) apply in a thin form to a device-physics paper; they are answered in Phase 5 as "departs" or "not applicable" as the evidence allows.

Items are questions for Phases 3 and 5. A paper that does not address one has not thereby failed.

### Core items

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to repeat (fits, current-density conversion, simulation)? | C-AVAILABILITY 2 | S3, Sec. "Simulation", p. 7 |
| P-3 | Does each reported quantity carry an uncertainty, and how was it obtained? | C-UNCERTAINTY 1 | HKU, HK4, Hy, switching currents, Rxy levels |
| P-4 | Are uncertainties carried into derived quantities (current density, thresholds, Hy)? | C-UNCERTAINTY 2 | p. 7, S6 |
| P-5 | Is the calibration of each quantitative measurement described (fields, currents, geometry)? | C-UNCERTAINTY 3 | pp. 3-7 |
| P-6 | Is there a comparison in which the effect should be absent (no Fe layer, no Pt, Fe along a symmetry axis)? | C-CONTROLS 1 | Figs. 2, S4 |
| P-7 | Were expectation-protecting steps used (randomised order, blind analysis)? | C-CONTROLS 2 | Figs. 2, 5, 6 |
| P-8 | Is each ordinary alternative to the asymmetry mechanism tested by a measurement? | C-CONTROLS 3 | pp. 6, 8, 14, S5 |
| P-9 | Is each step from raw to plotted data described (PHE fit, φM extraction, Rxy offsets)? | C-PROCESSING 1 | Figs. 1d, S3, 2 |
| P-10 | Is raw data shown next to processed data for headline results? | C-PROCESSING 2 | Fig. 2, S6 |
| P-11 | Do the features survive reasonable processing choices (loop-threshold criteria, offsets)? | C-PROCESSING 3 | Figs. 2, S6 |
| P-12 | Is the evidence for the tier-2/3 claims stronger than for routine ones? | C-EVIDENCE 1 | mechanism, logic |
| P-13 | Does more than one independent line of evidence support each headline claim? | C-EVIDENCE 2 | origin of asymmetry |
| P-14 | Does each conclusion match a result stated no more strongly? | C-EVIDENCE 3 | Abstract, Conclusions |
| P-15 | Does any value lie beyond an established limit or far beyond the best reported values? | C-EVIDENCE 4 | Jc comparison, p. 7 |
| P-16 | Are the same samples and values given identically everywhere? | C-CONSISTENCY 1 | whole paper |
| P-17 | Can quoted numbers be recomputed from stated inputs? | C-CONSISTENCY 2 | J values, ratios |
| P-18 | Does each figure show what the text says? | C-CONSISTENCY 3 | Figs. 1d, 2, 4, S4, S6 |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 2b,c, 5, 6, S6, S7 |
| P-20 | Is the number of independent samples stated for each result? | C-STATISTICS 1 | all |
| P-21 | Are conclusions based on effect sizes with uncertainty? | C-STATISTICS 2 | thresholds, Hy |
| P-22 | Are analysis choices (which loops shown, threshold criteria) disclosed? | C-STATISTICS 3 | Figs. 2, S4, S6 |
| P-23 | Does the scatter fit the measurement (fit residuals, noise on Rxy)? | C-STATISTICS 4 | Figs. 1d, 2, S3 |

### Ad hoc items

| Id | Question | Source | Applies to | Benchmark |
|---|---|---|---|---|
| P-24 | Is the Hall-resistance change separated into the AHE of the perpendicular layer, the planar Hall effect of the in-plane layer and thermoelectric terms, and is the switched fraction of the full AHE stated? | ad hoc (Hall-resistance readout) | Figs. 1c,d, 2, 5, 6 | Garello et al. 2013 (C-007); Avci et al. 2014 (C-008) |
| P-25 | Is the current density defined (geometry, which layers carry current) so that values compare with other work? | ad hoc (Hall-resistance readout) | p. 7 | Liu et al. PRL 109, 096602 (C-010, record only: unverified judgement) |
| P-26 | Do the model's anisotropy field, applied fields and current-density scale correspond to the measured ones, and does the predicted threshold scale with in-plane field as in the standard macrospin result? | ad hoc (macrospin model) | Figs. 3, 4 | Lee et al. 2013 (C-006) |
| P-27 | Is the field-like to damping-like ratio λ measured for this stack, given that the modelled asymmetry depends on it? | ad hoc (macrospin model) | Fig. 4f | Garello et al. 2013 (C-007) |
| P-28 | Are the logic inputs applied as separate physical inputs, are all input combinations repeated, and is the margin between input currents and thresholds shown? | ad hoc (logic demonstration) | Figs. 5, 6 | Liu et al. 2024 (C-001) |
| P-29 | Are the figures of merit for logic (pulse energy, speed, endurance, cascadability) reported? | ad hoc (logic demonstration) | pp. 11-15 | Liu et al. 2024 (C-001) |

## Part B: Reference triage

Record checks were made by a bibliographic search of the Crossref registry for every reference with a title; a hit counts as "matches" when the title, first author and year agree. No Crossref record carries an update, correction or retraction relation (a "has-part" relation on [20] and [35] is a link to supplementary data, not a notice). This does not rule out a notice that Crossref does not carry.

### Priority references

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [39] Liu et al., Nat. Commun. 15, 2978 (2024) | basis of the method and comparison: closest prior work on asymmetric switching and single-device Boolean logic | p. 3, intro; claims F-03, F-04, E-06 | matches (doi:10.1038/s41467-024-47375-5) | none found | medium (read anyway: bears on novelty) |
| [42] Qin et al., Appl. Phys. Lett. 124, 202406 (2024) | source of a number: Jc of the GaAs/MCA/Pt structure; basis of the PMA origin | p. 5, 7; claims A-02, F-01 | matches (doi:10.1063/5.0200132) | none found | medium (read anyway: sole support for the Jc comparison) |
| [38] Fan et al., Phys. Rev. Applied 11, 034018 (2019) | one of several supports: asymmetric SOT switching with a noncollinear in-plane field | p. 3; claim F-02 | matches; title as cited (doi:10.1103/physrevapplied.11.034018) | none found | medium |
| [37] Han et al., Phys. Rev. B 111, 214408 (2025) | one of several supports; authors' earlier work on the even-symmetric Hall signal in the same stack type | pp. 3, 4; claim F-02 | matches (doi:10.1103/physrevb.111.214408) | none found | medium |
| [43] Bayreuther et al., Phys. Rev. B 86, 054418 (2012) | source of the origin of the uniaxial anisotropy | p. 5; claim A-05 | matches (doi:10.1103/physrevb.86.054418) | none found | medium |
| [40] Huang et al., Adv. Funct. Mater. 34, 2308219 (2024) | one of several supports for logic from asymmetric switching | p. 3; claim F-03 | matches (doi:10.1002/adfm.202308219) | none found | medium |
| [41] Yu et al., Chin. Phys. Lett. 36, 067502 (2019) | one of two supports for the origin of PMA in MCA | p. 4; claim A-02 | matches (doi:10.1088/0256-307x/36/6/067502) | none found | low (background; PMA evidence is in [42] and Fig. 1) |
| [44] Shu et al., Phys. Rev. Applied 17, 024031 (2022) | theoretical basis: Hx breaks the Mxz mirror symmetry | p. 6; claim C-02 | matches (doi:10.1103/physrevapplied.17.024031) | none found | low (standard symmetry argument, checked by derivation in C-02) |
| [30] Liu et al., Phys. Rev. Lett. 109, 096602 (2012) | basis of the SOT mechanism | p. 3 | matches (doi:10.1103/physrevlett.109.096602) | none found | low (background) |

### Background references (low priority)

[1]-[29], [31]-[36], [45], [46]: background for the introduction and discussion, or alternatives that the paper names without relying on. Record check: all match, except as follows. [9] Tu et al. is listed as "Adv. Funct. Mater. 36, e19753 (2026)"; the record has first author, title and journal as cited, with an online date of 2025 and article number 202519753. [10] (Kang, Zhang, Zhao, NANOARCH 2019, "pp. 1") has no title and cannot be matched; Crossref returns only the proceedings front matter. [4], [14], [43] matched with a lower text similarity because of punctuation; first author, year and title agree on inspection. No other mismatches, and no notices.

### Incomplete or placeholder citations

- [10] has no title or page range.
- The text cites "Fig. S2c" and "Fig. 3(d)" in S3 (p. 21-22), which do not exist. These are figure references, not citations.

### Relevant work the paper does not cite

- Garello et al., Nat. Nanotechnol. 8, 587 (2013) (C-007): the standard method for separating AHE, planar Hall and field-like/damping-like contributions in a Hall-cross readout. A reader would expect it because the paper's Hall signal contains a planar-Hall part from the in-plane layer (Fig. 1c,d) and because the model depends on the field-like to damping-like ratio.
- Avci et al., Phys. Rev. B 90, 224427 (2014) (C-008): thermoelectric contributions to the transverse voltage in SOT measurements. A reader would expect it in the argument that heating does not explain the asymmetry (S5).
- Lee et al., Appl. Phys. Lett. 102, 112410 (2013) (C-006): the threshold-current scaling with an in-plane field along the current, used as a supporting benchmark for the macrospin comparison (its abstract does not treat a transverse field).
