# Phase 1: Checklist and reference triage

No sub-agent tool was available in this session, so Part A was written by the main agent (see `07_verification.md`).

## Part A: Checklist

### Cards selected

Core (all, in `references/checklists/core/`): availability.md, uncertainty.md, controls.md, processing.md, evidence.md, consistency.md, statistics.md.

Technique and claim cards (paths relative to `references/checklists/`):

- physics/condensed-matter/phase-transitions.md (CL-PHASE-TRANSITIONS): transition temperatures, crossover vs transition, critical exponents, scaling collapse.
- physics/condensed-matter/exotic-ground-states.md (CL-EXOTIC-GROUND-STATES): kagome-ice partial and full order.
- physics/condensed-matter/neutron-scattering.md (T-NEUTRON-SCATTERING): diffraction, polarized diffuse scattering, INS.
- physics/condensed-matter/magnetometry.md (T-MAGNETOMETRY): χ(T), M(H), derivatives.
- physics/condensed-matter/specific-heat.md (T-SPECIFIC-HEAT): Cmag, entropy.
- physics/condensed-matter/transport.md (T-TRANSPORT): Hall, MR, NLTC.
- physics/condensed-matter/topological-semimetals.md (CL-TOPOLOGICAL-SEMIMETALS): AHE attributed to Weyl points; nonlinear transverse response.
- physics/methods/monte-carlo-inference.md (T-MONTE-CARLO-INFERENCE): MC simulations compared with data.
- physics/methods/sample-environment.md (T-SAMPLE-ENVIRONMENT): hysteresis, sweep direction, cooling protocol, field near zero.
- physics/methods/model-fitting.md (T-MODEL-FITTING): β power-law fit, AHE scaling fit.

Techniques used in the paper with no card: capacitive dilatometry (magnetostriction); magnetic-space-group tensor analysis; tight-binding Berry-curvature calculation. None of these carries a headline claim on its own (magnetostriction supports H5 alongside magnetometry), so no ad hoc items were written. Raman spectroscopy and DFT appear only as cited results and were not given cards.

### Items

| Item | Question (short) | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAIL 1 | Whole paper |
| P-2 | Is the analysis (MC, scaling, subtractions) described well enough to repeat, or code available? | C-AVAIL 2 | Secs. 2.3, 3.2 |
| P-3 | Does each reported quantity carry an uncertainty? | C-UNC 1 | T1, T2, β, AHC, THE, coercive fields |
| P-4 | Are uncertainties carried into derived quantities (intrinsic AHC, entropy)? | C-UNC 2 | Secs. 2.1, 3.2 |
| P-5 | Is instrument calibration described (field near zero, temperature)? | C-UNC 3 | Sec. 2.4 |
| P-6 | Is there a comparison where the effect should be absent, and is it absent? | C-CTRL 1 | χ(1) for H//a; above T2; 8 K transport |
| P-7 | Were steps taken to stop expectations shaping the analysis (fit windows fixed in advance)? | C-CTRL 2 | β fit, scaling collapse |
| P-8 | Is every ordinary alternative to each headline interpretation tested? | C-CTRL 3 | THE, hysteresis, 3D XY |
| P-9 | Is each processing step described (background, subtraction, normalization, fitting)? | C-PROC 1 | Cmag, AHE/THE separation, antisymmetrization |
| P-10 | Is unprocessed data shown alongside processed? | C-PROC 2 | Hall data, magnetostriction |
| P-11 | Do features survive reasonable changes in processing choices? | C-PROC 3 | β window, THE subtraction |
| P-12 | Does more than one independent measurement support each headline claim? | C-EVID 2 | H1-H10 |
| P-13 | Does each conclusion in abstract and Sec. 4 match a result, stated no more strongly? | C-EVID 3 | Abstract, Sec. 4 |
| P-14 | Is any value beyond established limits or far beyond others' values? | C-EVID 4 | AHC comparison |
| P-15 | Does each quantity have the same value wherever it appears? | C-CONS 1 | T2 sim vs exp, plateaus, AHC comparisons, TN of Ce3MgBi5 |
| P-16 | Can derived numbers be recomputed? | C-CONS 2 | Rln17, 0.231 kB, 1.248R |
| P-17 | Does each figure show what the text says? | C-CONS 3 | Figs. 3(d), 6(a), 6(g), 8(b), 8(e) |
| P-18 | Do panels presented as separate measurements show different data? | C-CONS 4 | Reproduced figures |
| P-19 | Is the number of independent samples stated? | C-STAT 1 | All measurements |
| P-20 | Are effect sizes given with uncertainties? | C-STAT 2 | χ(1), hysteresis, AHE differences |
| P-21 | Are analysis choices (windows, representative data) disclosed? | C-STAT 3 | β fit, collapse |
| P-22 | Is the scatter consistent with the stated measurement? | C-STAT 4 | Fig. 6(a), Fig. 8(e) |
| P-23 | Is a measurement shown that couples to the order parameter and becomes non-zero at the transition? | CL-PHASE-TRANSITIONS 1 | T2: (1/3,1/3,0) peak |
| P-24 | Is the feature shown to be a sharp transition rather than a crossover (or vice versa)? | CL-PHASE-TRANSITIONS 2 | T1 |
| P-25 | Is there a bulk thermodynamic signature consistent with the whole sample? | CL-PHASE-TRANSITIONS 3 | Cmag at T2 |
| P-26 | What fixes the order of the transition? | CL-PHASE-TRANSITIONS 4 | T2; metamagnetic transitions |
| P-27 | For exponents and collapse: fit range, how Tc was fixed, corrections, sensitivity to choices? | CL-PHASE-TRANSITIONS 5 | β, collapse |
| P-28 | Is the width of a broad transition intrinsic or from inhomogeneity? | CL-PHASE-TRANSITIONS 7 | T1 |
| P-29 | Is the claimed order static, long-range and bulk? | CL-EXOTIC-GROUND-STATES 1 | KII static component |
| P-30 | Does the order signal come from the main phase? | CL-EXOTIC-GROUND-STATES 2 | HoAgGe crystals |
| P-31 | Is structural disorder quantified and excluded as a cause? | CL-EXOTIC-GROUND-STATES 4 | Diffuse scattering, hysteresis |
| P-32 | How is the scattering shown to be magnetic? | T-NEUTRON-SCATTERING 1 | SF channel, T dependence |
| P-33 | Was the magnetic structure derived by symmetry analysis, and were alternative models refined? | T-NEUTRON-SCATTERING 2 | KII, S1/3 vs S'1/3 |
| P-34 | How was the ordered moment obtained? | T-NEUTRON-SCATTERING 3 | Moments in KII and GS |
| P-35 | Are absorption and incoherent scattering accounted for? | T-NEUTRON-SCATTERING 4 | Ho, Ag absorption |
| P-36 | Is spurious scattering excluded? | T-NEUTRON-SCATTERING 5 | Diffuse maps |
| P-37 | How is an inelastic feature assigned (CEF vs other)? | T-NEUTRON-SCATTERING 6 | CEF at 4-6 meV |
| P-38 | Are sample dimensions, orientation and mounting given; how was moment obtained? | T-MAGNETOMETRY 1 | M(H), χ(T) |
| P-39 | How was the moment normalised (per Ho, per mol)? | T-MAGNETOMETRY 5 | M in μB/Ho |
| P-40 | Was a demagnetizing correction applied where internal field matters? | T-MAGNETOMETRY 6 | Comparisons of M and transport |
| P-41 | For derived quantities (χ(1) = d2M/dH2), are definition, smoothing and protocol stated? | T-MAGNETOMETRY 7 | Sec. 2.4 |
| P-42 | How were lattice and Schottky contributions subtracted? | T-SPECIFIC-HEAT 7 | Cmag, Rln17 |
| P-43 | Is the entropy released checked against the claimed state? | T-SPECIFIC-HEAT 8 | 1.248R at T2 vs Rln2 |
| P-44 | Is the terminal configuration stated? | T-TRANSPORT 1 | Hall, MR, NLTC |
| P-45 | How was the Hall voltage separated from offsets (field and current reversal)? | T-TRANSPORT 3 | Hysteretic Hall |
| P-46 | Excitation level, heating, frequency independence? | T-TRANSPORT 6 | NLTC |
| P-47 | Are the claimed Weyl nodes located relative to EF in the measured samples, with protecting symmetry? | CL-TOPOLOGICAL-SEMIMETALS 1 | Sec. 3.2 |
| P-48 | Is AHE separated from ordinary Hall and intrinsic distinguished from extrinsic by scaling and calculation? | CL-TOPOLOGICAL-SEMIMETALS 5 | Intrinsic AHC |
| P-49 | For nonlinear transverse signals: quadratic in current, frequency independent, follows symmetry? | CL-TOPOLOGICAL-SEMIMETALS 6 | NLTC |
| P-50 | Does the simulation reproduce the data where the inferred quantity does not matter? | T-MONTE-CARLO-INFERENCE 1 | Fig. 5(e) vs data |
| P-51 | Are convergence and MC errors reported? | T-MONTE-CARLO-INFERENCE 3/4 | Sec. 2.3 |
| P-52 | Is the finite size of simulated systems considered? | T-MONTE-CARLO-INFERENCE 5 | L = 6-30 |
| P-53 | How was the field at the sample near zero determined (remanent field)? | T-SAMPLE-ENVIRONMENT 1 | χ(1) at zero field |
| P-54 | Is the full thermal and field history stated for each data set? | T-SAMPLE-ENVIRONMENT 2 | ZFC vs FC hysteresis |
| P-55 | Are sweep direction and rate stated, both directions shown, and rate dependence of hysteresis tested? | T-SAMPLE-ENVIRONMENT 3 | Figs. 6, 9 |
| P-56 | Is the fitted model (power law, background) stated and justified? | T-MODEL-FITTING 1 | β fit |
| P-57 | Which parameters were fixed, and how do results change when the choices change? | T-MODEL-FITTING 6 | Fixed exponents in collapse; T2 in β fit |
| P-58 | How were fitted uncertainties obtained? | T-MODEL-FITTING 7 | β = 0.342(5) |

### Items dropped

- C-EVID 1 (tier-3 evidence): no claim is tier 3.
- CL-PHASE-TRANSITIONS 6 (quantum criticality): not claimed.
- CL-EXOTIC-GROUND-STATES 3, 5, 6, 7, 8 (spin liquid, ferroelectric, dielectric, density wave, nematic): not claimed.
- T-NEUTRON-SCATTERING 7, 8 (absolute normalisation, SANS): not used.
- T-MAGNETOMETRY 2, 3, 4 (substrate background, contamination, detection limit): bulk single crystals with moments of several μB/Ho; not at issue.
- T-SPECIFIC-HEAT 1-6 (sample mass, addenda, thermal contact, sharp transitions, ac calorimetry, DSC): instrumental details belong to the primary works and no claim here turns on them.
- T-TRANSPORT 2, 4, 5 (geometry conversion, carrier density, current homogeneity): no claim turns on them.
- CL-TOPOLOGICAL-SEMIMETALS 2, 3, 4, 7 (Fermi arcs, chiral anomaly, Berry phase from oscillations, large MR): not claimed.
- T-MONTE-CARLO-INFERENCE 2, 6, 7, 8 (inference on known truth, priors, RNG, posterior predictive): the MC is used as forward simulation, not inference.
- T-SAMPLE-ENVIRONMENT 4, 5 (strain, atmosphere): not relevant.
- T-MODEL-FITTING 2, 3, 4, 5, 8: kept implicit under P-56 to P-58; no claim turns on fit correlations or residuals beyond what those items cover.

No user concerns (standard review).

## Part B: Reference triage

Records were checked with `scripts/verify_citations.py` on the 102 references for which an identifier could be found through Crossref and arXiv (ref. [1] is a book without a matching record; refs [2]-[4] are books whose records were found). Output kept in the run's scratch folder. Fields were also compared by hand for the references below.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [37] Zhao et al., Science 367, 1218 (2020) | Main support: ice rule, ground state, field structures, CEF, entropy, β | Secs. 1, 2.1-2.3, 3.1; Figs. 3, 7; Table 1 | matches (doi:10.1126/science.aaw1666) | none found | high |
| [38] Zhao et al., Nat. Phys. 20, 442 (2024) | Sole support for time-reversal-like degeneracy and AHE hysteresis | Sec. 3.3; Fig. 9 | matches (doi:10.1038/s41567-023-02307-w) | none found | high |
| [39] Zhao et al., Phys. Rev. X 16, 021043 (2026) | Main support: diffuse scattering, MC, 3D XY, χ(1), magnetostriction | Secs. 2.2-2.4; Figs. 4-6 | matches (doi:10.1103/xl5f-zj9p) | none found | high |
| [43] Roychowdhury et al., PNAS 121, e2401970121 (2024) | Sole support: AHC values, intrinsic AHC, Weyl points, THE | Sec. 3.2; Fig. 8(a-d) | mismatch: co-author names are given as first names (e.g. "Kartik S" for Samanta K., "Claudia F" for Felser C.), and the article number is given as "01970" for e2401970121 | none found | high |
| [41] Miyamoto et al., Phys. Rev. Lett. 135, 076502 (2025) | Sole support: NLTC data | Sec. 3.2; Fig. 8(e) | matches (doi:10.1103/gfl2-bsjk) | none found | high |
| [40] Kirikoshi & Hayami, Phys. Rev. B 111, L201112 (2025) | One of several supports for the MSG statement | Sec. 3.2 | matches | none found | medium |
| [100] Wang et al., Phys. Rev. Res. 8, 033195 (2026) | Main support: Ce3MgBi5 hysteresis and chirality interpretation | Sec. 3.3; Fig. 10(a-b) | matches (doi:10.1103/1zq3-h31c) | none found | medium |
| [101] Han et al., Phys. Rev. B 113, 144105 (2026) | Support: Ce3MgBi5 ground state | Sec. 3.3; Fig. 10(c) | matches | none found | medium |
| [99] Gornicka et al., Phys. Rev. Mater. 10, 054413 (2026) | Ce3MgBi5 structure | Sec. 3.3 | matches | none found | low |
| [49] Li et al., Phys. Rev. B 112, 224426 (2025) | Support: specific heat and resistivity anisotropy | Sec. 2.1 | matches | none found | medium |
| [35] Paddison et al., Nat. Commun. 7, 13842 (2016) | Sole support: Dy3Mg2Sb3O14 statement | Sec. 1; Table 1 | matches | none found | medium |
| [24] Anghinolfi et al., Nat. Commun. 6, 8278 (2015) | Source of Fig. 2(a); 0.108 kB entropy | Sec. 1; Fig. 2 | matches | none found | medium |
| [63] Lou, Sandvik & Balents, PRL 99, 207203 (2007) | Theoretical basis: Zq anisotropy dangerously irrelevant in 3D XY | Sec. 2.3 | matches | none found | medium |
| [61] Gottlob & Hasenbusch, Physica A 201, 593 (1993); [62] Miyashita, JPSJ 66, 3411 (1997) | Source of 3D XY exponents; 3D six-state clock | Sec. 2.3 | match | none found | medium |
| [92] Nakatsuji et al., Nature 527, 212 (2015); [97] Nayak et al., Sci. Adv. 2, e1501870 (2016) | Comparison benchmarks for AHC | Sec. 4 | match | none found | medium |
| [20] Wills et al., PRB 66, 144407 (2002); [23] Chern & Tchernyshyov, Phil. Trans. A 370, 5718 (2012) | Theoretical basis: kagome ice entropies, routes | Sec. 1 | match | none found | medium |

Background, low priority (records checked; all match unless named): [1]-[4], [6]-[19], [21], [22], [25]-[34], [36], [42], [44]-[48], [50]-[60], [64]-[91], [93]-[96], [98], [102], [103]. Exceptions:

- [5] Yusuf & Kumar, Appl. Phys. Rev. 4: the record found is article 031303 (doi:10.1063/1.4996209, "Neutron scattering of advanced magnetic materials"); the paper gives 031302. Mismatch in article number.
- [28] Wang et al., Nature 439, 303 (2006): an erratum is attached to the record (doi:10.1038/nature05607). Background only; no claim here leans on it.
- [69] Lan, Hsieh & Kao, arXiv:1211.0780: preprint only; record matches.
- [1] Squires, Introduction to the Theory of Thermal Neutron Scattering, 3rd edn: not checked (book).

### Incomplete or misplaced citations

- Sec. 4, "Mn3X (X = Ir, Pt, Sn, Ge) and Mn3NiN ... [85-92]": refs [85]-[87] are dilatometer papers and a review of toroidal moments; the noncollinear-AFM references are [88]-[98].
- Sec. 2.1, "In INS measurements performed at 10 K [52-55]": refs [52]-[55] describe the NEAT spectrometer, not the HoAgGe measurement, which is in [37].
- Sec. 2.2, "the fluctuating spins still obey the kagome ice rule [24-25]" and "[20,60]": these are model and artificial-spin-ice works, cited as support for an interpretation of HoAgGe data.
- No "[ref]" placeholders or citations without an entry were found.

### Relevant work not cited

- Champion et al., Phys. Rev. B 68, 020401 (2003) (arXiv:cond-mat/0112007): reports β = 0.33(2), "characteristic of the 3D-XY model", for the frustrated pyrochlore antiferromagnet Er2Ti2O7. A reader would expect it where the paper presents 3D XY universality in HoAgGe as linking frustrated magnets with the 4He transition (Secs. 2.3, 4).
- The paper does not mention that ref. [37] analysed the same (1/3,1/3,0) peak and obtained β = 0.321(3), interpreted there as 3D Ising, nor that [39] reports β ~ 0.321(3) for a 9-11.6 K window. These are cited works, not missing works, but the result is omitted.
