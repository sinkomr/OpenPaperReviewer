# Phase 1: Checklist and reference triage

Run in the main agent (no sub-agent tool was available in this session; see `07_verification.md`). Standard review: no user concerns, so no `user` items.

## Part A: Checklist

### Cards selected

Core cards (all): `core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards (paths relative to `references/checklists/`):

- `physics/condensed-matter/ultrafast-spectroscopy.md` (T-ULTRAFAST-SPECTROSCOPY): pump–probe transient reflectivity is the only measurement.
- `physics/amo/strong-field-imaging.md` (T-STRONG-FIELD-IMAGING): only items 1–2 (peak-intensity calibration; focal-volume averaging and saturation) apply, by analogy: the claims rest on yield versus peak field.
- `physics/optics-photonics/nonlinear-optics.md` (T-NONLINEAR-OPTICS): multiphoton absorption orders and pump characterization at the sample.
- `physics/optics-photonics/pulse-characterization.md` (T-PULSE-CHARACTERIZATION): pulse durations by FROG, cross-correlation and coherent artefact feed the peak field.
- `physics/methods/model-fitting.md` (T-MODEL-FITTING): claims rest on power-law versus tunneling-form fits and on fitted Eth,eff.
- `physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): the number of crystals is not stated.
- `physics/condensed-matter/crystal-growth.md` (T-CRYSTAL-GROWTH): CVT growth, stoichiometry by EDX.
- `physics/condensed-matter/optical-spectroscopy.md` (T-OPTICAL-SPECTROSCOPY): σ1(ω) in Fig. 1a sets the gap and anisotropic optical response.
- `physics/methods/first-principles-evidence.md` (T-FIRST-PRINCIPLES-EVIDENCE): DFT effective masses and ε1 enter Ep and γK.

Techniques with no card: time-dependent variational (mean-field) simulation of the driven Hubbard model; Keldysh-formula and semiconductor-Bloch-equation toy calculations; coherent acoustic phonon generation as a carrier-density proxy. Ad hoc items below.

Items dropped as not applicable: ultrafast-spectroscopy 4 (decay times not claimed), 5 (no PLQY), 7 (no emission); strong-field-imaging 3–7 (no particle detection); nonlinear-optics 1, 2, 3 (no conversion efficiency, coefficient or phase matching claimed); pulse-characterization 5, 6 (chirp sign and interferometric methods not used); crystal-growth 2 (no solid-state reaction), 4 partly (transport-agent residues kept in P-27); optical-spectroscopy 1, 3, 4, 5, 7, 8 (the paper reports no new linear-spectroscopy analysis; Fig. 1a source not stated, kept in P-29); first-principles 2, 3, 5, 7 (the paper performs no DFT itself; it imports values).

### Items

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, with location and form? | core/availability 1 | Data statement p. 8 |
| P-2 | Is analysis and simulation code available, or described well enough to rewrite? | core/availability 2 | Hubbard simulations, fits |
| P-3 | Does each reported quantity carry an uncertainty, with its origin? | core/uncertainty 1 | Step energies, Ep, Eth,eff, α, E |
| P-4 | Are uncertainties carried into derived quantities (Ep, γK, field)? | core/uncertainty 2 | Fig. 3 blue-shift comparison |
| P-5 | Is the calibration of field (fluence, spot, duration, Fresnel factor) described? | core/uncertainty 3 | Methods; S2; S9 |
| P-6 | Is there a control comparison where the claimed effect should be absent, and is it absent? | core/controls 1 | Fig. 2 multiphoton calibration; 2 eV pump |
| P-7 | Were steps taken to protect against expectation (analysis fixed in advance, blinding)? | core/controls 2 | Fits, threshold positions |
| P-8 | Is each ordinary alternative to the headline interpretation tested by measurement, not only argued? | core/controls 3 | Tunneling vs saturation, defects, sequential resonant absorption, avalanche |
| P-9 | Is every processing step described (background subtraction, phonon fitting, normalization)? | core/processing 1 | S4; Fig. 3 n extraction |
| P-10 | Are unprocessed data shown for the headline results? | core/processing 2 | Figs. S10–S12 |
| P-11 | Do the features survive reasonable processing choices (proxy choice, fit window)? | core/processing 3 | Fig. 3 uses one proxy per dataset |
| P-12 | Is the evidence for the tier-3 headline strong enough to exclude ordinary explanations? | core/evidence 1 | Title claim |
| P-13 | Does more than one independent line of evidence support each headline claim? | core/evidence 2 | Field dependence, frequency steps, isotropy, theory |
| P-14 | Does each conclusion in abstract and discussion match a result, no stronger? | core/evidence 3 | "completes the picture", "excellent agreement", "quantitative agreement" |
| P-15 | Does any value lie beyond an established limit without comment? | core/evidence 4 | Eth,eff versus Zener scale |
| P-16 | Same quantity, same value throughout (pulse duration, γK, definitions)? | core/consistency 1 | Methods vs S2; Fig. 1 vs S3A; Fig. 2e γK |
| P-17 | Can derived numbers be recomputed from stated inputs (Ep, resonances, intensity, Table II)? | core/consistency 2 | p. 4–5; S6; S12 |
| P-18 | Do figures show what the text says (fit curves vs stated parameters)? | core/consistency 3 | Fig. 3c vs Eth,eff |
| P-19 | Do separate panels show separate data? | core/consistency 4 | Figs. 2–3, S10–S12 |
| P-20 | Is the number of independent samples stated for each result? | core/statistics 1 | All datasets |
| P-21 | Are conclusions based on effect sizes with uncertainties? | core/statistics 2 | Isotropy (Table I), steps |
| P-22 | Are analysis choices (which photon energies shown, fit ranges) disclosed? | core/statistics 3 | Fig. 3 selection |
| P-23 | Is the scatter consistent with the stated measurement noise? | core/statistics 4 | Fig. 3 field dependences, polar plots |
| P-24 | Fluence, spot size, repetition rate and excitation density stated; density dependence shown? | T-ULTRAFAST-SPECTROSCOPY 1 | Methods; S3 |
| P-25 | Sample stability and absence of damage or heating under the strongest pumping shown? | T-ULTRAFAST-SPECTROSCOPY 2 | 0.48 TW/cm², 1 kHz |
| P-26 | Instrument response, time zero and coherent artefact treated? | T-ULTRAFAST-SPECTROSCOPY 3 | S2, |ΔR/R|max definition |
| P-27 | Assignment of transient features (ΔR/R, phonon) to carrier density tested? | T-ULTRAFAST-SPECTROSCOPY 6 | Figs. 1c, 2c,d; S3 |
| P-28 | Peak intensity/field calibrated and checked in situ against a known feature? | T-STRONG-FIELD-IMAGING 1 | Field values; Ep check |
| P-29 | Are comparisons with theory made after focal-volume and temporal averaging; is saturation addressed? | T-STRONG-FIELD-IMAGING 2 | S9 toy model; Fig. 3 fits |
| P-30 | Pump beam size, profile, duration and spectrum measured at the sample; intensity convention stated? | T-NONLINEAR-OPTICS 4 | Methods; S2 |
| P-31 | Is the nonlinear signal shown to have the expected power law and polarization dependence over the range used? | T-NONLINEAR-OPTICS 6 | Figs. 2c,d, S14 |
| P-32 | Is damage or photo-induced change excluded at the headline powers? | T-NONLINEAR-OPTICS 7 | MIR at 19 MV/cm |
| P-33 | Is the assumed pulse shape and deconvolution for durations stated and justified? | T-PULSE-CHARACTERIZATION 1 | S2 (Gaussian) |
| P-34 | Was a stable train assumed, and could a coherent artefact be mistaken for the pulse? | T-PULSE-CHARACTERIZATION 2 | S2 uses coherent artefact as in-situ gauge |
| P-35 | Retrieved vs measured FROG traces shown? | T-PULSE-CHARACTERIZATION 3 | S2 probe FROG |
| P-36 | Is the measuring crystal thin and broadband enough? | T-PULSE-CHARACTERIZATION 4 | S2 BBO SFG |
| P-37 | Where in the beam was the pulse measured; spatio-temporal couplings? | T-PULSE-CHARACTERIZATION 7 | S2 |
| P-38 | Is the fitted model's form justified and are free parameters matched to what the data resolve? | T-MODEL-FITTING 1 | Tunneling form vs power law |
| P-39 | Are correlated parameters (A, Eth,eff) reported with uncertainties? | T-MODEL-FITTING 2, 7 | S5 Eth,eff |
| P-40 | Weighting and residuals shown? | T-MODEL-FITTING 3, 4 | Fig. 3c,f,i |
| P-41 | When one model is preferred over another, by what criterion, and against which alternatives? | T-MODEL-FITTING 5 | Tunneling vs fixed-order power law only |
| P-42 | Fixed parameters and their effect (N fixed in power law) disclosed and varied? | T-MODEL-FITTING 6 | S5 |
| P-43 | How many samples measured, how many show the effect, best vs typical? | T-REPRODUCIBILITY 1 | Not stated |
| P-44 | Independent preparations vs pieces of one crystal? | T-REPRODUCIBILITY 2 | Not stated |
| P-45 | Sample history, ageing, cleave-to-measurement time? | T-REPRODUCIBILITY 5 | Methods |
| P-46 | Comparison with values from other laboratories (gap, phonon frequency, field scales) made with their uncertainties? | T-REPRODUCIBILITY 6 | p. 2; S5 vs ref. [13] |
| P-47 | Growth route and conditions reported? | T-CRYSTAL-GROWTH 1 | Methods |
| P-48 | Competing phases checked? | T-CRYSTAL-GROWTH 3 | XRD stated, not shown |
| P-49 | Measured composition (EDX) reported against nominal? | T-CRYSTAL-GROWTH 5 | Methods (not shown) |
| P-50 | Homogeneity and single-grain nature of measured crystals? | T-CRYSTAL-GROWTH 6, 7 | SHG orientation (S1) |
| P-51 | Which sample each measurement was made on? | T-CRYSTAL-GROWTH 8 | Not stated |
| P-52 | Is the origin of σ1(ω) (Fig. 1a) stated, and its gap extraction justified, including excitons and d–d bands? | T-OPTICAL-SPECTROSCOPY 2 | Fig. 1a; Δ = 1.8 eV |
| P-53 | Is the anisotropic optical response treated with polarization relative to axes? | T-OPTICAL-SPECTROSCOPY 6 | Pump ∥ b; ε1 ≈ 9 |
| P-54 | Are imported DFT quantities (m*, ε1) taken with their functional and known biases? | T-FIRST-PRINCIPLES 1, 4 | m* ≈ 0.45 me [35] |
| P-55 | Are calculated quantities compared with what is measured (band masses vs reduced mass along field)? | T-FIRST-PRINCIPLES 6 | Ep, Table II |
| P-56 | Does the mean-field (Gaussian variational) Hubbard simulation capture the observables compared, and are its parameters (U/τ, lattice, Γ, γK convention) matched to experiment? | ad hoc; benchmark: Murakami et al., Rev. Mod. Phys. 97, 035001 (2025) [C-012] | Fig. 4; S10 |
| P-57 | Is the Keldysh parameter for a correlated insulator defined consistently with the cited many-body theory, and is the sensitivity of regime placement to that choice shown? | ad hoc; benchmark: Oka, Phys. Rev. B 86, 075148 (2012) [C-008]; Kruchinin et al., Rev. Mod. Phys. 90, 021002 (2018) [C-003] | S9; Figs. 2e, 3 |
| P-58 | Is the ponderomotive shift of a multiphoton threshold demonstrated by its field dependence at fixed photon energy, as in strong-field practice? | ad hoc; benchmark: Kruchinin et al., Rev. Mod. Phys. 90, 021002 (2018) [C-003] | Fig. 3a,d,g |
| P-59 | Is a coherent acoustic phonon amplitude shown to be proportional to absorbed carrier density over the regime used? | ad hoc; benchmark: Thomsen et al., Phys. Rev. B 34, 4129 (1986) [C-013] | S3C; Fig. 3d–i |
| P-60 | Are low-order or saturated alternatives (resonant intermediate states, defects, saturation) tested against the tunneling form? | ad hoc; benchmark: Kruchinin et al. [C-003] | Fig. 3c,f,i |

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on DOIs for 47 references (main and supplementary), and Crossref bibliographic search for the rest; records found for all but one background reference (S[7], rate-limited, not checked). DOIs were added by the reviewer; the paper's reference list gives none.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [12] Li et al., PRL 128, 187402 (2022) | Comparison/precedent; method precedent (Keldysh-space control in Ca2RuO4; ΔR/R ∝ n) | p. 1; p. 2 | matches (doi:10.1103/PhysRevLett.128.187402) | none | high |
| [13] Zhang et al., PNAS 122, e2426253122 (2025) | Comparison; benchmark for field scales (S5) | p. 1; S5, S9 | matches (doi:10.1073/pnas.2426253122) | none | medium |
| [22] Kim et al., PRL 120, 136402 (2018) (= S[16]) | Source of a number: Δ = 1.8 eV; 2.22 eV peak, ε1, TN | p. 2; S6; S9 | matches (doi:10.1103/PhysRevLett.120.136402) | none | high |
| [35] Lane & Zhu, PRB 102, 075124 (2020) (= S[6]) | Source of a number: m* ≈ 0.45 me; band masses 3.94, 0.51 me; ε1 support | p. 5; S3B; S9; S12 | matches (doi:10.1103/PhysRevB.102.075124) | Crossref lists a publisher "Correction" update on the record (dated 2022-02-16) | high |
| [36] Andrei et al., Rep. Prog. Phys. 89, 068004 (2026) (= S[3]) | Basis of method (Hubbard variational approach; CAP generation maps) | p. 4–5; S3; S10 | matches by search (doi:10.1088/1361-6633/ae6fea) | none | high |
| [7] Kruchinin, Krausz, Yakovlev, RMP 90, 021002 (2018) | Theoretical basis: Δ̃ = Δ + Ep; Keldysh in solids | p. 1; p. 4 | matches (doi:10.1103/RevModPhys.90.021002) | none | high |
| [5] Keldysh, JETP 47, 1945 (1964) (= S[19]) | Theoretical basis: γK; frequency-dependent resonances | p. 1; S9; S11 | record found as reprint (doi:10.1142/9789811279461_0008); original Russian journal record not checked | none | medium (original not reachable online; Popov [6] and Kruchinin [7] used as access route) |
| S[17] Oka, PRB 86, 075148 (2012) | Theoretical basis: many-body γK = ħω/(eEξ) | S9 | matches (doi:10.1103/PhysRevB.86.075148) | none | high |
| S[21] Stafford & Millis, PRB 48, 1409 (1993) | Source of a number: ξ formula | S9 | matches (doi:10.1103/PhysRevB.48.1409) | none | medium |
| S[33] Rajeev et al., PRL 102, 083001 (2009) | Benchmark: avalanche onset ~6 TW/cm² | S12 | matches (doi:10.1103/PhysRevLett.102.083001) | none | medium |
| [25] Wright et al., APL 124, 161903 (2024); [26] Sahu et al., PRB 114, 014413 (2026) | One of several supports: 27 GHz LA-phonon assignment | p. 2 | matches (doi:10.1063/5.0205946; doi:10.1103/vr4z-b3ky) by search | none | low |
| [27], [28] Thomsen et al. 1984, 1986 | Basis of method: CAP generation | p. 2 | matches | none | medium |
| [23], [24] Demsar 1999; Chia 2006 | One of several supports: ΔR/R ∝ n | p. 2 | matches | none | low |
| [29]–[32] multiphoton anisotropy refs | One of several supports | p. 3 | matches | none | low |
| [33], [34] Ouvrard 1985; Brec 1986 | Source: 2/m symmetry | p. 3 | matches by search | none | low |
| [37], [38] Murakami & Werner 2018; Murakami et al. 2025 | Comparison (Floquet DMFT) | p. 6 | matches (doi:10.1103/PhysRevB.98.075102; doi:10.1103/tkjh-lr83 by search; the DOI pattern RevModPhys.97.035001 is not registered) | none | low |
| [41] Büttiker & Landauer 1982 | Theoretical basis for tunneling-time remark | p. 6 | matches | none | low |
| S[9], S[10] Ganichev 1998, 2002 | Comparison: frequency-dependent tunneling in solids | S5 | matches | none | low |
| S[15] = [32] Kozák 2019 | Comparison: anisotropy suppression | S5 | matches | none | low |
| S[25] Kang et al., Nature 583, 785 (2020) | Background (PL band) | S9 | matches by search (doi:10.1038/s41586-020-2520-5) | none | low |

Background, low priority, record checked and matching: [1], [2] (correction notice on record), [3], [4], [6], [8] (correction notice on record), [9], [10], [11], [14]–[17], [18] (correction notice on record), [19]–[21], [39], [40], [42]–[51]; supplementary S[1], S[2], S[11]–S[14], S[18], S[20], S[22], S[24], S[26], S[27], S[29]–S[32]. S[4], S[5], S[31] are books (not checked). S[7] (Yan et al., J. Chem. Phys. 83, 5391 (1985)) not checked (Crossref rate limit).

### Incomplete or placeholder citations

None found. The main text cites "Supplementary Text S1–S12" and all are present. Reference [5] and S[19] give the Russian-journal volume only (Zh. Eksp. Teor. Fiz. 47, 1945 (1964)); the English translation (Sov. Phys. JETP 20, 1307 (1965)) is not given. Cosmetic.

### Relevant work not cited

- Experimental work arguing NiPS3 is Mott–Hubbard rather than charge-transfer (Cao et al., arXiv:2407.01881, found by search in this run, abstract read [C-014]): relevant because the paper calls Δ = 1.8 eV a "charge-transfer gap" and models it with a single-band Hubbard model; the distinction does not change any verdict here, so it is noted only.
