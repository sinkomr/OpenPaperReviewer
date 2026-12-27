# Phase 1: Checklist and reference triage

## Part A: Checklist

No user concerns (automated standard review), so no `user` items.

Techniques the paper uses: AFM-tip cracking and re-contacting of microcrystals; optical and FESEM imaging of the healed interface; AFM tapping-mode topography (step heights); waveguide FL transmission and "healing efficiency"; confocal micro-spectroscopy of Fabry–Pérot (FP) resonances; confocal z-scan FL mapping; AFM nanoindentation with Oliver–Pharr analysis; single-crystal XRD; Hirshfeld and energy-framework calculations. Ad hoc items were written for four of these (the ones the headline depends on): healing assessment, resonator/lasing, nanoindentation, confocal z-sectioning. Not written for: XRD, Hirshfeld surfaces, FESEM (support claims that no headline rests on).

Source ids in brackets refer to the card's sources table (core) or to the benchmark list at the end of this Part (ad hoc, B-1 … B-5).

### Core items

| Item | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where and in what form? | C-AVAILABILITY 1 | Data availability, p. 17; SI not supplied |
| P-2 | Is the analysis code available, or the analysis described precisely enough to repeat (here: the healing-efficiency area ratio, Oliver–Pharr analysis)? | C-AVAILABILITY 2 | p. 8–9, 15–16 |
| P-3 | Does each reported quantity carry an uncertainty, and is it stated how obtained (healing efficiency, ± values in nanoindentation, step heights, FSR)? | C-UNCERTAINTY 1 | pp. 8–11 |
| P-4 | Are uncertainties carried into derived quantities (efficiency average, 66% retention, unit-cell counts)? | C-UNCERTAINTY 2 | pp. 9, 11 |
| P-5 | Is calibration of each quantitative instrument described (cantilever stiffness, InvOLS, tip area function, spectrometer, force applied in cracking)? | C-UNCERTAINTY 3 | pp. 15–16 |
| P-6 | Is there a control in which the claimed effect should be absent (uncracked crystal re-measured; crack-and-realign without healing; a non-healing crystal)? | C-CONTROLS 1 | pp. 5–11 |
| P-7 | Were steps taken against expectation shaping data (selection of crystals, blinding of analysis, rules fixed beforehand)? | C-CONTROLS 2 | pp. 7, 9 |
| P-8 | For each headline interpretation, is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | pp. 5–12 |
| P-9 | Is each step from raw to plotted data described (background subtraction, area integration, normalization)? | C-PROCESSING 1 | pp. 8, 10, 16 |
| P-10 | Is the unprocessed data shown or available for the key results? | C-PROCESSING 2 | Fig. 4c, 5k; SI Fig. 10 |
| P-11 | Do the features the claims rest on survive reasonable processing changes? | C-PROCESSING 3 | Fig. 4c, 5k |
| P-12 | Is the evidence for each tier-3 claim strong enough to exclude ordinary explanations (lasing)? | C-EVIDENCE 1 | Title, p. 3, p. 4 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Abstract, Discussion |
| P-14 | Does each conclusion in the abstract and the Discussion correspond to a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract, p. 12–13 |
| P-15 | Does any value lie beyond established limits or far beyond others' values (n_g, healing %)? | C-EVIDENCE 4 | Fig. 5k, Fig. 4c |
| P-16 | Are the same samples and values named, with the same numbers, everywhere? | C-CONSISTENCY 1 | whole paper |
| P-17 | Can the quoted statistics and derived numbers be recomputed from the reported values? | C-CONSISTENCY 2 | pp. 8–9, 11, 13 |
| P-18 | Does each figure show what the text says, with readable axes and scale bars? | C-CONSISTENCY 3 | Figs. 3–6 |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 5b–g, 5k; Fig. 4b |
| P-20 | Is the number of independent samples stated for each result, with the unit of replication? | C-STATISTICS 1 | pp. 5–11 |
| P-21 | Are conclusions based on effect sizes with uncertainties, not only thresholds? | C-STATISTICS 2 | p. 9, 11 |
| P-22 | Are analysis choices (which crystals shown, exclusions, "nearly all") disclosed? | C-STATISTICS 3 | p. 7 |
| P-23 | Is the scatter consistent with the measurement (nanoindentation spread; efficiency spread)? | C-STATISTICS 4 | Fig. 6d, p. 9 |

Dropped core items: none (all apply; the processing card applies because spectra are area-integrated and background-subtracted).

### Ad hoc items

| Item | Question | Source | Applies at |
|---|---|---|---|
| P-24 | Healing assessment: is recovery of mechanical strength of the interface measured (tensile or shear load to failure of healed against pristine, or an equivalent), and not only the visual disappearance of the crack and optical transmission? | ad hoc; B-1 | pp. 5–11 |
| P-25 | Healing assessment: is the crack's depth (surface or through the thickness) characterized before healing, so that "crack disappeared" can be told from "gap closed and re-bonded"? | ad hoc; B-1 | pp. 5–7 |
| P-26 | Resonator and lasing: are pump-power dependence, a threshold, spectral narrowing and a coherent-emission signature shown before a device is called a laser? | ad hoc; B-2 | Title, pp. 3–4, 9–10 |
| P-27 | Resonator: does the resonance spacing agree with the cavity length and the group index for the stated geometry (FSR = λ²/(2 n_g h))? | ad hoc; B-2, B-3 | p. 9, Fig. 5k |
| P-28 | Nanoindentation: is the tip area function calibrated and the reference material appropriate; are depth, roughness, pile-up/creep and number of indents reported; are indents placed at the same distance from edges and steps? | ad hoc; B-4 (unverified judgement) | pp. 11, 15–16 |
| P-29 | Nanoindentation: is the comparison between pristine and healed regions made at matched surface topography and with a stated definition of the ± values? | ad hoc; B-4 (unverified judgement) | Fig. 6d |
| P-30 | Confocal z-sectioning: is slice spacing smaller than the axial resolution, and is the resolution stated, before layers are claimed to be separated? | ad hoc; B-5 (unverified judgement) | Fig. 5h |

Benchmarks for ad hoc items:
- B-1: A. Al-Handawi et al., Ferroelastic ionic organic crystals that self-heal to 95%, Nat. Commun. 15, 8095 (2024), doi:10.1038/s41467-024-51625-x (cited by the paper as ref. 10; opened in this run).
- B-2: X. Wang et al., Shape-Engineering of Self-Assembled Organic Single Microcrystal as Optical Microresonator for Laser Applications, Sci. Rep. 4, 7011 (2014), doi:10.1038/srep07011 (the paper's ref. 27; opened).
- B-3: same source: gives the FP mode-spacing relation with the group-index term (opened).
- B-4: W. C. Oliver and G. M. Pharr, J. Mater. Res. 19, 3–20 (2004), doi:10.1557/jmr.2004.19.1.3 (the paper's ref. 32; not opened: publisher not reachable). Unverified judgement.
- B-5: J. B. Pawley (ed.), Handbook of Biological Confocal Microscopy, 3rd ed. (Springer, 2006), doi:10.1007/978-0-387-45524-2 (not opened). Unverified judgement.

## Part B: Reference triage

Record check: DOIs were found with a Crossref bibliographic query for each reference and the records compared with the reference text by `verify_citations.py`: 32 records match, 1 mismatch (ref. 35: year printed as 2008, record 2009; cosmetic). Refs. 2 (Sandia report), 28 (book), 33 (book) have no DOI and are not checked. No notices were attached to any record found.

| Ref. | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 27 Wang et al., Sci. Rep. 2014 | Sole support for "HDMAC microcrystals display lasing characteristics", the crystal habit, facets and resonator behaviour; basis for the resonator part of the claims | p. 3 (×3), pp. 4–5, p. 9 | matches | none found | high |
| 10 Al-Handawi et al., Nat. Commun. 2024 | One of several supports for the field context; also the benchmark for how healing is assessed (B-1) | p. 1 (in group 4–15) | matches | none found | high (a Major finding is expected to rest on it; added by Phase 2 reading list) |
| 4 Commins et al., Angew. 2016 | Source of the number "~6.7% healing efficiency" and 24 h compression | p. 2 | matches | none found | medium (number source; primary text not reachable, number also stated in ref. 10) |
| 6 Commins et al., Chem. Sci. 2020 | Source of the number "up to 67%" | p. 2 | matches | none found | medium (primary text not reachable; number stated in ref. 10) |
| 8 Bhunia et al., Science 2021; 9 Mondal et al., Nat. Commun. 2023 | Support for "autonomous healing … in just milliseconds with crystallographic precision" | p. 3 | match | none found | medium (9 opened; 8 not reachable) |
| 32 Oliver & Pharr 2004 | Basis of the nanoindentation analysis | p. 15 (cited as 31,32 for InvOLS calibration; 33,34 for hardness) | matches | none found | medium (not reachable) |
| 30 Spackman et al. 2021; 35 Spackman & Jayatilaka | Basis of the energy-framework and Hirshfeld methods | pp. 4, 11, 16–17 | 30 matches; 35 year mismatch (2008 vs 2009) | none found | low |
| 31 Sader et al. 2012 | Cited for InvOLS calibration (it is a spring-constant method) | p. 15 | matches | none found | low |
| 36 Lee et al. 2004 | Cited for dipole–dipole interactions | p. 11 | matches (2003 online / 2004 volume) | none found | low |
| 34 Peng & Snyder 2019 | Cited for the hardness equations (a paper on a flexibility figure of merit) | p. 15 | matches | none found | low |

Background, low priority (records match, no notices): 1, 3, 5, 7, 11–26, 29. Ref. 29's year and details match; ref. 28 (book) is self-citation background not checked. References 2, 28, 33: not checked (no identifier).

Incomplete or placeholder citations in the text: none found. Cross-reference slips: "Fig. 2h" (no such panel, p. 11); the hardness equations are cited to refs. 33 and 34 (a textbook and a paper on a flexibility figure of merit), the InvOLS "Sader method" to refs. 31 and 32 (a spring-constant method and the Oliver–Pharr paper).

Relevant work the paper does not cite, only where a specific source is named:
- A. Al-Handawi et al. (ref. 10, already cited) states that visual disappearance of a crack can coincide with a mechanical recovery of only 49%, and that mechanical tests are needed to confirm restoration; the paper cites the reference but not that conclusion. (Covered in Phase 3, not added as a new source.)
- No other specific uncited source is named.
