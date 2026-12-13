# 01 Checklist and reference triage

## Part A: Checklist

### Cards selected

Paths are relative to `references/checklists/`.

- Core (all): `core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`
- `physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): sputtered films; claims on thickness, growth mode, stress
- `physics/condensed-matter/xrd.md` (T-XRD): phase, texture, lattice parameter, crystallite size from XRD
- `physics/condensed-matter/electron-microscopy.md` (T-ELECTRON-MICROSCOPY): morphology claims from SEM
- `physics/condensed-matter/scanning-probe-microscopy.md` (T-SCANNING-PROBE): AFM roughness
- `physics/condensed-matter/analytical-electron-microscopy.md` (T-ANALYTICAL-EM): SEM-EDX presence of elements and O/C signals
- `physics/condensed-matter/superconductivity.md` (CL-SUPERCONDUCTIVITY): reports Tc values from an inductive (shielding) measurement; only the Tc-definition item applies
- `physics/methods/model-fitting.md` (T-MODEL-FITTING): multi-component fits of positron lifetime spectra; claims rest on fitted τ1, τ2, I1, I2
- `physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one film per condition; a "reproducible" claim

Cards considered and not selected: `physics/methods/image-analysis.md` (no numbers are extracted from images by segmentation or thresholding; Sq is a standard AFM output); `physics/methods/large-facilities.md` (applies to synchrotron, neutron and XFEL data; the positron beamline is covered by the ad hoc items); `physics/condensed-matter/transport.md` (no transport data).

**Technique with no card:** positron annihilation spectroscopy (VE-PALS and DBS), which carries the defect claims. Ad hoc items AH-1 to AH-5 below are written for it, with the benchmark F. Tuomisto and I. Makkonen, Rev. Mod. Phys. 85, 1583 (2013), doi:10.1103/RevModPhys.85.1583 (record matched in this run; content to be checked in Phase 7). No card covers the inductive (two-coil) Tc measurement either; CL-SUPERCONDUCTIVITY item 4 and the core uncertainty card cover what matters.

### Items

| ID | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind Figs. 3–5 available, and where? ("Data will be made available on request") | C-AVAILABILITY 1 | Data availability, p. 11 |
| P-2 | Is the PALS/DBS analysis (fit model, S/W windows, defect-size model) described here or in a reachable source in enough detail to repeat it? | C-AVAILABILITY 2 | §2, deferral to [12] |
| P-3 | Does each quantity have one value across text and figures (AFM scan area; depth vs energy in Fig. 4a vs 4b; thickness values)? | C-CONSISTENCY 1 | §2, Figs. 2, 4 |
| P-4 | Can the derived numbers (lattice parameter 4.40 → 4.34 Å, crystallite size 18 → 36 nm, τav = ΣτiIi) be recomputed from the figures? | C-CONSISTENCY 2 | §3 p. 8, Figs. 3, 5 |
| P-5 | Do Figs. 1–5 show what the text says (compact vs columnar, "steadily", monotonic trends)? | C-CONSISTENCY 3 | §3 |
| P-6 | Are the separately labelled panels (SEM, AFM, PAS curves) independent data? | C-CONSISTENCY 4 | Figs. 1, 2, 4 |
| P-7 | Is there a control or reference in which the claimed defect–Tc link should be absent or differ, e.g. a film with varied defects at fixed texture/composition, or an annealed film? | C-CONTROLS 1 | Headline H6 |
| P-8 | Were randomization or blinding used? | C-CONTROLS 2 | Whole study |
| P-9 | Are the ordinary alternatives for the Tc decrease (N stoichiometry, texture, stress/lattice parameter, grain size, oxygen/contamination, thickness) tested by measurement? | C-CONTROLS 3 | H6, H7 |
| P-10 | Is the evidence in proportion to the claims (H6 "confirming", H7 "reproducible")? | C-EVIDENCE 1 | H6, H7 |
| P-11 | Does more than one independent method support the defect claims? (PALS and DBS share the positron probe; SEM/AFM are surface/morphology) | C-EVIDENCE 2 | H3, H4 |
| P-12 | Do the abstract and conclusions match the body in scope and qualification ("larger or possibly more concentrated" vs "average size"; "reduced compressive stress" without a stress measurement) | C-EVIDENCE 3 | Abstract, §4 |
| P-13 | Does any value lie beyond established limits? (Tc 11.8–14.4 K vs 15–17 K reported for NbTiN) | C-EVIDENCE 4 | Fig. 5(h) |
| P-14 | Is every processing step between raw data and plotted values described (PALS fits, S/W windows, XRD peak fitting, AFM levelling)? | C-PROCESSING 1 | Figs. 2–5 |
| P-15 | Are unprocessed data (raw lifetime spectra, Tc transition curves) shown? | C-PROCESSING 2 | Figs. 4, 5 |
| P-16 | Do τ1, τ2, I1, I2 survive changes in the fit (number of components, fixed parameters, source correction)? | C-PROCESSING 3 | Fig. 5(c–f) |
| P-17 | How many independent films per pressure? | C-STATISTICS 1 | Whole series |
| P-18 | Are trends given with effect sizes and uncertainties, not only described? | C-STATISTICS 2 | Fig. 5 |
| P-19 | How were the three pressures shown in Figs. 1–2 chosen; are all data shown? | C-STATISTICS 3 | Figs. 1, 2 |
| P-20 | Is the scatter consistent with the error bars? | C-STATISTICS 4 | Figs. 4, 5 |
| P-21 | Does each quantity carry an uncertainty with a stated origin (Sq ±, Tc error bars, PAS error bars, lattice parameter, crystallite size, thickness)? | C-UNCERTAINTY 1 | §3, Fig. 5 |
| P-22 | Are uncertainties propagated into derived quantities (τav, lattice parameter, crystallite size)? | C-UNCERTAINTY 2 | §3 |
| P-23 | Is the calibration of each instrument described (Tc thermometry, XRD angle scale, depth scale of PAS)? | C-UNCERTAINTY 3 | §2 |
| P-24 | Are the growth conditions complete enough to repeat (deposition time and rate, gas flows, target–substrate distance, bias polarity, how temperature was measured, discharge voltage)? | T-THIN-FILM-GROWTH 1 | §2 |
| P-25 | Was thickness measured on each film whose properties are reported? | T-THIN-FILM-GROWTH 2 | Fig. 1 |
| P-26 | Was the film composition (Nb/Ti, N, O) measured on each film, or assumed? | T-THIN-FILM-GROWTH 4 | §2, Fig. 1(g) |
| P-27 | Is the strain/stress state measured (in-plane and out-of-plane lattice parameters, sin²ψ, wafer curvature), or inferred from the symmetric peak shift? | T-THIN-FILM-GROWTH 5 | §3 p. 8, §4 |
| P-28 | Do the PAS signals at 6 keV come from the film and not the Si substrate? | T-THIN-FILM-GROWTH 7 | Fig. 4 |
| P-29 | Are all observed peaks assigned and the reference entry identified, over the measured 20–95° range? | T-XRD 1 | Fig. 3 |
| P-30 | Is the texture conclusion (relative intensities) supported beyond a symmetric θ–2θ scan (pole figures, rocking curves, texture coefficients)? | T-XRD 3, T-XRD 8 | H2 |
| P-31 | Were angle calibration and specimen displacement considered for the peak-shift and lattice-parameter claims? | T-XRD 4 | §3 p. 8 |
| P-32 | Was instrumental broadening removed for Scherrer sizes, and size/strain separated? | T-XRD 5 | §3 p. 8 |
| P-33 | For SEM morphology claims: how many regions per sample were examined, and how were they chosen? | T-ELECTRON-MICROSCOPY 5 | Fig. 1 |
| P-34 | SEM imaging conditions, coating, charging stated? | T-ELECTRON-MICROSCOPY 6 | §2, Fig. 1 |
| P-35 | Were AFM imaging conditions (tip, levelling) stated for Sq? | T-SCANNING-PROBE 1 (adapted to roughness) | Fig. 2 |
| P-36 | Are EDX peak assignments checked against overlaps (N Kα with Ti L, O Kα near Ti L/Nb)? Is the O/C attributed to surface without evidence? | T-ANALYTICAL-EM 2, 4 | Fig. 1(g) |
| P-37 | Is the Tc criterion stated, and are transition widths given? | CL-SUPERCONDUCTIVITY 4 | §2, Fig. 5(h) |
| P-38 | Is the number of lifetime components justified, and resolved by the data? | T-MODEL-FITTING 1 | §2, Fig. 5 |
| P-39 | Are τ and I correlations in the fit reported? (τ2 and I2 are often strongly correlated) | T-MODEL-FITTING 2 | Fig. 5(e, f) |
| P-40 | Residuals / χ² of the lifetime fits shown? | T-MODEL-FITTING 4 | — |
| P-41 | How were the fit uncertainties obtained? | T-MODEL-FITTING 7 | Fig. 5 |
| P-42 | Was the instrument time resolution (timing function) included? | T-MODEL-FITTING 8 | PALS |
| P-43 | How many films were made per condition, and are the films shown typical? | T-REPRODUCIBILITY 1 | Whole study |
| P-44 | Do replicate results come from independent depositions? (none reported) | T-REPRODUCIBILITY 2 | H7 |
| P-45 | Is the variation in Tc related to measured properties of each film (composition, thickness, defects)? | T-REPRODUCIBILITY 3 | H6 |
| P-46 | Storage time and ambient exposure between deposition, PAS and Tc measurements? | T-REPRODUCIBILITY 5 | — |
| P-47 | When the result is compared with the earlier HiPIMS study, are the measurement conditions and spreads compared? | T-REPRODUCIBILITY 6 | H7 |
| AH-1 | Is the defect-free (bulk) positron lifetime of NbTiN given, and are τ1 and I1 interpreted within a stated trapping model (e.g. saturation trapping vs a reduced bulk component)? | ad hoc (benchmark: Tuomisto & Makkonen 2013) | Fig. 5(c, d) |
| AH-2 | Is the claim of unchanged defect type supported by an S–W plot showing a single straight trajectory? | ad hoc (benchmark: Tuomisto & Makkonen 2013) | §3 p. 9 |
| AH-3 | Are the assignments of lifetimes to defect sizes (V1, V2, V5, V9, V15) based on calculations for NbTiN, with their source and uncertainty given? | ad hoc (benchmark: Tuomisto & Makkonen 2013) | Fig. 5 caption, [12] |
| AH-4 | Is the depth probed (implantation profile at 6 keV, positron diffusion to grain boundaries and surface) compatible with the depth relevant for the Tc measurement? | ad hoc (benchmark: Tuomisto & Makkonen 2013) | Figs. 4, 5 |
| AH-5 | Are fit quality, total counts and time resolution of the lifetime spectra stated, so the reader can judge whether two components are resolved? | ad hoc (benchmark: Tuomisto & Makkonen 2013) | §2 |

**Dropped card items:** T-THIN-FILM-GROWTH 3 (no in situ monitoring), 6 (no interface claim), 8 (not ALD); T-XRD 2 (no purity claim beyond "cubic phase"), 6, 7 (no refinement or phase fractions); T-ELECTRON-MICROSCOPY 1–4 (no TEM, no diffraction, no atomic-contrast claim); T-SCANNING-PROBE 2–8 (no layer heights, MFM, KPFM, PFM or C-AFM); T-ANALYTICAL-EM 1, 3, 5–8 (EDX used only for presence; no quantification, maps or EELS); CL-SUPERCONDUCTIVITY 1–3, 5, 6 (superconductivity of NbTiN is not in question; no resistance, field or heat-capacity claim); T-MODEL-FITTING 3, 5, 6 (folded into P-38–P-42 and AH-5); T-REPRODUCIBILITY 4, 7 (4 folded into P-24; no round robin).

## Part B: Reference triage

The paper's references with a DOI or arXiv identifier were checked with `scripts/verify_citations.py` (32 identifiers; 27 matches, 4 mismatches, 1 lookup reported "not found" by the script, later confirmed to resolve at doi.org). No correction, expression of concern or retraction was reported on any record.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [12] Lakki Reddy Venkata et al., Mater. Des. 268, 116504 (2026) | Basis of method (PAS procedures, defect-size thresholds V1…V15, monovacancy range); comparison underpinning H7 ("reproducible across different sputtering processes") | §1 p. 2; §2 p. 4; §3 p. 9; Fig. 5 caption; §4 | matches | none | high |
| [41] Wang et al., Sci. Rep. 9, 3534 (2019) | Sole support for inferring "no major change in the local defect chemistry" from S–W behaviour | §3 p. 9 | matches | none | medium |
| [24] Zhang et al., Supercond. Sci. Technol. 37, 095010 (2024) | Source of numbers in Introduction; also documents that N deficiency/excess lowers Tc (relevant to the alternative explanation) | §1 p. 2 | matches | none | medium |
| [39] Windischmann, Crit. Rev. Solid State Mater. Sci. 17, 547 (1992) | Supports the peening/compressive stress interpretation of the peak shift | §3 p. 8 | matches | none | medium |
| [40] Hoffman, J. Vac. Sci. Technol. A 12, 953 (1994) | Supports the tensile-stress interpretation | §3 p. 8 | no identifier in the paper; record found as doi:10.1116/1.579073, matches (paper omits volume, pages and the "A" of the journal) | none | medium |
| [26]–[29] Quéré & Rullier 1989; Alloul et al. 2009; Chudy et al. 2012; Obaidat et al. 2008 | One of several supports for "vacancy-type defects ... may disturb the lattice and weaken electron–phonon coupling, thereby reducing Tc" | §1 p. 2 | all match | none | medium |
| [30] Uvarov & Popov 2007; [31] Incalza et al. arXiv:2512.18063 | Basis of method (Scherrer, K ≈ 0.9) | §2 p. 4 | match | none | low |
| [37] Fonnesu et al., SRF2021 (JACoW) | Basis of method (inductive Tc setup) | §2 p. 4 | script reported "not found" (Crossref); the DOI 10.18429/JACOW-SRF2021-SUPFDV018 resolves at doi.org to the JACoW SRF2021 page; treated as matches | none | medium |
| [38] Yamamoto et al., Physica C 185–189, 2719 (1991) | Reference for cubic δ-NbTiN phase (and implicitly the dashed reference positions) | §3 p. 8 | matches | none | low |
| [33] Wagner et al., AIP Conf. Proc. (2018) | Basis of method (MePS/ELBE) | §2 | mismatch: the reference gives no year, volume or venue name; record is AIP Conf. Proc. 2018, article 040003 | none | low |
| [32] Michel, JLSRF 2, A39 (2016) | Facility description | §2 | mismatch reported on first author only because the record lists "Dr. Michel"; otherwise matches | none | low |
| [35] Olsen et al. PALSfit (2007); [36] Anwand et al. (2012); [34] Grodzicki et al. (2024) | Basis of method | §2 | match | none | low |
| [18] Di Leo, J. Low Temp. Phys. 78 | Source of numbers (Tc 16–17 K) in Introduction | §1 | mismatch: year 1990 in the record vs 1989 in the paper | none | low |
| [20], [21], [23], [25] | Source of numbers in Introduction (background comparisons) | §1 | match | none | low |

**Background, low priority:** [1]–[11], [13]–[17], [19], [22]. Of these, [7] has a record mismatch (arXiv record year 2023; the paper gives 2024). [8], [9], [14]–[17], [19], [22] have no DOI or arXiv identifier and were not checked; [15] (Chapman) is given with no publisher or year.

### Reading list for Phase 4

[12] (high), [41] (medium), [24] (medium), [39] (medium).

### Incomplete or placeholder citations

- [15] Chapman, "Glow Discharge Processes - Sputtering and Plasma Etching" has no publisher, place or year.
- [40] Hoffman gives no volume, pages or DOI, and calls the journal "Journal of Vacuum Science and Technology" (it is J. Vac. Sci. Technol. A).
- [33] gives no year, volume or proceedings title.
- [9] Valente-Feliciano 2014 has no venue (a PhD thesis is implied but not stated).
- No "[ref]" placeholders and no in-text citation without a list entry were found.

### Relevant work not cited

- J. A. Thornton, J. Vac. Sci. Technol. 11, 666 (1974), doi:10.1116/1.1312732 (record matched): the standard structure-zone model relating sputtering pressure and substrate temperature to columnar morphology. The paper's morphology argument (§3 pp. 5–6) is exactly this model, and a reader would expect it to be cited.
- F. Tuomisto and I. Makkonen, Rev. Mod. Phys. 85, 1583 (2013), doi:10.1103/RevModPhys.85.1583 (record matched): standard review of positron trapping models, S–W analysis and defect identification, relevant to τ1 interpretation and the S–W conclusion.
