# Phase 1: Checklist and reference triage

No sub-agent tool was available in this run, so Part A was written by the main agent (see 07_verification.md).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards:
- T-TRANSPORT `references/checklists/physics/condensed-matter/transport.md`: R(T), I–V, Hall, MR.
- T-QUANTUM-TRANSPORT `references/checklists/physics/condensed-matter/quantum-transport.md`: WAL/HLN fits.
- CL-PHASE-TRANSITIONS `references/checklists/physics/condensed-matter/phase-transitions.md`: BKT transition and TBKT assignment.
- CL-SUPERCONDUCTIVITY `references/checklists/physics/condensed-matter/superconductivity.md`: Tc definitions from resistance (the paper does not claim a new superconductor; items 2, 3, 6 dropped).
- T-THIN-FILM-GROWTH `references/checklists/physics/condensed-matter/thin-film-growth.md`: sputtered films.
- T-XRD `references/checklists/physics/condensed-matter/xrd.md`: phase identification.
- T-ELECTRON-MICROSCOPY `references/checklists/physics/condensed-matter/electron-microscopy.md`: TEM/SAED phase claim.
- T-SCANNING-PROBE `references/checklists/physics/condensed-matter/scanning-probe-microscopy.md`: AFM thickness (item 2 only).
- T-MODEL-FITTING `references/checklists/physics/methods/model-fitting.md`: all regime assignments rest on fits.
- T-REPRODUCIBILITY-ACROSS-SAMPLES `references/checklists/physics/methods/reproducibility-across-samples.md`: four samples, reproducibility claims.

Techniques used with no card: fluctuation-conductivity (AL/MT/DOS) analysis of R(T) and MC in superconductors; I–V power-law BKT analysis. Ad hoc items below.

Cards considered and not selected: T-CRYOGENICS-THERMOMETRY (measurements of interest at 55–110 K; only the control at 2 K), T-VAN-DER-WAALS (films, not exfoliated layers), T-COMPOSITION-ANALYSIS (no composition stated beyond nominal), T-LOW-NOISE-ELECTRONICS (delta mode; signals are not near the noise floor except Hall, covered by T-TRANSPORT item 3).

### Items

| # | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | All figures; no statement. |
| P-2 | Is the analysis described well enough to reproduce (fit ranges, bounds, free parameters, fitted values)? | C-AVAILABILITY 2 | Eqs. 6, 7, 9, 17; Figs. 1, 2, S2, S3. |
| P-3 | Does each fitted quantity (Tc, TBKT, τ, τφ, ℓφ, α′, α) carry an uncertainty? | C-UNCERTAINTY 1 | pp. 3–6. |
| P-4 | Are uncertainties carried into derived quantities (ℓφ = √(Dτφ), regime boundaries)? | C-UNCERTAINTY 2 | Eq. 18, Fig. 2(h). |
| P-5 | Thermometry calibration and temperature stability at 55–110 K? | C-UNCERTAINTY 3 | Methods. |
| P-6 | Is there a control in which the WAL-like feature should be absent, and is it absent there under comparable conditions? | C-CONTROLS 1 | B59g, Fig. S5; H4. |
| P-7 | Any protection against expectation in choosing fit windows and regime boundaries? | C-CONTROLS 2 | Fig. 2(h). |
| P-8 | Ordinary alternatives for the MC cusp (normal-state orbital MR, SF beyond 80 K, vortex/flux-flow, inhomogeneous Tc, multiband) tested by measurement? | C-CONTROLS 3 | H1, H2, H6. |
| P-9 | Every processing step described (symmetrisation of MC, normalisation, background)? | C-PROCESSING 1 | Fig. 2. |
| P-10 | Raw data shown alongside processed (raw Rxy, raw R(B))? | C-PROCESSING 2 | Figs. 2(a), 3. |
| P-11 | Do the regime assignments survive changes of fit window and parameter bounds? | C-PROCESSING 3 | Fig. 2, S2. |
| P-12 | Do the headline claims rest on more than one independent kind of measurement? | C-EVIDENCE 2 | H1–H6. |
| P-13 | Does each abstract and conclusion statement match a result in the body, stated no more strongly? | C-EVIDENCE 3 | Abstract, Conclusion. |
| P-14 | Any value beyond established limits (τφ, ℓφ, α′ > 1, fluctuation conductance ≫ normal conductance)? | C-EVIDENCE 4 | pp. 3–6. |
| P-15 | Same quantity, same value everywhere (Tc, TBKT, thickness, growth parameters)? | C-CONSISTENCY 1 | Main text vs SI vs Tables S2–S3. |
| P-16 | Can derived numbers be recomputed (D range from Hc2, D from ℓφ and τφ, e²/h)? | C-CONSISTENCY 2 | Eqs. 13, 18. |
| P-17 | Does each figure show what the text says (cusp shapes, TBKT arrow, panel labels)? | C-CONSISTENCY 3 | Figs. 1(d), 2(e–g), S2(f), S5. |
| P-18 | Are separate measurements separate data? | C-CONSISTENCY 4 | Fig. S2(f) vs others. |
| P-19 | Number of independent samples per result stated? | C-STATISTICS 1 | MC on 2 samples, I–V and Hall on 1. |
| P-20 | Model preference judged by size of difference with uncertainties, not visual agreement? | C-STATISTICS 2 | HLN vs B², SF vs HLN. |
| P-21 | Choice of representative curves and temperatures disclosed? | C-STATISTICS 3 | Fig. 2. |
| P-22 | Scatter consistent with the measurement (residual structure)? | C-STATISTICS 4 | Fig. S6. |
| P-23 | Terminal configuration, contacts and their ohmicity stated? | T-TRANSPORT 1 | Methods, Fig. 1(c). |
| P-24 | Geometry: is conductance converted to sheet conductance, and are dimensions given? | T-TRANSPORT 2 | ΔG in S; e²/h comparison. |
| P-25 | Hall offset handling and raw transverse signal shown? | T-TRANSPORT 3 | Methods, Fig. 3. |
| P-26 | Hall-to-carrier model: is "Hall carrier concentration changes sign" justified with a single-band model near Tc? | T-TRANSPORT 4 | p. 6, H5. |
| P-27 | Current homogeneity in mechanically scribed bars; contact-pair independence? | T-TRANSPORT 5 | Methods. |
| P-28 | Excitation level, heating; independence of results from current, especially for I–V at mA? | T-TRANSPORT 6 | Fig. 1(e,f). |
| P-29 | HLN fit: regime (2D, diffusive, field range) shown to apply; which parameters free; does the α′ and ℓφ interpretation allow other explanations? | T-QUANTUM-TRANSPORT 4 | Fig. 2(e–g), S2(a). |
| P-30 | Is the order parameter and its broken symmetry measured (superfluid stiffness for BKT), or only R(T) and I–V? | CL-PHASE-TRANSITIONS 1 | H3, H8. |
| P-31 | Is the BKT feature a sharp transition (α jump) and not a crossover given finite size and inhomogeneity? | CL-PHASE-TRANSITIONS 2 | Fig. 1(f). |
| P-32 | Fitted range, how TBKT was fixed, sensitivity to range? | CL-PHASE-TRANSITIONS 5 | HN fits 68–78 K, 55–65 K. |
| P-33 | Is the transition width intrinsic or from Tc inhomogeneity? | CL-PHASE-TRANSITIONS 7 | Figs. 1(d), S3. |
| P-34 | Zero resistance within stated resolution? | CL-SUPERCONDUCTIVITY 1 | Figs. 1(d), S3. |
| P-35 | Criterion defining each Tc (mean-field fit, zero, onset, "Tc0") and agreement between them? | CL-SUPERCONDUCTIVITY 4 | Text vs Table S3. |
| P-36 | Response to field and current consistent; critical field criteria stated ("Hc1")? | CL-SUPERCONDUCTIVITY 5 | p. 4. |
| P-37 | Growth conditions sufficient and consistent with Table S2? | T-THIN-FILM-GROWTH 1 | Section 4, Table S2. |
| P-38 | Thickness measured on the films reported? | T-THIN-FILM-GROWTH 2 / T-SCANNING-PROBE 2 | Fig. S1, Table S3. |
| P-39 | Oxygen content / doping measured or assumed? | T-THIN-FILM-GROWTH 4 | Not stated. |
| P-40 | Substrate (SrTiO3) contribution or interdiffusion excluded after 830–880 °C anneal? | T-THIN-FILM-GROWTH 7 | Not addressed. |
| P-41 | Every XRD peak assigned and reference pattern accounted for; secondary phases (2201, 2223) limits? | T-XRD 1, 2 | Fig. 1(b). |
| P-42 | Phase claims for a textured film supported by more than a symmetric scan? | T-XRD 8 | Fig. 1(b). |
| P-43 | TEM: specimen preparation, regions examined, how many? | T-ELECTRON-MICROSCOPY 1, 5 | Fig. 1(a), S1. |
| P-44 | SAED/FFT d-spacing assignment and area? | T-ELECTRON-MICROSCOPY 4 | Fig. S1(b). |
| P-45 | Model form and number of free parameters matched to data (SF MC fits: Tc, C, τφ, D; R(T) SF: R0, A, A_AL, A_MT, A_DOS, Tc, τ, τφ)? | T-MODEL-FITTING 1 | Eqs. 6, 17. |
| P-46 | Parameter correlations and whether each claimed parameter is determined (τφ, D, C)? | T-MODEL-FITTING 2 | Fig. 2, p. 6. |
| P-47 | Residuals shown across the fitting range for all fits? | T-MODEL-FITTING 4 | Only Fig. S6. |
| P-48 | Model comparison criterion (HLN vs B², SF vs HLN), and is it fair given different numbers of parameters? | T-MODEL-FITTING 5 | p. 5. |
| P-49 | Bounds and their basis; effect of changing them (D range, τ, τφ ranges)? | T-MODEL-FITTING 6 | pp. 3, 6. |
| P-50 | How fitted uncertainties obtained? | T-MODEL-FITTING 7 | None given. |
| P-51 | Yield: how many films made, measured, showing the effect? | T-REPRODUCIBILITY 1 | Table S3. |
| P-52 | Replicates independent growth runs? | T-REPRODUCIBILITY 2 | Table S2. |
| P-53 | Variation between samples related to measured properties (Tc, thickness, TBKT − Tc)? | T-REPRODUCIBILITY 3 | B18 vs B08D vs B06C. |
| P-54 | Is the Gaussian AL/MT fluctuation theory used inside its validity range (ε = ln(T/Tc) ≫ Ginzburg number; fluctuation correction small compared with normal conductance)? | ad hoc; benchmark: Larkin & Varlamov, Theory of Fluctuations in Superconductors (2005), doi:10.1093/acprof:oso/9780198528159.001.0001 (unverified judgement unless opened) | Figs. 1(d), 2(b–d). |
| P-55 | For cuprates (d-wave, strong pair breaking), is the MT term expected and are its parameters (τφ, δ) physically consistent? | ad hoc; benchmark: Larkin & Varlamov (2005) as above; Truccato et al., J. Phys.: Condens. Matter 18, 8295 (2006), doi:10.1088/0953-8984/18/35/015 | Eqs. 4, 14–16. |
| P-56 | Is the BKT I–V criterion α = 3 applied with a sharp jump and with inhomogeneity and finite-size effects considered? | ad hoc; benchmark: Venditti et al., Phys. Rev. B 100, 064506 (2019), doi:10.1103/PhysRevB.100.064506 | Fig. 1(e,f). |
| P-57 | Is the HN fit window close enough to TBKT, and is TBKT consistent with the zero-resistance temperature? | ad hoc; benchmark: Halperin & Nelson, J. Low Temp. Phys. 36, 599 (1979), doi:10.1007/BF00116988 | Figs. 1(d), S3(c). |
| P-58 | Is the Hall sign reversal compared with known cuprate Hall-anomaly phenomenology (vortex, fluctuation contributions) in temperature and field dependence? | ad hoc; benchmark: Zhao et al., Phys. Rev. Lett. 122, 247001 (2019), doi:10.1103/PhysRevLett.122.247001 | Fig. 3. |

Card items dropped as plainly not applicable: T-QUANTUM-TRANSPORT 1–3, 5–7; CL-PHASE-TRANSITIONS 3 (no thermodynamic probe used or claimed; noted under P-30), 4, 6; CL-SUPERCONDUCTIVITY 2, 3, 6; T-THIN-FILM-GROWTH 3, 5, 6, 8; T-XRD 3–7; T-ELECTRON-MICROSCOPY 2, 3, 6; T-SCANNING-PROBE 1, 3–8; T-MODEL-FITTING 3, 8; T-REPRODUCIBILITY 5–7.

## Part B: Reference triage

Record checks: `scripts/verify_citations.py` was run on the 53 references for which a DOI was found by Crossref bibliographic search (input and output in the scratch work directory). Result: 52 matches, 1 flagged mismatch (ref 37, a Crossref author string "Larkin (late)"; the record otherwise matches the book, so recorded as matches). No retraction was reported on any record. Ref 25 carries a Crossref relation of type "correction"; ref 52 has a published Comment and Reply (Crossref returned the Reply, doi:10.1103/PhysRevLett.124.249702, for the bibliographic query).

| Ref | Short | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|---|
| 5 | Yadav et al., Nanoscale 16, 20319 (2024), TiN SF + WL | Basis of method (MC SF model incl. fitting coefficient C); comparison (crossover in TiN) | pp. 1, 2, 4, 5, 6 | matches doi:10.1039/D4NR02639J | none found | high |
| 25 | He et al., PRX 11, 031068 (2021), SF in overdoped Bi2212 | Sole support (with 26) of the lacuna claim H7 | p. 2 | matches doi:10.1103/PhysRevX.11.031068 | Crossref "correction" relation (to be checked in Phase 4) | high |
| 34 | Truccato et al., JPCM 18, 8295 (2006), MT in Bi-2212 whiskers | Source of the τ and τφ ranges used to constrain the fit; bears on H7 | p. 3 | matches doi:10.1088/0953-8984/18/35/015 | none found | high |
| 48 | Wang et al., Science 299, 86 (2003), Hc2 in cuprates | Source of the Hc2(0) = 50–150 T range that sets the D bound | p. 6 | matches doi:10.1126/science.1078422 | none found | high |
| 52 | Zhao et al., PRL 122, 247001 (2019), sign-reversing Hall in thin Bi2212 | Main support for the Hall sign-reversal interpretation (H5) | p. 6 | matches doi:10.1103/PhysRevLett.122.247001 | Comment and Reply published (Reply doi:10.1103/PhysRevLett.124.249702) | high |
| 24 | Weitzel et al., PRL 131, 186002 (2023), BKT sharpness in NbN | Cited for WAL/WL→SF crossover in NbN (p. 2), for BKT I–V (p. 4) and α ≈ 1 above 77 K | pp. 2, 4 | matches doi:10.1103/PhysRevLett.131.186002 | none found | high |
| 41 | Venditti et al., PRB 100, 064506 (2019), BKT I–V vs inhomogeneity | Basis of I–V method | p. 4 | matches | none | medium |
| 39 | Halperin & Nelson, JLTP 36, 599 (1979) | Theoretical basis of Eq. 7 | p. 3 | matches | none | medium |
| 8 / 43 | Hikami, Larkin, Nagaoka, PTP 63, 707 (1980) | Theoretical basis of Eq. 9 (cited twice under two numbers) | pp. 1, 4, 6 | matches (duplicate entries) | none | medium |
| 2 | Giannouri et al., PRB 56, 6148 (1997) | Basis of SF MC formulas | pp. 4, 5 | matches | none | medium |
| 47 | Harris et al., PRMaterials 2, 041801 (2018) | Basis of SF MC formulas (βLdS, δ) | pp. 5, 6 | matches | none | medium |
| 27, 28, 29, 30, 31, 32, 33 | AL, Redi, Larkin, Thompson, Maki, Dorin, Ioffe | Theoretical basis of SF terms | p. 3 | matches (29 not checked: JETP Lett. 31, 219 (1980), no DOI) | none | medium |
| 37 | Larkin & Varlamov (2005) book | Comparison for amplitudes; ad hoc benchmark | p. 3 | matches (Crossref author string flagged) | none | medium |
| 38 | Maki & Thompson PRB 39, 2767 (1989) | Comparison for amplitudes | p. 3 | matches | none | medium |
| 49 | Zavaritsky et al., Physica B 294–295, 363 (2001) | Hc2 range | p. 6 | matches | none | medium |
| 26 | Chen et al., Science 366, 1099 (2019) | Support (with 25) of the lacuna claim | p. 2 | matches | none | medium |

Background, low priority (records checked, all match unless named): 1, 3, 4, 6, 9, 10, 11, 12, 13, 14, 15, 16, 18, 19, 20, 21, 22, 23, 35, 36, 40, 42, 44, 45, 46, 51, 53, 54, 55, 56. Not checked (no identifier): 17 (book chapter), 29, 50 (textbook). Ref 7 duplicates ref 6 (same Nano Lett. paper, doi:10.1021/acs.nanolett.1c04370). Ref 43 duplicates ref 8. Ref 40 gives the journal as "J. Phys."; the record is J. Phys. C: Solid State Phys. 6, 1181 (1973).

### Incomplete or placeholder citations

- Ref 7 duplicates ref 6, and ref 43 duplicates ref 8.
- Ref 40 journal name incomplete ("J. Phys." for J. Phys. C).
- Table S1 lists 12 prior works by first author, journal and year only, with no volume, page or DOI, and none of them is in the reference list.
- Ref 19 is given as Natl. Sci. Rev. 11, no. 5 (2023); the record (doi:10.1093/nsr/nwad249) matched on first author and year.

### Relevant work not cited

Transport measurements of fluctuation conductivity in Bi-2212 exist, which bears on the lacuna claim H7. The paper's own ref 34 (Truccato et al. 2006) is one; it is examined in Phase 4. No further source is added here, because only sources opened in this run can be relied on.
