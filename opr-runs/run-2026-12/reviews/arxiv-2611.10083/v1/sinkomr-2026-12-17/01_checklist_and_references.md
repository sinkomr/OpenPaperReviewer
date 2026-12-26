# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: solid-state synthesis with cold pressing; powder XRD with Rietveld refinement (lattice parameters, phase fractions); SEM-BSE; EDX for fluorine; Raman spectroscopy; Archimedes-free geometric density; four-probe resistivity (Tc, dT, RRR); magnetotransport (Hc2, Hirr, Arrhenius/TAFF analysis); dc magnetization (ZFC/FC, M-H, Bean Jc). Ad hoc items were written for the four techniques the headline rests on: XRD lattice parameters, EDX fluorine, resistive-transition analysis and Bean Jc. SEM, Raman and the geometric density are covered by core items only. No user concerns were given (standard review, so no `user` items).

Dropped core items: C-EVIDENCE 1 (no tier-3 claim in the registry) and C-CONTROLS 2 (randomization and blinding do not apply to a solid-state processing series; the point is covered by P-12). Everything else applies.

### Core items

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data statement p. 30; all figures |
| P-2 | Is the analysis described well enough to repeat it (Rietveld, Tc definitions, Bean, U0 fits)? | C-AVAILABILITY 2 | Rietveld (Supplement B), Fig. 5, 7, 8 |
| P-3 | Does each reported quantity carry an uncertainty, and how was it obtained (a, V, x_act, density, Tc, Jc, U0, eta)? | C-UNCERTAINTY 1 | Figs. 1, 2, 5, 7, 8, 9 |
| P-4 | Are uncertainties carried into derived quantities (relative density, Jc, slopes, U0)? | C-UNCERTAINTY 2 | Fig. 1, 6c, 7c, 8b |
| P-5 | Is the calibration of each quantitative measurement described (EDX F standards, XRD position standard, temperature scale, sample geometry)? | C-UNCERTAINTY 3 | pp. 7-9 |
| P-6 | Is there a control or comparison in which the claimed effect should be absent (a no-pressure or reference pellet, a replicate series)? | C-CONTROLS 1 | Whole design |
| P-7 | For each interpretation (fluorine incorporation, densification, secondary phase, connectivity), is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | Secs. III(a), III(d), III(e), Discussion |
| P-8 | Is each processing step between raw data and plotted result described (Tc onset/offset criteria, background subtraction, Lorentzian fits, TAFF fit range)? | C-PROCESSING 1 | Figs. 4-8; Supplement Z7, Z12 |
| P-9 | Are unprocessed data shown or available for the headline results (raw M-H, raw rho(T), raw EDX spectra)? | C-PROCESSING 2 | Figs. 5, 8; Z12 |
| P-10 | Do the features the claims rest on survive reasonable changes of criterion (Tc onset, 90 %/10 % criteria, fit range)? | C-PROCESSING 3 | Figs. 5c, 6c, 7 |
| P-11 | Does more than one independent measurement support each headline claim (is fluorine incorporation shown by a second method)? | C-EVIDENCE 2 | H2, H6 |
| P-12 | Is each conclusion in the abstract and conclusion traceable to a result, with the same scope? | C-EVIDENCE 3 | Abstract, p. 29 |
| P-13 | Does any value lie beyond established limits or far beyond other results (Hc2 slope, Jc, Tc against earlier work)? | C-EVIDENCE 4 | Fig. 6c; Fig. 8b; Fig. 5c |
| P-14 | Does each quantity have the same value in abstract, text, captions and figures? | C-CONSISTENCY 1 | Tc, a minimum, Jc, dT, x_act |
| P-15 | Can derived numbers be recomputed from the values given (differences, ratios, slopes, relative density)? | C-CONSISTENCY 2 | Abstract, pp. 15-24 |
| P-16 | Do the figures show what the text says they show? | C-CONSISTENCY 3 | Figs. 2, 5, 8, 9 |
| P-17 | Where panels are presented as separate measurements, do they show different data (S3 and S6 resistivity)? | C-CONSISTENCY 4 | Fig. 5a, 8a |
| P-18 | Is the number of independent samples per condition stated, and what is the unit of replication? | C-STATISTICS 1 | Whole design |
| P-19 | Are conclusions based on effect sizes with uncertainties and not on ranking alone? | C-STATISTICS 2 | H6, H8 |
| P-20 | Are the choices that affect the result (S5 and S6 selected for magnetotransport; Tc criteria; which samples shown in SEM) disclosed and justified? | C-STATISTICS 3 | pp. 12, 18, 21 |
| P-21 | Is the scatter in the data what the measurement should give (neighbouring samples; fit error bars)? | C-STATISTICS 4 | Figs. 2, 5, 9 |

### Ad hoc items

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-22 | Was the XRD zero or sample-displacement error controlled (internal standard or refined displacement) before lattice-parameter differences of about 0.002 A were interpreted? | ad hoc; benchmark: standard powder-diffraction practice for lattice parameters (unverified judgement) | Fig. 2c-e |
| P-23 | Is the lattice-parameter-to-fluorine relation calibrated on the same synthesis route with a measured fluorine content, and does the paper compare its a and V against it quantitatively? | ad hoc; benchmark: C-001 (Ref. 6, lattice against nominal x), C-002 (Ref. 7, WDS fluorine against a) | Sec. III(a), Z3, Z4 |
| P-24 | Is EDX fluorine quantified with standards, with the F K / Fe L overlap, absorption and surface roughness addressed, and on flat polished areas of known phase? | ad hoc; benchmark: C-002 (Ref. 7 used wavelength-dispersive spectroscopy for the actual fluorine content) and general EDS practice (unverified judgement) | Fig. 2f |
| P-25 | Is the oxygen content (oxygen vacancies) considered as a second source of electron doping and lattice contraction? | ad hoc; benchmark: C-004 (Ref. 31, states that XRD cannot fix the oxygen-site vacancy) | Sec. III(a) |
| P-26 | Are Tc,onset, Tc,offset, Hc2 and Hirr criteria defined, applied identically to all samples, and is the ranking robust to the criterion? | ad hoc; benchmark: C-001 (same group, same 90 %/10 % definitions) | Figs. 5c, 6c |
| P-27 | Is the thermally activated regime for the Arrhenius fit identified by resistivity decades well below the normal-state value, and is the fit range and its uncertainty given? | ad hoc; benchmark: standard TAFF practice (unverified judgement) | Fig. 7 |
| P-28 | Is the Bean Jc from a porous granular sample normalised for porosity or compared with it, and is the intergrain against intragrain contribution separated? | ad hoc; benchmark: C-006 (Ref. 41, Bean on a polycrystalline PrFeAsO0.8F0.2 sample) and Bean's model (unverified judgement) | Fig. 8b, 9c |
| P-29 | Is the background subtraction for M-H loops appropriate for a paramagnetic rare-earth (Pr3+) contribution that changes between 5 K and 60 K? | ad hoc; benchmark: standard magnetometry practice (unverified judgement) | p. 23, Z12 |

## Part B: Reference triage

Record checks used `scripts/verify_citations.py` on 41 of the 42 references (all except [14], a book chapter). The paper gives a DOI only for [14]; the DOIs for the others were found by title search in Crossref and then checked by the script against the reference text. Result: the script reported 39 matches and 2 mismatches ([4], year; [30], first author); a hand comparison shows that [28] also differs (title against venue). These three are listed below.

### References that carry weight

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [6] Singh et al., J. Alloys Compd. 1072, 188942 (2026) | Basis of the synthesis method; source of phase diagram, Tc, Hc2 slope (6.3 T/K), Hirr slope, Jc comparison; comparison for lattice trends | pp. 3, 5, 10, 11, 13, 19, 22, 24, 27 | matches (Crossref); arXiv version has a different title ("Complete electronic phase diagram...") | none found | high |
| [7] Rotundu et al., PRB 80, 144517 (2009) | Source of x_act reference data (WDS), lattice trend, Tc against F | pp. 9, 26, 27 | matches | none found | high |
| [16] Azam et al., Ceram. Int. 51, 13734 (2025) | "A similar result has been observed" for high-pressure Sm1111 | p. 11 | matches | none found | high |
| [31] Bhoi et al., Physica C 468, 2275 (2008) and [8] Zhao et al., PRB 78, 132504 (2008) | Cited together for "final density and associated intergrain connectivity may contribute to the superconducting response" | p. 12 | both match | none found | high (sole outside support for a density-connectivity statement) |
| [38] Maki, Phys. Rev. 148, 362 (1966) | Cited for "microstructural heterogeneity may also disrupt current paths through a porous polycrystalline network" | p. 21 | matches (title: Effect of Pauli Paramagnetism on Magnetic Properties of High-Field Superconductors) | none found | high (topic of the record does not obviously fit the use) |
| [41] Meena et al., J. Supercond. Nov. Magn. 27, 687 (2014) | Jc comparison ("comparable to previously reported values for PrFeAsO0.7F0.3 [6, 41]") | p. 24 | matches; the record is for PrFeAsO0.8F0.2 | none found | high (supports a comparison in a headline-adjacent claim) |
| [37] Fujioka et al., Appl. Phys. Lett. 105, 102602 (2014) | "similar steep upper-critical-field slopes ... F doped Sm1111 single crystals" | p. 19 | matches | none found | medium |
| [13] Arumugam et al., Sci. Rep. 7, 11731 (2017) | Pressure dependence of Tc varies with F content | pp. 3-4 | matches | none found | medium |
| [27] Bean, Rev. Mod. Phys. 36, 31 (1964) | Basis of the Jc calculation | pp. 8, 23 | matches | none found | medium (classic; only the record can be reached) |
| [28] Palstra et al. | Basis of the Arrhenius analysis; "[28]" | pp. 9, 20, 28 | mismatch: the paper gives Phys. Rev. Lett. 61, 1662 (1988) with the title "Critical currents and thermally activated flux motion in high-temperature superconductors"; that title belongs to Appl. Phys. Lett. 54, 763 (1989); the PRL record has a different title | none found | medium |
| [36] Werthamer, Helfand, Hohenberg, Phys. Rev. 147, 295 (1966) | WHH model (not used to give a value) | p. 18 | matches | none found | low |
| [21] Dong, Xu, Ma, Natl. Sci. Rev. 11, nwae122 (2024) and [22] Marconi et al., J. Alloys Compd. 579, 355 (2013) | Precedent for "pressure only during room-temperature pelletization" | p. 4 | both match | none found | medium (novelty framing; [22] is Bi-2223) |
| [29] Bhoi et al., Physica C 471, 258 (2011) | EDX precedent; hysteresis loops; secondary phases | pp. 9, 10, 23 | matches | none found | low |
| [30] Mezzi et al., Surf. Interface Anal. 42, 692 (2010) | EDX precedent | p. 10 | mismatch: first author in the record is Kaciulis | none found | low |

### Background references (low priority)

[1]-[5], [9]-[12], [14], [15], [17]-[20], [23]-[26], [32]-[35], [39]-[40], [42]: records match, or (for [4]) differ in year only, and carry no notices. [4]: the paper gives 2020; the record says 2021 (article number 12, 20). [15]: the page "214" is incomplete (the record is article 214509); [14] is a book chapter (not checked). Self-citations [4], [17], [19], [20], [23], [24], [32], [39], [40] are used as background or method basis ("previous experimental optimization [6, 24]").

### Incomplete or placeholder citations

- No placeholder citations in the text. [14] has no page range in the form used elsewhere; [15] has an incomplete page number; [28] has a venue that does not match its title.
- The paper cites [29] and [30] for EDX use on PrFeAsO0.60F0.12 and F-doped SmFeAsO. Whether those papers used EDX was not checked (only records were seen).

### Relevant work not cited

- No missing work could be named with a specific source and a reason beyond the sources already cited. The pelletization-pressure reports for other superconductors appear only through [22] (Bi-2223); a search of arXiv for oxypnictide compaction-pressure studies returned nothing relevant.
