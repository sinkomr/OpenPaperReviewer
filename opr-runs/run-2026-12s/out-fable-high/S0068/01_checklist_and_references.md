# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: sputter growth of thin films with stylus profilometry, XRD, SEM and EDX; dc four-probe sheet resistance against temperature and field down to 0.3–0.4 K; crossing-point analysis of magnetoresistance isotherms; finite-size scaling in temperature groups and an activated-scaling fit of zν; two-coil mutual inductance (imported from Ref. 32).

Ad hoc items were written for the three techniques the headline rests on: (i) the quantum-Griffiths scaling analysis of a field-tuned transition; (ii) low-temperature dc transport on high-resistance films; (iii) transport in granular films. No ad hoc items were written for growth, XRD, SEM, EDX or the two-coil technique: no headline claim rests on data from them in this paper, and the core cards cover what is needed.

Citation ids (C-001, …) are those of the citations table.

### Core cards

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability statement, p. 14 |
| P-2 | Is the analysis described well enough to write it again (temperature groups, Bc, Rc, T0, fit ranges)? | C-AVAILABILITY 2 | Scaling analysis, pp. 8–9; Figs. 3, 4 |
| P-3 | Does each reported quantity (crossing fields, zν, Bc*, Bc**, thickness, coherence length, grain size) carry an uncertainty? | C-UNCERTAINTY 1 | Figs. 3, 4; abstract; p. 13 |
| P-4 | Are uncertainties carried into derived quantities (zν from the collapse, Bc* from the fit)? | C-UNCERTAINTY 2 | Figs. 3(b,c), 4(d,h) |
| P-5 | Is the calibration of each instrument described: thermometry in field, field values at the mT level, thickness? | C-UNCERTAINTY 3 | Methods, pp. 13–14; Fig. 4(e–h) |
| P-6 | Is there a comparison in which the effect should be absent, and is it absent there (thicker films in field; a film with a sharp transition)? | C-CONTROLS 1 | Discussion, p. 11 |
| P-7 | Is each ordinary alternative to the headline interpretation tested by a measurement, not only argued? | C-CONTROLS 3 | Results and discussion, pp. 7–13 |
| P-8 | Is each step between raw data and plotted result described (crossing-point extraction, grouping, rescaling, fitting)? | C-PROCESSING 1 | pp. 8–9 |
| P-9 | Are the unprocessed inputs to the headline numbers shown (scaling collapses, ln T against ln t)? | C-PROCESSING 2 | Figs. S2, S3 (cited p. 8) |
| P-10 | Do the features survive reasonable changes of processing (grouping of isotherms, free exponent, fit range)? | C-PROCESSING 3 | Figs. 3(b,c), 4(d,h) |
| P-11 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Whole paper |
| P-12 | Does each conclusion in the abstract and summary correspond to a result in the body, stated no more strongly? | C-EVIDENCE 3 | Abstract; summary p. 13 |
| P-13 | Does any quoted or plotted value lie beyond an established limit or far from what other stated values imply? | C-EVIDENCE 4 | Critical fields against the stated coherence length |
| P-14 | Are the same samples and values given everywhere, with data for each sample named? | C-CONSISTENCY 1 | Figs. 1, 2, 4; abstract; text |
| P-15 | Can the numbers the paper quotes be recomputed from what it gives? | C-CONSISTENCY 2 | "~3 %", νψ = 0.6, fits |
| P-16 | Does each figure show what the text says, with axes and labels that allow a check? | C-CONSISTENCY 3 | Figs. 1–5 |
| P-17 | Where panels are presented as separate measurements, do they show different data, and where they are the same film, the same zero-field curve? | C-CONSISTENCY 4 | Fig. 1 against Figs. 2 and 4; Fig. 2(a) against 2(c) |
| P-18 | Is the number of independent films behind each result stated? | C-STATISTICS 1 | Methods; Figs. 2–4 |
| P-19 | Are the analysis choices disclosed (which isotherms form a group, which crossings are used, which orientation is shown for which film)? | C-STATISTICS 3 | pp. 8–10 |
| P-20 | Is the scatter of the plotted points in keeping with the measurement, and are calculated curves marked as such? | C-STATISTICS 4 | Figs. 3(a), 4(c), 4(g) |

Dropped core items, with the reason:
- C-CONTROLS 2 (randomization and blinding): there is no allocation of subjects or scoring by an observer; the analysis choices it would cover are asked under P-19.
- C-EVIDENCE 1 (tier-3 evidence): the registry has no tier-3 claim.
- C-STATISTICS 2 (effect sizes, not thresholds): the paper uses no significance test; uncertainties are asked under P-3 and P-4.

### Ad hoc items

| Item | Question | Source and benchmark | Where it applies |
|---|---|---|---|
| P-21 | Does the zero-field state reach zero resistance, so that the field-tuned transition starts from a superconductor? | ad hoc; benchmark [C-001], which reports zero resistance at 5.73 K before analysing the field-tuned transition | Figs. 1, 2(c), 4(a), 4(e) |
| P-22 | Are the effective exponents given with uncertainties, are the scaling collapses shown, and is the divergence followed to temperatures well below the turn of the boundary? | ad hoc; benchmark [C-001] (zν = 3.42 ± 0.25 from 500–700 mK; data to 60 mK) | Figs. 3(b,c), 4(d,h); Figs. S2, S3 |
| P-23 | Is the fitted critical field consistent with where the measured boundary ends, and is νψ = 0.6 tested or only imposed? | ad hoc; benchmark [C-003] (the boundary ends at Bc*), [C-004] (νψ = 0.60(6)) | Figs. 3, 4 |
| P-24 | Is the anomalous boundary compared quantitatively with a model that predicts it? | ad hoc; benchmark [C-001] (boundary reproduced by fluctuation theory) | Figs. 3(a), 4(c), 4(g); Fig. 5(b) |
| P-25 | Are the excitation current, sample dimensions, filtering and thermometry stated, and is the response shown to be ohmic at the lowest temperatures? | ad hoc; benchmark [C-005] (low-temperature saturation removed by filtering), [C-007] (electron-phonon cooling power) | Methods p. 14; Figs. 2–4 below 1 K |
| P-26 | Is the re-entrant resistance of a granular film excluded as the origin of the sign change of dR/dT that defines the low-temperature boundary? | ad hoc; benchmark [C-002] (multiple re-entrances in R(T) and R(B) explained by granularity) | Figs. 2(c), 4(a), 4(e) |
| P-27 | How were fields of 1–14 mT set and measured in a 9 T superconducting magnet? | ad hoc; unverified judgement (no benchmark source was opened: that such magnets retain trapped flux of this order after a field excursion is recalled, not checked) | Fig. 4(e–h) |
| P-28 | Were the quantities the mechanism rests on (superfluid stiffness, spin-orbit scattering) measured on the films that show the effect? | ad hoc; benchmark [C-006] (Js reported for 55 nm and 23 nm films only) | Discussion pp. 11–13 |

## Part B: Reference triage

Record check: the paper prints no DOIs. Identifiers were found by title search (OpenAlex) or built from the journal's pattern, and 45 of the 49 references were then looked up with `verify_citations.py` (Crossref; arXiv for Ref. 27). 44 match in first author, year and title; Ref. 27 was looked up by its arXiv identifier, whose year (2023) differs from the journal's (2024), which is not a mismatch of the record. No correction, expression of concern or retraction was reported on any record. Refs. 2 and 37 (books) and 36 and 39 (no identifier found) were not checked.

| Ref. | Role in the paper | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 32 Poojary et al., J. Alloys Compd. 1058, 186937 (2026) | Sole source for the superfluid stiffness, the coherence length, the granular morphology and the film series; basis of the mechanism | pp. 3, 5, 12, 14 | matches | none | high |
| 28 Liu et al., Nat. Commun. 10, 3633 (2019) | One of two precedents for an anomalous boundary; the template of the analysis; basis of the comparison with spin-orbit systems | pp. 2, 11 | matches | none | high |
| 29 Wang et al., Sci. Adv. 10 (2024) | Second precedent for an anomalous boundary | pp. 2, 11 | matches (article number is eadp1402; printed as "1402") | none | high |
| 46 Kovács and Iglói, Phys. Rev. B 82, 054437 (2010) | Source of ν = 1.2 and ψ = 0.5 (νψ = 0.6) | p. 9 | matches | none | high |
| 27 Wang et al., Rep. Prog. Phys. 87, 014502 (2024) | Divergent exponent as the hallmark of QGS; role of slow puddle fluctuations | p. 2 | matches (arXiv:2312.07354) | none | medium |
| 17 Xing et al., Science 350, 542 (2015) | First of the QGS reports; conventional boundary | p. 2 | matches | none | medium |
| 45 Del Maestro et al., Phys. Rev. Lett. 101, 035701 (2008) | Infinite-randomness fixed point, cited with Ref. 46 for the exponents | p. 9 | matches | none | medium |
| 44 Goldman, Int. J. Mod. Phys. B 24, 4081 (2010) | Scaling form, Eq. (1) | p. 8 | matches | none | medium |
| 41 Yadav et al., Sci. Rep. 13, 22701 (2023) | Re-entrance reported in granular TiN | p. 6 | matches | none | medium |
| 43 Postolova et al., Sci. Rep. 7, 1718 (2017) | Re-entrance reported in disordered TiN | p. 6 | matches | none | medium |
| 42 Parab et al., Supercond. Sci. Technol. 30, 055005 (2017) | Re-entrance reported in Nb–Cu films | p. 6 | matches (journal printed as "Sci. Technol.") | none | medium |
| 39 Raychaudhuri and Dutta, J. Phys.: Condens. Matter 34, 083001 (2022) | Phase fluctuations when Js is comparable to the gap | pp. 5, 12 | not checked | not checked | medium |
| 47, 48 (granular Al) | Enhanced fluctuations in granular films | p. 12 | match | none | medium |
| 18–23 (other QGS reports) | Conventional boundary; QGS in 3D-like systems | p. 2 | match | none | medium |
| 37, 38, 40 | Josephson and charging energies of a granular array | p. 5 | 38, 40 match; 37 not checked (book) | none | low |

Background, low priority: 1–16, 24–26, 30, 31, 33–36, 49. Records match for all that were looked up; 2 and 36 were not checked. None carries a notice.

Incomplete or placeholder citations:
- "as theoretically described by Larkin et al." (p. 11) has no entry in the reference list.
- "a classical A15 superconductor with intermediate spin-orbit coupling" (p. 3) and "the SOI in Nb2.5Sn is expected to be moderate" (p. 11) cite nothing.
- Ref. 29 is printed "Sci. Adv. 10(48), 1402 (2024)"; the record is Science Advances 10, eadp1402.
- Ref. 42 is printed "Sci. Technol. 30, 055005 (2017)"; the record is Superconductor Science and Technology.
- Refs. 17–21 are cited (p. 2) for a critical field "eventually diverging as T tends to zero"; see claim E-08.

Relevant work the paper does not cite:
- I. Tamir et al., "Sensitivity of the superconducting state in thin films", Sci. Adv. 5, eaau3826 (2019) [C-005]. It shows that a temperature-independent resistance at low temperature in thin superconducting films can be produced by unfiltered external radiation and by heating. A reader would expect it because the low-temperature branch of the boundary here is defined by resistance that stops falling below about 1 K, and the paper states neither filtering nor excitation current. The paper's own Ref. 27 discusses this work.
