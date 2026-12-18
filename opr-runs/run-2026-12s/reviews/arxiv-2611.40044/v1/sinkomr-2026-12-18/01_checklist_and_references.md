# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (1) soft X-ray ptychography with XMCD contrast; (2) stroboscopic pump–probe imaging with the synchrotron bunch structure; (3) electrical pulse and ac excitation of nanowires (current density, heating); (4) imaging of spin waves and driven magnetic response; (5) micromagnetic simulation (TetraX), only mentioned. Ad hoc items were written for techniques 1, 2 and 4; technique 3 is covered by the core uncertainty and calibration items, and technique 5 shows no output.

Core-card items (all seven cards apply; "processing" applies because the images are reconstructed, subtracted, aligned and differenced):

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability statement, p. 22 |
| P-2 | Is the analysis code available, or the analysis described precisely enough to repeat? | C-AVAILABILITY 2 | Sec. 2.1; Figs. 3–6 |
| P-3 | Does each reported quantity carry an uncertainty, and how was it obtained? | C-UNCERTAINTY 1 | v = 640 m/s; J values; 170 nm; 3.7 GHz; threshold 3×10^11 A/m² |
| P-4 | Are uncertainties propagated into derived quantities (current density from voltage, field, velocity)? | C-UNCERTAINTY 2 | Eq. (1); Sec. 3.2, 3.5 |
| P-5 | Is the calibration of each instrument described (current monitor, timing reference, time zero)? | C-UNCERTAINTY 3 | Sec. 2.3 |
| P-6 | Is there a comparison in which the claimed effect should be absent, shown to be absent (excitation off, off-resonance, noise floor)? | C-CONTROLS 1 | Figs. 5c,d and 6 |
| P-7 | Were steps taken against expectation shaping the data (ordering, blinding, fixed analysis)? | C-CONTROLS 2 | Choice of guide lines and frames in Figs. 3, 5 |
| P-8 | For each headline interpretation, is every ordinary alternative tested by measurement and not only argued? | C-CONTROLS 3 | Secs. 3.2–3.5 |
| P-9 | Is each step between raw data and plotted result described (background, reconstruction, alignment, differences)? | C-PROCESSING 1 | Sec. 2.1; Figs. 3–6 |
| P-10 | Is unprocessed data shown or available next to processed data for the headline results? | C-PROCESSING 2 | Figs. 3–6 (only processed XMCD maps) |
| P-11 | Do the features survive reasonable changes in processing parameters? | C-PROCESSING 3 | Fig. 5c,d (differences, averaging 34 nm, guide lines) |
| P-12 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | No tier-3 claim; applied to the tier-2 headline claims |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Spin waves (Sec. 3.4), resonances (Sec. 3.5) |
| P-14 | Does each conclusion in the abstract correspond to a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract s.2–4 |
| P-15 | Does any value lie beyond established limits or far beyond others' values? | C-EVIDENCE 4 | DW speed 640 m/s; 10 nm resolution; sub-100 ps |
| P-16 | Are the same samples, compositions and numbers given everywhere? | C-CONSISTENCY 1 | Sec. 2.2 vs Figs. 3–6; Table 1 vs text; Fig. 5 label vs caption |
| P-17 | Can quoted statistics and derived numbers be recomputed? | C-CONSISTENCY 2 | Oersted field, S/N, 30:1, 67 Gbit/s, T_RF, bunch length |
| P-18 | Does each figure show what the text says, with axes, scales and units? | C-CONSISTENCY 3 | Figs. 3–6 (no contrast bars, no time-zero) |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 3a vs 5b; 5b vs 6 |
| P-20 | Is the number of independent samples stated, with the unit of replication? | C-STATISTICS 1 | Number of wires; repeats; Sec. 2.2 |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | v, λ, amplitude of 1% |
| P-22 | Are the choices that affect the result (which frames, which wire, which frequency) disclosed? | C-STATISTICS 3 | "results are shown here for only one value of each" (p. 16) |
| P-23 | Is the scatter in the data what the measurement should give? | C-STATISTICS 4 | Fig. 5d traces; Fig. 3 position series |

Ad hoc items:

| Id | Question | Technique | Benchmark | Where it applies |
|---|---|---|---|---|
| P-24 | Is the spatial resolution of the reconstructed images quantified for the data shown (for example by Fourier ring correlation or phase retrieval transfer function), with sample-to-detector distance and pixel size stated? | ptychography | Butcher et al., Rev. Sci. Instrum. 96 (2025), doi:10.1063/5.0303529 (C-001, abstract read: a sub-10 nm demonstration; how that resolution was quantified is not in the abstract; the checklist question rests on general practice) | Sec. 2.1; Secs. 3.2–3.4; abstract s.3 |
| P-25 | Are the diffraction data of one scan consistent with a single stationary object, i.e. is the repeated process reproducible enough and is the initial state restored for every scan point (repeat scans, drift checks)? | ptychography with a repeated process | Butcher et al., Phys. Rev. B 111 (2025), doi:10.1103/2y4r-my27 (C-002, abstract read) | Secs. 3.2, 3.3 (paper itself raises non-reproducibility, p. 12) |
| P-26 | Are the time origin, the timing jitter between electrical excitation and X-ray bunch, and the instrument response characterized, with the delay step stated against the resolution? | pump–probe stroboscopic imaging | Finizio et al., J. Phys. D 59, 383002 (2026), doi:10.1088/1361-6463/aea628 (C-003, abstract read; unverified judgement on its detailed content) | Sec. 2.3; Fig. 4; abstract s.2 |
| P-27 | Is the excitation amplitude at the sample known at each frequency used (transmission, standing waves), so that responses at different frequencies can be compared? | pump–probe / electrical excitation | Finizio et al. 2026 (C-003; unverified judgement) | Sec. 3.5 (current "could not be quantified" above 2 GHz) |
| P-28 | Is a propagating spin-wave pattern separated from other periodic contrast (DW oscillation, drift, noise) by a noise floor, a frequency series giving k(f), and a propagation direction that does not rest on phase fronts alone? | spin-wave imaging | Körber et al., Phys. Rev. B 104, 184429 (2021), doi:10.1103/physrevb.104.184429 (C-004, abstract read) | Sec. 3.4, Fig. 5 |

Dropped core items: none. P-12 is applied to the tier-2 headline claims, as the paper has no tier-3 claim.

## Part B: Reference triage

The paper's reference list is author–year and unnumbered, so references are cited below by author and year. Record checks were made by DOI or arXiv lookup (`verify_citations.py`) for the references listed; the DOIs were found in this run by a Crossref bibliographic search and then checked by the script against the paper's reference text (first author, year, title).

Roles and priorities of the references the argument leans on:

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| Butcher et al. 2025b, PRB 111(22) | one of several supports (time-resolved ptychography precedent; novelty context) | Sec. 1.4, p. 5 | matches (doi:10.1103/2y4r-my27) | none found | medium |
| Neethirajan et al. 2024, PRX 14, 031028 | basis of a method choice (energy slightly below the edge); also cited for 3D samples | Sec. 1.4, Sec. 2.1 | matches (doi:10.1103/physrevx.14.031028) | none found | medium |
| Gómez-Cruz et al. 2026, PRB (listed "144, 134425") | basis of the interpretation of the DW speed (exchange spring); source of sample details | pp. 7, 12 | partly matches: first author, year, topic agree (record: "Non-reciprocity and exchange-spring delay of domain-wall Walker breakdown…", PRB, doi:10.1103/17v6-d7j3, volume 114); the volume given (144) differs; page not checked | none found | medium |
| Gómez-Cruz et al. 2026, ACS Nano 20(31), 21615 | sample growth and DW states | pp. 7, 12 | matches (doi:10.1021/acsnano.6c00987) | none found | low |
| Schöbitz et al. 2019, PRL 123, 217201 | one of several supports (DW speed, Œrsted field, circulation switching) | pp. 11, 14 | matches (doi:10.1103/physrevlett.123.217201) | erratum PRL 125, 249901 (2020), content not read | low |
| Álvaro Gómez et al. 2022, PRB 106, 054433 | basis of switching-by-current in modulations; static threshold method | pp. 7–8, 14 | matches (doi:10.1103/PhysRevB.106.054433) | none found | medium |
| Baruffaldi et al. 2025, Comm. Phys. 8 | source of a statement (EIGER-iLGAD at Fe L3) | p. 21 | matches (doi:10.1038/s42005-025-02240-9) | none found | medium |
| Körber et al. 2021b, PRB 104, 184429 | context for time-resolved STXM spin-wave imaging | p. 16 | matches (doi:10.1103/physrevb.104.184429) | none found | medium |
| Otálora et al. 2016, PRL 117, 227203 | theoretical basis (curvature-induced asymmetric dispersion) | p. 14 | matches (doi:10.1103/physrevlett.117.227203) | none found | medium |
| Martin et al. 2026, PRB 113, 134423 | source of mode labelling; "recent experiment" | p. 17 | matches (doi:10.1103/7gwp-twyl) | none found | low |
| Finizio et al. 2018, Microsc. Microanal. 24(S2), 452 | one of several supports (fast-counting STXM at SLS/BESSY) | pp. 5, 6, 14 | matches the record in Crossref (doi:10.1017/s1431927618014502, "Sub-100ps Magnetic Imaging at the PolLux Endstation of the Swiss Light Source") | none found | medium |
| Finizio et al. 2026, J. Phys. D 59, 383002 | source of a statement (DLSR and soft X-ray ptychography) | p. 19 | matches (doi:10.1088/1361-6463/aea628) | none found | low |
| Gubaidulin et al. 2024, IPAC 2024 | source of the SOLEIL II bunch length | p. 20 | not found in Crossref (conference paper; not looked up elsewhere); not checked | none | medium |
| Pfeiffer 2018, Nat. Photon. 12, 9 | background (ptychography review), paper's own reference; not used by this review as a benchmark (C-016, removed) | pp. 5 | matches (doi:10.1038/s41566-017-0072-5) | none found | low |

Background references checked by DOI or arXiv lookup, records matching: Shapiro et al. 2014 (doi:10.1038/nphoton.2014.207), Dierolf et al. 2010, Desjardins et al. 2020, Favre-Nicolin et al. 2020, Mille et al. 2022, Butcher et al. 2025a, Wintz et al. 2016, Gutt et al. 2010 (record title: "Single-pulse resonant magnetic scattering using a soft x-ray free-electron laser"), Rychły et al. 2018 (arXiv:1807.02580; the script's first-author mismatch comes from the letter "ł"; title and year agree). Background references whose record does not match the text as printed: Eisebitt et al. 2004 ("Nature 332, 885"; the record is Nature 432, 885–888), Bran et al. 2023 ("Nanoscale 18"; the record is Nanoscale 15, 8387–8394). Background references with no DOI or arXiv identifier, not checked: Hubert & Schäfer 1999, Parkin patents, Néel 1949, Kortright 2000, Buess 2004, Cowburn 1999, Jamet 2015 (book chapter), Thiaville & Nakatani 2006, Stancil & Prabhakar 2009 and the other books, the older journal articles, and the 2027 "in preparation" entries.

Incomplete or placeholder citations in the text:
- Sec. 1.1 "Soft X-ray ptychography" heading has no text (p. 3).
- "(CC-BY, ????)" in the acknowledgements and as a reference entry (pp. 22, 23).
- "Gómez-Cruz et al., 2027a" and "2027b" are listed with the same title ("Characterization of azimuthal anisotropy in FeNi nanowires"); 2027b is cited for "the physics underlying this very fast field-driven switching" (p. 14).
- Two references "Gómez-Cruz et al., 2026" (ACS Nano and PRB) share a year without a/b; the text cannot tell which is meant on p. 7 ("(Gómez-Cruz et al., 2026)" used for growth, circulation, DW and switching).
- "Curci et al. 2027" and the 2027 entries have no venue or identifier.
- "Spatial resolution has been proven to be 10 nm" (p. 5) has no citation.
- "We have confirmed with micromagnetic simulations using the TetraX software" (p. 16) has no figure, parameters or output shown, and points to Curci et al. 2027 for "a more detailed analysis".

Relevant work not cited, where a specific source can be named:
- Butcher et al., Rev. Sci. Instrum. 96 (2025), "Soft x-ray ptychography with SOPHIE: Guide and instrumentation", doi:10.1063/5.0303529 (opened, abstract): reports "sub-10 nm spatial resolution at a photon energy of 706 eV". A reader would expect this, or an equivalent, as the support for "spatial resolution has been proven to be 10 nm". Priority: high (main outside support for the 10 nm statement, A-04).
- Butcher et al., Phys. Rev. B 111 (2025) is cited (Sec. 1.4) but not discussed; it reports time-resolved pump–probe soft X-ray ptychography at GHz fields with spin-wave nucleation, which bears on the novelty framing of the present work.

Reading list for Phase 4 is fixed at the end of Phase 2.
