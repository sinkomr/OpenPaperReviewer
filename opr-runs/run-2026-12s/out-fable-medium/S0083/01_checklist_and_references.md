# Phase 1: Checklist and reference triage

## Part A: Checklist

Sources: the seven core cards (ids as in `references/checklists/INDEX.md`), no user concerns (standard review), and ad hoc items for the techniques the headline rests on.

Techniques used by the paper: (i) on-chip photoconductive (LT-GaAs) sampling of zero-bias photocurrent transients; (ii) scanning the pump across a metal-semiconductor edge; (iii) bias-dependent transients with a two-component fit; (iv) FFT of a transient to obtain a bandwidth; (v) two-colour transient reflectance; (vi) contact engineering by thermal evaporation; (vii) AFM and optical microscopy for thickness. Ad hoc items were written for (i) to (vi). None was written for (vii), which carries no headline claim.

Dropped core-card items: C-CONTROLS item 2 (randomisation and blinding) and C-STATISTICS item 2 (effect sizes against significance thresholds). The paper makes no group comparison and applies no significance test, so neither can be applied as written.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | Data availability statement |
| P-2 | Is the analysis code available, or described well enough to write again? | C-AVAILABILITY 2 | Deconvolution, FFT, two-component fits, bi-exponential fits |
| P-3 | Does each reported quantity carry an uncertainty, with its origin stated? | C-UNCERTAINTY 1 | 48.5 ps, 14.2 ps, 4.4 GHz, 7.5 GHz, 44.6 ps, Fig. 4c |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | Bandwidths from transients; lifetime comparison in Fig. 4c |
| P-5 | Is the calibration of each instrument described? | C-UNCERTAINTY 3 | Sampling circuit response; delay zero; spot position and size; current scale |
| P-6 | Is there a comparison in which the claimed effect should be absent, and is it absent there? | C-CONTROLS 1 | Schottky device; pump on bare metal; pump away from the contact |
| P-7 | Is every ordinary alternative to each headline interpretation tested by a measurement? | C-CONTROLS 3 | Super-diffusion; phonon bottleneck |
| P-8 | Is each processing step described well enough to repeat? | C-PROCESSING 1 | Normalisation, background subtraction, deconvolution, FFT, fits |
| P-9 | Are unprocessed data shown or available for the headline results? | C-PROCESSING 2 | Fig. 1b, 1c; Fig. 4a, 4c |
| P-10 | Do the features a claim rests on survive reasonable changes to the processing? | C-PROCESSING 3 | Two-component decomposition; choice of bi-exponential component |
| P-11 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Super-diffusion; phonon bottleneck as rate limit |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | All headline claims |
| P-13 | Does each conclusion in the abstract and Discussion match a result in the body, no more strongly? | C-EVIDENCE 3 | Abstract, Discussion |
| P-14 | Does any value lie beyond an established limit or far beyond the best reported values, with an account of it? | C-EVIDENCE 4 | Lifetimes, bandwidths, implied diffusion lengths |
| P-15 | Are the same samples, values and units given everywhere? | C-CONSISTENCY 1 | MoS2/Au lifetimes; sample lists; scan range |
| P-16 | Can the derived numbers be recomputed from the values given? | C-CONSISTENCY 2 | Bandwidths from lifetimes; cold-carrier diffusion time |
| P-17 | Does each figure show what the text and caption say it shows? | C-CONSISTENCY 3 | Fig. 3e; Fig. 4 panel references; Fig. 2b |
| P-18 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 1b against 2b and 2c; Fig. 3a to 3d |
| P-19 | Is the number of independent samples stated for each result? | C-STATISTICS 1 | Devices per material; flakes per thickness |
| P-20 | Are the choices that affect the result (data shown as representative, exclusions) disclosed? | C-STATISTICS 3 | Choice of devices and traces shown |
| P-21 | Is the scatter in the data what the stated measurement should give? | C-STATISTICS 4 | Fig. 2c inset; Fig. 3e, 3f; Fig. 4c |
| P-22 | Is the time resolution of the sampling circuit shown by a measured instrument response, and is the device's own RC time estimated? | ad hoc, technique (i). Benchmark: C-001, which reports that device resistance and capacitance were considered when assigning the response time | p. 4; Fig. 1b |
| P-23 | Is the response time shown to be set by transport and not by the lifetime of the photoexcited carriers, for example by fluence or temperature dependence? | ad hoc, technique (i). Benchmark: C-001 | pp. 4, 6 |
| P-24 | Is the pump spot size stated, so that a position scan can be separated from the beam profile? | ad hoc, technique (ii). Unverified judgement: no benchmark source was opened | Fig. 2c, 2d |
| P-25 | Is a thermoelectric origin separated from a built-in-field origin by a test whose outcome differs between them, such as gate dependence or photon energy below the gap? | ad hoc, technique (ii). Unverified judgement: the paper's own refs. [9], [10] are the usual benchmarks and were not opened | pp. 5, 6 |
| P-26 | Are the fit function, its parameters and their uncertainties given, and are residuals small against the differences being claimed? | ad hoc, technique (iii). Unverified judgement | Fig. 3 |
| P-27 | Is the bandwidth criterion stated, and is the frequency resolution of the record enough to place the roll-off? | ad hoc, technique (iv). Unverified judgement | Fig. 1c |
| P-28 | Is the pump-probe signal assigned to a specific population (carriers, excitons, lattice temperature) on evidence such as probe-wavelength or fluence dependence? | ad hoc, technique (v). Benchmark: C-006, which assigns sub-picosecond signals in few-layer MoS2 to carrier cooling using fluence and temperature dependence | p. 9; Fig. 4a |
| P-29 | Are the two experiments compared under matching excitation (photon energy, fluence, the same flake)? | ad hoc, technique (v). Unverified judgement | Fig. 4c; Methods |
| P-30 | Is the contact type shown by current-voltage curves, ideally against temperature? | ad hoc, technique (vi). Benchmark: C-003, which states that typical metal-semiconductor interfaces show chemical disorder and Fermi-level pinning | p. 4; Fig. 2 |

## Part B: Reference triage

Record check: `verify_citations.py` was run once on the 27 references for which a DOI was found through a Crossref bibliographic search; all 27 records exist. Fields that differ are listed below. Three references could not be found at all. No correction, expression of concern or retraction was reported on any record found.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [14] Block et al., "Observation of giant hot-carrier superdiffusion in semiconductors", Nature Nanotechnology 16, 631-636 (2021) | Main outside support for the super-diffusion mechanism; theoretical basis | pp. 2, 4, 6, 9, Discussion (eight places) | not found. Crossref title and bibliographic searches return no such title; OpenAlex lists no article at Nature Nanotechnology volume 16, first page 631. A record by the same first author in the same journal, volume and year exists with a different title, pages and subject: C-007 | none found | high |
| [21] Sung et al., "Long-range hot-carrier transport in two-dimensional semiconductor heterostructures", Nature Materials 19, 171-176 (2020) | Support for the enhanced hot-carrier diffusion coefficient | pp. 3, 6, 9, Discussion | not found. No such title in Crossref; OpenAlex lists no article at Nature Materials volume 19, first page 171. A record with the same first author, year and page range exists in another journal with a different title and material: C-008 | none found | high |
| [28] Wang, Q. et al., "Ultrafast hot-carrier cooling in single-layer MoSe2 and WSe2", ACS Photonics 5, 3105-3112 (2018) | Sole support for faster hot-carrier cooling in MoSe2 | p. 9 | not found. No such title in Crossref; OpenAlex lists no article at ACS Photonics volume 5, first page 3105 | none found | high |
| [7] Wang, H. et al., Nature Communications 6, 8831 (2015) | Cited for microsecond to millisecond response of TMDC photodetectors; also in the Discussion | pp. 2, Discussion | matches | none | high (prior time-domain measurement of a closely related device type, on monolayer MoS2; bears on novelty and on the mechanism) |
| [5] Kaasbjerg et al., Phys. Rev. B 85, 115317 (2012) | Source of the mobility range; source of the phonon gap in MoS2 and MoSe2; transit scaling | pp. 2, 4, 6, 9, Discussion | matches | none | high (supplies key numbers) |
| [23] Klemens, Phys. Rev. 148, 845 (1966) | Theoretical basis of the phonon-decay argument | p. 9, Discussion | matches (single author; cited as "et al.") | none | high |
| [6] Li et al., Phys. Rev. B 87, 115418 (2013) | Second source for mobility and phonon gap | pp. 2, 9, Discussion | matches | none | medium |
| [20] Liu et al., Nature 557, 696 (2018) | Cited with the contact approach | p. 3 | matches | none | medium (bears on the contact claim) |
| [15] Massicotte et al., Nature Nanotechnology 11, 42 (2016) | Cited for the limits of optical techniques | p. 2 | matches | none | medium (prior time-resolved photocurrent work) |
| [12] Hong et al., Light Sci. Appl. 12, 280 (2023) | Support for the Ohmic contacts | pp. 2, 4, Discussion | matches | none | medium |
| [16] Allain et al., Nature Materials 14, 1195 (2015) | Support for the Ohmic contacts and for the Schottky argument | pp. 3, 4, 6 | matches | none | medium |
| [18] Smith et al., IEEE J. Quantum Electron. 24, 255 (1988) | Basis of the sampling method and its resolution | pp. 3, 4 | matches | none | medium |
| [24] Ridley, Semicond. Sci. Technol. 4, 1142 (1989) | Hot-phonon effect | p. 9, Discussion | mismatch: title as cited "The hot-phonon effect in low-dimensional semiconductors"; as found "Hot phonons in high-field transport" | none | medium |
| [25] Nie et al., ACS Nano 8, 10931 (2014) | Initial electron-phonon thermalisation | p. 9 | mismatch: title as cited "Ultrafast carrier relaxation by intra- and intervalley electron-phonon scattering in monolayer MoS2"; as found "Ultrafast Carrier Thermalization and Cooling Dynamics in Few-Layer MoS2" (C-006) | none | medium |
| [27] Lugli et al., Phys. Rev. B 39, 7852 (1989) | Hot-phonon effect | p. 9, Discussion | matches | none | medium |
| [9] Buscema et al., Nano Lett. 13, 358 (2013); [10] Zhang et al., Sci. Rep. 5, 7938 (2015) | Prior photothermoelectric and photovoltaic work at MoS2 contacts | pp. 2, 6 | match | none | medium |
| [13] Guo et al., Science 356, 59 (2017) | Cited for hot-carrier transport "within TMDCs" | p. 2 | matches; the title concerns hybrid perovskites | none | medium |
| [26] Shi et al., ACS Nano 7, 1072 (2013) | Pump-probe method | p. 9 | matches | none | medium |

Background, low priority, records match: [1], [2], [3], [4], [8], [11], [17], [19], [29], [30]. [22] matches except for the title ("sub-picosecond" as cited, "femtosecond" as found).

Incomplete or placeholder citations: none in the text. Every number cited has an entry in the list.

Relevant work the paper does not use where a reader would expect it: none is added from outside the paper's own list. Two works in the list, [7] (C-001) and [15] (C-002), report picosecond time-resolved photocurrent in TMDC devices; the Introduction does not describe them as such when it states that direct time-domain measurements are lacking.

Sources opened in this phase, with the ids used in the rest of the review: C-001 ([7], full text), C-002 ([15], abstract), C-003 ([20], abstract), C-004 ([5], full text of the arXiv version), C-005 (Molina-Sánchez and Wirtz, phonon dispersion of MoS2, full text of the arXiv version; not in the paper's list), C-006 ([25], abstract), C-007 and C-008 (nearest records to [14] and [21], abstracts), C-009 ([23], record only).
