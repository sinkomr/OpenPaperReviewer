# 01 Checklist and reference triage

Run as a single agent (no sub-agent tool was available in this session), so Part A was written by the main agent.

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:

- `references/checklists/physics/condensed-matter/transport.md` (T-TRANSPORT): resistance, V–I and magnetoresistance data carry every claim.
- `references/checklists/physics/methods/low-noise-electronics.md` (T-LOW-NOISE-ELECTRONICS): the central signal is a lock-in second harmonic.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): kink vs flat rests on a few devices.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): Eq. (2) fit separates mechanisms; power-law fits give α.
- `references/checklists/physics/condensed-matter/electron-microscopy.md` (T-ELECTRON-MICROSCOPY): TEM/FFT continuity across the boundary.
- `references/checklists/physics/condensed-matter/scanning-probe-microscopy.md` (T-SCANNING-PROBE): AFM heights and slopes define the asymmetry.
- `references/checklists/physics/condensed-matter/van-der-waals-materials.md` (T-VAN-DER-WAALS): grown layered nanosheets; strain claims; folds and wrinkles.
- `references/checklists/physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): CVD growth; strain state and composition claims.
- `references/checklists/physics/condensed-matter/superconductivity.md` (CL-SUPERCONDUCTIVITY): only the Tc definition and field-response items apply (FTS is a known superconductor).
- `references/checklists/physics/condensed-matter/phase-transitions.md` (CL-PHASE-TRANSITIONS): the BKT assignment of T_BKT.

Techniques used without a card: second-harmonic (nonreciprocal, magnetochiral) transport in superconductors and its symmetry analysis; vortex-ratchet and paraconductivity interpretations. Ad hoc items below cover them.

### Items

| # | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability (p. 11): none public. |
| P-2 | Is the analysis (γ extraction, symmetrization, fits) described well enough to redo? | C-AVAILABILITY 2 | Eq. (1), (2); Methods. |
| P-3 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | R2ω for D1 at 10 K, 4 T in Fig. 1(g) vs Fig. 4(c); Tc values. |
| P-4 | Can derived numbers (γ) be recomputed from plotted R2ω, Rω, B, I? | C-CONSISTENCY 2 | Figs. 2(g–i), 3(g), 4(b), 4(d). |
| P-5 | Does each figure show what the text says? | C-CONSISTENCY 3 | "two orders of magnitude" (Fig. 2i), "similar monotonic increase" (Fig. 3g), "linearly" (Fig. 4d). |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. 2(d)/4(a) at 11 K; Fig. 3 D1/D2. |
| P-7 | Is there a control in which the effect should be absent, and is it absent? | C-CONTROLS 1 | Flat nanosheet (Figs. 1f, 2c/f/i); in-plane field (Fig. 3). |
| P-8 | Were steps taken against expectation bias? | C-CONTROLS 2 | Device selection; none described. |
| P-9 | Is each ordinary alternative tested by measurement? | C-CONTROLS 3 | Strain polarity vs geometric/edge asymmetry, contact asymmetry, heating/thermoelectric. |
| P-10 | Is the tier-3 claim backed by evidence that excludes ordinary explanations? | C-EVIDENCE 1 | "general route" claim. |
| P-11 | Does more than one independent kind of measurement support each headline? | C-EVIDENCE 2 | Strain/polarity: only geometry + transport. |
| P-12 | Do abstract and conclusions match the body, no stronger? | C-EVIDENCE 3 | "demonstrate", "establish", "general route". |
| P-13 | Does any value lie beyond established limits? | C-EVIDENCE 4 | γ magnitudes vs other polar superconductors. |
| P-14 | Is each processing step described (symmetrization, γ normalization, field window)? | C-PROCESSING 1 | Methods; Fig. 2 text. |
| P-15 | Are unprocessed data shown for the headline? | C-PROCESSING 2 | Raw (unantisymmetrized) R2ω not shown. |
| P-16 | Do features survive reasonable processing changes? | C-PROCESSING 3 | γ restricted to |B| > 1 T; Eq. (2) fit window. |
| P-17 | Is the number of independent devices stated? | C-STATISTICS 1 | D1, D2, one flat device; SM "multiple devices" missing. |
| P-18 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | γ kink vs flat. |
| P-19 | Are representative-data choices disclosed? | C-STATISTICS 3 | Which devices shown. |
| P-20 | Is the scatter consistent with the measurement? | C-STATISTICS 4 | Noise in R2ω traces; flat γ near noise. |
| P-21 | Does each quantity carry an uncertainty? | C-UNCERTAINTY 1 | Tc, T_BKT, γ, RN. |
| P-22 | Are uncertainties propagated into γ and fit results? | C-UNCERTAINTY 2 | Figs. 2–4. |
| P-23 | Is calibration described (thermometry, field angle)? | C-UNCERTAINTY 3 | Rotator angle, temperature. |
| P-24 | Which contacts carry current and sense voltage, and are contacts ohmic? | T-TRANSPORT 1 | Fig. 2 schematics; contacts on/near the ridge. |
| P-25 | Is current distribution uniform between voltage contacts; same result for other contact pairs? | T-TRANSPORT 5 | Current over a 1.6 µm ridge; across vs along. |
| P-26 | What excitation and frequency were used, and is the result independent of them? | T-TRANSPORT 6 | 17.7 Hz; current dependence (Fig. 4c–d); frequency dependence not shown. |
| P-27 | Which lock-in output (X/Y) is plotted and how was phase set? | T-LOW-NOISE-ELECTRONICS 5 | R2ω throughout. |
| P-28 | Time constant, sweep rate stated? | T-LOW-NOISE-ELECTRONICS 6 | Field sweeps Figs. 2–4. |
| P-29 | Is the harmonic shown not to come from heating, source distortion, overload? | T-LOW-NOISE-ELECTRONICS 7 | R2ω in all figures. |
| P-30 | Are values rms or amplitude? | T-LOW-NOISE-ELECTRONICS 8 | I0 in Eq. (1). |
| P-31 | Noise floor stated and compared with signal? | T-LOW-NOISE-ELECTRONICS 4 | Flat device R2ω and γ (Fig. 2i). |
| P-32 | How many devices were made and measured; how many showed the effect; best or typical? | T-REPRODUCIBILITY 1 | Kink vs flat. |
| P-33 | Do replicates come from independent preparations? | T-REPRODUCIBILITY 2 | D1, D2, flat device origin. |
| P-34 | Is variation related to measured sample properties (thickness, kink geometry)? | T-REPRODUCIBILITY 3 | Thickness of D1/D2/flat device. |
| P-35 | Is the model form justified and the number of parameters matched to the data? | T-MODEL-FITTING 1 | Eq. (2). |
| P-36 | Are fixed parameters/limits (fit window, γs) stated and varied? | T-MODEL-FITTING 6 | Fig. 4(f). |
| P-37 | Residuals shown / fitted uncertainties given? | T-MODEL-FITTING 4, 7 | Fig. 4(f), Fig. 1(e). |
| P-38 | Is TEM specimen preparation described and the imaged region representative? | T-ELECTRON-MICROSCOPY 1, 5 | Fig. 1(a) flake on Cu grid; Fig. 3(a) cross-section. |
| P-39 | Does the FFT pattern support single crystallinity across the boundary with its area stated? | T-ELECTRON-MICROSCOPY 4 | Fig. 1(a) inset. |
| P-40 | AFM: tip and mode stated; lateral profile shapes trustworthy on steep slopes? | T-SCANNING-PROBE 1, 2 | Fig. 1(b) slopes. |
| P-41 | Is the strain (and its variation) measured across the region producing the data? | T-VAN-DER-WAALS 3, 5; T-THIN-FILM-GROWTH 5 | Strain gradient inferred, not measured. |
| P-42 | Are folds/wrinkles located relative to the channel and contacts? | T-VAN-DER-WAALS 4 | Device images. |
| P-43 | Processing history and contact metal stated? | T-VAN-DER-WAALS 6, 7 | Device fabrication not described. |
| P-44 | Are growth conditions sufficient to repeat, and the kink formation controlled? | T-THIN-FILM-GROWTH 1 | Methods. |
| P-45 | Is composition measured on the samples? | T-THIN-FILM-GROWTH 4 | Te0.7Se0.3 nominal. |
| P-46 | Which criterion defines Tc? | CL-SUPERCONDUCTIVITY 4 | Midpoint, stated. |
| P-47 | Is a BKT transition distinguished from a crossover or from inhomogeneity/heating, given sample dimensionality? | CL-PHASE-TRANSITIONS 2, 5, 7 | Fig. 1(d–e). |
| P-48 | Are extrinsic second-harmonic sources (contact asymmetry, Joule heating with thermoelectric/Nernst, geometric edge-barrier asymmetry) excluded by measurement, e.g. frequency independence, contact permutation, I² scaling of V2ω? | ad hoc; benchmark Tokura & Nagaosa 2018 (doi:10.1038/s41467-018-05759-4) and Hou et al. 2023 (doi:10.1103/PhysRevLett.131.027001) | All R2ω data. |
| P-49 | Is the measured angular and current-direction dependence consistent with the symmetry form invoked, (P × B)·I with in-plane P? | ad hoc; benchmark Tokura & Nagaosa 2018 (doi:10.1038/s41467-018-05759-4) | Figs. 2–3 vs p. 4 symmetry statement. |
| P-50 | Is γ computed consistently (stated R0, I definition) so that values can be compared across devices and with literature? | ad hoc; benchmark Wakatsuki et al. 2017 (doi:10.1126/sciadv.1602390) | Eq. (1); Figs. 2–4. |
| P-51 | Is the mechanism separation (vortex vs paraconductivity) tested by an independent prediction, not only a one-parameter fit? | ad hoc; benchmark Wakatsuki et al. 2017 (doi:10.1126/sciadv.1602390), Itahashi et al. 2020 (doi:10.1126/sciadv.aay9120) | Fig. 4(e–f). |

Dropped card items (plainly not applicable): T-TRANSPORT 2–4 (no resistivity conversion or Hall analysis); T-ELECTRON-MICROSCOPY 2, 3, 6 (no atomic-contrast interpretation, no SEM claims; dose is a note only); T-SCANNING-PROBE 3–8 (no MFM/KPFM/PFM/C-AFM); T-VAN-DER-WAALS 1, 2, 8 (no layer-number, twist or encapsulation claims); T-THIN-FILM-GROWTH 2, 3, 6, 7, 8 (no RHEED, interfaces, substrate signal or ALD); CL-SUPERCONDUCTIVITY 1–3, 5–6 (superconductivity of FeTe0.7Se0.3 is established and not a claim of the paper; zero resistance is visible in Fig. 1c); CL-PHASE-TRANSITIONS 1, 3, 4, 6; T-LOW-NOISE-ELECTRONICS 1–3 (grounding/impedance notes only); T-MODEL-FITTING 2, 3, 5, 8; T-REPRODUCIBILITY 4–7.

## Part B: Reference triage

Record check: all 44 references with entries were matched to a DOI through Crossref and checked with `scripts/verify_citations.py` (summary: 44 matches on author/year/title; the script does not compare page or article numbers, which were compared by hand). No correction, retraction or expression of concern was reported on any record.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [9] Wakatsuki et al., Sci. Adv. 3 (2017) | Theoretical basis of Eq. (1) and second-harmonic method; paraconductivity enhancement | p. 1, p. 4 (Eq. 1) | mismatch: article number cited as 054510; record is e1602390 (doi:10.1126/sciadv.1602390). 054510 is the article number of [8]. | none | high |
| [39] Itahashi et al., Sci. Adv. 6, eaay9120 (2020) | Source of Eq. (2) fit form; comparison for Bz coupling in polar superconductors | p. 7, p. 9 | matches (doi:10.1126/sciadv.aay9120) | none | high |
| [33] S. Li et al., ACS Nano 18, 31076 (2024) | Prior nonreciprocity in FeTe0.7Se0.3 junctions with an asymmetric barrier; CVD FTS platform | p. 3 | matches (doi:10.1021/acsnano.4c07951) | none | high |
| [13] Z. Yang et al., Appl. Phys. Rev. 12, 031411 (2025) | Precedent: strain gradient gives nonreciprocity | p. 4 | matches (doi:10.1063/5.0270321) | none | high |
| [41] Itahashi et al., Phys. Rev. Res. 2, 023127 (2020) | Paraconductivity framework; vortex pinning weakening at high current | p. 8 | matches (doi:10.1103/physrevresearch.2.023127) | none | medium |
| [8] Hoshino et al., Phys. Rev. B 98, 054510 (2018) | Paraconductivity contribution below Tc | p. 1, p. 9 | matches | none | medium |
| [11] Zhang et al., Nat. Commun. 11, 5634 (2020) | Comparison: Bz coupling in polar superconductor | p. 7 | matches (doi:10.1038/s41467-020-19459-5) | none | medium |
| [40] Yasuda et al., Nat. Commun. 10, 2734 (2019) | Comparison: Bz coupling | p. 7 | matches (doi:10.1038/s41467-019-10658-3) | none | medium |
| [32] Hu et al., Nano Lett. 21, 5338 (2021) | CVD growth of FTS nanosheets (method basis) | p. 3 | matches (doi:10.1021/acs.nanolett.1c01577) | none | medium |
| [44] de Souza Silva et al., PRL 98, 117005 (2007) | Vortex ratchet concept | p. 9 | matches | none | medium |
| [16] Rikken et al., PRL 87, 236602 (2001) | Phenomenological R(B,I) form | p. 2 | matches | none | medium |
| [37] Yokouchi et al., Nat. Commun. 8 (2017) | Angular selection rules chiral vs polar | p. 7 | mismatch: page given as "1"; record is article 866 (doi:10.1038/s41467-017-01094-2) | none | low |
| [26] Rooney et al., Nat. Commun. 9 (2018) | Background: nonuniform strain in 3D deformations | p. 2 | mismatch: page given as "1"; record is article 3597 (doi:10.1038/s41467-018-06074-8) | none | low |
| [34] Yang et al., Science 360, 904 (2018) | Background: flexo-photovoltaic effect | p. 4 | matches; venue printed as "Science (1979)", a reference-manager artefact | none | low |

Background, low priority, records match: [1]–[7], [10], [12], [14], [15], [17]–[25], [27]–[31], [35], [38], [42], [43], [45]. [15] (magneto-chiral dichroism, an optical effect) is cited with [16] for the resistance expression; only [16] is a transport source.

### Incomplete or placeholder citations

- [36] "See Supplemental Material at [URL] …": placeholder; the material is not supplied.
- [9]: wrong article number (see table).
- [26], [37]: page given as "1".

### Relevant work not cited

- Hou et al., "Ubiquitous superconducting diode effect in superconductor thin films", Phys. Rev. Lett. 131, 027001 (2023), doi:10.1103/PhysRevLett.131.027001 (arXiv:2205.09276). A reader would expect it because it reports nonreciprocal critical currents under out-of-plane field in films of centrosymmetric superconductors and attributes them to asymmetric edges/geometry, the main ordinary alternative to a strain-induced polarity here. To be opened in Phase 4.
