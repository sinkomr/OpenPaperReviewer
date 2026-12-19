# Phase 5: Methods deep-dive

## Topic 1: STM/STS acquisition and energy resolution

**What the paper does.** Every figure caption gives the setpoints (10 mV; 200 pA, 500 pA or 1 nA) and Vmod = 0.1 mV. The temperature is 0.4 K for the vortex data and 1.6 K for Fig. 1D. The paper states an energy resolution of "~0.37 meV at 0.4 K" (p. 5). Fig. 2 maps used 500 pA; Fig. 3 linecuts used 1 nA.

**What standard practice requires.** The resolution should be determined, for example by fitting a known gap, and the features interpreted should be resolved at that resolution (T-STM-STS 5). Setpoint independence should be shown (T-STM-STS 4). For vortex zero modes, the ZBCP should be followed against tunnel coupling [C-008].

**Assessment.** Gap.
- The acquisition parameters are reported consistently.
- The resolution is quoted without saying how it was obtained.
- The ZBCP (FWHM ~0.5 meV) is close to the resolution. An unresolved ±0.3–0.4 meV pair cannot be excluded on width alone.
- No setpoint, tip-height or temperature series is shown.
- Tip material and preparation are not stated.

**Claims affected.** D-04, D-07, D-08, B-03.

**What would close it.** A resolution determined on a reference superconductor or by a gap fit; ZBCP spectra at several setpoints or tip heights; temperature dependence of the ZBCP.

## Topic 2: Growth and characterisation of the heterostructure

**What the paper does.** It states 20 UC FeTe plus 1QL Bi2Te3 by MBE. Growth details are referred to a Methods section that is absent. Topography and FFT show the moiré (Fig. 1D–G). Island morphology and edge spectra are in Fig. S3, which was not supplied. HR-STEM is acknowledged but not shown.

**What standard practice requires.** Growth conditions, thickness measured on the films studied, measured composition, and evidence that the signal comes from the intended layer (T-THIN-FILM-GROWTH 1, 2, 4, 7). For FeTe, the density of interstitial Fe should be measured [C-004].

**Assessment.** Gap.
- The moiré is well documented.
- The thickness, composition and interstitial-Fe content are not documented.
- The paper's own origin argument depends on the interstitial-Fe content (E-06).

**Claims affected.** A-01, A-02, A-04, B-01, E-03, E-06, F-04.

**What would close it.** Growth parameters, step-height profiles of measured islands, interstitial-Fe counts on FeTe before and after Bi2Te3 growth, and the HR-STEM cross-section.

## Topic 3: Fitting and extraction of energies

**What the paper does.** It uses:
- a multigap Dynes fit for the gaps (Fig. S3B, not supplied);
- a sine fit of the inner gap (Fig. 1I);
- multi-peak fits of vortex spectra (Figs. 3F–G) with ± values;
- a BdG fit for kF and EF (Fig. S8A, not supplied);
- a multi-Lorentzian ZBCP profile compared with an "MZM spatial profile" model, with Δ = 4.4 meV and EF = 20 meV fixed and ξ0 fitted (Figs. 3H–I).

**What standard practice requires.** The model form, fixed parameters and their basis, how uncertainties were obtained, residuals, a criterion for model comparison (integer against half-odd), and resolution convolution for features near resolution (T-MODEL-FITTING 1, 4–8). Kong et al. compare level ratios across vortices with a trivial contrast [C-001].

**Assessment.** Gap.
- The MZM profile model is not written down.
- Δ = 4.4 meV (the dip energy in B-02) and EF = 20 meV (inconsistent with the EF ~300 meV of D-02) are fixed without a stated basis.
- No residuals are shown.
- The integer reading of the levels is asserted ("approximately follow"), not tested against the half-odd alternative. The quoted values favour integer only at about 2σ (D-07).
- The plotted L-2 positions in Fig. 3G (about −2.3 to −2.5 meV, at the axis edge) disagree with the quoted −2.1 meV.

**Claims affected.** B-02, D-02, D-05, D-07, D-08, D-09.

**What would close it.** The fit models and fixed parameters with their basis; a level-ratio analysis with propagated uncertainties over several vortices; Fig. 3G replotted with a wider axis.

## Topic 4: Replication and sample size

**What the paper does.** Spectra are shown for one vortex. Three zero-bias maps at three fields come from one area. No number of vortices, islands, samples or tips is stated. The abstract says MZMs are seen "in all measured vortices".

**What standard practice requires.** The number of independent units and what counts as one; disclosure of how representative data were chosen (C-STATISTICS 1, 3). In vortex-MZM work, the fraction of vortices with a ZBCP at each field is reported [C-007], and level statistics cover several vortices [C-001, C-009].

**Assessment.** Gap. This is the main methodological gap. The tier-3 claims F-01 and F-03 rest on a count the paper does not give.

**Claims affected.** D-07, D-08, F-01, F-02, F-03, F-04.

**What would close it.** A table of all vortices measured (field, island, sample), each with its ZBCP status and level ratios.

## Topic 5: Controls and alternatives

**What the paper does.**
- It compares spectra on bare FeTe and on the islands (Fig. S3D, text p. 4) and shows a zero-field spectrum (Fig. 2I, red).
- It argues against vortex-vortex interaction for the star shape.
- It argues against a Bi2Te3 origin of the topology on thickness grounds.
- It does not compare with vortices lacking a ZBCP.
- It does not test a trivial merged-CdGM origin of the ZBCP, a single-layer two-band origin of the two sets of states, or interfacial rather than FeTe superconductivity.

**What standard practice requires.** Alternatives tested by measurement, not only argued (C-CONTROLS 3; CL-MAJORANA-MODES 1).

**Assessment.** Gap. The zero-field spectrum is a useful control: it shows a clean gap with no zero-bias states. The alternatives that matter most for the headline (E-01, E-02, D-08) are argued by analogy, not tested.

**Claims affected.** D-08, D-10, E-01, E-02, E-07.

**What would close it.** Spectra on exposed FeTe after the same growth; a Bi2Te3-thickness series; trivial-vortex comparisons.

## Topic 6: Consistency of quantities across the paper

**What the paper does.** It quotes Δ in three ways: coherence peaks 1.85 and 2.92 meV, a dip at 4.4 meV, and Δ = 4.4 meV in the model. It quotes EF as ~300 meV (p. 5) and 20 meV (Fig. 3H–I), and kF as ~0.3 nm⁻¹. The level spacing is "about 0.7 meV" against 0.79–1.17 meV from the fits. The ZBCP amplitude is "approximately twice" against about 1.4–1.7 read from Fig. 2I. The Dirac surface state of 1QL Bi2Te3 is invoked on p. 5 but denied on p. 6.

**What standard practice requires.** One value per quantity, or an explanation of why two differ (C-CONSISTENCY 1).

**Assessment.** Gap. Each inconsistency is small on its own. Together they leave unclear which gap and which Fermi energy belong to which layer, which is exactly what the stacked-vortex interpretation needs.

**Claims affected.** D-02, D-04, D-05, D-07, E-03.

**What would close it.** A table assigning each gap, EF and kF to a layer, with sources and uncertainties.

## Topic 7: Availability of data, code and supplementary material

**What the paper does.** "Source data will be provided with this paper", with more data and code on request. The Supplementary Materials and the Methods section are referred to throughout but are not in the arXiv v1 PDF, and there are no ancillary files.

**What standard practice requires.** Data for the main results in a repository, or a stated reason why not; code or a full description (C-AVAILABILITY 1, 2).

**Assessment.** Gap. Five claims could not be judged at all because their evidence is only in the missing material.

**Claims affected.** A-01, A-04, B-01, C-04, D-02, E-04.

**What would close it.** Posting the Supplementary Materials and Methods, and depositing the STM data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Code or analysis detail | departs | Topics 3, 7 |
| P-3 | Same quantity, same value | departs | Topic 6; D-04, D-05, D-07 |
| P-4 | Derived numbers recomputable | departs | D-02 (vF), D-03, D-07 |
| P-5 | Figures show what text says | departs | D-04, D-07 (Fig. 3G), C-03 (Fig. 2G), F-03 |
| P-6 | Separate measurements, separate data | not enough detail to tell | Q-2 (Figs. 2A, 3A same vortex?) |
| P-7 | Control where effect absent | complies | B-01 (zero-field spectrum Fig. 2I); bare FeTe in Fig. S3 not supplied |
| P-8 | Protection against expectation | not enough detail to tell | Topic 4 |
| P-9 | Alternatives tested | departs | Topic 5; D-08, D-10, E-01, E-02 |
| P-10 | Tier-3 evidence strength | departs | D-08, E-02, F-01, F-03 |
| P-11 | Independent lines of evidence | departs | D-08 (STS only); E-01 |
| P-12 | Conclusions matched to results | departs | F-01–F-04 |
| P-13 | Values beyond limits flagged | departs | D-02 (ħvF ≈ 10 eV·Å) |
| P-14 | Processing steps described | departs | C-03; Topic 3 |
| P-15 | Unprocessed data | complies | Figs. 3C, 3E waterfalls |
| P-16 | Robustness to processing | not enough detail to tell | D-07 |
| P-17 | Sample size stated | departs | Topic 4 |
| P-18 | Effect sizes with uncertainties | departs | D-07 (ratios not given); B-03 complies |
| P-19 | Analysis choices disclosed | departs | Topic 4 |
| P-20 | Scatter fits stated uncertainty | not enough detail to tell | D-07 |
| P-21 | Uncertainty stated | departs | B-02, D-02 |
| P-22 | Uncertainty propagated | departs | D-07 |
| P-23 | Calibration described | departs | Topic 1; D-03 |
| P-24 | Signal read as LDOS | complies | dI/dV by lock-in, captions |
| P-25 | Tip independence | departs | Topic 1 |
| P-26 | Surface vs buried layer | departs | E-01, E-02 |
| P-27 | Setpoint effects | departs | Topic 1 |
| P-28 | Energy resolution | departs | D-04, D-07, Topic 1 |
| P-29 | Gap extraction method | departs | B-02 (fit not supplied); Topic 3 |
| P-30 | Calibration, drift, processing | departs | A-03, C-03 |
| P-31 | Trivial ZBCP origins | departs | D-08 |
| P-32 | Topological band in the right place | departs | E-04, E-05 |
| P-33 | Clean gap at zero field | complies | Fig. 2I red spectrum shows a gap with near-zero in-gap conductance |
| P-34 | Stability and fraction | departs | F-01 |
| P-35 | Which phase superconducts | departs | E-01, B-01 |
| P-36 | Growth conditions | departs | Topic 2 |
| P-37 | Thickness measured | departs | A-01, A-04 |
| P-38 | Composition measured | departs | A-02, E-06 |
| P-39 | Interface intermixing | departs | Topic 2 (HR-STEM not shown) |
| P-40 | Signal from intended layer | departs | E-01, E-06 |
| P-41 | Model form justified | departs | Topic 3 |
| P-42 | Residuals shown | departs | Topic 3 |
| P-43 | Model comparison criterion | departs | D-07 |
| P-44 | Fixed parameters with basis | departs | D-09, Topic 3 |
| P-45 | Fitted uncertainties method | departs | D-07 |
| P-46 | Resolution in fits | not enough detail to tell | D-07, Topic 1 |
| AH-1 | Integer vs half-odd, several vortices | departs | D-07 |
| AH-2 | Fraction of vortices with ZBCP | departs | F-01 |
| AH-3 | Tunnel-coupling dependence | departs | D-08, Topic 1 |
| AH-4 | Trivial merged-CdGM zero-bias peak excluded | departs | D-08 (argued qualitatively by non-splitting, not tested) |
| AH-5 | Topological band in the same samples | departs | E-04, E-05 |

## Effect on verdicts

No verdict changed.
