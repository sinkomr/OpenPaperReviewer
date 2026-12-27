# 05 Methods deep-dive

## Topic 1: Second-harmonic lock-in measurement

**What the paper does.** Rω and R2ω are measured simultaneously with a Keithley 6221 a.c. source at 17.7 Hz and two SR830 lock-ins; Rω is symmetrized and R2ω antisymmetrized in B (Experimental details, p. 11). Currents of 0–250 µA; a flat device serves as null (Figs. 1f, 2f).

**What standard practice requires.** For a harmonic attributed to a bilinear γBI term, the plotted lock-in component and its phase are stated, V2ω is shown to scale as I² from small currents, the signal is shown independent of frequency, and heating, source distortion and contact rectification are excluded (T-LOW-NOISE-ELECTRONICS 5–7; the bilinear form follows [C-001]).

**Assessment.** Gap. The flat-device null is a real strength: it rules out harmonic distortion in the source and amplifiers, which would appear in any device. But the lock-in component (X or Y) and phase, time constant, sweep rate, frequency dependence, rms-vs-amplitude convention and contact configuration are not stated. These matter here because a current-induced temperature gradient across a partly suspended ridge, combined with the vortex Nernst effect, would give a B-odd, I²-scaling, Bz-coupled 2ω voltage in the kink device and not in a flat one; such a signal typically has a quadrature component and depends on frequency. The ±4 T data of Fig. 1(g) are unequal although the Methods say R2ω was antisymmetrized, so which panels are raw is unclear.

**Claims affected.** C-01, C-02, C-07, D-06, E-05, F-01, F-02.

**What would close it.** Report the in-phase and quadrature R2ω, its dependence on frequency (e.g. 7–300 Hz), and R2ω with current and voltage contacts interchanged, on the kink and flat devices.

## Topic 2: Extraction of γ

**What the paper does.** γ = 2R2ω/(R0BI0) (Eq. 1), restricted to |B| > 1 T in Fig. 2 to avoid division by small B and Rω; peak values used in Figs. 3(g), 4(b), 4(d).

**What standard practice requires.** The resistance and current used in the normalisation must be stated so values can be recomputed and compared [C-002 framework; C-004 uses a 1/√2 prefactor for the same quantity].

**Assessment.** Gap. R0 is called "the linear resistance" without saying at which field or current; the current in Fig. 2 is not given. Recomputation from Fig. 4(c, d) gives γ ≈ 120 T⁻¹A⁻¹ at 50 µA instead of the plotted ~20, and a trend with current (falling more than threefold) that the plot does not show (E-04). Because γ divides by Rω, it is largest wherever Rω is small, which biases γ maxima toward the low-temperature tail (E-02) and makes the flat-device γ a noise ratio (C-06). The kink-vs-flat comparison survives in the raw R2ω data (Fig. 2f), so this gap weakens the quantitative statements more than the qualitative one.

**Claims affected.** C-05, C-06, C-07, D-05, E-02, E-04, E-07.

**What would close it.** State R0 and I0 for every γ, give one worked example per figure, and show R2ω noise floors as γ limits.

## Topic 3: Samples, devices and replication

**What the paper does.** Two kink devices are labelled (D1 for Figs. 1, 2, 3d–g, 4; D2 for Fig. 3b–c); the flat device is unlabelled. Device fabrication, contact metal, channel dimensions and the thickness of each measured device are not given. "Multiple devices" are said to be in the Supplemental Material [36], which is a placeholder.

**What standard practice requires.** How many devices were made and measured, how many showed the effect, whether replicates are independent preparations, and how properties vary with measured sample parameters (T-REPRODUCIBILITY-ACROSS-SAMPLES 1–3).

**Assessment.** Gap. The kink-vs-flat conclusion rests on one flat device in the main text. The two D1 data sets at nominally the same conditions disagree by ~10× and in sign at +4 T (Fig. 1g vs Fig. 4c, C-01), which raises the question of what is representative. On the positive side, the Bz selection rule is seen on two kink devices (D1 and D2).

**Claims affected.** C-01, C-02, C-04, C-07, F-01, F-03.

**What would close it.** A table of all devices (kink/flat, thickness, kink height and flank radii, contacts, γ at a fixed reduced temperature and field), and the Supplemental Material.

## Topic 4: Structural characterisation and the strain claim

**What the paper does.** TEM/FFT on a flake on a Cu grid (Fig. 1a); AFM profiles (Fig. 1b); cross-sectional image with R1 = 550 nm and R2 = 90 nm (Fig. 3a). No strain measurement.

**What standard practice requires.** Strain and strain gradients are measured, not inferred, on the region that produces the data (T-VAN-DER-WAALS 3, 5; T-THIN-FILM-GROWTH 5); the authors' own strain-gradient precedent used X-ray reciprocal-space maps and STEM strain mapping [C-005].

**Assessment.** Gap, central to the title. The geometry is well documented and the asymmetry of curvature is clear. But the bending strain implied by R = 90 nm for a sheet tens of nanometres thick is far beyond an elastic limit (A-05), so the curvature must be largely relaxed by slip or kink bands, and the real strain field cannot be inferred. The characterised flakes are not stated to be the measured devices. A surface-oxide gradient, known in these nanosheets [C-004], is not examined.

**Claims affected.** A-05, D-06, F-01, F-02, F-04, F-06.

**What would close it.** Raman (strain-sensitive mode) or nano-beam/4D-STEM diffraction maps across the kink of D1, and elemental depth profiling of the curved region.

## Topic 5: Symmetry analysis of the geometry

**What the paper does.** Invokes ΔR ∝ (P × B)·I with in-plane P (p. 4); tests field direction (Fig. 3) and two current directions (Fig. 2).

**What standard practice requires.** The polar form requires P, B and I mutually orthogonal [C-001], so the current-direction dependence is as diagnostic as the field-direction dependence.

**Assessment.** Gap. Field-direction data are thorough and sound. The current-direction data are not reconciled with the form: a straight ridge allows P across the ridge, which with Bz predicts a response for current along the ridge only, yet the across-ridge configuration gives the larger R2ω (C-09). The paper does not state P's direction.

**Claims affected.** C-08, C-09, D-06, F-02.

**What would close it.** R2ω versus current angle relative to the ridge, on one device, under Bz.

## Topic 6: Mechanism analysis near Tc

**What the paper does.** Separates vortex and paraconductivity contributions using T, I dependences and a one-parameter fit of Eq. (2) (Fig. 4e, f); BKT analysis (Fig. 1d, e).

**What standard practice requires.** A decomposition into mechanisms needs a model with independent predictions, fit-window robustness and residuals (T-MODEL-FITTING 1, 4, 6, 7); the paraconductivity enhancement is identified in the fluctuation regime around and above Tc [C-002, C-003].

**Assessment.** Gap. The fit form forces agreement in the tail where γ → 0; γs is described inconsistently; no window variation or uncertainty. The signal is near zero above Tc. The BKT analysis lacks a Halperin–Nelson cross-check and heating test. What the data do show soundly is that the response is confined to the resistive part of the transition.

**Claims affected.** B-03, E-02, E-06, E-07, E-08.

**What would close it.** γ(T) at several fields with fits of a paraconductivity model above Tc, window varied; R(T) BKT fit on the same device.

## Topic 7: Data, code and supplementary availability

**What the paper does.** "There are no publicly available research data or software supporting this manuscript." Supplemental Material is a placeholder.

**What standard practice requires.** Data behind the main results available or deposited; analysis reproducible (C-AVAILABILITY 1, 2).

**Assessment.** Gap. Raw (unantisymmetrized) data and γ-extraction scripts would resolve E-04 and C-01 directly.

**Claims affected.** C-01, C-07, C-08, E-04.

**What would close it.** Deposit raw lock-in data for Figs. 1–4 and the γ-extraction procedure, and supply the Supplemental Material.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis reproducible | departs | Topics 2, 7; E-04 |
| P-3 | Same quantity same value | departs | C-01; Topic 3 |
| P-4 | Derived numbers recomputable | departs | E-04; Topic 2 |
| P-5 | Figures match text | departs | C-06, D-05, E-03 |
| P-6 | Separate panels separate data | complies | Figs. 2(d)/4(a) differ as expected; Fig. 3 D1/D2 distinct |
| P-7 | Null control present | complies | C-02, D-03 |
| P-8 | Protection against expectation | not enough detail to tell | not described; device selection unstated |
| P-9 | Alternatives tested by measurement | departs | C-07, D-06, F-01 |
| P-10 | Tier-3 evidence strength | departs | F-05 |
| P-11 | Independent lines of evidence | departs | A-05, D-06, F-02 |
| P-12 | Conclusions match results | departs | F-05, F-06 |
| P-13 | Values beyond limits | complies | γ ~10¹–10³ T⁻¹A⁻¹, within the range of polar superconductors; bending strain issue noted in A-05 |
| P-14 | Processing steps described | departs | Topics 1, 2 |
| P-15 | Unprocessed data shown | departs | C-01; Topic 1 |
| P-16 | Robust to processing choices | not enough detail to tell | |B| > 1 T window; Eq. (2) window (E-07) |
| P-17 | Number of devices stated | departs | Topic 3 |
| P-18 | Effect sizes with uncertainty | departs | C-06 |
| P-19 | Representative-data choices disclosed | departs | Topic 3 |
| P-20 | Scatter fits measurement | not enough detail to tell | noise floor not stated; C-06 |
| P-21 | Uncertainties stated | departs | B-01, B-02, A-03 (none given) |
| P-22 | Uncertainty propagation | departs | none propagated into γ |
| P-23 | Calibration (angle, temperature) | not enough detail to tell | D-01 |
| P-24 | Contacts and terminals | not enough detail to tell | Topic 1; C-01 |
| P-25 | Current uniformity | departs | B-03, C-08 (ridge geometry, not addressed) |
| P-26 | Excitation and frequency independence | departs | Topic 1; E-03 |
| P-27 | Lock-in component and phase | not enough detail to tell | Topic 1 |
| P-28 | Time constant, sweep rate | not enough detail to tell | Topic 1 |
| P-29 | Harmonic not from heating/distortion | departs | Topic 1; C-07 (distortion excluded by flat null; heating not) |
| P-30 | rms or amplitude | not enough detail to tell | E-04 |
| P-31 | Noise floor | departs | C-06 |
| P-32 | Device yield | departs | Topic 3 |
| P-33 | Independent preparations | not enough detail to tell | Topic 3 |
| P-34 | Variation vs sample properties | departs | C-04 |
| P-35 | Model form justified | departs | E-07 |
| P-36 | Fixed parameters and windows | departs | E-07 |
| P-37 | Residuals and fit uncertainties | departs | E-07, B-02 |
| P-38 | TEM preparation and representativeness | departs | A-02 (flake on grid, not the device) |
| P-39 | FFT area and orientation | not enough detail to tell | A-02 |
| P-40 | AFM tip and mode | not enough detail to tell | A-03 |
| P-41 | Strain measured on region | departs | A-05; Topic 4 |
| P-42 | Folds located vs channel | complies | Fig. 1(b), Fig. 2 schematics place the kink in the channel |
| P-43 | Processing history, contacts | departs | Topic 3 |
| P-44 | Growth reproducible, kink controlled | departs | A-01, F-06 |
| P-45 | Composition measured | departs | nominal only (00_extraction §5) |
| P-46 | Tc criterion | complies | B-01 |
| P-47 | BKT vs crossover | departs | B-03, A-04 |
| P-48 | Extrinsic second-harmonic sources excluded | departs | C-07; Topic 1 |
| P-49 | Symmetry form vs geometry | departs | C-09; Topic 5 |
| P-50 | γ computed consistently | departs | E-04; Topic 2 |
| P-51 | Mechanism separation tested | departs | E-07, E-08; Topic 6 |

## Effect on verdicts

No verdict changed.
