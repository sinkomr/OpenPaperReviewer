# Phase 1: Checklist and reference triage

No sub-agent tool was available in this run, so Part A was written by the main agent (see 07_verification.md).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards:

- `references/checklists/physics/condensed-matter/superconductivity.md` (CL-SUPERCONDUCTIVITY): the paper claims superconductivity and new Tc values from resistance drops, RF anomalies, critical fields and critical currents.
- `references/checklists/physics/condensed-matter/high-pressure.md` (T-HIGH-PRESSURE): all data are from diamond anvil cells.
- `references/checklists/physics/condensed-matter/transport.md` (T-TRANSPORT): four-probe R(T), I–V curves, Jc.
- `references/checklists/physics/condensed-matter/xrd.md` (T-XRD): phase identification, lattice parameters, crystallite size from synchrotron XRD.
- `references/checklists/physics/condensed-matter/analytical-electron-microscopy.md` (T-ANALYTICAL-EM): La:Th ratio and Ga content from SEM-EDX.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): gap, λL, ΔC/C from fits of Jc(T); Bloch–Grüneisen fit; one- vs two-gap comparison.
- `references/checklists/physics/methods/low-noise-electronics.md` (T-LOW-NOISE-ELECTRONICS): lock-in RF, 2nd/3rd-harmonic signals, pulsed-current offsets.
- `references/checklists/physics/methods/large-facilities.md` (T-LARGE-FACILITIES): synchrotron XRD at Sirius EMA.
- `references/checklists/physics/methods/first-principles-evidence.md` (T-FIRST-PRINCIPLES-EVIDENCE): DFT EOS and electron–phonon estimates used to support volumes and λ.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): headline Tc from one DAC; comparison with other laboratories' (La,Ce)H and LaH10 data; sample degradation.

Techniques used in the paper with no card: the contactless radio-frequency transmission/reflection method with Lenz lenses (central to the "two independent methods" headline), and the extraction of a superconducting gap from self-field critical current (Talantsev–Tallon method; covered only generically by T-MODEL-FITTING). Ad hoc items are written for both.

Cards considered and not selected: T-VIBRATIONAL-SPECTROSCOPY (Raman is used only for pressure and to show the H2 vibron, covered by T-HIGH-PRESSURE item 2), T-MAGNETOMETRY (no magnetometry), T-QUANTUM-OSCILLATIONS (16 T steady fields, no oscillations), CL-PHASE-TRANSITIONS (covered by CL-SUPERCONDUCTIVITY), T-CRYSTAL-GROWTH (alloys are arc-melted precursors, not the samples whose phase purity is claimed; composition is covered by T-ANALYTICAL-EM).

### Items

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data statement p. 12 |
| P-2 | Is the analysis (Le Bail, Jc fitting, RF background subtraction) available as code or described well enough to repeat? | C-AVAILABILITY 2 | SI S3–S4, Fig. 4e, Fig. 3d |
| P-3 | Does each quoted quantity carry an uncertainty, and is its origin stated? | C-UNCERTAINTY 1 | Tc values, Δ(0), λL, Bc2, volumes |
| P-4 | Are uncertainties carried into derived quantities (ξ, κ, VF, Bc1, λ)? | C-UNCERTAINTY 2 | pp. 5–7, Table S3 |
| P-5 | Are pressure and temperature calibrations described? | C-UNCERTAINTY 3 | SI S3; Raman figures S3–S8 |
| P-6 | Is there a control in which the effect should be absent (e.g., pure LaH10 made the same way, or a field/frequency null for RF)? | C-CONTROLS 1 | Stabilization and "minimal suppression" claims; RF anomalies |
| P-7 | Were expectation-protecting steps taken (e.g., in choosing anomalies, background polynomials)? | C-CONTROLS 2 | RF anomaly picking, Fig. 4, S22 |
| P-8 | Is each ordinary alternative to the headline interpretations tested by a measurement? (phase separation into LaH10/ThH10 domains; thermal or instrumental RF artefacts; intergranular weak links in Jc) | C-CONTROLS 3 | Fig. 1, Fig. 4, Fig. 3d |
| P-9 | Is each processing step described (background subtraction, smoothing, rescaling, offset subtraction)? | C-PROCESSING 1 | Fig. 4e–g (polynomial background, SG smoothing), Fig. 5a (rescaled), I–V offset |
| P-10 | For headline results, is unprocessed data shown? | C-PROCESSING 2 | Fig. S27b raw RF; Fig. 5a |
| P-11 | Do the features survive reasonable processing changes? | C-PROCESSING 3 | 83 K and 253 K RF anomalies |
| P-12 | Is the evidence for tier-3 claims stronger than for routine ones? | C-EVIDENCE 1 | XH16 at ~253 K |
| P-13 | Does more than one independent method support each headline claim, on the same sample? | C-EVIDENCE 2 | 232 K Tc, 83 K, 253 K, field dependence |
| P-14 | Does each concluding statement correspond to a result, no stronger than that result? | C-EVIDENCE 3 | Abstract, Conclusions |
| P-15 | Is any value beyond established limits, and is that acknowledged? | C-EVIDENCE 4 | 253 K RF feature at 123 GPa vs LaH10 |
| P-16 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | Jc cross section; Tc of S3 (225/228/240 K); Bc1 vs Bp; pressure ranges |
| P-17 | Can derived numbers be recomputed from inputs? | C-CONSISTENCY 2 | ξ, VF, Bc1, Bp, Jc, Carbotte Δ |
| P-18 | Does each figure show what the text says? | C-CONSISTENCY 3 | Figs. 3–5, S21–S27 |
| P-19 | Are separate measurements shown as separate data? | C-CONSISTENCY 4 | Fig. 3c vs Fig. S24c; Fig. S21b vs Fig. 5a |
| P-20 | Is the number of independent samples stated, and what counts as one? | C-STATISTICS 1 | DACs S0–S5, SM; Tc(P) points |
| P-21 | Are effects reported with uncertainties rather than thresholds? | C-STATISTICS 2 | Tc increase "20–40 K" over (La,Ce)H |
| P-22 | Are selection choices disclosed (which curves shown, which DAC is "representative")? | C-STATISTICS 3 | Fig. 5a, Fig. 5c |
| P-23 | Is the scatter consistent with stated uncertainties? | C-STATISTICS 4 | Tc(P) scatter vs "bell-shaped" claim |
| P-24 | Does the resistance fall to zero within a stated resolution, with residual value given? | CL-SUPERCONDUCTIVITY 1 | Fig. 3a inset, S21, S23b |
| P-25 | Is diamagnetic shielding/flux expulsion shown with volume fraction? | CL-SUPERCONDUCTIVITY 2 | RF section (no magnetometry) |
| P-26 | Is there a thermodynamic signature? | CL-SUPERCONDUCTIVITY 3 | none; ΔC/C only inferred from Jc fit |
| P-27 | Which criterion defines each Tc, and do probes agree on the same sample? | CL-SUPERCONDUCTIVITY 4 | onset vs R50 vs RF 50% |
| P-28 | Does the transition move down in field in every probe, and are criteria stated? | CL-SUPERCONDUCTIVITY 5 | Fig. 3b, Fig. S26 |
| P-29 | Is it shown which phase carries the superconductivity? | CL-SUPERCONDUCTIVITY 6 | XH10 vs XH9 vs XH16 vs XH6 vs Au/Ta |
| P-30 | Which pressure gauge and calibration, and at what temperature? | T-HIGH-PRESSURE 1, 3 | All pressure values |
| P-31 | If diamond Raman edge is used, which calibration, and was it cross-checked? | T-HIGH-PRESSURE 2 | Fig. S8 (diamond edge) |
| P-32 | How large is the pressure gradient across the sample? | T-HIGH-PRESSURE 5 | SM 113–123 GPa; ±3 GPa |
| P-33 | Are leads insulated and four-terminal configuration kept; can current bypass the sample? | T-HIGH-PRESSURE 6, T-TRANSPORT 1 | Ta/Au electrodes, CaF2/epoxy and Ta2O5 gaskets |
| P-34 | Is the conversion to Jc (geometry, thickness) justified? | T-TRANSPORT 2 | Fig. 3d, SI S3 |
| P-35 | Is the current distribution uniform, and do results depend on contact pair? | T-TRANSPORT 5 | Fig. S21a three channels; "XH9 bridge" |
| P-36 | Are excitation level, heating and offsets shown not to matter? | T-TRANSPORT 6 | 380 mA pulses; degradation S24d |
| P-37 | Is every peak assigned and every reflection of the claimed phase accounted for? | T-XRD 1 | Figs. 1, 2, S11–S19 |
| P-38 | Where single-phase is claimed, is the detection limit stated? | T-XRD 2 | XH4 "completely homogeneous and single-phase" |
| P-39 | Where lattice parameters carry a conclusion (composition, solid solution), is the scale calibrated and the distinction from end members shown? | T-XRD 4 | Solid solution vs LaH10/ThH10 |
| P-40 | Where crystallite size is derived from widths, is instrumental broadening removed and size/strain separated? | T-XRD 5 | XH4 5–6 nm |
| P-41 | Is the refinement fit shown with model plausibility? | T-XRD 6 | Le Bail fits |
| P-42 | Is the La:Th ratio quantified with method and uncertainty, and from the right region? | T-ANALYTICAL-EM 3, 5 | Fig. S2 |
| P-43 | Is the model for Jc(T) justified and the number of free parameters matched to the data? | T-MODEL-FITTING 1 | Fig. 3d |
| P-44 | Are correlated parameters reported (Δ, Tc, λL, ΔC/C)? | T-MODEL-FITTING 2 | Fig. 3d |
| P-45 | Are residuals shown, and how was the one- vs two-gap preference decided? | T-MODEL-FITTING 4, 5 | Fig. 3d |
| P-46 | Which parameters were fixed (Tc, cross section) and how do results change? | T-MODEL-FITTING 6 | Fig. 3d |
| P-47 | How were fitted uncertainties obtained? | T-MODEL-FITTING 7 | Δ(0) ± 4.5 meV |
| P-48 | For lock-in and harmonic signals, are pickup, nonlinearity, phase and filter settings addressed? | T-LOW-NOISE-ELECTRONICS 2, 5, 7 | Fig. 4d–g, S25, S26 |
| P-49 | What did the beam see, and is the instrument configuration and resolution given? | T-LARGE-FACILITIES 2, 3, 7 | XRD maps, CeO2 standard |
| P-50 | Does the DFT model correspond to the sample (ordering, stoichiometry), and is convergence shown? | T-FIRST-PRINCIPLES-EVIDENCE 2, 3 | Fig. 5d, Fig. S29 |
| P-51 | Does the calculation test the interpretation or only illustrate it? | T-FIRST-PRINCIPLES-EVIDENCE 7 | λDFT agreement with λ from BG fit |
| P-52 | How many samples showed the effect; is the headline value the best or typical? | T-REPRODUCIBILITY 1 | 232 K from one DAC |
| P-53 | Are replicates independent preparations? | T-REPRODUCIBILITY 2 | S1 multiple heatings |
| P-54 | Is ageing/degradation during measurement addressed? | T-REPRODUCIBILITY 5 | Fig. S24d; air stability of films |
| P-55 | When comparing with other labs, is the inter-laboratory spread considered? | T-REPRODUCIBILITY 6 | (La,Ce)H, LaH10 comparisons |
| P-56 | RF method: is the RF anomaly shown to shift with magnetic field at a fixed carrier frequency, and is a reference run without the superconducting sample (or above Tc) shown? | ad hoc; benchmark: Timofeev et al., Rev. Sci. Instrum. 73, 371 (2002) [paper ref 44] | Fig. 4, S26, S27 |
| P-57 | RF method: is the RF transition temperature compared with the resistive Tc on the same sample and pressure? | ad hoc; benchmark: Timofeev et al. (2002) [ref 44] | DAC SM vs S1–S3 |
| P-58 | Gap from self-field Jc: is the self-field condition met (sample dimensions vs λL), is the current-carrying cross section known, and are granular weak links excluded? | ad hoc; benchmark: Talantsev and Tallon, Nat. Commun. 6, 7820 (2015) [paper ref 32] | Fig. 3d |
| P-59 | Gap from self-field Jc: is the Tc used in the fit the Tc of the phase actually carrying the current? | ad hoc; benchmark: Talantsev and Tallon (2015) [ref 32] | Fig. 3d, Tc(offset) 175 K |

Dropped card items: T-TRANSPORT 3 and 4 (no Hall data in the main text; Table S3 footnote mentions "Hall effect measurements" for λL of XH10 but shows none, recorded as an open question), T-HIGH-PRESSURE 4 (no pressure medium besides ammonia borane, which is the reactant; covered by P-32), T-HIGH-PRESSURE 7 (no magnetometry), T-XRD 3, 7, 8 (no intensity-based or quantitative phase analysis; not a film), T-ANALYTICAL-EM 1, 2, 6, 7, 8 (EDX used only for a ratio), T-MODEL-FITTING 3, 8, T-LOW-NOISE-ELECTRONICS 1, 3, 4, 6, 8, T-LARGE-FACILITIES 1, 4, 5, 6, T-FIRST-PRINCIPLES-EVIDENCE 1, 4, 5, 6, T-REPRODUCIBILITY 3, 4, 7, C-CONTROLS 2 kept as P-7.

## Part B: Reference triage

Record checks were done with `scripts/verify_citations.py` on 64 references for which a DOI or arXiv identifier was found through Crossref (the paper gives no DOIs). Output kept in the run's work directory.

### Prioritized references

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [7] Sun et al., Nat. Commun. 12, 6863 (2021), doi:10.1038/s41467-021-26706-w | Comparison/benchmark: LaH10 Tc(P) and structural stability on decompression; Fig. 5c data | p. 1, Fig. 5c | matches | none | high (benchmark for headline "stabilizes" and "minimally suppressing") |
| [2] Drozdov et al., Nature 569, 528 (2019), doi:10.1038/s41586-019-1201-8 | Benchmark LaH10 Tc ~250 K | pp. 1–2, Fig. 5c | matches | none | medium |
| [8] Bi et al., Nat. Commun. 13, 5952 (2022), doi:10.1038/s41467-022-33743-6 | Comparison: (La,Ce)H9-10 Tc and stabilization pressure | p. 2, Fig. 5c | matches | none | high (sole outside basis, with [9], of "20–40 K higher than Ce analogues") |
| [9] Chen et al., Nat. Commun. 14, 2660 (2023), doi:10.1038/s41467-023-38254-6 | Same as [8] | p. 2, Fig. 5c | matches | none | high |
| [32] Talantsev and Tallon, Nat. Commun. 6, 7820 (2015), doi:10.1038/ncomms8820 | Basis of method: gap from self-field Jc(T) | p. 6, Fig. 3d, SI S3 | matches | none | high (key method for headline gap claim) |
| [14] Song et al., J. Phys. Chem. C 128, 2656 (2024), doi:10.1021/acs.jpcc.3c07213 | Theoretical motivation: Th raises Tc by 20–30 K; "maximum Tc predicted" | pp. 2, 5 | matches | none | medium |
| [26] Wang et al., JACS 148, 24000 (2026), doi:10.1021/jacs.6c04117 | Comparison: (La,Ce)4H23 Tc ≈ 68 K at 67 GPa, synthesis approach | pp. 5, 9, Fig. 5c | matches | none | medium (comparison for 83 K claim) |
| [5] Semenok et al., Mater. Today 33, 36 (2020), doi:10.1016/j.mattod.2019.10.005 | ThH9/ThH10 Tc and volumes | pp. 1, 3 | matches | none | medium |
| [21] Aslandukova et al., Sci. Adv. 10, eadl5416 (2024) | Prototype hP13, cF80 structures | p. 5 | matches | none | medium |
| [57] Zhong et al., JACS 144, 13394 (2022) | XH18 Tc 271–306 K, supports XH16 attribution | p. 9 | matches | none | medium (supports tier-3 interpretation, but only as analogy) |
| [35] Carbotte, RMP 62, 1027 (1990) | Eq. 1 | p. 7 | matches | none | medium |
| [31] Allen and Dynes, PRB 12, 905 (1975) | λ inversion | p. 5 | matches | none | low |
| [34] Du et al., Nature 641, 619 (2025) | H3S gap comparison | p. 6 | matches | none | low |
| [39] Minkov et al., Nat. Commun. 13, 3194 (2022) | Comparison of Bc1 | p. 7 | matches | two corrections (doi:10.1038/s41467-023-40837-2, doi:10.1038/s41467-026-73704-x) and an addendum (doi:10.1038/s41467-026-73705-w) | low (cited only for a comparison the paper disagrees with; notices recorded) |
| [46] Minkov et al., Nat. Phys. 19, 1293 (2023) | Background on SQUID methods | p. 7 | matches | correction (doi:10.1038/s41567-025-02823-x) | low |

### Background references (low priority)

[1], [3], [4], [6], [10], [11], [12], [13], [16], [17], [18], [19], [20], [23], [24], [25], [27], [28], [29], [30], [33], [37], [38], [40], [41], [42], [44], [45], [47], [48], [49], [51], [53], [54], [55], [56], [58], [59], [60], [61], [62], [64], [65], [66], [67], [69], [71]: records match. Exceptions:

- [68] "B. Francis, Phys. Rev. 1947, 71, 809-824": mismatch in first author; the record is F. Birch, "Finite Elastic Strain of Cubic Crystals" (doi:10.1103/PhysRev.71.809). The given name was printed as the surname.
- [15] "S. Xiaoxu … Chinese Journal of High Pressure Physics 2026, 40, 040104-040101-040104-040108": not found through Crossref; page string garbled; author names printed in a transformed order. Not checked. It is the sole support for the Y-Th-H comparison (Tc 184 K) and is also SI ref [23].
- [22] Scherrer 1918: no identifier; not checked (classic, background).
- [29]: Crossref returned an issue-level DOI (doi:10.1002/pssb.202470003) with the right title; article-level DOI not confirmed.
- [36] "E. F. Talantsev, V. Chistyakov, Superconductor Science and Technology 2024.": incomplete (no volume, page or title); Crossref returns the same record as [24]; possibly a duplicate of [24]. Not checked.
- [43] "M. L. Kulić. (2023).": incomplete, no title or venue. Not found.
- [50] "Z. Qiu … Nature communications 2026.": incomplete; a plausible record exists (doi:10.1038/s41467-026-76534-z, nickelate superconductivity at 100 K) but not confirmed against the citation. Not checked.
- [52] "D. V. Semenok … (2025).": incomplete; no title or venue. The script matched it to the record of [13], but the author list differs; treated as not checked. It is also SI ref [22], the basis of the RF method.
- [63] "Y. Song … (2025).": incomplete; not found.
- [70] Anderson 1995 (book): record exists (doi:10.1093/oso/9780195056068.001.0001), not run through the script.

### Incomplete or placeholder citations

- [11], [26], [48], [50]: journal and year only (no volume/pages) in the paper; [26] and [48] resolved by Crossref.
- [36], [43], [52], [63]: no title or venue.
- SI: "Figure 29d" (S24) presumably means Figure S29d.
- Table S3 footnote d cites "Hall effect measurements" with no reference or data.

### Relevant work not cited

- None named with confidence. A reader would expect a pure-LaH10 synthesis in the same set-up as a control, but that is a missing control (P-6), not missing literature.
