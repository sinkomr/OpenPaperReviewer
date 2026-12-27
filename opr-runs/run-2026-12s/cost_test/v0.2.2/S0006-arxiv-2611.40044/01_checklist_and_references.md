# Phase 1: Checklist and reference triage

## Part A: Checklist

### Techniques the paper uses

Soft-X-ray scanning ptychography with XMCD contrast (the core of every headline); stroboscopic (pump-probe) timing against the storage-ring RF and filling modes; electrical excitation of single nanowires with current pulses and ac current, with the current monitored by an oscilloscope; imaging of propagating spin waves in real space; micromagnetic spin-wave simulation (TetraX). Ad hoc items below cover ptychography resolution and reconstruction, stroboscopic timing, XMCD geometry, electrical excitation and heating, and spin-wave imaging. TetraX is used for one statement and gets one item.

### Core items

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind Figs. 3–6 available, and is the form stated? ("upon reasonable request" is the only statement.) | C-AVAILABILITY 1 | p. 22 |
| P-2 | Is the analysis (reconstruction parameters, alignment, optical density, XMCD asymmetry, DW position and velocity, wavelength extraction) described well enough to repeat? | C-AVAILABILITY 2 | Sec. 2.1, 3.2, 3.4 |
| P-3 | Does each headline quantity carry an uncertainty and a stated method: 640 m/s, 170 nm, "few hundreds of picoseconds", time resolution, current density, spatial resolution? | C-UNCERTAINTY 1 | Sec. 3.2–3.4, abstract |
| P-4 | Are uncertainties carried into derived quantities (Oersted field, DW speed from frame positions, switching time from frame series)? | C-UNCERTAINTY 2 | Sec. 3.2, 3.3, 3.5 |
| P-5 | Are calibrations described: current at the wire (not only at the generator), delay zero, photon energy, length scale of the images? | C-UNCERTAINTY 3 | Sec. 2.3 |
| P-6 | Is there a comparison in which the dynamic contrast should be absent (no excitation, or no pump synchrony) and is it absent? | C-CONTROLS 1 | Figs. 3–6 |
| P-7 | How were the shown frames, shown frequencies and DW guide lines chosen, and was the analysis fixed before seeing the data? | C-CONTROLS 2, C-STATISTICS 3 | Figs. 3–6 |
| P-8 | For each headline interpretation (switching speed, SW emission and propagation, resonance, exchange-spring speed), is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | Sec. 3.2–3.5 |
| P-9 | Is every processing step between diffraction patterns and plotted XMCD images described (background, reconstruction, alignment, normalization, difference images)? | C-PROCESSING 1 | Sec. 2.1; Figs. 3–6 |
| P-10 | Are unprocessed data (diffraction patterns, single-polarization images) shown or available next to processed images for the key results? | C-PROCESSING 2 | Figs. 3–6 |
| P-11 | Do the features the claims rest on (DW position, 170 nm periodicity, modulation contrast) survive reasonable processing choices? | C-PROCESSING 3 | Figs. 3–5 |
| P-12 | For any claim that needs exceptional evidence (non-reciprocal SW emission by DWs in wires), is the evidence stronger than for routine ones? | C-EVIDENCE 1 | Sec. 3.4 |
| P-13 | Does more than one independent kind of measurement support each headline? | C-EVIDENCE 2 | all |
| P-14 | Does each sentence of the abstract and the conclusions trace to a result stated no more strongly? | C-EVIDENCE 3 | abstract; Sec. 4 |
| P-15 | Do any quoted values lie beyond established limits or best reported values (DW speed in a field-driven wire, 10 nm resolution, time resolution)? | C-EVIDENCE 4 | p. 5, 12 |
| P-16 | Are the same samples, compositions and values given the same way everywhere? | C-CONSISTENCY 1 | whole paper |
| P-17 | Can derived numbers be recomputed from the inputs (Oersted fields, harmonics, 30 : 1, S/N, data rate, resistances)? | C-CONSISTENCY 2 | Sec. 2, 3, 4 |
| P-18 | Does each figure show what the text says, with scale bars, units and contrast scales? | C-CONSISTENCY 3 | Figs. 1–6 |
| P-19 | Where panels are separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 3, 5, 6 |
| P-20 | Is the number of independent wires, runs and beamtimes behind each figure stated? | C-STATISTICS 1 | Sec. 2.2, 3 |
| P-21 | Are effect sizes given with uncertainties (DW speed, SW amplitude, XMCD amplitude versus frequency)? | C-STATISTICS 2 | Sec. 3 |
| P-22 | Does the scatter fit the measurement (noise in the difference images, frame-to-frame jitter in DW position)? | C-STATISTICS 4 | Figs. 3–5 |

No core item was dropped as inapplicable: C-STATISTICS 1 and 2 apply in a weak sense because the paper is a method demonstration with one or two images per phenomenon; their answers will say so.

### Ad hoc items (technique-specific)

| Id | Technique | Question | Benchmark | Applies to |
|---|---|---|---|---|
| P-23 | ptychography | Is the achieved spatial resolution in these data quantified by a stated criterion (Fourier ring correlation, edge or line profile), as distinct from the resolution reported for the method elsewhere? | Pfeiffer 2018 (R076); Banterle et al. 2013, doi:10.1016/j.jsb.2013.05.004 (record confirmed in Phase 1 by a Crossref search; content not opened, so unverified judgement) | abstract; Sec. 1.4 |
| P-24 | ptychography | Are scan step, overlap, probe modes, iterations and convergence given, and does the stated overlap match what reconstruction needs? | Bunk et al. 2008 (R010) | Sec. 2.1 |
| P-25 | stroboscopic timing | Are delay zero, electrical edge shape at the sample, timing jitter and drift between generator and ring measured and included in the quoted time resolution? | Baumgartner et al. 2017 (R003); Finizio et al. 2018 (R032) | abstract; Sec. 2.3, 3.3 |
| P-26 | stroboscopic timing | Is it shown that the process repeats identically from pulse to pulse (or the effect of stochastic timing on the averaged image is assessed)? | Baumgartner et al. 2017 (R003) | Sec. 3.2, 3.3 |
| P-27 | XMCD | Are incidence angle, the magnetization component seen, and the XMCD contrast scale stated, so images can be read as magnetization? | Stöhr et al. 1998 (R088) | Sec. 2.1; Figs. 1–6 |
| P-28 | electrical excitation | Is the current in the wire at each frequency calibrated, and is Joule heating measured and shown not to alter the dynamics? | Baumgartner et al. 2017 (R003); Schöbitz et al. 2019 (R082) | Sec. 2.3, 3.2–3.5 |
| P-29 | spin-wave imaging | Is the wavelength obtained from phase-resolved data with an uncertainty, and is the direction of propagation separated from standing-wave patterns? | Wintz et al. 2016 (R096) | Sec. 3.4; Fig. 5 |
| P-30 | spin-wave imaging | Are both propagation directions measured before non-reciprocity or one-way emission is claimed, with simulation inputs and output shown? | Körber et al. 2021b (R060); Otálora et al. 2016 (R072) | Sec. 3.4 |
| P-31 | micromagnetic simulation | Are the simulation parameters and the computed dispersion shown, or referenced to an available source? | Körber et al. 2021a (R059) | Sec. 3.4, 3.5 |

Benchmarks go through verification in Phase 7. My first recalled DOI for Banterle et al. 2013 was wrong (ending 05.024); the search found the record at 10.1016/j.jsb.2013.05.004. Its content was not opened, so P-23 rests on unverified judgement for that benchmark.

## Part B: Reference triage

The paper's reference list has 100 entries and no numbers; it is cited by author and year. I use ids R000–R100 below in the order of the list on pp. 22–26 (R100 is Butcher et al. 2025a, which the PDF text merges with R011). Records were looked up in Crossref by DOI. I found each DOI by a bibliographic search on the reference text, then ran `verify_citations.py` on 91 entries: 89 match, and 2 differ (R080 in an accent of the first author's name; R039 first described as a year mismatch, but Phase 7 found that its authors and venue differ too and that the record is probably not the cited work, see the table). Volume and page were compared by hand against Crossref. No notice (correction, concern, retraction) was returned for any of the 91.

### References the argument leans on

| Id | Reference | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|---|
| R083 | Shapiro et al. 2014, Nat. Photonics 8, 765 | one of several supports for "spatial resolution ... proven to be 10 nm" | p. 5 | matches | none | high |
| R076 | Pfeiffer 2018, Nat. Photonics 12, 9 | one of several supports for ptychography resolution; basis of method | p. 5 | matches | none | high |
| R070 | Neethirajan et al. 2024, Phys. Rev. X 14, 031028 | basis of the choice of photon energy "about 1 eV below the Fe L3 (707 eV) edge"; support for 3D samples | p. 5, 7 | matches | none | high |
| R012 | Butcher et al. 2025b, Phys. Rev. B 111 (L220409) | prior time-resolved ptychography: positions the work | p. 5 | matches (article L220409) | none | high |
| R032 | Finizio et al. 2018, Microsc. Microanal. 24 (S2) 452 | comparison: STXM with register-based fast counting, "sub-100 ps" | p. 5–6, 14 | matches | none | high |
| R072 | Otálora et al. 2016, PRL 117, 227203 | theoretical basis of non-reciprocal spin waves in curved systems | p. 14–16 | matches | none | high |
| R060 | Körber et al. 2021b, PRB 104, 184429 | prior experiment on SW non-reciprocity in tubes (time-resolved STXM) | p. 16 | matches | none | high |
| R037 | Giordano et al. 2023, Phys. Rev. Mater. 7, 024405 | prior experiment on tubes (µ-BLS) | p. 16 | matches | none | high |
| R010 | Bunk et al. 2008, Ultramicroscopy 108, 481 | basis of reconstruction; overlap | p. 5; (overlap on p. 6 is uncited) | matches | none | medium |
| R003 | Baumgartner et al. 2017, Nat. Nanotechnol. 12, 980 | comparison/ context: time-resolved STXM with electrical pulses | p. 11, 12 (speed from before-after) | matches | none | medium |
| R082 | Schöbitz et al. 2019, PRL 123, 217201 | DW speed "several hundreds of m/s", role of the Oersted field | p. 11, 14 | matches | none | medium |
| R096 | Wintz et al. 2016, Nat. Nanotechnol. 11, 948 | comparison: SW emission imaged by time-resolved STXM | p. 16 | matches | none | medium |
| R045 | Gómez-Cruz et al. 2026, Phys. Rev. B ("144, 134425") | source of the "exchange-spring" explanation and the sample description | p. 7, 8, 12 | volume in the paper 144, Crossref 114 | none | medium |
| R002 | Baruffaldi et al. 2025, Commun. Phys. 8 | source of the EIGER-iLGAD figure "down to roughly 550 eV" | p. 21 | matches | none | medium |
| R039 | Gubaidulin et al. 2024 (J. Phys. Conf. Ser. 3094, 012030) | source of "9 ps RMS ... 21 ps FWHM" for SOLEIL II | p. 20 | doubtful: the entry (Gubaidulin, Gamelin, Loulergue, Nagaoka, Schreiber; 2024; Proceedings of IPAC2024; no title) differs from this record in authors, year and venue (Phase 7) | none | medium |
| R069 | Mokso et al. 2017, J. Synchrotron Rad. 24, 1250 | source of "7.7 Gbit/s" (GigaFRoST) | p. 21 | matches | none | medium |
| R015 | Correa et al. 2024, J. Synchrotron Rad. 31, 1209 | source of "40000 frames per second" (TEMPUS) | p. 21 | matches | none | medium |
| R064 | Martin et al. 2026, Phys. Rev. B 113, 134423 | prior measurement of the lowest SW mode; defines mode labels | p. 17 | matches | none | medium |
| R059 | Körber et al. 2021a, AIP Adv. 11 | TetraX software used for the simulations | p. 16–18 | matches | none | medium |
| R028 | Favre-Nicolin et al. 2020, J. Appl. Cryst. 53 | PyNX, reconstruction software | p. 6 | matches | none | medium |
| R020 | Desjardins et al. 2020, J. Synchrotron Rad. 27, 1577 | camera description | p. 6 | matches | none | medium |
| R004 | Belkhou et al. 2015, J. Synchrotron Rad. 22, 968 | beamline description | p. 6, 19 | matches | none | low |

Also in this table by need: R088 Stöhr et al. 1998 (XMCD principles) is medium (it is the paper's source for XMLD of antiferromagnets, p. 5; it is used here as benchmark for P-27).

### Background references (low priority)

All others are background and low priority. Their records match, except for these differences between the paper's text and the record found:

- R007 Bran et al. 2023: paper gives Nanoscale **18**, 8387; the record is volume 15.
- R026 Eisebitt et al. 2004: paper gives Nature **332**, 885; the record is volume 432.
- R023 Donnelly et al. 2017: paper gives Nature 547, **238**; the record is pages 328–331.
- R080 Rychly et al.: record gives first author "Rychły" (accent only), online 2018 and in print 2019.
- R009 Buess et al. 2004 matches once the correct record (10.1103/physrevlett.93.077207) is used. The first search returned a publisher's note for the same paper.
- R098 Yan et al. 2011 (APL 99, 122505) matches the record "Fast domain wall dynamics in magnetic nanotubes", 10.1063/1.3643037. The search first returned a 2012 paper by the same first author.

Entries without an identifier I could check: R013 "CC-BY, (????)" (a placeholder), R017 Curci et al. 2027 and R043/R044 Gómez-Cruz et al. 2027a, 2027b (unpublished, dated in the future), R053 Hubert & Schäfer 1999, R063 Makarov & Sheka 2022, R074 Parkin patents, R086 Stancil & Prabhakar 2009, R090 Vazquez 2020 (books and patents; not checked), R071 Néel 1949 (C. R. Acad. Sci. 228, 664; no DOI found; not checked). R057 Kortright et al. 2000, R066 Mermin 1979 and similar older references match their records.

### Incomplete or placeholder citations, and omissions

- Section 1.1 "Soft X-ray ptychography" has a heading and no text (p. 3).
- "CC-BY, (????)" appears in the acknowledgements (p. 22) and in the reference list (p. 23).
- Gómez-Cruz et al. 2027a and 2027b carry the same title, "Characterization of azimuthal anisotropy in FeNi nanowires", with different authors; the text cites 2027b for "the physics underlying this very fast field-driven switching" (p. 14). Two different Gómez-Cruz et al. entries are both dated 2026 and are not distinguished in the text (R038 ACS Nano, R045 PRB).
- The sentence "the spatial resolution has been proven to be 10 nm" (p. 5) has no citation.
- I matched every author-year citation in the text against the list by a text search; none lacks an entry (the Gómez-Cruz 2026 and 2027 citations are ambiguous between entries, as noted above).
- Uncited relevant work I can name: the arXiv preprint of Butcher et al. 2025b (arXiv:2408.14172), which is already cited as a journal article, and Finizio et al. 2026, J. Phys. D 59, 383002 (R031), which the paper cites only in Sec. 4.2 for the benefits of fourth-generation sources, though it reviews time-resolved scanning microscopy and is the natural comparison for the time-resolution claims. Both are on the reading list below if I can open them.
