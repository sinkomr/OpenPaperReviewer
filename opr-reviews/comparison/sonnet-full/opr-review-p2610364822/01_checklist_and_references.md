# Phase 1: Checklist and reference triage

## Part A: Checklist

### Cards selected

Core cards (all seven; paths relative to `skill/references/checklists/`): `core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards whose "applies when" line matches (read through the folder indexes `physics/condensed-matter/INDEX.md` and `physics/methods/INDEX.md`):

- `physics/condensed-matter/superconductivity.md` (CL-SUPERCONDUCTIVITY): the paper reports Tc, diamagnetic shielding, critical fields and critical currents.
- `physics/condensed-matter/transport.md` (T-TRANSPORT): R(T,H), V(I) curves, resistivity.
- `physics/condensed-matter/magnetometry.md` (T-MAGNETOMETRY): SQUID M(T), M(H), superconducting screening.
- `physics/condensed-matter/electron-microscopy.md` (T-ELECTRON-MICROSCOPY): grain size and spacing from SEM (items for SEM only).
- `physics/condensed-matter/composition-analysis.md` (T-COMPOSITION-ANALYSIS): nominal compositions and Nb/Cu solubility are used as if they were the sample compositions.
- `physics/condensed-matter/quantum-transport.md` (T-QUANTUM-TRANSPORT): interference oscillations with a stated period (item 3 only).
- `physics/methods/model-fitting.md` (T-MODEL-FITTING): fit of Eq. 45/55 to Ic(H).
- `physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): two samples reported out of more than 50 prepared.
- `physics/methods/sample-environment.md` (T-SAMPLE-ENVIRONMENT): magnet remanent field, field at the sample, ZFC/FC protocols.

Dropped as plainly not applicable: from superconductivity none; from transport items 3 and 4 (Hall effect; the Hall sensor is used as a field probe only); from magnetometry items 2 to 5 (background, contamination, detection limit, normalisation are not what the claims turn on; the shielding fraction is not claimed); from electron microscopy items 1 to 4 (no TEM or diffraction; SEM preparation is mentioned only in passing); from composition analysis items 2 to 5 and 7 (no ICP, EPMA or SIMS was used); from quantum transport items 1, 2, 4 to 7 (no semiconductor devices); from model fitting items 2, 5, 7, 8 (no fit output is shown, so correlations, model comparison, uncertainties and instrument response cannot be asked of it); from reproducibility items 4 to 7 (partly covered under items 1 to 3); from sample environment items 4 and 5; cards for crystal growth and low-noise electronics were considered and not used (growth is by melting and its relevant items are covered by P-44 to P-46; no lock-in claim depends on noise-floor data beyond P-33).

Techniques used in the paper with no card: ac susceptibility of granular superconductors (cards cover dc magnetometry only; see ad hoc items P-50, P-52); critical-current oscillations and effective-medium theory of a Josephson-coupled 3D granular network (P-47 and P-51); arc/RF-levitation melting of Cu-Nb alloys (no card; partly covered by P-44 to P-46).

### Items

Core cards.

| Id | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | all results; no statement in the paper |
| P-2 | Is the analysis described well enough to redo it (fit, J_c, xi, lambda, E_J)? | C-AVAILABILITY 2 | Secs. II.II, II.III, III |
| P-3 | Does each reported quantity have an uncertainty? | C-UNCERTAINTY 1 | Tc, fields, Ic, J_c, periods |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | xi, kappa, E_J, a, d |
| P-5 | Is calibration of each instrument described? | C-UNCERTAINTY 3 | Hall sensor, magnet, thermometry |
| P-6 | Is there a control comparison where the effect should be absent? | C-CONTROLS 1 | Ic(H) oscillations; pure Nb, pure Cu |
| P-7 | Protection against expectation (blind, fixed analysis)? | C-CONTROLS 2 | choice of exponent, H_1, criterion |
| P-8 | Is each ordinary alternative tested by measurement? | C-CONTROLS 3 | double transition, oscillations, phase randomisation |
| P-9 | Is every processing step from raw data to plotted value described? | C-PROCESSING 1 | Ic extraction, Hc definitions, normalisation of R |
| P-10 | Is unprocessed data shown alongside processed? | C-PROCESSING 2 | Ic(H) |
| P-11 | Do features survive reasonable processing changes? | C-PROCESSING 3 | voltage criterion, exponent 1/2 vs 2 |
| P-12 | Is evidence in proportion to the size of the claim? | C-EVIDENCE 1 | "unprecedented", quantum interference |
| P-13 | More than one independent line of evidence per headline? | C-EVIDENCE 2 | oscillations, double transition |
| P-14 | Does each conclusion match a result stated no more strongly? | C-EVIDENCE 3 | abstract, Conclusion |
| P-15 | Any value beyond established limits? | C-EVIDENCE 4 | Hc2 15 kOe, Hc1 400 Oe, rho 1e-24, kappa |
| P-16 | Same quantity, same value everywhere? | C-CONSISTENCY 1 | sample ids, fields, grain size, anneal time |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | Eqs. 5, 12, 17-20, 26, 48, 59-62 |
| P-18 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 9, 12, 17, 18; missing figures |
| P-19 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. 3-6, 14-15, 17-18 |
| P-20 | Sample size and unit of replication stated? | C-STATISTICS 1 | two samples |
| P-21 | Effect sizes with uncertainties, not only thresholds? | C-STATISTICS 2 | oscillation amplitude |
| P-22 | Analysis choices disclosed? | C-STATISTICS 3 | cut-off 1e-7 V, exponent change |
| P-23 | Scatter fits the measurement? | C-STATISTICS 4 | Figs. 16-18 |

Technique cards.

| Id | Question (short) | Source | Applies to |
|---|---|---|---|
| P-24 | Zero resistance with four terminals, residual value in ohms? | CL-SUPERCONDUCTIVITY 1 | Figs. 14-15 |
| P-25 | Shielding fraction with volume, demagnetising correction, known field? | CL-SUPERCONDUCTIVITY 2 | Figs. 1-6 |
| P-26 | A bulk thermodynamic signature at the resistive Tc? | CL-SUPERCONDUCTIVITY 3 | no heat capacity |
| P-27 | Definition of each Tc and agreement between probes? | CL-SUPERCONDUCTIVITY 4 | Tc, TcJ from M(T), chi', R(T) |
| P-28 | Response to field and current; criteria for critical field and current | CL-SUPERCONDUCTIVITY 5 | Figs. 7-9, 16-18 |
| P-29 | Which phase superconducts (Nb, alloyed Nb, impurity)? | CL-SUPERCONDUCTIVITY 6 | 8.2 K vs 9.25 K |
| P-30 | Terminals, contacts, ohmic behaviour? | T-TRANSPORT 1 | all transport |
| P-31 | Conversion from resistance to resistivity, geometry? | T-TRANSPORT 2 | Eqs. 19-20 |
| P-32 | Uniform current distribution; contact-pair independence? | T-TRANSPORT 5 | strip, 100 mA |
| P-33 | Excitation level, frequency, heating? | T-TRANSPORT 6 | R(T) "ac"; V(I) up to 0.2 A |
| P-34 | Moment from detector signal, size, orientation, mounting? | T-MAGNETOMETRY 1 | M(T), M(H) |
| P-35 | Demagnetising field and shape? | T-MAGNETOMETRY 6 | strip in perpendicular field; Hc1 values |
| P-36 | Quantities from M(T) and chi(T): definition, protocol? | T-MAGNETOMETRY 7 | TcJ definitions |
| P-37 | How much of the sample was examined by SEM? | T-ELECTRON-MICROSCOPY 5 | grain statistics |
| P-38 | SEM conditions, signal, charging? | T-ELECTRON-MICROSCOPY 6 | grain sizes |
| P-39 | Is composition measured on the reported samples? | T-COMPOSITION-ANALYSIS 1 | nominal Nb wt%, solubility |
| P-40 | Sampled volume; phase specificity; consistency across points? | T-COMPOSITION-ANALYSIS 6 | cocoon effect, strip location |
| P-41 | Is the model form justified and fully stated? | T-MODEL-FITTING 1 | Eq. 45, 54, 55 |
| P-42 | Are residuals and goodness of fit shown? | T-MODEL-FITTING 4 | missing figure |
| P-43 | Fixed, tied or bounded parameters and their basis? | T-MODEL-FITTING 6 | R, lambda_j, zeta, H_1 |
| P-44 | Samples made, measured, showing the effect; best vs typical? | T-REPRODUCIBILITY 1 | >50 made, 2 shown |
| P-45 | Independent preparations or pieces of one? | T-REPRODUCIBILITY 2 | 10-01, 11-02 |
| P-46 | Spread related to measured properties of each sample? | T-REPRODUCIBILITY 3 | Hc1J across samples |
| P-47 | Period against enclosed area, with area and uncertainty? | T-QUANTUM-TRANSPORT 3 | 24 Oe, Eqs. 57-62 |
| P-48 | Field at the sample; remanent field corrected? | T-SAMPLE-ENVIRONMENT 1 | Hall sensor, 0.21 Oe |
| P-49 | Full thermal and field history, ZFC/FC protocol? | T-SAMPLE-ENVIRONMENT 2 | M(T), chi(T), V(I) |

Ad hoc items (benchmark source for each; verified in Phase 7).

| Id | Question | Source | Benchmark |
|---|---|---|---|
| P-50 | For ac susceptibility of a granular superconductor, is the intergranular (second) step shown to depend on the ac amplitude as well as on dc field, with a stated criterion for each step? | ad hoc | F. M. Araujo-Moreira et al., J. Appl. Phys. 80, 3390 (1996), doi:10.1063/1.363204 |
| P-51 | For a claimed oscillation of Ic(H) in a 3D random granular network, does the model reproduce a central peak and a decay set by the sample penetration depth, and is the oscillation period shown to follow from a flux-quantum area that is consistent with the microstructure? | ad hoc | Raboutou, Peyral, Rosenblatt, AIP Conf. Proc. 58, 272 (1980), doi:10.1063/1.32153 and Phys. Rev. Lett. 45, 1035 (1980), doi:10.1103/PhysRevLett.45.1035 |
| P-52 | Are critical-state models used to interpret chi(T) with their assumptions stated (field range, geometry, Jc(H))? | ad hoc | D.-X. Chen and R. B. Goldfarb, J. Appl. Phys. 66, 2489 (1989), doi:10.1063/1.344261 |

No user concerns (standard review).

## Part B: Reference triage

Record checks: `scripts/verify_citations.py` was run on the 25 references that carry or could be given a DOI or arXiv identifier (output in the work folder, `verify_phase1.txt`). The identifiers for references that print none were found by me from Crossref and OpenAlex searches on the printed author, journal, volume and page; the records matched the printed first author, year, journal, volume and pages. All 25 records matched, and none carries a correction or retraction notice according to the script. A "matches" for these records therefore checks that the reference exists as printed, not that the cited work supports the sentence.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [1] Onnes (Leiden Commun. 1911, 1922) | Source of the number Tc(Nb bulk) = (9.25 ± 2.02) K, the baseline for the Tc-suppression argument | Sec. II.I; Sec. III | not found in Crossref (historical communication); not checked | none found | high |
| [16] de Almeida et al., J. Electr. Electron. Eng. 3(2), 2024 | Sole support for the microstructure, the cocoon effect and the sample photographs/SEM images | Intro; Secs. II.I, II.II, III | mismatch: the record found is an SSRN preprint (doi:10.2139/ssrn.4797006) with the same title and authors; the printed journal DOI "10.33140/JEEE" is truncated and the journal article was not found | none found | high |
| [18] Kulkarni et al., Int. J. Hydrogen Energy 37, 19092 (2012) | Cited for "intrinsic Josephson effect" in layered perovskites (Intro) and, in captions, for the photographs and SEM images (apparently meant to be [16]) | Intro; captions on pp. 4-6 | matches (record exists) but the title is a fuel-cell anode paper | none found | high |
| [23] Rosenblatt et al., AIP Conf. Proc. 58, 33 (1980) | Theoretical basis of Eqs. 38-45 and of the whole interpretation | Intro; Secs. III, V | matches: "Phase ordering and structural disorder in bulk granular superconductors" (Rosenblatt, Peyral, Raboutou) | none found | high |
| [34] H. H. Wen et al., PRL 82, 410 (1999) | One of two supports for a two-step transition from Josephson coupling | Sec. II.II | matches (title: Josephson-coupling origin for the upward curvature of the pseudo-upper-critical field in Bi2Sr2-xLaxCuO6+d crystals) | none found | medium |
| [35] O. F. de Lima et al., Europhys. Lett. 51, 174 (2000) | Second support for the same statement | Sec. II.II | not found in Crossref searches; not checked | not checked | medium |
| [36] Deutscher and de Gennes, Proximity effects (1969) | Basis of Eqs. 6-8, 11-12, proximity statements, "Hc" in normal metal | Secs. II.II, III (10 citations) | book chapter; not checked | - | medium |
| [38] Lynton; [39] Blatter et al.; Table 2 | Source of lambda_0 values used in Eq. 17 | Sec. II.II | [39] matches; [38] book, not checked | none found | medium |
| [42] L. M. Larrimore, web page | Source of rho_Cu = 2.12e-9 Ohm cm used in Eq. 26 | Sec. II.III | URL points to a site root; not found | - | medium |
| [44] Lawrence and Doniach, Proc. 12th LT Conf. (1971) | Cited for the Hamiltonian of Eq. 27 | Sec. III | conference proceedings; not checked | - | medium |
| [45] Chen and Goldfarb; [46] Araujo-Moreira et al. | Critical-state models of chi | Sec. III | both match | none found | medium |
| [47] Bean and Livingston, PRL 12, 14 (1964) | Cited as "The Bean Model [47]" | Sec. III | matches, but the title is "Surface Barrier in Type-II Superconductors" | none found | medium |
| [21] Itzler et al., PRB 49, 6815 (1994) | Comparison system (ac susceptibility of wire networks) | Intro | matches | none found | medium |
| [24], [25], [26], [14], [13], [15] | Cu-Nb phase diagram, solubility numbers | Secs. II.I, II.II | [14],[24],[25],[26] match; [13],[15] books | none found | medium |
| [37] Abrikosov, [40] Schmidt, [41] Maxwell, [43] Kittel | Theory used for kappa, resistivity | Secs. II.II, II.III | historical/book; not checked | - | low |

Background, low priority, one line: [2] Onnes and Tuyn (not checked), [3] Flokstra et al. PRL 120, 247001, [4] Chen et al. PRB 96, 020506, [5] Gedik arXiv:cond-mat/0306639, [6] Barba-Ortega et al., [7] Drees et al. Nat. Commun. 5, 5731 (record matches; subject is magnetic excitations in cobalt oxides, not superconductivity), [8] Bozat and Gedik, [9] Palau (conference talk, not checked), [10] Nanowerk news item (not a scholarly source), [11] Miyata et al. Nat. Mater. 14, 775 (record matches; the printed reference has no DOI), [12] newsletter item (not a scholarly source), [17] Bednorz and Müller, [19] Buisson et al., [20] Abilio et al., [22] Cardoso thesis (listed but not cited in the text), [27]-[33], [31] Giffard et al. All records that could be looked up match as printed; none carries a notice. Records not checked: [1], [2], [9], [10], [12], [13], [15], [22], [27]-[29], [33], [35]-[38], [40]-[44].

Incomplete or placeholder citations in the text: "Ref. [XX]" appears 11 times, standing for figures (the Ic(H) oscillation figure, the Cu20wt%Nb H-T phase diagram) that are absent from the PDF; "Shown in Ref. [18]" in captions on pp. 4-6, where [16] is evidently meant; "see for more details the figure 19" and "figure 26", "graph 25", "graphs of the 5 and 6", "results of the 20 e 21", "equation 55" for the fit (Eq. 54 has exponent 1/2), figures that do not exist or do not match the numbering; "Hc1J = H" with a missing symbol; [22] is never cited in the text.

Relevant work not cited that a reader would expect, with a named source: the clean-niobium parameters, for the comparison of xi, lambda and kappa made in Sec. II.II: "Niobium in the clean limit: An intrinsic type-I superconductor", Phys. Rev. B 106, L180505 (2022), doi:10.1103/physrevb.106.l180505 (opened in Phase 3 at abstract level) and "Niobium's intrinsic coherence length and penetration depth revisited using low-energy muon spin spectroscopy and secondary-ion mass spectrometry", Phys. Rev. B 113 (2026), doi:10.1103/2nsw-n8gf (abstract). Also the earlier experimental work on critical current versus field in 3D granular assemblies by the same group as [23] (Raboutou et al., PRL 45, 1035 (1980), doi:10.1103/PhysRevLett.45.1035; AIP Conf. Proc. 58, 272 (1980), doi:10.1063/1.32153), relevant to the paper's statement that its oscillations are "unprecedented".

## Reading list for Phase 4 (fixed after Phase 2)

[23], [16], [18], [1], [34], [21], [47]. References [35] and [36] could not be reached (see Phase 4).
