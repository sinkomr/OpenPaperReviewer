# Phase 1: Checklist and reference triage

Run in the main agent (no sub-agent tool was available in this session).

## Part A: Checklist

### Cards selected

Core cards (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards whose "Applies when" line matches:

- `references/checklists/physics/condensed-matter/xrd.md` (T-XRD): strain and lattice-parameter change from small Bragg-peak shifts.
- `references/checklists/physics/condensed-matter/ultrafast-spectroscopy.md` (T-ULTRAFAST-SPECTROSCOPY): pump–probe transmission and a decay time.
- `references/checklists/physics/condensed-matter/optical-spectroscopy.md` (T-OPTICAL-SPECTROSCOPY): THz–FIR reflectivity with Kramers-Kronig analysis; dielectric function.
- `references/checklists/physics/optics-photonics/nonlinear-optics.md` (T-NONLINEAR-OPTICS): THz-modulated SHG and an effective EO (χ(2)) coefficient.
- `references/checklists/physics/methods/large-facilities.md` (T-LARGE-FACILITIES): XFEL data.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): pseudo-Voigt, Eq. (1) and Lorentz fits.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one crystal of each cut.

Techniques with no card: time-resolved X-ray diffraction under THz fields (partly covered by T-XRD and T-LARGE-FACILITIES); THz field calibration at the sample. Ad hoc items P-37 to P-39 cover these.

### Items

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, with a location? | C-AVAILABILITY 1 | all figures |
| P-2 | Is analysis code available or the analysis described well enough to redo? | C-AVAILABILITY 2 | Eq. (1) fit, RSM, KK |
| P-3 | Does each reported quantity carry an uncertainty and its origin? | C-UNCERTAINTY 1 | d33, Δφ0, 1.7 THz, 1.6 ps, r33, Q33 |
| P-4 | Are uncertainties propagated into derived quantities (d33, r33, Q33)? | C-UNCERTAINTY 2 | pp. 6, 11, 13 |
| P-5 | Is calibration described (THz field, angle scale, timing)? | C-UNCERTAINTY 3 | Methods |
| P-6 | Is there a comparison in which the effect should be absent, shown absent? | C-CONTROLS 1 | all pump–probe data |
| P-7 | Were steps taken against expectation shaping the data? | C-CONTROLS 2 | fitting choices |
| P-8 | Is every ordinary alternative to each headline interpretation tested by measurement? | C-CONTROLS 3 | strain, polariton, EO, Q33 |
| P-9 | Is each processing step described well enough to repeat? | C-PROCESSING 1 | subtraction in Fig. 3a; RSM |
| P-10 | Is unprocessed data shown for headline results? | C-PROCESSING 2 | Fig. 2, 3 |
| P-11 | Do the features survive reasonable changes in processing? | C-PROCESSING 3 | residual oscillation |
| P-12 | Is the evidence strong enough for tier-3 claims? | C-EVIDENCE 1 | EO enhancement |
| P-13 | Does more than one independent measurement support each headline? | C-EVIDENCE 2 | all headlines |
| P-14 | Does each abstract/conclusion statement match a body result, no stronger? | C-EVIDENCE 3 | abstract; last paragraph |
| P-15 | Does any value lie beyond established limits, and is that addressed? | C-EVIDENCE 4 | r33 ≈ 400 pm/V; Δn ≈ 0.09 |
| P-16 | Does each quantity have the same value everywhere? | C-CONSISTENCY 1 | Δn/n sign; fields; ε33 |
| P-17 | Can derived numbers be recomputed from stated values? | C-CONSISTENCY 2 | Δc/c, d33, Δn/n, r33, Q33 |
| P-18 | Does each figure show what the text says? | C-CONSISTENCY 3 | Fig. 2a "purple line"; Fig. S1 labels |
| P-19 | Do separate measurements show different data? | C-CONSISTENCY 4 | Fig. S2a vs Fig. 3a |
| P-20 | Is the number of independent samples/runs stated? | C-STATISTICS 1 | all |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | all |
| P-22 | Are analysis choices (representative data, exclusions) disclosed? | C-STATISTICS 3 | Eq. (1), Table S1 |
| P-23 | Is the scatter consistent with the measurement noise? | C-STATISTICS 4 | Fig. 3a, 4f |
| P-24 | Small peak shifts: angular scale calibrated, displacement/transparency accounted for? | T-XRD 4 | Fig. 2b,c |
| P-25 | Excitation conditions stated and dependence on excitation level shown? | T-ULTRAFAST 1 | THz field, spot, fluence |
| P-26 | Sample unchanged by the pump; stable signal before time zero? | T-ULTRAFAST 2 | all |
| P-27 | Time zero, IRF and coherent artefacts during overlap handled? | T-ULTRAFAST 3 | Figs. 3a, 4 |
| P-28 | Is a decay time shown to be set by the claimed process? | T-ULTRAFAST 4 | τ = 1.6 ps |
| P-29 | How was each transient feature assigned, and was the model tested? | T-ULTRAFAST 6 | ΔT/T, ΔI/I0 |
| P-30 | KK analysis: measured range, extrapolations and sensitivity stated? | T-OPTICAL 4 | Fig. S3 |
| P-31 | Polarization relative to crystal axes stated; tensor treatment? | T-OPTICAL 6 | all optical, THz geometry |
| P-32 | Nonlinear coefficient: definition, convention, effective vs tensor component? | T-NONLINEAR 2 | r33, Q33 |
| P-33 | Phase matching and group-velocity mismatch accounted for? | T-NONLINEAR 3 | SHG, transmission in 0.5 mm |
| P-34 | Pump (THz) characterized at the sample: profile, waveform, inside vs outside field? | T-NONLINEAR 4 | Methods; Fig. 1d, 3c |
| P-35 | Detected signal shown to come from the claimed process (power law, symmetry, controls)? | T-NONLINEAR 6 | SHG, ΔT/T |
| P-36 | Sample stable and undamaged; photorefractive effects? | T-NONLINEAR 7 | LiNbO3 under 800/400 nm |
| P-37 | Is the THz field inside the sample (Fresnel transmission, refraction, field component along c) derived from the measured free-space field and used in d33, r33 and Q33? | ad hoc; benchmark: boundary conditions for D and E at a dielectric interface (textbook electrodynamics; unverified judgement) and the LiNbO3 THz dielectric constant ε33 ≈ 28.6 [C-006] | pp. 6, 11, 13 |
| P-38 | Is a lattice-spacing change on sub-ps timescales reconciled with acoustic propagation (strain develops over depth / sound velocity)? | ad hoc; benchmark: [C-010] (strain timescale set by thickness / sound velocity) | Fig. 2, H2–H3 |
| P-39 | Is the frequency of a THz-driven oscillation shown to be intrinsic (e.g. independent of pump spectrum), and is the internal waveform used in the subtraction? | ad hoc; benchmark: [C-008] (THz drives the forward polariton; signal includes field-following contribution) | Fig. 3 |
| P-40 | Beam dose / damage with accumulated exposure? | T-LARGE-FACILITIES 1 | XRD |
| P-41 | Region probed by the beam (footprint, penetration/extinction depth)? | T-LARGE-FACILITIES 2 | XRD |
| P-42 | Instrument resolution stated and compared with widths and absent features? | T-LARGE-FACILITIES 3 | Fig. 2a width; Suppl. Note 5 |
| P-43 | Background measurement and subtraction? | T-LARGE-FACILITIES 4 | ROI integration |
| P-44 | Normalization to incident beam intensity (I0 monitor)? | T-LARGE-FACILITIES 5 | ΔI/I0 |
| P-45 | Instrument configuration reported? | T-LARGE-FACILITIES 7 | Methods |
| P-46 | Model form and number of parameters justified? | T-MODEL-FITTING 1 | Eq. (1); Table S1 |
| P-47 | Parameter correlations reported? | T-MODEL-FITTING 2 | Eq. (1) |
| P-48 | Residuals shown across the fit range? | T-MODEL-FITTING 4 | Fig. 3a |
| P-49 | Fixed parameters and their effect stated? | T-MODEL-FITTING 6 | ε∞ = 7, oscillator frequencies; t_on |
| P-50 | How were fitted uncertainties obtained? | T-MODEL-FITTING 7 | all fits |
| P-51 | How many samples measured; best vs typical? | T-REPRODUCIBILITY 1 | one crystal per cut |
| P-52 | Comparisons with values measured elsewhere weighed against inter-lab spread? | T-REPRODUCIBILITY 6 | d33 6 vs 16 pm/V; r33 |

Dropped as not applicable: T-XRD 1–3, 5–8 (no phase identification, size, refinement or thin films); T-ULTRAFAST 5, 7 (no PL); T-OPTICAL 1–3, 5, 7, 8 (no absorption edges, ellipsometry, THz-TDS or conductivity models; reflectivity normalization is folded into P-30); T-NONLINEAR 1, 5 (no conversion efficiency or χ(3) measurement); T-LARGE-FACILITIES 6 (no facility software named); T-MODEL-FITTING 3, 5, 8; T-REPRODUCIBILITY 2–5, 7.

## Part B: Reference triage

Record checks: `scripts/verify_citations.py` was run on the 21 references (main and supplementary) whose DOIs were found through Crossref. 20 matched; [47] (doi:10.1021/acsphotonics.6c02028, "accepted for publication") has no registry record yet. Notices: [S10] Zelmon et al. 1997 carries a correction (doi:10.1364/josab.616304), which the paper cites as "Erratum, J. Opt. Soc. Am. B 43, 2788 (2026)". [14] Chen et al. 2016 has a published Comment, Phys. Rev. B 97, 226101 (2018), on its modelling of diffraction intensities (Crossref record; abstract read via OpenAlex, C-012).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [37] Warner et al., JASA 42, 1223 (1967) | source of a number (static d33 ≈ 6 pm/V; also used for static Q33) | p. 6; Suppl. Note 10 [S33] | matches | none found | high |
| [38] Yamada et al., JJAP 6, 151 (1967) | source of a number (d33 ≈ 16 pm/V; ε33 = 30 via [S34]) | p. 6; Suppl. Notes 9, 10 | matches | none found | high |
| [44] Wemple et al., APL 12, 209 (1968) | source of a number (P_S = 0.71 C/m²) | p. 13; [S32] | matches | none found | high |
| [43] Kaminow & Johnston, Phys. Rev. 160, 519 (1967) | theoretical basis for phonon contribution to EO effect | p. 11 | matches | erratum cited by the paper (Phys. Rev. 178, 1528 (1969)) not checked | high |
| [39] Barker & Loudon, Phys. Rev. 158, 433 (1967) | theoretical basis (A1 phonons, polariton dispersion) | pp. 4, 9 | matches | none found | high |
| [40] Kojima et al., JJAP 55, 10TC02 (2016) | theoretical basis (A1 polariton branches); [S3] for A1 mode frequencies | p. 9; Suppl. Note 4 | matches | none found | high |
| [30] Dastrup et al., APL 110, 162901 (2017) | comparison; THz drives polaritons directly; 3.9 THz mode | pp. 9–10; [S9] | matches | none found | high |
| [41] Cavalleri et al., Nature 442, 664 (2006) | comparison (1.5 THz polariton seen by X-rays in LiTaO3) | p. 9 | matches | none found | medium |
| [14] Chen et al., PRB 94, 180104 (2016) | comparison (BaTiO3 slow strain dynamics) | pp. 3, 10 | matches | published Comment (PRB 97, 226101) | medium |
| [42] Gollwitzer et al., PRL 135, 116906 (2025) | comparison (LaAlO3 quadratic expansion) | p. 10 | matches | none found | medium |
| [45] Hoang et al., Nat. Commun. 16, 7966 (2025) | comparison (BaTiO3 polarization–strain decoupling) | p. 13 | matches | none found | medium |
| [34] Lu et al., Nat. Commun. 12, 3183 (2021) | background/support: polaritons enhance THz χ(2) | p. 4 | matches | none found | medium |
| [36] Lyford et al., Acta Cryst. A71, 255 (2015) | support for PDI satellite assignment | p. 5; [S1] | matches | none found | medium |
| [46] Monoszlai et al., Opt. Lett. 38, 5106 (2013) | method (DSTMS source) | p. 14 | matches | none found | low |
| [47] Kida et al., ACS Photonics (accepted, 2026) | method (THz spectrum shaped by Pockels effect in DSTMS) | p. 15 | not found (no record yet) | — | medium |
| [S10] Zelmon et al., JOSA B 14, 3319 (1997) | source of numbers (n_e = 2.1755, 2.3321) | Suppl. Notes 6, 8 | matches | correction (doi:10.1364/josab.616304), cited by the paper | medium |
| [S11] De Toro et al., Opt. Commun. 154, 23 (1998) | comparison (static r33) | Suppl. Note 8 | matches | none found | medium |
| [S12] Chelladurai et al., FiO 2022 FTh3E.4 | comparison (r33 at 270 GHz) | Suppl. Note 8 | matches | none found | medium |
| [S13] Yonekura et al., JJAP 47, 5503 (2008) | comparison (r33 dispersion) | Suppl. Note 8 | matches | none found | medium |
| [S5] Watanuki et al., JPSJ 70, 2784 (2001) | source of oscillator parameters | Suppl. Note 4 | matches | none found | medium |
| [29] Bakker et al., PRB 50, 914 (1994) | background; [S4] oscillator parameters | pp. 4, 9 | matches | none found | low |

Background, low priority: [1]–[13], [15]–[28], [31]–[33], [35], [48]–[50], [S6]–[S8], [S14]–[S31] not checked individually (no identifiers in the reference list); none is relied on for a number or a headline claim. [S1]–[S4], [S9], [S32]–[S34] duplicate main-text references.

### Incomplete or placeholder citations

- "Supplementary information The online version contains supplementary material available at" (p. 19): URL left blank.
- [47] is "accepted for publication" with a DOI not yet registered.
- [S10] gives a 2026 erratum volume number (43) for JOSA B; Crossref lists a correction record (doi:10.1364/josab.616304) whose volume was not checked.

### Relevant work not cited

- The THz-frequency dielectric constant and refractive index of LiNbO3 along c, and the velocity mismatch between THz and optical pulses in LiNbO3, are standard in the THz-generation literature; the paper does not use them to correct the field inside the crystal. Lu et al. [34] (C-005), which the paper cites, states the velocity mismatch. No specific additional source is added here beyond those opened.

### Reading list (provisional; fixed in Phase 2)

High: [37], [38], [44], [43], [39], [40], [30]. Medium, as time allows: [41], [14], [42], [34], [S13].
