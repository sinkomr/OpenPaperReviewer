# Phase 1: Checklist and reference triage

Standard review; no user concerns. Items are questions for Phases 3 and 5. The paper not addressing an item is not a failure by itself.

## Part A: Checklist

### Core cards (all seven in `checklists/INDEX.md` apply: the paper is empirical and reports processed, measured and derived quantities)

| Item | Card | Question | Applies to |
|---|---|---|---|
| P-1 | C-AVAILABILITY 1 | Are the data behind the main results available, and where? | Data Availability, p. 28 |
| P-2 | C-AVAILABILITY 2 | Is the analysis described precisely enough to repeat (fit models, ROI choice, background model)? | Methods pp. 27-28; Fig. 3 |
| P-3 | C-UNCERTAINTY 1 | Does each headline quantity carry an uncertainty with its origin (timescales ~100 fs, ~15 ps, ~1 ns; Δc/c; fit parameters)? | Abstract; pp. 14-15, 21 |
| P-4 | C-UNCERTAINTY 2 | Are uncertainties carried into derived quantities (v_s from thickness/time, Δc/c, DECP phase from t0)? | pp. 14, 19, 21 |
| P-5 | C-UNCERTAINTY 3 | Is the calibration described: fluence, time zero and instrument response, film thickness, XRD momentum scale? | Methods pp. 24-27 |
| P-6 | C-CONTROLS 1 | Is there a comparison in which the effect should be absent (below-gap or off-resonance pump; reference film; nonpolar sample; linear-optics control for SHG)? | pp. 12-15 |
| P-7 | C-CONTROLS 3 | For each headline interpretation, is every ordinary alternative tested by a measurement? (Thermal, linear-optical, partial-recovery, other-mode alternatives.) | Groups C, D, E, F |
| P-8 | C-PROCESSING 1 | Is every processing step described (Gaussian fits, ROI, background subtraction, smoothing, FFT window)? | Methods p. 27; Fig. 3a,b |
| P-9 | C-PROCESSING 2 | Is unprocessed data shown next to the processed version for the headline results? | Figs. 2b, 3a; SI Figs. 4, 5 |
| P-10 | C-PROCESSING 3 | Does the ~100-fs timescale and the oscillation survive reasonable changes of the background model and fit window? | Fig. 3a; p. 15 |
| P-11 | C-EVIDENCE 1 | Is the evidence for each tier-3 claim (speed-limit circumvention; independence of electronic and lattice responses) strong enough to exclude ordinary explanations? | pp. 22-24 |
| P-12 | C-EVIDENCE 2 | Do independent kinds of measurement support each headline claim? | Groups C-F |
| P-13 | C-EVIDENCE 3 | Does each concluding statement in the abstract and Discussion correspond to a specific result, with the same scope? | Abstract; pp. 23-24 |
| P-14 | C-EVIDENCE 4 | Does any quoted value lie beyond an established limit? (Check Δc/c, sound velocity, mode frequency, polarization.) | pp. 7, 14, 16, 21 |
| P-15 | C-CONSISTENCY 1 | Does each quantity have the same value wherever it appears (fluence, timescales, ΔI/I, Δq, thickness)? | Text, captions, SI |
| P-16 | C-CONSISTENCY 2 | Can the derived numbers be recomputed (f from T, Δc/c, v_s, acoustic frequency, shear-mode examples)? | pp. 14-17, 21 |
| P-17 | C-CONSISTENCY 3 | Do the figures show what the text says (Fig. 2a vs 2d; Fig. 2b vs 3a; plateaus and extrema)? | Figs. 2, 3; SI Figs. 4-7 |
| P-18 | C-CONSISTENCY 4 | Where panels are presented as separate measurements, do they show different data (Fig. 2a vs SI Fig. 4c; Fig. 2e vs SI Fig. 5b; Fig. 2b vs Fig. 3a and SI Fig. 7)? | Figs. 2, 3; SI |
| P-19 | C-STATISTICS 1 | Is the number of independent samples/scans stated, and the unit of replication named? (One film.) | Methods; SI |
| P-20 | C-STATISTICS 2 | Are conclusions based on effect sizes with uncertainties? | pp. 14-19 |
| P-21 | C-STATISTICS 3 | Are analysis choices (representative traces, scans averaged, ROI, fit windows) disclosed? | Methods |
| P-22 | C-STATISTICS 4 | Is the scatter in the traces what the measurement should give (error bands vs point scatter; SHG without error bars)? | Figs. 2, 3; SI Figs. 6, 7 |

Dropped: C-CONTROLS item 2 (randomization and blinding of allocation or analysis), because it concerns animal and human-subject designs; the pump-on/pump-off alternation is a within-sample design and is covered by P-6.

### Techniques the paper uses and ad hoc items

Techniques: (1) femtosecond XFEL and 100-ps synchrotron time-resolved X-ray diffraction of a thin film; (2) time-resolved SHG; (3) coherent-phonon (DECP) analysis of a diffraction-intensity oscillation; (4) sputtered-film growth and static XRD/SHG polarimetry characterization. Ad hoc items were written for (1), (2) and (3), which carry the headline; none for (4), whose static results are covered by core items and Group A.

| Item | Technique | Question | Benchmark source | Applies to |
|---|---|---|---|---|
| P-23 | tr-XRD (strain) | Is the film-averaged peak shift interpreted with the film thickness, pump penetration depth and sound velocity, and is the interpreted "lattice" the quantity that the claim is about (ionic/optical displacements as well as film-averaged c-axis strain)? | Thomsen et al., Phys. Rev. B 34, 4129 (1986), doi:10.1103/PhysRevB.34.4129; Buzzi et al. (ref. 31). To be opened in Phases 4/7; otherwise unverified judgement | pp. 12-14, 21 |
| P-24 | tr-XRD (excitation) | Are the absorbed fluence, penetration depth, heat deposited and temperature rise (single pulse and accumulation at the repetition rate) estimated, and is the response shown to be non-thermal and linear on every timescale claimed? | Buzzi et al. (ref. 31), review of pump-probe practice with femtosecond X-rays; unverified judgement unless opened | pp. 12, 25-26; SI Note 4 |
| P-25 | tr-XRD / tr-SHG (timing) | Are time zero and instrument response determined and comparable between the XFEL, SR and SHG experiments, and are fluence, geometry and repetition rate equivalent where traces are compared? | Katayama et al. (ref. 55); unverified judgement | pp. 14-15, 25-27 |
| P-26 | tr-SHG | Is the change of SHG attributed to χ(2) after excluding pump-induced changes of linear reflectance/absorption at the fundamental and at 2ω, and is the SHG depth sensitivity compared with the diffraction depth sensitivity? | Fiebig, Pavlov, Pisarev, J. Opt. Soc. Am. B 22, 96 (2005), doi:10.1364/JOSAB.22.000096; unverified judgement unless opened | pp. 14, 18, 27 |
| P-27 | coherent phonon | Are frequency, damping and phase robust to the background model, is t0 independently calibrated, and is "cosine-like phase" (DECP) vs "sine-like" (ISRS) a reliable discriminator for the excitation mechanism in an absorbing, resonantly pumped material? | Zeiger et al. (ref. 47); Merlin, Solid State Commun. 102, 207 (1997); Stevens, Kuhl, Merlin, Phys. Rev. B 65, 144304 (2002), to be opened; otherwise unverified judgement | pp. 15, 19, 27 |
| P-28 | coherent phonon / XRD | Is the displacement pattern of the mode assigned by an independent probe or calculation (Raman, DFT phonons, Q-dependence of the oscillation), and is the structure-factor sensitivity of each reflection computed so a null can be turned into an amplitude limit? | Rettig et al. (ref. 48); unverified judgement unless opened | pp. 16-18 |

## Part B: Reference triage

Record check: for every reference I resolved a DOI through Crossref's bibliographic search (the paper prints no DOIs) and then ran `scripts/verify_citations.py` on the 55 entries (ref. 29 by arXiv id). All 55 records exist and agree with the printed first author and year (and the title where the title was in the entry). The two apparent mismatches on the first pass (refs. 11 and 38) were my search hits, not errors in the paper: the DOIs found on a second search (10.1103/PhysRevB.94.180104; 10.1038/nphoton.2012.141) match. Notices found on records: ref. 31 (a correction, doi:10.1038/s41578-018-0028-5), ref. 37 (an erratum, doi:10.7566/jpsj.94.118001), ref. 51 (a correction, doi:10.1038/s41567-024-02699-3). Their scope was not read in this phase (see priority).

### Detailed entries

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 22 Yu et al., PRMaterials 8, 064402 (2024) | comparison/benchmark; basis of the excitation scheme; prior LuFe2O4 SHG results | pp. 7, 11, 14, 27 (SHG details) | matches | none found | high |
| 25 Fujiwara et al., Sci. Rep. 11, 4277 (2021) | theoretical/structural basis: polar Cm charge order, 12.9 µC cm-2 / 16.5°, SHG vs correlation length, high-T analogue of the decorrelated state | pp. 7, 16, 19-22 | matches | none found | high |
| 42 Lee et al., APL 107, 042906 (2015) | source of a key number (v_s = 5.88 nm ps-1) | p. 14 | matches | none found | high |
| 47 Zeiger et al., PRB 45, 768 (1992) | theoretical basis of the DECP argument | pp. 18-19 | matches | none found | high |
| 43 Pizzi et al., ACS Nano 15, 12509 (2021) | sole support for the 100 cm-1 shear/intralayer boundary used in the mode assignment | p. 17 | matches | none found | high |
| 46 Liu et al., pss RRL 11, 1700177 (2017) | one of two supports for the mode assignment (0.85-1.15 THz collective excitation) | p. 18 | matches | none found | high |
| 44 Tan et al., Nat. Mater. 11, 294 (2012); 45 Zhao et al., Nano Lett. 13, 1007 (2013) | source of numbers (43 cm-1, 32 cm-1) in the frequency analogy | p. 17 | matches | none found | medium |
| 48 Rettig et al., PRB 99, 134302 (2019) | precedent for separating charge-order and coherent-lattice dynamics | pp. 18-19 | matches | none found | medium |
| 53 Xu et al., PRL 101, 227602 (2008) | justifies the 1.55 eV Fe2+ → Fe3+ pump | p. 25 | matches | none found | medium |
| 36 Yu et al., Materials 16, 1989 (2023) and 35 Sakagami et al., CrystEngComm 23, 6163 (2021) | basis of sample growth, single-domain claim, SHG tensor ratio | pp. 10, 25; SI pp. 4, 7 | matches | none found | medium |
| 37 Wang et al., JPSJ 94, 094802 (2025) | "previous reports on nominally identical films"; SHG tensor ratio comparison (SI ref. 4) | p. 10; SI p. 7 | matches | erratum (doi:10.7566/jpsj.94.118001) | medium (carries an erratum; scope to be read) |
| 8 Hoang et al., Nat. Commun. 16, 7966 (2025) | supports the contrast with conventional ferroelectrics (photoexcitation reduces polarization faster than ions move) | pp. 4, 23 | matches | none found | medium |
| 51 Amano et al., Nat. Phys. 20, 1778 (2024) | comparison (V2O3 strain-wave-paced transition) | p. 23 | matches | correction (doi:10.1038/s41567-024-02699-3) | low (background comparison; no claim leans on it) |
| 31 Buzzi et al., Nat. Rev. Mater. 3, 299 (2018) | background; ad hoc benchmark | p. 8; P-23, P-24 | matches | correction (doi:10.1038/s41578-018-0028-5) | low |

### Background references (low priority, one line)

All records match; no notices on any of them except as listed above: 1-7, 9-21, 23, 24, 26-30, 32-34, 38-41, 49, 50, 52, 54, 55. Ref. 29 is an arXiv preprint (2607.09425, 2026), cited for electric-field and current-pulse reversal of the polarization (background, not used by any claim). Refs. 40, 41, 54, 55 and 38, 39 are instrument/facility references. Ref. 30 (Itoh et al., THz SHG on LuFe2O4) and ref. 22 are cited together for the statement that prior ultrafast work could not resolve the structure.

### Incomplete or placeholder citations in the text

None found. Every superscript in the text has a list entry; the SI has its own four references. The text uses "ref. 22" in Methods (SHG setup) consistently with the list.

### Relevant uncited work

- Picosecond acoustics: Thomsen et al., Phys. Rev. B 34, 4129 (1986), the standard treatment of strain pulses launched at an absorbing surface and their detection; relevant because the "~15 ps lattice time" is film-thickness/sound-velocity limited (claim B-01 to B-03; P-23). To be opened in Phases 4/7.
- Coherent-phonon generation beyond the DECP/ISRS dichotomy: Merlin, Solid State Commun. 102, 207 (1997), and Stevens, Kuhl, Merlin, Phys. Rev. B 65, 144304 (2002), relevant because the paper uses the cosine/sine phase as "independent support for the displacive assignment" (D-02; P-27). To be opened in Phases 4/7.
- Fiebig et al. (2005), a review of SHG as a probe of electronic and magnetic structure, relevant to what an SHG intensity change represents (P-26).

These three are named as benchmarks only. A named source I do not open in this run stays marked as unverified judgement.

## Reading list for Phase 4 (fixed at the end of Phase 2; see `02_claims_registry.md`)

Refs. 22, 25, 42, 43, 44/45, 46, 47, 48, 53, 36/37 (with erratum), and the ad hoc benchmarks Thomsen 1986 and Stevens-Kuhl-Merlin 2002.
