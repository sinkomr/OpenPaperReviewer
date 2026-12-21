# Phase 1: Checklist and reference triage

Date: 2026-12-15. Mode: standard; no user concerns were given.

## Part A: Checklist

Technique cards: no technique cards installed (ablation). The techniques used in the paper, all of which count as techniques with no card: pulsed laser deposition of YBCO on MgO(001); X-ray diffraction (theta-2theta, Cu K-alpha); FIB cross-sectioning with (HAADF-)STEM; four-point resistance measurement in a PPMS DynaCool-14T; continuous visible-laser illumination of the sample in the cryostat (400-900 nm, 532 nm power series); magnetoresistance at 9 T with illumination; derivative (dR/dT) analysis of transition curves.

Core cards used, with every item: availability, uncertainty, controls, processing, evidence, consistency, statistics (card paths: references/checklists/core/<name>.md). No card item was dropped as inapplicable. Two were applied in an adapted form and say so below.

### Items from the core cards

| Item | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available and where? | C-AVAILABILITY 1 | Data availability statement (p. 12); Figs. 2-5 |
| P-2 | Is the analysis (Tc extraction, derivatives, c-axis fraction) described well enough to repeat? | C-AVAILABILITY 2 | Tc definitions p. 4; Supplementary Note 1 (missing) |
| P-3 | Does each reported quantity (Tc, Rn, power density, lattice parameter) carry an uncertainty and a method for it? | C-UNCERTAINTY 1 | Every Tc and Rn in text and Figs. 1-5; power values; lattice parameters |
| P-4 | Are uncertainties carried into derived quantities (c-axis fraction, penetration fractions)? | C-UNCERTAINTY 2 | 99.95%; "one-fourth"; strain inference |
| P-5 | Is calibration described: laser power density, temperature sensor, XRD alignment? | C-UNCERTAINTY 3 | Laser calibration (Fig. S2); PPMS thermometry; XRD lattice parameters |
| P-6 | Is there a comparison in which the claimed effect should be absent, and is it absent there? | C-CONTROLS 1 | Dark curves; 9 T dark control; thermometry control; substrate-only or non-superconducting control |
| P-7 | Protection against expectation: randomized or recorded order of power settings, history, blinding (adapted: in a physics measurement the issue is measurement order and thermal history, not blinding) | C-CONTROLS 2 | Order and history of the power and wavelength series |
| P-8 | For each headline interpretation, is every ordinary alternative tested by a measurement (sample heating, thermometry offset, optical absorption, photoconductivity, substrate)? | C-CONTROLS 3 | H2, H3, H5, H6, H7 |
| P-9 | Is every step from raw data to plotted Tc described (extrapolations, smoothing, derivative)? | C-PROCESSING 1 | Figs. 1g, 2d, 2g, 3c, 4 |
| P-10 | Are unprocessed data (R-T files) shown or available for the key results? | C-PROCESSING 2 | Figs. 2e, 3b |
| P-11 | Do the features survive reasonable changes in how Tc is extracted? | C-PROCESSING 3 | Dome I and II in the three Tc definitions |
| P-12 | For tier-3 claims is the evidence stronger than for routine results? | C-EVIDENCE 1 | H1, H2, H3, H6 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Mechanism claims H2, H5, H6 |
| P-14 | Does each conclusion in the abstract and summary correspond to a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; pp. 10-11 |
| P-15 | Does any quoted or plotted value lie beyond an established limit or far beyond others' values? | C-EVIDENCE 4 | Tc suppression of 15 K at about 0.4 W cm-2; Rn changes of 30 % at 90 K |
| P-16 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | Pristine Tc, Rn across Figs. 1-4; stated numbers vs figures |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | Photon energies, penetration fraction, spot area |
| P-18 | Does each figure show what the text says it shows? | C-CONSISTENCY 3 | Figs. 2e, 2g, 4a, 5; Fig. 1e labels |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 4 0 T curves vs Figs. 2e and 3b |
| P-20 | Number of independent samples and the unit of replication | C-STATISTICS 1 | One film per thickness; repeat cool-downs |
| P-21 | Effect sizes with uncertainties, conclusions worded to match | C-STATISTICS 2 | 0.4-1 K Dome I; 0.1-0.4 K wavelength effect |
| P-22 | Analysis choices disclosed (which curves are shown, which powers measured, omitted points) | C-STATISTICS 3 | Missing 833 mW cm-2 point in Fig. 2g; the 47 K curve in Fig. 2e |
| P-23 | Is the scatter consistent with the measurement (smooth curves, no point scatter)? | C-STATISTICS 4 | Fig. 2g, 3c point-to-point behaviour; smooth line in Fig. 5 |

### Ad hoc items (technique with no card, tagged `ad hoc`)

The technique that matters to the headline claims is continuous-wave laser illumination during transport measurements of an oxide superconductor. Items tagged `ad hoc`:

| Item | Question | Source and benchmark | Applies to |
|---|---|---|---|
| P-24 | Is the film temperature under illumination known (sensor on or thermally anchored to the film, or the film's own resistance used as a thermometer), and is the offset from the nominal temperature estimated at each power? | ad hoc. Benchmark: El Hage et al., Phys. Rev. Lett. 132, 066001 (2024), whose protocol illuminates, switches the light off and waits 30 min "to allow for thermalization" before measuring (C-020, opened, full text). The need to compare the sample temperature with the sensor temperature is the reviewer's judgement | Figs. 2, 3; H1, H3 |
| P-25 | Is persistence or reversibility of the light-induced change tested (dark Tc after illumination; relaxation on warming), as the photodoping literature the paper cites would predict for an oxygen mechanism? | ad hoc. Benchmarks: Kudinov et al., Phys. Rev. B 47, 9017 (1993) (C-019, abstract) and El Hage 2024 (C-020) | Dome I mechanism (H5) |
| P-26 | When comparing wavelengths, are the incident and absorbed power or photon flux stated and reconciled with the sample's reflectivity at each wavelength, and is the beam profile on the sample stated? | ad hoc. Benchmark: none found that states this standard; marked as unverified judgement | Fig. 2b-d; spot of 5.9 mm radius |
| P-27 | For the 9 T experiment, are a dark 9 T curve and the field orientation given, so that the two-feature derivative can be assigned to illumination rather than to the intrinsic vortex-state transition? | ad hoc. Benchmark: none found; marked as unverified judgement | Fig. 4a |
| P-28 | Is the oxygen content of the films determined by a method independent of the claims (calibrated c-axis parameter, Hall coefficient, Tc against doping), with lattice-parameter uncertainty and sample-height correction? | ad hoc. Benchmark: none opened; marked as unverified judgement | "optimally doped"; c-axis values; strain inference |

### Concerns from the user

None (standard review).

## Part B: Reference triage

Record check for all 23 references was run with `scripts/verify_citations.py` on a list of Crossref DOIs that I located by bibliographic search (the paper's reference list carries no identifiers). Result: 23 matches (first author, year and, where the reference gave a title, the title agree). No correction, expression of concern or retraction was reported for any record; the OpenAlex records read for the references used in Phase 3 show `is_retracted` false. Abstract text was read via the OpenAlex records for refs 2, 4, 5, 6, 7, 8, 10, 11, 12, 14, 15, 16, 17, 18, 19, 20, 21, 22 and 23; the full text of ref. 20 was opened (Nature, open access). Refs 3 and 9 could be confirmed only as records (publisher abstract elided, publisher page blocked), and for refs 1 and 13 no abstract was returned, so those four were confirmed as records only. Publisher pages for refs 7, 14 and 21 (APS, AIP) returned a bot check, so those were read at abstract level only.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 3 Cava et al., Physica C 156, 523 (1988) | Source of a number (delta = 0.07 gives 92 K; delta > 0.55 kills superconductivity); also cited for oxygen sensitivity of Tc | p. 2; p. 10 (with 4, 5) | matches | none found | medium (tier-1 background claim A-02); on the reading list because the source supplies a number |
| 4 Talantsev et al., APL 104, 242601 (2014) | One of several supports: oxygen/doping dependence of Tc and Jc | p. 2; p. 10 | matches | none found | low |
| 5 Deutscher, APL Mater. 2, 096108 (2014) | One of several supports (same) | p. 2; p. 10 | matches | none found | low |
| 6 Jorgensen et al., PRB 36, 3608 (1987) | Background: vacancies in chain site O(1) | p. 2 | matches | none found | low |
| 7 Hartman, PR Materials 3 (2019) | Source of numbers (formation energies 1.35-1.91 eV) and basis of two mechanism steps (vacancy excitation by visible light; 900 nm defect level) | p. 2; p. 10 | matches (citation lacks the article number 114806) | none found | high |
| 8 Filippetti et al., PRB 78, 233103 (2008) | Background: vacancy ordering in chains | p. 2 | matches | none found | low |
| 9 Markowitsch et al., Physica C 405, 173 (2004) | Sole outside support for "also confirmed in previous work" of Dome I; one of several for photoinduced Tc enhancement | p. 2; p. 10 | matches | none found | high |
| 10 Federici et al., PRB 52, 15592 (1995) | One of several supports for photoinduced superconductivity by oxygen-vacancy defects | p. 2 | matches | none found | medium |
| 11 Markowitsch et al., SUST 22, 034011 (2009) | One of several supports (same) | p. 2 | matches | none found | medium |
| 12 Kaiser et al., PRB 89, 184516 (2014) | Support for transient photoinduced superconductivity and apical-mode resonance | p. 2 | matches | none found | medium |
| 13 Hu et al., Nat. Mater. 13, 705 (2014) | Same | p. 2 | matches | none found | medium |
| 14 Tolpygo, PRB 53, 12462 (1996) | Cited for resonant phonon modes (p. 2) and for oxygen-vacancy formation "in the visible laser range" as a corroboration of the mechanism (p. 11) | p. 2; p. 11 | matches | none found | high |
| 15 Hussey, JPCM 20, 123201 (2008) | Basis of a method: T* from deviation from linear resistivity | p. 4 | matches | none found | low |
| 16 Solovjov et al., Sci. Rep. 9, 9274 (2019) | Same | p. 4 | matches | none found | low |
| 17 Tafuri and Kirtley, Rep. Prog. Phys. 68, 2573 (2005) | Background for weak-link I-V behaviour | p. 6 | matches | none found | low |
| 18 Il'in et al., Phys. Status Solidi C 2, 1680 (2005) | Support for "hot spots under light illumination" | p. 7 | matches | none found | medium |
| 19 Stockhausen et al., SUST 25, 035012 (2012) | Same | p. 7 | matches | none found | medium |
| 20 Yang et al., Sci. Rep. 5, 11504 (2015) | Sole support for the inference "low concentration of oxygen defects" | p. 7 | matches | none found | high |
| 21 Li et al., J. Appl. Phys. 80, 2929 (1996) | Source of a number (penetration depth 70-80 nm at 532 nm) that carries the Fig. 4 interpretation | p. 9 | matches | none found | high |
| 22 Kadin et al., PRL 65, 3193 (1990) | Theoretical basis for photon-induced vortex-antivortex pairs | p. 9; p. 10 | matches | none found | medium |
| 23 Walko et al., SUST 7, 246 (1994) | Same (experiment) | p. 9; p. 10 | matches | none found | medium |
| 1, 2 Arpaia et al. (2015, 2017) | Background: YBCO nanowire detectors | p. 2 | matches | none found | low |

Background references (1, 2, 4, 5, 6, 8, 15, 16, 17): records match, no notices; none carries a claim that a headline depends on. No record failed the check and none was not found.

Incomplete or placeholder citations in the text: none of the "[ref]" kind. Defects found: "PDF card PDF card 97-064-7653" (duplicated words, p. 3); the main text cites "Figs. 4(a) and S6" for magnetic-field data where S6 is the I-V classification (p. 8); the citation of ref. 7 has no article number; Fig. S7 is listed but never cited in the text; the Fig. 4 caption labels the two panels "(a)" and "(b)" and also "(a)" inside the sentence.

Relevant work the paper does not cite (each opened in this run; see citations table):
- Kudinov et al., Phys. Rev. B 47, 9017 (1993), doi:10.1103/PhysRevB.47.9017: persistent photoconductivity and metastable photoinduced superconductivity in YBa2Cu3O6+x films, persisting below 270 K; bears on whether a photo-induced oxygen or hole-transfer mechanism (Dome I) should leave a persistent change.
- El Hage et al., Phys. Rev. Lett. 132, 066001 (2024), doi:10.1103/PhysRevLett.132.066001 (arXiv:2310.02761): illumination effects in oxygen-deficient YBCO, whose introduction states that persistent photoconductivity and photosuperconductivity "vanish in samples with optimum oxygen stoichiometry"; bears on the paper's pairing of "optimally doped" films with an oxygen-optimization mechanism.
