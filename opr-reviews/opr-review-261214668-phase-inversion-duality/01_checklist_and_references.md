# Phase 1: Checklist and reference triage

No sub-agent tool was available in this run; Part A and Part B were both written by the main agent.

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:

- `references/checklists/physics/condensed-matter/phase-transitions.md` (CL-PHASE-TRANSITIONS): the paper states the order of a transition (continuous percolation) and reports a scaling collapse.
- `references/checklists/physics/condensed-matter/transport.md` (T-TRANSPORT): four-probe van der Pauw resistance is the main measured quantity.
- `references/checklists/physics/condensed-matter/optical-spectroscopy.md` (T-OPTICAL-SPECTROSCOPY): reflectivity at 521 nm is used as a quantitative measure of metallic fraction. Only item 3 (absolute/scaled reflectance) is adjacent; items 1, 2, 4-8 dropped (no absorption edges, KK, ellipsometry, THz or conductivity models).
- `references/checklists/physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): PLD-grown VO2 film; thickness (~40 nm vs ~100 nm) carries the 2D argument. Items 3 (no RHEED), 6 (no interface claim) and 8 (not ALD) dropped.
- `references/checklists/physics/condensed-matter/xrd.md` (T-XRD): phase confirmed by XRD. Only items 1, 2 and 8 kept; items 3-7 dropped (no refinement, size, strain or phase fractions from XRD).
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): GEM fits with fixed/tied parameters carry claims.
- `references/checklists/physics/methods/monte-carlo-inference.md` (T-MONTE-CARLO-INFERENCE): data interpreted by comparison with simulated resistor-network configurations. Items 3, 4, 6 (MCMC, priors) dropped.
- `references/checklists/physics/methods/sample-environment.md` (T-SAMPLE-ENVIRONMENT): the central object is hysteresis between temperature-sweep directions and its rate dependence. Items 1, 4 (field, strain) dropped.
- `references/checklists/physics/methods/low-noise-electronics.md` (T-LOW-NOISE-ELECTRONICS): four lock-ins, preamplifier, dynamic range ~2000. Item 7 (harmonics) dropped.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): all main data from one film; thickness comparison rests on two films. Item 7 (round robin) dropped.

Not selected: `methods/cryogenics-thermometry.md` (applies below ~4 K; this work is at 330-374 K, but its item 2 on sensor vs sample temperature is folded into P-24 below); `methods/image-analysis.md` (only simulated images are segmented); `condensed-matter/scanning-probe-microscopy.md` (AFM used only for an rms roughness).

Techniques with no card: (i) the conversion of a two-probe-type data pair (resistance, reflectivity) into a conductivity-vs-phase-fraction curve and its test against the Keller-Dykhne-Mendelson duality; (ii) finite-contrast percolation scaling collapse. Ad hoc items A-1 and A-2 cover these.

### Items

| ID | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 1-4 available with an identifier? | C-AVAILABILITY 1 | Data statement, Ref. [98] |
| P-2 | Is the simulation code available or described well enough to rewrite? | C-AVAILABILITY 2 | SM III, End Matter |
| P-3 | Does each quantity (h, t, pc, film thickness, lattice size, run counts) have one value throughout? | C-CONSISTENCY 1 | Text, captions, SM |
| P-4 | Can derived numbers be recomputed (sqrt h, scaling window, Delta = h^{1/(t+s)})? | C-CONSISTENCY 2 | Figs. 2-3, SM VI |
| P-5 | Do the figures show what the text says (flat product line, pc1 + pc2, collapse quality)? | C-CONSISTENCY 3 | Figs. 2-4 |
| P-6 | Do panels labelled as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 1, 2, S6 |
| P-7 | Is there a control in which the duality should be absent, and is it absent there? | C-CONTROLS 1 | SM IV (thicker film), Fig. 4a |
| P-8 | Were analysis choices (p scaling, h, pc definition) fixed before seeing the symmetry? | C-CONTROLS 2 | pp. 1-3 |
| P-9 | Is each ordinary alternative to the duality interpretation (probe lag, symmetric branch shift, reflectivity nonlinearity, T-dependent h) tested by measurement? | C-CONTROLS 3 | Figs. 1-2 |
| P-10 | For the tier-3 claims (duality, matching lattices, critical percolation), is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | H-3, H-4, H-5, H-9 |
| P-11 | Does more than one independent kind of measurement support each headline? | C-EVIDENCE 2 | Throughout |
| P-12 | Do abstract and conclusions match the body in strength? | C-EVIDENCE 3 | Abstract, Conclusions |
| P-13 | Any value beyond established limits (e.g. t = 2.25 vs 2D t ~ 1.3)? | C-EVIDENCE 4 | GEM fits |
| P-14 | Is each processing step from raw R(T), reflectivity(T) to sigma~(p) described with parameters? | C-PROCESSING 1 | pp. 1-2 |
| P-15 | Is unprocessed data shown alongside processed for the headline? | C-PROCESSING 2 | Fig. 1a,b; only 3 of 7 rates |
| P-16 | Do the symmetry and the collapse survive reasonable changes in processing (p endpoints, h choice, pc definition)? | C-PROCESSING 3 | Figs. 2-3 |
| P-17 | How many independent samples, and what is the unit of replication? | C-STATISTICS 1 | One ~40 nm film; one ~100 nm film |
| P-18 | Are effect sizes given with uncertainties (deviation of the Eq. 2 product from h; pc1 + pc2 - 1)? | C-STATISTICS 2 | Fig. 2 |
| P-19 | Are selection choices disclosed (which sweeps, order, exclusions)? | C-STATISTICS 3 | Fig. 2, Ref. [71] |
| P-20 | Is the scatter consistent with the measurement? | C-STATISTICS 4 | Figs. 2-3 |
| P-21 | Do h, pc, t and the duality product carry uncertainties? | C-UNCERTAINTY 1-2 | Throughout |
| P-22 | Is the reflectivity calibration (p = 0 and 1 anchors) and temperature calibration described? | C-UNCERTAINTY 3 | pp. 1-2, End Matter |
| P-23 | Is the critical point fixed independently, the fitted range stated, and the sensitivity of the collapse to exponents and pc shown? | CL-PHASE-TRANSITIONS 5 | Fig. 3 |
| P-24 | Is the rate-dependent hysteresis shown to belong to the sample and not to the measurement (thermal lag between probes / thermometer)? | CL-PHASE-TRANSITIONS 4; T-SAMPLE-ENVIRONMENT 3 | Figs. 1-2 |
| P-25 | Is the transition width intrinsic or from a distribution of local Tc? | CL-PHASE-TRANSITIONS 7 | Fig. 1 |
| P-26 | Sharp transition vs crossover: does finite h permit a "critical" claim at all? | CL-PHASE-TRANSITIONS 2 | Fig. 3, SM VI |
| P-27 | Contacts, terminal configuration, ohmicity? | T-TRANSPORT 1 | End Matter |
| P-28 | Conversion of van der Pauw resistance to conductivity; does the film geometry meet vdP assumptions? | T-TRANSPORT 2 | pp. 1-2 |
| P-29 | Is current uniform; does the result depend on contact pairs; is the inhomogeneous two-phase film compatible with a single vdP value? | T-TRANSPORT 5 | Fig. 1 |
| P-30 | Excitation level and frequency; independence of the result from them (self-heating near the MIT)? | T-TRANSPORT 6 | End Matter |
| P-31 | How was reflectance put on a scale that measures metallic fraction (anchors, linearity, spot)? | T-OPTICAL-SPECTROSCOPY 3 | pp. 1-2 |
| P-32 | Growth conditions given in full? | T-THIN-FILM-GROWTH 1 | SM I |
| P-33 | How was film thickness determined, on the measured films? | T-THIN-FILM-GROWTH 2 | SM I, SM IV |
| P-34 | Oxygen stoichiometry measured or assumed? | T-THIN-FILM-GROWTH 4 | SM I |
| P-35 | Strain state measured? | T-THIN-FILM-GROWTH 5 | SM I |
| P-36 | Is the signal from the film and not the substrate? | T-THIN-FILM-GROWTH 7 | SM I |
| P-37 | Are all XRD peaks assigned; other vanadium oxides excluded; more than a symmetric scan? | T-XRD 1, 2, 8 | Figs. S1-S2 |
| P-38 | Is the GEM model choice justified, and the number of free parameters matched to the data? | T-MODEL-FITTING 1 | Eq. 1 |
| P-39 | Are fitted parameters correlated or poorly determined? | T-MODEL-FITTING 2 | t vs pc |
| P-40 | Weighting and error model of the fits? | T-MODEL-FITTING 3 | Eq. 1 fits |
| P-41 | Residuals and goodness of fit shown? | T-MODEL-FITTING 4 | Figs. 1c-e, 2 |
| P-42 | When GEM is preferred over Bruggeman/Maxwell-Garnett, what criterion? | T-MODEL-FITTING 5 | p. 2 |
| P-43 | Which parameters were fixed or tied (pc2 = 1 - pc1; t global; t = s = 1.3), and how do results change? | T-MODEL-FITTING 6 | Figs. 1-3 |
| P-44 | How were fit uncertainties obtained? | T-MODEL-FITTING 7 | Not given |
| P-45 | Is the simulation validated against a known case? | T-MONTE-CARLO-INFERENCE 1 | Fig. S5 |
| P-46 | Was the inverse (trial-and-error) procedure tested on synthetic data with known microstructure? | T-MONTE-CARLO-INFERENCE 2 | Fig. 4b, SM III |
| P-47 | Are simulated sample sizes adequate and their uncertainty carried? | T-MONTE-CARLO-INFERENCE 5 | Figs. 4, S7, S8, EM2 |
| P-48 | Random-number generator and independence of runs? | T-MONTE-CARLO-INFERENCE 7 | SM III |
| P-49 | Are simulated outputs compared with features the procedure was not tuned to? | T-MONTE-CARLO-INFERENCE 8 | Fig. 4c |
| P-50 | Thermal history and protocol stated (order of sweeps, resets, sample evolution)? | T-SAMPLE-ENVIRONMENT 2 | Ref. [71] |
| P-51 | Sweep rate dependence of hysteresis and drift shown, and time per point? | T-SAMPLE-ENVIRONMENT 3 | Figs. 1-2 |
| P-52 | Atmosphere during measurement? | T-SAMPLE-ENVIRONMENT 5 | End Matter |
| P-53 | Grounding and differential inputs? | T-LOW-NOISE-ELECTRONICS 1 | Fig. EM1 |
| P-54 | Pickup and background at ~9 Hz; why this frequency? | T-LOW-NOISE-ELECTRONICS 2 | End Matter |
| P-55 | Is the 100 MOhm preamplifier input impedance adequate versus the insulating-state sample resistance and contact resistance? | T-LOW-NOISE-ELECTRONICS 3 | End Matter |
| P-56 | Noise floor vs signal at the insulating end? | T-LOW-NOISE-ELECTRONICS 4 | Fig. 1a |
| P-57 | Which lock-in output (X, R) is plotted, and the quadrature component? | T-LOW-NOISE-ELECTRONICS 5 | End Matter |
| P-58 | Lock-in time constant vs ramp rate (up to 15 K/min at ~9 Hz)? | T-LOW-NOISE-ELECTRONICS 6 | End Matter |
| P-59 | Calibration of the current-sense gain chain? | T-LOW-NOISE-ELECTRONICS 8 | End Matter |
| P-60 | How many films were made and measured; is the 40 nm film typical? | T-REPRODUCIBILITY 1 | Throughout |
| P-61 | Are the 40 nm and 100 nm films independent preparations under the same conditions? | T-REPRODUCIBILITY 2, 4 | SM IV |
| P-62 | Is the presence/absence of duality related to measured sample properties beyond thickness (h, quality)? | T-REPRODUCIBILITY 3 | SM IV |
| P-63 | Ageing and evolution with thermal cycling? | T-REPRODUCIBILITY 5 | Ref. [71] |
| P-64 | Comparison with other labs' results (McLachlan's printed-ink data, Lin et al. cluster counts, Rozen et al. thick film)? | T-REPRODUCIBILITY 6 | pp. 4, End Matter, SM IV |
| A-1 | Does the duality test rest on its stated preconditions: a two-phase medium with fixed, temperature-independent phase conductivities; statistical isotropy; strictly 2D conduction; and a phase-fraction variable that is the same on both branches? A symmetric branch shift of a self-dual curve also satisfies Eq. 2. | ad hoc; benchmark Keller 1964 [49], Dykhne 1971 [48], Mendelson 1975 [50] | Eq. 2, Fig. 2 |
| A-2 | A finite-h scaling collapse tests the scaling form only if h (or the crossover scale) is varied or if the exponents and pc are determined independently; is that the case? | ad hoc; benchmark Efros & Shklovskii 1976 [73], Straley 1977 [72] | Fig. 3 |

Benchmarks for A-1 and A-2 are the paper's own references and are read in Phase 4. If not opened, the items stand as unverified judgement.

## Part B: Reference triage

`verify_citations.py` was run once on 76 references for which a DOI could be identified (the paper's bibliography gives no DOIs; DOIs were found by Crossref bibliographic search). Output: 74 matches, 2 not found (see notes on [93] and [98]). Records were then compared by hand where the script could not match titles because of MathML markup.

### References the argument leans on

| Ref | Short reference | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|---|
| [48] | Dykhne, Sov. Phys. JETP 32, 63 (1971) | Theoretical basis (duality) | Abstract-level claim, p. 3, SM V | not checked (no DOI; JETP archive) | none found | high |
| [49] | Keller, J. Math. Phys. 5, 548 (1964) | Theoretical basis (duality theorem) | p. 3 | matches (doi:10.1063/1.1704146) | none | high |
| [50] | Mendelson, J. Appl. Phys. 46, 4740 (1975) | Theoretical basis (duality for 2D heterogeneous media) | p. 3, SM V | matches (doi:10.1063/1.321549) | none | high |
| [51] | Torquato, Random heterogeneous materials (2002) | Theoretical basis; SM V derivation "closely follows Ref. 51" | p. 3, SM V | not checked (book) | - | medium |
| [72] | Straley, PRB 15, 5733 (1977) | Theoretical basis (scaling; u = 1/2 in 2D) | p. 3, Fig. 3 | matches | none | high |
| [73] | Efros & Shklovskii, PSS(b) 76, 475 (1976) | Theoretical basis (scaling, sigma(pc) ~ sqrt(sigma_I sigma_M)) | p. 3, Fig. 3 | matches | none | high |
| [74] | Straley, J. Phys. C 9, 783 (1976) | Scaling framework | Fig. 3 caption | matches | none | medium |
| [77] | Clerc et al., Adv. Phys. 39, 191 (1990) | Source of number t = s ~ 1.3 in 2D | p. 3, Table S1 | matches | none | high |
| [78] | Snarskii et al., Transport Processes in Macroscopically Disordered Media (2016) | Source of the critical window |x| <= 1 | p. 3 | not checked (book) | - | medium |
| [57] | McLachlan, Blaszkiewicz, Newnham, J. Am. Ceram. Soc. 73, 2187 (1990) | Basis of method (GEM Eq. 1) | p. 2, SM II | matches | none | high |
| [59] | McLachlan, J. Phys. C 20, 865 (1987) | Comparison (printed-ink dual images show hysteresis) | Ref. [58], End Matter | **mismatch**: J. Phys. C 20, 865 (1987) is "An equation for the conductivity of binary mixtures with anisotropic grain structures"; the cited title is J. Phys. C 21, 1521 (1988), doi:10.1088/0022-3719/21/8/025 | none | medium |
| [84] | Sykes & Essam, PRL 10, 3 (1963) | Theoretical basis (matching lattices, pc + pc* = 1) | Abstract claim, p. 3 | matches | none | high |
| [97] | Mendelson, PRE 56, 6586 (1997) | Comparison: correlated bond placement shifts pc and gives matching lattices | End Matter | matches | none | high |
| [85] | Note citing Kesten, Percolation Theory for Mathematicians (1982) p. 38 | Basis of dual-lattice/matching statement | p. 3 | not checked (book) | - | medium |
| [86] | Kirkpatrick, PRL 27, 1722 (1971) | Benchmark for simulation validation (Fig. S5) | SM III | matches | none | medium |
| [20] | Lin et al., Sci. China 65, 297411 (2022) | Comparison: cluster counts in V2O3 from imaging | p. 4, SM III | matches (doi:10.1007/s11433-022-1932-9) | none | medium |
| [18] | Rozen et al., APL 88, 081902 (2006) | Comparison for thick-film data (Fig. S9) and reflectivity as phase fraction | p. 2, SM IV | matches | none | medium |
| [17] | Koughia et al., JVST A 38, 063401 (2020) | Reflectivity as weighted phase contributions | p. 2 | matches (doi:10.1116/6.0000443) | none | medium |
| [54]-[56] | Kalcheim 2019; del Valle 2021; Gunes 2021 | Reflectivity as weighted phase contributions (with [17], [18]) | p. 2 | all match | none | medium |
| [12], [32] | Sharoni 2008; Wang 2015 | Support for "Bernoulli percolation does not explain experiments" and "random resistance network cannot explain any of the results" | pp. 1, 3 | match | none | medium |
| [31] | Burgy, Dagotto, Mayr, PRB 67, 014410 (2003) | Speculation that percolation is discontinuous | p. 1 | matches | none | medium |
| [70] | Berlyand & Golden, PRB 50, 2114 (1994) | Continuum vs lattice; sigma(pc) ~ sqrt h | pp. 3-4 | matches | none | low |
| [6], [13] | Kundu 2023; Bar 2018 | Rate-dependent hysteresis width "well-known" | p. 2 | match | none | low |
| [96] | Bajaj & Bansal, Meas. Sci. Technol. 37, 045204 (2026) | Basis of method (cryostat, ramps) | End Matter | matches (doi:10.1088/1361-6501/ae3596) | none | medium |
| [98] | Zenodo data set | Data availability | Data statement | not found in Crossref (DataCite DOI); doi.org resolves it (HTTP 302 to zenodo.org; a made-up Zenodo DOI returns 404), but zenodo.org is not reachable from this session | - | low (availability only) |

### Background references (low priority)

[1]-[5], [7]-[11], [14]-[16], [19], [21]-[30], [33]-[47], [52], [53], [58], [60]-[69], [71], [75], [76], [79]-[83], [87]-[95]. Records checked where a DOI exists: all match except as noted. Not checked (books, chapters, notes, or no DOI): [14], [15], [21], [35], [52], [53], [58], [61], [62], [69], [71], [75], [79]-[82], [91]. Notes:

- [40] Marković et al., Nat. Rev. Phys. 2, 499 (2020): record carries a correction notice (doi:10.1038/s42254-021-00358-7). Cited as background only.
- [65] Hilton et al., PRL 99, 226401 (2007): an erratum exists (PRL 100, 019906 (2008), found by Crossref search). Background only (SM II).
- [10] Liu et al. PRL 116, 036401: the paper itself cites the erratum (116, 209901).
- [93] Guzmán-Verri et al., Nature 576, 429 (2019): record matches under doi:10.1038/s41586-019-1824-9 (an initial DOI guess in this run was wrong; the paper gives no DOI).
- [37] and [39] are the same paper (Szabo et al., PRL 124, 137402 (2020)) listed twice.
- [30] is a compound entry (Jin et al. PRL 129, 245701 and a Physics viewpoint, doi:10.1103/physics.15.188); both records found.

### Incomplete or placeholder citations

- None of the form "[ref]". The main text cites "[Eq. S4]" for the GEM; SM equation numbers restart, so "Eq. S4" denotes different equations in SM II, III and V.
- Ref. [59] is misattributed (title belongs to J. Phys. C 21, 1521 (1988)).
- Ref. [39] duplicates [37].

### Relevant work not cited

None named with enough confidence to add as a verified source in this run. (A reader might expect work on thermal-lag artefacts in rate-dependent hysteresis measurements and on the optical effective-medium response of VO2 films near the transition; no specific source was opened, so none is listed.)
