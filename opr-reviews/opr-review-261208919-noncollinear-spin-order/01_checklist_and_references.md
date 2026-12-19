# Phase 1: Checklist and reference triage

Written in the main agent (no sub-agent tool was available in this session).

## Part A: Checklist

### Cards selected

Core cards (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards whose "Applies when" line matches:

- `references/checklists/physics/condensed-matter/neutron-scattering.md` (T-NEUTRON-SCATTERING): polarized diffraction, magnetic structure, INS.
- `references/checklists/physics/condensed-matter/nmr-musr.md` (T-NMR-MUSR): 1H NMR spectra used to argue about order and short-range correlations.
- `references/checklists/physics/condensed-matter/specific-heat.md` (T-SPECIFIC-HEAT): field- and angle-dependent heat capacity.
- `references/checklists/physics/condensed-matter/magnetometry.md` (T-MAGNETOMETRY): dc magnetization vs field and angle.
- `references/checklists/physics/condensed-matter/phase-transitions.md` (CL-PHASE-TRANSITIONS): phase diagram, field-induced transition, SRO crossover.
- `references/checklists/physics/condensed-matter/exotic-ground-states.md` (CL-EXOTIC-GROUND-STATES): claim of a noncollinear ordered ground state.
- `references/checklists/physics/condensed-matter/spin-resonance.md` (T-SPIN-RESONANCE): a g-factor from ESR is used to exclude a mechanism.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): magnetic-structure refinement with fixed moments and model comparison by R-factor.
- `references/checklists/physics/methods/large-facilities.md` (T-LARGE-FACILITIES): JRR-3 and SNS data.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one natural crystal for neutron work, unstated samples elsewhere.

Techniques used in the paper with no dedicated card: pulsed-field magnetization (covered partly by the magnetometry card; the `quantum-oscillations` card mentions pulsed fields but its subject is oscillations, so it was not selected); field-angle rotation of the sample (covered by items below). No ad hoc items were needed: the selected cards cover the headline techniques.

### Items

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data for the main results available, and where? | C-AVAILABILITY 1 | Sec. VI |
| P-2 | Is the analysis (refinement, NMR processing) described in enough detail to repeat? | C-AVAILABILITY 2 | Sec. III.C, SM S3 |
| P-3 | Does each quantity have the same value wherever it appears (moment size, R-factors, Hb, gap, field ranges)? | C-CONSISTENCY 1 | Secs. I, III.C, IV; SM Table S3 |
| P-4 | Can derived numbers be recomputed (field components at angles, Zeeman energy vs gap, ratios)? | C-CONSISTENCY 2 | Secs. I, III.A, IV |
| P-5 | Does each figure show what the text says (number of reflections, ranges, captions)? | C-CONSISTENCY 3 | Figs. 1d, 2, 3, 4, 7c, 9 |
| P-6 | Is there a control comparison in which the claimed effect is absent (e.g. paramagnetic data, H∥c, H∥b NMR)? | C-CONTROLS 1 | Figs. 3c, 7, 9c |
| P-7 | Were steps taken against expectation bias? | C-CONTROLS 2 | whole paper |
| P-8 | For each headline interpretation, are ordinary alternatives tested by a measurement (collinear structure, paramagnetic NMR shift, g-anisotropy, spin-flop)? | C-CONTROLS 3 | Secs. III.C, III.D, IV |
| P-9 | Is evidence for the noncollinear structure and the SRO interpretation proportionate to the claims? | C-EVIDENCE 1 | H2, H5, H6 |
| P-10 | Does more than one independent technique support each headline claim? | C-EVIDENCE 2 | H2, H5, H6, H8 |
| P-11 | Do abstract and conclusion statements match the body's results in scope and qualification? | C-EVIDENCE 3 | Abstract, Sec. V |
| P-12 | Does any value exceed an established limit (e.g. ordered moment vs spin-only Cu2+ moment)? | C-EVIDENCE 4 | SM Table S3 |
| P-13 | Is each processing step described (ΔCp reference subtraction, polarization correction, ΔISF, NMR normalization)? | C-PROCESSING 1 | Figs. 2, 3, 7, 9 |
| P-14 | Are unprocessed data shown alongside processed ones for the headline results? | C-PROCESSING 2 | Figs. 3, 7 |
| P-15 | Do the features survive reasonable changes of processing? | C-PROCESSING 3 | Fig. 3 (ΔCp reference) |
| P-16 | Is the number of samples stated and the unit of replication clear? | C-STATISTICS 1 | Sec. II |
| P-17 | Are effect sizes given with uncertainties (Hc, TN, moment, R-factor differences)? | C-STATISTICS 2 | Secs. III.A, III.C |
| P-18 | Are the choices of what to show (representative spectra, reflections) disclosed? | C-STATISTICS 3 | Figs. 7c, 9 |
| P-19 | Is scatter consistent with the measurement? | C-STATISTICS 4 | Figs. 4, 7 |
| P-20 | Do reported quantities carry uncertainties and stated origin? | C-UNCERTAINTY 1 | Hc, TN, moments, g |
| P-21 | Are uncertainties carried into derived quantities (moment from fixed-moment refinements)? | C-UNCERTAINTY 2 | Sec. III.C |
| P-22 | Are field, temperature and angle calibrations described? | C-UNCERTAINTY 3 | Sec. II |
| P-23 | How is the magnetic origin of scattering shown (T-dependence, polarization analysis)? | T-NEUTRON-SCATTERING 1 | Fig. 7 |
| P-24 | Was the magnetic structure derived by symmetry analysis, and were the other allowed models refined against the same data? | T-NEUTRON-SCATTERING 2 | Sec. III.C, SM S3 |
| P-25 | How was the ordered moment obtained (normalization, form factor, extinction, absorption)? | T-NEUTRON-SCATTERING 3 | Sec. III.C |
| P-26 | Is hydrogen incoherent scattering and absorption accounted for? | T-NEUTRON-SCATTERING 4 | Secs. II, III.B |
| P-27 | Is spurious scattering (Al holder, λ/2) excluded? | T-NEUTRON-SCATTERING 5 | Figs. 6, 7 |
| P-28 | Are inelastic features (gap, bandwidths) compared with resolution and assigned? | T-NEUTRON-SCATTERING 6 | Figs. 1c, 10 |
| P-29 | Is the NMR shift reference stated and is the shift related to bulk susceptibility? | T-NMR-MUSR 1 | Fig. 9 |
| P-30 | When order (or SRO) is claimed from the spectra, are static internal fields distinguished from fluctuations and converted with a stated coupling; how are lines assigned? | T-NMR-MUSR 4 | Sec. III.D |
| P-31 | Are sample mass and the sample's share of the heat-capacity signal stated? | T-SPECIFIC-HEAT 1 | Sec. II |
| P-32 | Was the addenda measured and subtracted? | T-SPECIFIC-HEAT 2 | Sec. II |
| P-33 | Is the method able to resolve the anomaly (relaxation analysis near transitions)? | T-SPECIFIC-HEAT 4 | Figs. 2, 3 |
| P-34 | Are anomaly size / entropy reported? | T-SPECIFIC-HEAT 8 | Figs. 2, 3 |
| P-35 | Are sample dimensions, orientation and mounting given for magnetization; how is the moment obtained? | T-MAGNETOMETRY 1 | Fig. 4 |
| P-36 | How was moment converted to µB/f.u. (mass, composition)? | T-MAGNETOMETRY 5 | Figs. 1d, 4 |
| P-37 | Is the measurement temperature for M(H) stated? | T-MAGNETOMETRY 7 | Figs. 1d, 4 |
| P-38 | Is the order parameter of the field-induced transition named and measured? | CL-PHASE-TRANSITIONS 1 | Secs. III.A, IV |
| P-39 | Is the SRO regime shown to be a crossover and the metamagnetic feature shown to be a transition? | CL-PHASE-TRANSITIONS 2 | Fig. 5, Sec. IV |
| P-40 | What fixes the order of the metamagnetic transitions (hysteresis)? | CL-PHASE-TRANSITIONS 4 | Fig. 4 |
| P-41 | Is the claimed order static, long-range and bulk; is SRO distinguished from LRO and from probe-time-scale freezing? | CL-EXOTIC-GROUND-STATES 1 | Secs. III.B–D |
| P-42 | Does the order belong to the main phase (sample purity, polytypes)? | CL-EXOTIC-GROUND-STATES 2 | SM S1 |
| P-43 | Is structural disorder (stacking, polytypes) quantified and considered as a source of the features? | CL-EXOTIC-GROUND-STATES 4 | Secs. I, III.A |
| P-44 | How were field and frequency determined for the ESR g-factor, and in which directions? | T-SPIN-RESONANCE 1 | Sec. IV |
| P-45 | Is the number of free refinement parameters matched to the data (23 reflections, four angles, equal moments)? | T-MODEL-FITTING 1 | Sec. III.C |
| P-46 | Are parameter correlations (moment size vs orientation) reported and handled? | T-MODEL-FITTING 2 | Sec. III.C, Table S3 |
| P-47 | Is the R-factor difference between competing models tested with a stated criterion? | T-MODEL-FITTING 5 | Sec. III.C |
| P-48 | Which parameters were fixed or tied, and how do results change with those choices? | T-MODEL-FITTING 6 | Sec. III.C, Table S3 |
| P-49 | How were the fitted uncertainties (0.47(1), 0.70(1) µB) obtained? | T-MODEL-FITTING 7 | Sec. III.C |
| P-50 | Is the beam footprint / sample illuminated and characterised? | T-LARGE-FACILITIES 2 | Sec. II |
| P-51 | Is instrument resolution stated and compared to features? | T-LARGE-FACILITIES 3 | Figs. 1c, 10 |
| P-52 | Is the instrument configuration reported for each data set (counting times, collimation)? | T-LARGE-FACILITIES 7 | Sec. II |
| P-53 | How many crystals were measured with each technique, and are results from different specimens consistent? | T-REPRODUCIBILITY 1, 2 | Sec. II |
| P-54 | When results are compared with other laboratories (synthetic crystals, previous Hc), are differences discussed? | T-REPRODUCIBILITY 6 | Secs. I, III.A |

Dropped as plainly not applicable: T-NMR-MUSR 2, 3, 5–8 (no superconductivity, no T1 analysis, no μSR); T-SPECIFIC-HEAT 3 (relaxation details are given at the level of method only, folded into P-33), 5–7 (no ac calorimetry, DSC or background separation claimed); T-MAGNETOMETRY 2–4, 6 (bulk crystal, signal large, no screening claim); CL-PHASE-TRANSITIONS 3, 5–7 (no critical exponents or QCP); CL-EXOTIC-GROUND-STATES 3, 5–8 (no spin liquid, ferroelectric, density wave or nematic claim); T-SPIN-RESONANCE 2–8; T-MODEL-FITTING 3, 4, 8; T-LARGE-FACILITIES 1, 4–6; T-NEUTRON-SCATTERING 7, 8; T-REPRODUCIBILITY 3–5, 7.

No user concerns (standard review).

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on the 48 references with a DOI in the LaTeX bibliography (identifiers taken from the arXiv source). Result: 43 matches; 4 reported mismatches ([6], [19], [20], [39]) were caused by diacritics in first-author names lost when the LaTeX was cleaned; the records (Rüegg, Gomilšek, Gomilšek, Fauqué) match the references as printed, so they are counted as matches. [48] not found (see below). No correction or retraction notices were reported for any record, except that [26] is itself an erratum to [25].

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [25] Nikitin et al., PRR 5, 033111 (2023) | Source of prior magnetic structure (collinear, 0.3 µB along a), INS model (J1 = 10.6 meV, δ = 1.05, D = 3 meV), metamagnetic fields Ha = 5 T, Hb = 13.9 T, energy scales Jb, Ja, the observed gap, sample, irreps; comparison basis for "noncollinear" | Secs. I, II, III.A–D, IV | matches | Erratum published as [26] | high |
| [26] Nikitin et al., Erratum, PRR 6, 039001 (2024) | Cited jointly with [25] for every use above | same as [25] | matches | is itself an erratum | high |
| [27] Chakkingal et al., PRMater 9, 054407 (2025) | Double transition at TN in synthetic crystals; polytype with doubled cell; similar bulk properties; SRO from SH and magnetization; metamagnetic fields | Secs. I, III.A, IV | matches | none found | high |
| [17] Ginga et al., PRMater 9, 094412 (2025) | DFT+U exchange hierarchy; FM and AFM J2 from ab initio; polymorphs magnetically similar | Secs. I, III.C | matches (DOI 10.1103/g459-sxb7) | none found | high (theoretical basis for the exchange hierarchy) |
| [16] Vilminot et al., Dalton Trans. 1455 (2006) | Prior TN, CM order, SRO above TN, NMR comparison | Secs. I, III.A, III.D | matches | none found | medium |
| [46] Prokhnenko et al., PRB 103, 014427 (2021) | Comparison: dioptase spin-flop crossover | Sec. IV | matches | none found | medium |
| [28] Bissengaliyeva et al., J. Chem. Eng. Data 58, 2904 (2013) | Prior TN from heat capacity | Secs. I, III.A | matches | none found | low |
| [38]–[40] Boothroyd; Fauqué et al.; Croft et al. | Polarization-correction procedure | Sec. III.B | matches | none found | medium (method basis) |
| [30], [31] Kimata et al.; Tanaka et al. | SH method (dual-slope, rotator) | Sec. II | matches | none found | medium (method basis) |
| [41]–[45] | Reduced Cu moments in other Cu2+ compounds | Sec. III.C | matches | none found | low |
| [47]–[49] | g-factor anisotropy in Cu oxides | Sec. IV | [47], [49] match; [48] not found | none found | low |

Background, low priority, record checked: [1]–[15], [18]–[24], [32]–[37]. All match (with the diacritics caveat above for [6], [19], [20]).

- **[48]** K. Tanaka, K. Hirota, S. Nitta, K. Motizuki, "Anisotropy of g-factor and magnetic anisotropy energy of antiferromagnetic Li2CuO2", in Electronic Properties of Transition Metal Compounds (CRC Press, 2020). Its DOI 10.1201/9781003063049-204 does not resolve at doi.org (HTTP 404), Crossref and OpenAlex have no record, and a Crossref bibliographic search finds no work of that title; the closest record is K. Tanaka and K. Motizuki, "Anisotropy of g-Factor and Magnetic Anisotropy Energy of Antiferromagnetic Cu-Compound Bi2CuO4", J. Phys. Soc. Jpn. 67, 1755 (1998). Record status: not found. Background reference; no claim depends on it alone.
- **[29]** is the paper's own Supplementary Materials, no identifier; read from the arXiv source archive.

### Incomplete or placeholder citations

- None of the form "[ref]". Several statements rely on data "not shown" with no citation: SH between 5 and 9 T down to 0.3 K (Sec. III.A), the ESR spectrum (Sec. IV), the temperature dependence of the gap (Sec. IV).
- The statement that magnetization along a stays above that along c "up to 30 T" (Sec. I) has no figure in this paper (Fig. 1d ends at 20 T); it is attributed implicitly to [25–27].

### Relevant work not cited

None identified that a reader would specifically expect beyond those cited; the brochantite literature found ([25], [17], [27]) is cited.

## Reading list for Phase 4 (provisional)

[25] with [26]; [27]; [17].
