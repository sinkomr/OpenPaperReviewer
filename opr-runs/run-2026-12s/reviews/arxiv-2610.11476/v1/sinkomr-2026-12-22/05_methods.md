# Phase 5: Methods deep-dive

## Topic 1: The automated end station

**What the paper does.** Describes an air robot, a transfer chamber pumped to 10^-5 Pa, a vacuum robot, gate valves and computer control, ending in a 10^-7 Pa main chamber (p. 3, Fig. 2). Gives a rate of about 100 spectra a day (pp. 3-4).

**What standard practice requires.** An account of unattended operation: run length, spectra acquired, failures and interventions (unverified judgement, P-25).

**Assessment.** Sound as a description of hardware and sequence. Gap on performance: no run record, repeatability or failure rate.

**Claims affected.** B-01, B-04, B-05, B-06, B-07, E-04.

**What would close it.** A time-stamped log of a multi-day unattended run.

## Topic 2: Soft X-ray absorption measurement and calibration

**What the paper does.** Shows B K and N K spectra in arbitrary units on a 10 um grid (Fig. 1). Gives no detection mode, flux normalisation, energy step or resolution, energy calibration, incidence angle, polarisation, dwell time or spot size.

**What standard practice requires.** At least detection mode, normalisation and background treatment; ref. [37] states total electron yield and a step-function correction for its own spectra [C-001]. Angle and polarisation matter for anisotropic h-BN (unverified judgement). The BL08U description read for this review concerns an XPS station [C-002].

**Assessment.** Gap. Without these, the spectra cannot be reproduced or compared quantitatively.

**Claims affected.** B-03, B-06, B-08, D-04, D-05.

**What would close it.** An acquisition-parameter table for Figs. 1 and 5.

## Topic 3: Data model and provenance

**What the paper does.** Files in ARIM-mdx, metadata in OMNES, tabular or JSON, value and unit separated, relational links drawn as a graph (pp. 4-5, Fig. 3).

**What standard practice requires.** A published schema and an example record; for FAIR, persistent identifiers, access protocol, vocabularies and licence [C-003].

**Assessment.** The choices named (separate units, metadata layer over heterogeneous files, explicit links) are sound. Gap: no schema, record, access route or worked trace; Fig. 3 mixes causal steps with attribute links.

**Claims affected.** C-03, C-04, C-05, C-07, E-01.

**What would close it.** The schema, typed edge definitions and one real trace.

## Topic 4: Spectral classification and projection of measured data

**What the paper does.** Takes four embedding methods of calculated spectra from [37] and treats them as "black boxes" (p. 6); plots three stars in a UMAP map (Fig. 5) with no processing description.

**What standard practice requires.** The preprocessing of measured spectra, the transform into the fitted embedding, tests on independent data and a rejection criterion. Ref. [37] states background correction, resolution alignment and UMAP settings [C-001].

**Assessment.** Gap. The present paper omits the steps on which the placement depends.

**Claims affected.** D-05, D-06, D-07, D-08.

**What would close it.** The procedure, the three spectra, and blind tests including out-of-class samples.

## Topic 5: Provenance of the experimental data shown

**What the paper does.** States PIONEER measured the Fig. 5 stars (p. 6 and caption). Fig. 1 names no instrument.

**What standard practice requires.** Each new measurement identified and shown, and reused data credited.

**Assessment.** Gap. The Fig. 5 stars lie 0.1 to 0.2 units from the measured-data positions already published in ref. [37] Fig. 7 [C-001], which similar spectra of the same materials could also give, although one spectrum in ref. [37] moves by 0.3 to 1.1 units with its background correction alone (Fig. S4e); reuse is not confirmed; only the calculated data are credited to [37].

**Claims affected.** D-05, C-05, E-01.

**What would close it.** Spectrum files with dates, beamline and OMNES records; a corrected credit if the points come from [37].

## Topic 6: Availability

**What the paper does.** No data or code statement. OMNES access is not described.

**What standard practice requires.** A location for the data behind the figures, or a reason why not [C-003].

**Assessment.** Gap.

**Claims affected.** D-05, C-05, C-07.

**What would close it.** A deposit with identifiers.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability for figures | departs | Topic 6 |
| P-2 | Code and OMNES rebuildable | departs | Topics 3, 6 |
| P-3 | Uncertainty on performance numbers | departs | B-04, E-04 |
| P-4 | Energy and instrument calibration | departs | Topic 2 |
| P-5 | Case where identification fails | departs | D-06 |
| P-6 | Ordinary alternatives tested | departs | D-08 |
| P-7 | Processing steps described | departs | Topic 4 |
| P-8 | Unprocessed spectra shown | departs | D-05 |
| P-9 | Robustness to processing choices | not enough detail to tell | D-03, D-06 |
| P-10 | Evidence in proportion | departs | D-07, D-08 |
| P-11 | Independent lines of evidence | departs | E-01 |
| P-12 | Conclusions match results | departs | E-04, E-05 |
| P-13 | Values beyond established limits | complies | B-02, B-04 |
| P-14 | Same sources and samples everywhere | departs | D-02, D-05 |
| P-15 | Numbers follow from one another | complies | B-04 |
| P-16 | Figures show what text says | departs | B-08, C-04 |
| P-17 | New data differ from published data | not enough detail to tell | D-05; Topic 5 |
| P-18 | Numbers of spectra stated | departs | B-05, D-05 |
| P-19 | Selection of shown data disclosed | not enough detail to tell | B-06, B-08 |
| P-20 | XAS detection and normalisation | departs | Topic 2 |
| P-21 | Angle and polarisation for h-BN | departs | D-04; Topic 2 |
| P-22 | Projection of measured spectra described | departs | Topic 4 |
| P-23 | Tested out-of-class criterion | departs | D-08 |
| P-24 | FAIR identifiers, licence, protocol | departs | C-07; Topic 3 |
| P-25 | Unattended run and success rate | departs | Topic 1 |

## Effect on verdicts

No verdict changed.
