# Phase 1: Checklist and reference triage

## Part A: Checklist

There are no user concerns (standard review, automated run).

**Techniques the paper uses:** (1) unpolarized neutron powder diffraction with Rietveld refinement of a magnetic structure (HERMES); (2) unpolarized single-crystal triple-axis elastic diffraction used to look for modulations and extra reflections from the shape and width of the (111) Bragg peak and line scans; (3) unpolarized triple-axis elastic diffuse-scattering maps and line scans, interpreted through a magnetic form factor; (4) magnetization (taken from [22], not measured here); (5) DFT (taken from [22]). Ad hoc items were written for techniques 1, 2 and 3, the ones the headline rests on. None was written for 4 and 5, which are not measured or computed in this paper.

### Core-card items

Items from every core card apply and none was dropped, except that the controls item on randomization and blinding (P-7) is limited to analysis choices, since there are no allocation or subject-level decisions in a diffraction study.

| Id | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | whole paper (no availability statement) |
| P-2 | Is the analysis described well enough to repeat (Rietveld settings, map construction)? | C-AVAILABILITY 2 | Sec. II, III A, III B |
| P-3 | Does each reported quantity carry an uncertainty and a stated origin? | C-UNCERTAINTY 1 | Table I, Fig. 2c, Fig. 4, Fig. 5(h) |
| P-4 | Are uncertainties carried into derived statements (moment comparisons, widths against resolution, ratio plots)? | C-UNCERTAINTY 2 | Sec. III A, III B |
| P-5 | Is the calibration of each instrument and the intensity normalization described? | C-UNCERTAINTY 3 | Sec. II, Figs. 3 to 5 |
| P-6 | Is there a comparison in which the claimed effect should be absent (empty can, nonmagnetic background, paramagnetic reference above T_C)? | C-CONTROLS 1 | Fig. 5 |
| P-7 | Were analysis choices (reference temperature 200 K, normalization point h = 0.3, ring exclusion) fixed in advance or disclosed? | C-CONTROLS 2 | Fig. 5 |
| P-8 | For each interpretation (magnetic origin of the diffuse signal, form-factor broadening as localization, metamagnetism mechanism), is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | Sec. III B, IV |
| P-9 | Is each processing step between raw data and plotted result described (difference maps, normalization, masking)? | C-PROCESSING 1 | Fig. 5 |
| P-10 | Are unprocessed data shown next to processed data for the key results? | C-PROCESSING 2 | Fig. 5(a)-(d) against (e)-(h) |
| P-11 | Do the features survive reasonable changes of the processing choices (reference temperature, normalization point)? | C-PROCESSING 3 | Fig. 5(e)-(h) |
| P-12 | Is the evidence for the exceptional (tier-3) claims stronger than for routine ones? | C-EVIDENCE 1 | no claim was placed at tier 3; applied to the title claim |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | all headline claims |
| P-14 | Does each conclusion in the abstract and Sec. V correspond to a result in the body, stated no more strongly? | C-EVIDENCE 3 | Abstract, Sec. IV, V, title |
| P-15 | Does any value lie beyond established limits or far from reference values? | C-EVIDENCE 4 | µ_Co against DFT and M_sat; a(T) |
| P-16 | Are the same samples and values given everywhere, and does every named sample carry data? | C-CONSISTENCY 1 | Abstract, Sec. II to V |
| P-17 | Can quoted numbers be recomputed from the inputs? | C-CONSISTENCY 2 | Table I, Fig. 2c, Fig. 4 |
| P-18 | Does each figure show what the text says it shows, with readable axes? | C-CONSISTENCY 3 | Figs. 2 to 5 |
| P-19 | Where panels are separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 3(g)-(j), Fig. 5(a)-(g) |
| P-20 | Is the number of independent samples stated for each result? | C-STATISTICS 1 | one crystal, one powder |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Fig. 5(h), Fig. 4 |
| P-22 | Are choices that affect the result disclosed (which scans and temperatures are shown, which h values are left out)? | C-STATISTICS 3 | Fig. 5(h), Fig. 3(b)-(e) |
| P-23 | Is the scatter what the measurement should give? | C-STATISTICS 4 | Fig. 4, Fig. 5(h), Fig. 2(c) |

### Ad hoc items

Benchmarks are cited by the citation ids of the citations table; where no source could be opened the item is marked unverified judgement.

**Technique 1: magnetic Rietveld refinement of unpolarized neutron powder data**

| Id | Question | Benchmark | Applies to |
|---|---|---|---|
| P-24 | With a reported goodness-of-fit χ² of 0.585 to 0.940, are the quoted standard deviations of the moment correctly scaled? (A reduced χ² well below 1 means the weights overstate the noise.) | C-001 (IUCr Rietveld guidelines; its abstract lists e.s.d. calculation and R-value interpretation); statistics of χ² is standard, unverified judgement beyond that | Table I |
| P-25 | Are the impurity phase (Lu2O3), site occupancies and form factor treated and reported, so that the moment is not correlated with the scale factor unseen? | C-001, C-002 | Sec. III A, Table I |
| P-26 | Are noncollinear q = 0 alternatives excluded by a calculated intensity, not by the visual absence of a change? | C-002 (FullProf magnetic-structure method); unverified judgement for the criterion | Fig. 2(b), p. 7 |

**Technique 2: single-crystal search for modulation from Bragg-peak shape and survey scans**

| Id | Question | Benchmark | Applies to |
|---|---|---|---|
| P-27 | Is the instrumental resolution established on a purely nuclear reflection (not computed and combined with an adjustable mosaic), so that a temperature-independent width can be read as "no modulation"? | unverified judgement | Fig. 4(c) |
| P-28 | Is the sensitivity of the survey scans stated (temperature, counting statistics, upper limit on an antiferromagnetic or modulated moment, coverage of the zone)? | unverified judgement | Fig. 3(b)-(e) |

**Technique 3: unpolarized elastic diffuse scattering read through a form factor**

| Id | Question | Benchmark | Applies to |
|---|---|---|---|
| P-29 | Is the magnetic part of the diffuse signal separated from nuclear diffuse scattering (phonon, incoherent, can, sample environment) by polarization analysis, a paramagnetic reference or a field dependence? | C-003 (polarization analysis of thermal-neutron scattering) | Fig. 5 |
| P-30 | Are absorption, normalization and geometry corrections stated for a strongly absorbing plate-like crystal, given that elastic maps are compared across Q? | C-004 (neutron cross sections, including absorption) | Sec. II, Fig. 5 |
| P-31 | Is the energy window of the triple-axis analyzer stated against the fluctuation energy scale, so that a change of the q-dependence is not a change of what part of the dynamics is integrated? | unverified judgement | Sec. II, III B |
| P-32 | Is the q-dependence fitted with a calculated form factor (with a parameter and uncertainty) and with the q-dependence of the susceptibility treated separately? | C-005 (form-factor analysis of a partially delocalized d-electron system) | Fig. 5(h), Sec. III B, IV |

## Part B: Reference triage

Record check: a Crossref record lookup by DOI was done for 33 of the paper's 42 references (listed as `refs_to_verify.json` in the work folder; checked by `verify_citations.py`): 31 matched on first author and year, one was flagged only because the surname was typed without its diacritic ([37]), and one has no registry record ([25]). The record lookup shows no correction or retraction on any of them. The abstract-level reading of the reading-list sources is in Phase 4. DOIs for the Physical Review references were built from journal, volume and article number and then looked up, so a match confirms that the record exists and has the cited first author and year, not that the right article was cited for the sentence.

**Priority high or medium**

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [22] Shiotani et al., Phys. Rev. Mater. 8, 114409 (2024) | source of numbers (T_C, M_sat = 3.43 µB/f.u., DFT moments), of the metamagnetic transition and the ~100 K anisotropy that the paper explains; comparison | Intro p. 3; Sec. II; III A p. 7; IV p. 12 | matches | none in the record | high |
| [36] Tomiyasu et al., Phys. Rev. Lett. 113, 236402 (2014) | basis of the method (form-factor reading of diffuse scattering) | IV p. 12 | matches (first author, year; title not in the reference text) | none | high |
| [26, 27] FullProf | basis of the refinement | II p. 4 | matches | none | medium |
| [30, 31, 32] Mirebeau et al. | comparison: (200) in Tb2Sn2O7 and Gd2Mo2O7, basis of the exclusion of noncollinear states | III A p. 7 | matches (first author, year) | none | medium |
| [39, 40, 41] Goto 1992, Givord 1979, Neznakhin 2020 | theoretical basis of the itinerant-metamagnetism scenario | IV p. 12 | matches | none | medium |
| [33, 34, 35] Bramwell, Clancy, Fennell | comparison: spin-ice diffuse scattering | III B p. 11 | matches | none | low |
| [10, 37, 38] Wakefield, Röntgen, Neves | theoretical basis: flat bands | IV p. 12 | matches ([37] flagged by the script only because the first author's surname was typed without the diacritic; the record reads "Röntgen") | none | low |
| [2, 42] Harris 1997, Ross 2009 | theoretical basis: local anisotropy and frustration | IV p. 12 | matches | none | low |

**Background, low priority.** [1] to [9], [11] to [21], [23], [28], [29]: background or instrument references. Record lookup matched for [1, 3 to 6, 9, 10, 16, 18, 19, 21, 23, 28, 29, 38, 39, 40]. Not found: [25] Phys. Rev. Mater. 9, 124411 (2025): the DOI built from the citation has no registry record (it may be a recent publication not yet indexed, or the identifier may differ). Not checked (no DOI found or no identifier): [7, 8, 11 to 15, 20, 24], among them [24], a conference-meeting proceedings entry (Japan Society of Powder and Powder Metallurgy, spring meeting 2025). None of these carries a claim or number that a headline claim leans on, except that [21, 25] are cited for the existence of related compounds.

**Incomplete or placeholder citations.**
- Sec. III A p. 7: "similar to that obtained from DFT calculations (1.3 µB)" carries no reference, and neither does "Previous DFT calculations have suggested that the Lu site carries a small magnetic moment that is antiparallel to the Co moments". [22] is the likely source and was opened only at abstract level.
- Sec. IV p. 12: "In some itinerant-electron ferromagnets, a finite applied magnetic field can enhance the ferromagnetic moment [39–41]" is cited for itinerant metamagnetism, but [40, 41] are cited next as "conventional" systems with a field dependence unlike LuInCo4; the use of [39–41] is read in Phase 4.

**Relevant work not cited.** The standard way to separate magnetic from nuclear diffuse neutron scattering, uniaxial or XYZ polarization analysis, e.g. Moon, Riste and Koehler, Phys. Rev. 181, 920 (1969) (C-003), is not mentioned, and no polarized-neutron measurement is cited or proposed for the diffuse signal. A reader would expect it because the central claim is that the diffuse scattering is magnetic.

## Citations used in this phase

C-001 McCusker et al., Rietveld refinement guidelines, J. Appl. Cryst. 32, 36 (1999), doi:10.1107/S0021889898009856, access: abstract (OpenAlex record).
C-002 Rodríguez-Carvajal, Physica B 192, 55 (1993), doi:10.1016/0921-4526(93)90108-I, access: metadata (record exists, no abstract available).
C-003 Moon, Riste, Koehler, Phys. Rev. 181, 920 (1969), doi:10.1103/PhysRev.181.920, access: abstract.
C-004 Sears, Neutron News 3, 26 (1992), doi:10.1080/10448639208218770, access: abstract.
C-005 = ref [36], Tomiyasu et al., access: abstract.
C-006 = ref [22], Shiotani et al., access: abstract.
