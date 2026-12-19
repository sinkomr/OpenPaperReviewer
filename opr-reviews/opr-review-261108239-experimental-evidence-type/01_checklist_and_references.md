# Phase 1: Checklist and reference triage

Run in the main agent (no sub-agent tool was available in this session; see 07_verification.md).

## Part A: Checklist

### Cards selected

Core (all): core/availability.md, core/consistency.md, core/controls.md, core/evidence.md, core/processing.md, core/statistics.md, core/uncertainty.md.

Technique and claim cards (paths relative to `references/checklists/`):

- physics/condensed-matter/superconductivity.md (CL-SUPERCONDUCTIVITY): the paper classifies the superconducting state and bases it on shielding, heat capacity and critical fields.
- physics/condensed-matter/phase-transitions.md (CL-PHASE-TRANSITIONS): the paper states the order of a transition (first order in field) from heat capacity and hysteresis.
- physics/condensed-matter/specific-heat.md (T-SPECIFIC-HEAT): relaxation calorimetry is the basis of hallmarks (ii) and (iii).
- physics/methods/sample-environment.md (T-SAMPLE-ENVIRONMENT): a headline rests on hysteresis between field-sweep directions at fields of a few tens of oersted.
- physics/methods/cryogenics-thermometry.md (T-CRYOGENICS-THERMOMETRY): transition temperatures below 4 K are compared between two instruments.
- physics/condensed-matter/crystal-growth.md (T-CRYSTAL-GROWTH): flux-grown crystals, phase purity asserted.
- physics/methods/reproducibility-across-samples.md (T-REPRODUCIBILITY-ACROSS-SAMPLES): one crystal for ac χ, two for C(T,H).
- physics/condensed-matter/magnetometry.md (T-MAGNETOMETRY): susceptibility in cm³/g and its demagnetization-dependent size are used (ac χ in a PPMS; the card is written for SQUID/VSM but its normalization and demagnetization items apply).

Techniques without a card: ac susceptibility in a superimposed dc field as a probe of the intermediate state (the differential paramagnetic effect); Type-I versus Type-II discrimination generally. Ad hoc items are written for these (P-31 to P-34).

Not selected: T-XRD (the XRD is only asserted; covered by T-CRYSTAL-GROWTH item 3 and P-25), T-FIRST-PRINCIPLES-EVIDENCE (the DFT-based κ estimates are cited, not computed here).

### Items

| Item | Question (short form of the card question) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | Figs. 1–3 |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2 | ∆C/γTc, Fig. 3 |
| P-3 | Does each quantity have the same value and units everywhere? | C-CONSISTENCY 1 | Fig. 1 caption field range; Fig. 2 units; ∆C/γTc |
| P-4 | Can derived numbers be recomputed from the values given? | C-CONSISTENCY 2 | Eq. (1) and ξ0, κ ranges; ∆C/γTc |
| P-5 | Does each figure show what the text says it shows? | C-CONSISTENCY 3 | Figs. 1–3 |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Fig. 2(a)/(b), Fig. 3(a)/(b) |
| P-7 | Is there a comparison in which the effect should be absent? | C-CONTROLS 1 | hysteresis (zero-hysteresis reference, magnet offset) |
| P-8 | For each headline interpretation, is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | DPE (Type-II reversible magnetization), C peaks, hysteresis (magnet remanence) |
| P-9 | Is evidence strong enough to exclude ordinary explanations for the strongest claims? | C-EVIDENCE 1 | H1 |
| P-10 | Does more than one independent kind of measurement support each headline? | C-EVIDENCE 2 | H1 |
| P-11 | Does each conclusion correspond to a result, stated no more strongly? | C-EVIDENCE 3 | "establishing", "divergent", "confirms" |
| P-12 | Does any value lie beyond established limits? | C-EVIDENCE 4 | DPE size vs. diamagnetic signal |
| P-13 | Is every processing step described? | C-PROCESSING 1 | χ normalization; C analysis |
| P-14 | Are unprocessed data shown or available? | C-PROCESSING 2 | relaxation curves near the first-order transition |
| P-15 | Do the features survive reasonable processing changes? | C-PROCESSING 3 | C peaks (fit model) |
| P-16 | Is the number of independent samples stated? | C-STATISTICS 1 | Methods |
| P-17 | Are data selections and representative choices disclosed? | C-STATISTICS 3 | fields shown, crystal for Fig. 3 |
| P-18 | Is the scatter consistent with the measurement? | C-STATISTICS 4 | Figs. 2–3 |
| P-19 | Does each reported quantity carry an uncertainty? | C-UNCERTAINTY 1 | Tc, ∆C/γTc, fields |
| P-20 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | ∆C/γTc |
| P-21 | Is instrument calibration described? | C-UNCERTAINTY 3 | field calibration, thermometry |
| P-22 | Shielding fraction given with volume, demagnetization and known field? | CL-SUPERCONDUCTIVITY 2 | Fig. 1 |
| P-23 | Thermodynamic anomaly size consistent with bulk superconductivity? | CL-SUPERCONDUCTIVITY 3 | Fig. 2 |
| P-24 | Tc criteria and agreement between probes; critical fields compared between probes? | CL-SUPERCONDUCTIVITY 4, 5 | Figs. 1–2 |
| P-25 | Is phase purity quantified and impurity superconductors excluded? | CL-SUPERCONDUCTIVITY 6; T-CRYSTAL-GROWTH 3, 4 | Methods |
| P-26 | What fixes the order of the transition, and is hysteresis shown to belong to the sample? | CL-PHASE-TRANSITIONS 4 | Figs. 2–3 |
| P-27 | Near a sharp or first-order transition, how were relaxation data taken and analysed, and is any latent heat quoted from a method that can resolve it? | T-SPECIFIC-HEAT 4 | Fig. 2 |
| P-28 | Is the anomaly size reported with its construction and checked against expectation (entropy balance)? | T-SPECIFIC-HEAT 8 | ∆C/γTc ≈ 1.2 |
| P-29 | Was the field at the sample determined and the remanent field measured or corrected, especially near zero field and in hysteresis loops? | T-SAMPLE-ENVIRONMENT 1 | Figs. 1–3 |
| P-30 | Are sweep direction, rate and history stated, and does hysteresis depend on rate or dwell time? | T-SAMPLE-ENVIRONMENT 2, 3 | Fig. 3; Fig. 1 warming/cooling |
| P-31 | Does the DPE peak exceed what a reversible Type-II superconductor can give (peak height compared with the full diamagnetic susceptibility)? | ad hoc; benchmark: Zhao et al., PRB 85, 214526 (2012) [C-014] | Fig. 1 |
| P-32 | Is the intermediate state shown directly (field range (1−N)Hc < Ha < Hc with a stated demagnetization factor, M(H) curves, μSR volume fractions or imaging)? | ad hoc; benchmarks: Leng et al. [12] (C-011); Bekaert et al. [10] (C-009) | H1 |
| P-33 | Is the measured critical field compared with the thermodynamic critical field obtained from the heat capacity (Rutgers relation or free-energy integration)? | ad hoc; benchmark: Singh et al. [4] (C-004), which derives Hc(0) from thermodynamics | H1 |
| P-34 | Is the Ginzburg-Landau parameter estimated from measured quantities of these crystals (mean free path, penetration depth), not only clean-limit theory? | ad hoc; benchmark: Singh et al. [4] (C-004) | Introduction, H1 |
| P-35 | Thermometer calibration and agreement between the two instruments' temperature scales? | T-CRYOGENICS-THERMOMETRY 1, 2 | Fig. 1 vs. Fig. 2 |
| P-36 | Which crystal and batch was used for each data set, and do results agree between crystals? | T-CRYSTAL-GROWTH 8; T-REPRODUCIBILITY-ACROSS-SAMPLES 1, 2 | Figs. 1–3 |
| P-37 | Sample orientation, normalization and demagnetization stated for the susceptibility? | T-MAGNETOMETRY 5, 6 | Fig. 1 |

Dropped as plainly not applicable: C-CONTROLS 2 (blinding; no allocation or selection step in a measurement of this kind), C-STATISTICS 2 (no significance testing), CL-SUPERCONDUCTIVITY 1 (zero resistance; superconductivity itself is not in question and no resistance is reported), T-SPECIFIC-HEAT 5–7 (ac calorimetry, DSC, lattice/Schottky subtraction not used), CL-PHASE-TRANSITIONS 1–3, 5–7 except as covered above (the order parameter is not in question; no exponents), T-CRYSTAL-GROWTH 2, 5–7 folded into P-25/P-36, T-CRYOGENICS-THERMOMETRY 3–7 (devices, rf heating, thermometer magnetoresistance at fields below 100 Oe is negligible), T-MAGNETOMETRY 1–4, 7 (no dc moment or derived moment quantities), T-REPRODUCIBILITY-ACROSS-SAMPLES 3–7.

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on the references with identifiers (DOIs added by the reviewer from Crossref where the paper gives none), and by Crossref, OpenAlex and arXiv searches for those that did not resolve.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [3] Singh et al., PRB 76, 214510 (2007) | source of numbers (Tc, κ ≈ 1–2, ∆C/γTc = 0.94, lattice); basis of growth method | Sec. I, II, III.B | matches (doi:10.1103/PhysRevB.76.214510) | none found | high |
| [4] Singh et al., PRB 82, 144532 (2010) | source of numbers (vF = 9.1 × 10⁷ cm/s, ξ(0) = 0.133 μm, ∆C/γTc = 1.32, κ); crystal growth; prior C(T,H) | Sec. I, II, III.B | matches (doi:10.1103/PhysRevB.82.144532) | none found | high |
| [10] Bekaert et al., PRB 94, 144506 (2016) | theoretical basis (ξ0, κ, Type-I) | Sec. I | matches (doi:10.1103/PhysRevB.94.144506) | none found | high |
| [11] Bekaert et al., Univ. Antwerp report (2015) | theoretical basis (ξ0, κ ranges) | Sec. I | not checked (no identifier; not found by search) | n/a | high (cannot be read) |
| [14] Hein & Falge, Phys. Rev. 123, 407 (1961) | basis of the DPE interpretation | Sec. III.A | matches (doi:10.1103/PhysRev.123.407) | none found | high |
| [12] Leng et al., PRB 100, 224501 (2019) | comparison (Type-I PdTe2) | Sec. I, IV | matches (doi:10.1103/PhysRevB.100.224501) | none found | medium |
| [13] Gao, Wang, Chen, PRB 113, 075115 (2026) | comparison (Type-I YbSb2) | Sec. I, IV | not found (no Crossref record for the cited volume and article number; author/title searches found nothing matching) | n/a | medium |
| [8] Mehta et al., PRB 113, 134529 (2026) | background (OsB2 and RuB2 as Z2 metals) | Sec. I | not found (nearest record by the same first authors is PRB 109, L241104 (2024), on YRuB2, a different compound and author list) | n/a | low |
| [9] Gupta et al., arXiv:2610.26264 (2026) | background (Z2 metal; TRS breaking in RuB2) | Sec. I | matches | none found | low |
| [6] Singh et al., PRB 97, 054506 (2018) | background (RuB2) | Sec. I | matches | none found | low |
| [7] Datta et al., J. Phys.: Condens. Matter 32, 315701 (2020) | background | Sec. I | matches (doi:10.1088/1361-648X/ab79f6, found by search) | none found | low |

Background, low priority, records match: [1] Bouquet et al. PRL 87, 047001; [2] Choi et al. Nature 418, 758; [5] Suh et al. PRB 76, 144511. Not found or not checkable: [8], [13] (above), [11] (no identifier).

### Incomplete or placeholder citations

- [11] is a university report with no identifier or URL; it cannot be located.
- [8] and [13] could not be found as cited.
- [9] is given as a DOI URL to arXiv; acceptable.

### Relevant work not cited

- Zhao et al., "Type I Superconductivity in YbSb2 Single Crystals", PRB 85, 214526 (2012) (arXiv:1202.4772). It is the primary report of Type-I YbSb2, which the paper invokes, and it states the criterion that a DPE peak in a Type-II superconductor cannot exceed the absolute diamagnetic susceptibility, which bears directly on hallmark (i). Opened in this run (C-014).
- The paper cites [4] for ∆C/γTc but not for its earlier report, in the same material, of a field-enhanced "divergent" heat-capacity anomaly and of a remanent field of about 25 Oe in the PPMS measurements. Both bear on hallmarks (ii) and (iii). (Not an uncited work; an uncited result of a cited work.)
