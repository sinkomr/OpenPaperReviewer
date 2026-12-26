# Phase 5: Methods deep-dive

## Topic 1: Diamagnetic-response imaging of biased devices

**What the paper does.** SQUID susceptometer with pickup loop radii 0.75/1.6 µm and field coil radii 3.0/6.0 µm; field coil driven at 86 µA, 277.7 Hz; δM by lock-in, 0.3 s time constant (S2). DR shown on log (Figs. 2, 4) and linear (Figs. S3, S4) scales; leads-only reference at 211.9 mK (Fig. S9a). Limits stated in S2: δM is not quantitative near boundaries, and adjacent screening enhances the signal over weak regions.

**What standard practice requires.** Stated sensor–sample distance and resolution compared with feature sizes; evidence that the probe does not alter the state imaged (T-MAGNETIC-IMAGING §1, §7). The same group's prior work validates DR against transport and GL modelling [C-005]. TES transitions are magnetic-field sensitive [C-001].

**Assessment.** Sound for identifying superconducting regions at field-coil resolution; the internal controls (leads always diamagnetic, Au banks never; the 211 mK reference) behave correctly. Gap 1: the scan height is not stated, so the effective resolution for the hourglass waist, the 10 µm fingers and the "indentation" (E-10) cannot be judged (P-19). Gap 2: no check that the field-coil excitation leaves the TES state unchanged. On a single-turn assumption the coil produces of order 10 µT at its centre (A-02), and the paper does not report ITES or the images with the coil off (P-22). The DR-under-bias images and the "continuous path with finite resistance" observations (B-08, D-08) are the most exposed.

**Claims affected.** A-02, B-08, B-09, D-05, D-08, E-09, E-10 (confidence, not verdicts).

**What would close it.** State the scan height. Record ITES and one DC-flux image with the field coil off and on at an in-transition bias point.

## Topic 2: Current reconstruction from flux images

**What the paper does.** Forward model Φ = KPSF ∗ KBS ∗ g with a PSF fitted to a vortex image (S2, Fig. S2b); regularized least squares with a second-derivative penalty (Eqs. S2–S3); residuals and components shown for every main-text bias point (Figs. S7, S8); the same method for AC images (Figs. S5, S6) and the temperature series (Figs. S9, S10).

**What standard practice requires.** Stated assumptions (2D current, current conservation), regularization type and strength, and a check of the reconstruction (T-MAGNETIC-IMAGING §3; C-PROCESSING §3). The method's source treats current as 2D only when the film is much thinner than the pickup loop and scan height [C-007], and flags the choice of prior strength as the difficult step [C-008].

**Assessment.** Partly sound. Raw flux images, fits and residuals are all shown, which is good practice and lets a reader see that the main features (edge current at 0 %Rn, meander confinement, lead-adjacent bands) are already in the raw flux. Gaps: σ and how it was chosen are not given; scan height and pixel size are not given; the 2D assumption is not discussed for a 0.55 µm bilayer against a 0.75–1.6 µm pickup loop; no current-conservation check (∫|j| across a lead against ITES); at low signal the reconstruction puts current along image borders outside the device (Fig. S5g, S5h); the residuals are structured along edges and leads (Figs. S7u, S8u), where the claimed edge currents sit. Coarse conclusions are unaffected; absolute |j| values and fine features carry unquantified uncertainty.

**Claims affected.** A-03, C-03, C-06, E-05, E-10 (confidence).

**What would close it.** Report σ (and its selection rule), scan height and pixel size; show reconstructions at σ/3 and 3σ for one bias point; report ∫j across a lead against ITES for each bias point.

## Topic 3: Transport characterization and bias-point assignment

**What the paper does.** ITES read with the scanning SQUID near a lead, following ref. 25 [C-006], with shunt Rs ∼ 180 µΩ; %Rn for each bias point stated with Rn = 8.9 mΩ (square) and 6.4 mΩ (meander); Tc values 98.5 and 78.5 mK stated without R(T) data.

**What standard practice requires.** Stated calibration, criterion for Tc and Ic, and uncertainties (C-UNCERTAINTY §1, §3; CL-SUPERCONDUCTIVITY §4–5).

**Assessment.** Largely sound. The %Rn labels recompute correctly from Figs. 1b and 3b within reading error (B-03, D-04), and the superconducting-branch slope is close to 1, consistent with the ref. 25 calibration. Gaps: how Rn was measured is not stated, and Fig. 1b never reaches the normal state (about 54 %Rn at 7 mA), so "switches… to the normal branch" is inaccurate (B-01). Tc criteria are in ref. 26 [C-005], not here. No uncertainties anywhere. The switching current is compared across devices without a current-density normalization (D-03).

**Claims affected.** B-01, B-03, D-03, D-04, A-06, D-01.

**What would close it.** State how Rn was obtained (for example from ITES–Ibias extended to the normal branch or from R(T) above Tc); give Tc criteria and bias currents; give uncertainties on %Rn.

## Topic 4: Device temperature under bias

**What the paper does.** Images are labelled by bath temperature ("At fixed bath temperatures below Tc"); thermometry and its location are not described. The hysteresis is attributed to thermal decoupling by the membrane (B-02).

**What standard practice requires.** Showing that the sample is at the stated temperature under measurement conditions, or accounting for self-heating (T-CRYOGENICS-THERMOMETRY §2–3; T-TRANSPORT §6). In voltage-biased operation the TES is held in its transition by electrothermal feedback [C-006].

**Assessment.** Gap. Every in-transition image has 70–190 pW of Joule dissipation (F-05 table), and every 0 %Rn image has none, so the change in DR between them mixes current-density and temperature effects. The paper attributes the change to "current" throughout. This is the main interpretive gap of the paper.

**Claims affected.** F-05 (Partially Supported, Major), and the attribution wording in B-06, C-07, E-05.

**What would close it.** Images at one bias point for two bath temperatures, or at matched Joule power and different current; comparison with zero-bias DR at the inferred device temperature (as in ref. 26).

## Topic 5: Lock-in detection and AC-bias images

**What the paper does.** AC bias at 23 Hz, peak-to-peak amplitudes stated (50, 250, 20 µA; 1 mA in the temperature series); simultaneous ADC channels; sign changes explained by the slope ∂ITES/∂Ibias (S4).

**What standard practice requires.** Stated phase reference and plotted output; stated amplitude convention (T-LOW-NOISE-ELECTRONICS §5, §8).

**Assessment.** Mostly sound. The sign reversals in Figs. S5 and S6 follow the slopes of Figs. 1b and 3b, as S4 explains. Gaps: the lock-in phase reference and plotted output (X, R) are not stated, so the absolute sign of AC relative to DC images cannot be checked (in the square device the 0 %Rn AC and DC flux have opposite colour sign, in the meander the same); the field-coil current is not stated as rms or amplitude. The 250 µA p-p AC bias in the meander spans a sizeable part of the ITES–Ibias curve (Fig. 3b shading), so those images average over a range of operating points, which S4 acknowledges.

**Claims affected.** C-06, E-02, E-03, E-04 (confidence only).

**What would close it.** State the phase setting and plotted output, and the rms or amplitude convention.

## Topic 6: London modelling

**What the paper does.** 2D London equation for a fully superconducting square with the actual lead geometry, four Pearl lengths, using SuperScreen (ref. 37) (S7, Fig. S11). Stated as qualitative; thickness limitation acknowledged.

**What standard practice requires.** For a qualitative claim: model and data compared on the same footing, parameters with units.

**Assessment.** Sound for the qualitative point, with two gaps: Λ has no units or tie to the bilayer, and the comparison is by eye. The normal-state map (Fig. S9e) also concentrates current on the contact side, so the evidence for screening is the sharper edge at 0 %Rn, not the asymmetry itself (C-04).

**Claims affected.** C-04, E-08.

**What would close it.** Give Λ in µm with an independent estimate; compare line cuts of |j| from model and data.

## Topic 7: Replication, data and code availability

**What the paper does.** One device of each design; one image per bias point; no repeat scans or cooldowns reported; data "available from the corresponding author upon reasonable request"; no code statement.

**What standard practice requires.** Number of devices and runs stated (T-REPRODUCIBILITY §1–2, §5); data in a repository, code available or fully specified (C-AVAILABILITY).

**Assessment.** Gap, typical of a first demonstration letter. The findings are presented as observations on these devices, and ref. 26 imaged three square devices of the same design (DR only). Generalizations in the discussion (F-07) go beyond two devices. Data on request does not meet C-AVAILABILITY §1, and missing reconstruction parameters (Topic 2) mean the analysis cannot be repeated.

**Claims affected.** F-04, F-07, E-09 (confidence).

**What would close it.** Deposit the raw flux and DR images with reconstruction parameters; image a second device of each design or repeat one bias point after thermal cycling.

## Topic 8: Internal consistency and presentation

**What the paper does / what is found.** The Fig. S7 caption labels its rows "10%, 7%, 5%, and 0% Rn" for currents that the main text gives as 45, 13, 5 and 0 %Rn (Q-8). S5 contains "Figs. and show the residuals" with missing figure numbers (Q-9). S2 describes the vortex sample as both a "2 mm thick superconducting sample" and a "2 mm thick superconducting film" (Q-10). Fig. 5's caption says "Unlike within the transition (Fig. 4), a finite diamagnetic response appears within the Au fingers", while the text reports a faint finger response in Fig. 4a at 0 %Rn (a matter of degree). Typographical errors ("the its screening", "in in the zero-resistance", "indention", "molydenum"). Refs. 1 and 2 duplicate one chapter; ref. 25 lacks volume and DOI; ref. 21 is miscited (F-02).

**What standard practice requires.** C-CONSISTENCY §1, §3.

**Assessment.** Gap, cosmetic to minor; no conclusion depends on these.

**Claims affected.** B-03 (note), A-08 (note), F-02.

**What would close it.** Correct the captions, placeholder and reference list.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Code or full analysis detail | departs | Topics 2, 7 |
| P-3 | Same value everywhere | departs | B-01; Topic 8 (Fig. S7 labels) |
| P-4 | Derived numbers recomputable | complies | B-03, D-04, C-01 |
| P-5 | Figures show what text says | departs | E-05; Topic 8 |
| P-6 | Separate panels, separate data | complies | A-01 |
| P-7 | Control where effect absent | departs | A-09 (no zero-current image); B-06 complies (211 mK reference) |
| P-8 | Alternatives tested | departs | F-05; B-07; D-02 |
| P-9 | Evidence matched to claim size | complies | F-04; no tier-3 claims |
| P-10 | Independent lines of evidence | complies | F-04, C-06 (DR plus DC and AC flux) |
| P-11 | Conclusions no stronger than results | departs | F-07, F-05 |
| P-12 | Processing steps described | departs | Topic 2 (σ, height missing); A-09 |
| P-13 | Unprocessed data shown | complies | Figs. S7, S8; Topic 2 |
| P-14 | Robust to processing choices | not enough detail to tell | Topic 2 |
| P-15 | Number of independent devices | departs | Topic 7 |
| P-16 | Scatter versus noise | complies | C-06, E-02 (low-signal images flagged by the paper itself) |
| P-17 | Uncertainties stated | departs | Topic 3 |
| P-18 | Calibration described | complies | ref. 25 approach; Topic 3 |
| P-19 | Sensor height and resolution | departs | Topic 1 |
| P-20 | Sensor response calibration | not enough detail to tell | Topic 2 (PSF from vortex; flux scale not discussed) |
| P-21 | Reconstruction assumptions and checks | departs | A-03; Topic 2 |
| P-22 | Probe influence on the state | departs | A-02; Topic 1 |
| P-23 | Shielding and identity of superconducting phase (fingers) | complies | E-07, E-09 |
| P-24 | Tc criterion and agreement | not enough detail to tell | A-06, D-01 (criterion only in ref. 26) |
| P-25 | Critical-current criterion | departs | D-03 |
| P-26 | Heating by bias current | departs | F-05; Topic 4 |
| P-27 | Device temperature versus bath | departs | F-05; Topic 4 |
| P-28 | Thermometer identity | not enough detail to tell | Topic 4 |
| P-29 | Lock-in phase and output | departs | Topic 5 |
| P-30 | Time constants and scan rate | complies | S2; A-04 |
| P-31 | rms, amplitude or peak-to-peak | departs | Topic 5 (field-coil current); AC bias complies |
| P-32 | Devices made and measured | departs | Topic 7 |
| P-33 | Measurement history | not enough detail to tell | Topic 7 |
| P-34 | Pixel size and sampling | not enough detail to tell | Topic 1 |
| P-35 | Processing creates features | departs | Topic 2 (edge artifacts at low signal; main features in raw flux) |
| P-36 | Scan artifacts and probe shape | complies | A-08 (teardrop PSF modelled) |

## Effect on verdicts

No verdict changed.
