# Phase 3: Group C

### C-01: Noise-limited resolution as the phonon-free floor

**Claim (verbatim).** "If all the energy were captured in the electron system with no athermal phonon escape then this noise-limited energy resolution should match the measured energy resolution" (Sec. III A, p. 4; Table I (∆E_noise))

**Internal evidence.** ∆E_noise = 21 meV for TES MC, reproduced from Fig. 2 (20.7 meV). A zero-photon event has no down-conversion noise, so its width tests whether the pulse analysis reaches that floor. It is 32.5 meV (Fig. 3) and 38.4 ± 0.2 meV (Fig. 4), 1.5-1.8 times higher. The paper's preceding sentence normalizes ∆E_noise by the captured fraction κ; that would account for these widths only with κ ≈ 0.65 or 0.55, against κ = 0.92-0.94 at the estimated 88-90% trapping. The paper does not discuss the zero-photon widths.

**Literature.** de Visser et al. measure this quantity (R0, the optimal filter on noise records) to catch baseline fluctuations outside the noise spectrum [C-002].

**Alternatives.** (i) κ ≈ 0.55-0.65. (ii) Drift, trigger or digitization noise in pulse records but not in the 200 averaged noise traces. (iii) Zero-photon events selected or filtered differently. None is excluded.

**Standard practice.** P-3 and P-8 depart.

**Strongest reading.** ∆E_noise is the resolution implied by the averaged noise spectrum and impedance-derived responsivity.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2-4, Table I; C-002
- **Would settle it:** Widths of randomly triggered records, same filter and calibration, against ∆E_noise/κ with κ measured.
- **Summary:** Zero-photon widths are 1.5-1.8 times the noise-limited value, unexplained in the paper.

### C-02: Full-trapping predictions

**Check.** Eq. 1 with κ = 1, J = 0, F = 0.5 and ξ = 1+2β (the last two inferred by the review) gives 18.4, 20.8 and 20.0 meV against 19, 21, 20 in Table I. These exclude readout noise; the noise-based values that include it are 21, 28, 30 meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I, Eq. 1
- **Summary:** Table values are reproduced from the listed parameters.

### C-03: Phonon loss as primary noise source

**Claim (verbatim).** "This indicates that phonon loss is likely the primary noise source for our W TES devices." (Sec. IV, p. 7)

**Internal evidence.** The argument is that ∆E_full trapping is equal for the devices while ∆E_meas is not. But measured noise also differs (∆E_noise = 21, 28, 30 meV). For TES MC the two runs disagree. In Fig. 3 the one-photon width (41.1 meV) exceeds the zero-photon width (32.5 meV) by 25 meV in quadrature. In Fig. 4 the one-photon width (34.3 meV) is below the zero-photon width (38.4 meV), leaving no resolved photon-induced term. Phonon loss could also widen the baseline by 1/κ (Sec. III A); this needs κ ≈ 0.55-0.65, which would keep phonon loss important but not fit 90% trapping (C-04). For TES S, 45 meV is unexplained by noise, with no zero-photon width given.

**Literature.** Phonon-escape noise is established for substrate-supported pair-breaking detectors [C-002]; Kozorezov et al. (not opened) treat it for TESs [C-005].

**Alternatives.** Excess noise in pulse records; position dependence; drift. None is tested.

**Standard practice.** P-8 departs.

**Strongest reading.** Phonon loss is a plausible large contributor, especially for TES S.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4, Table I
- **Would settle it:** Baseline widths and measured κ for all devices; width against photon energy at fixed bias.
- **Summary:** Plausible, but the zero-photon widths leave the noise budget undetermined.

### C-04: 90% trapping estimate

**Claim (verbatim).** "Based on a simple model of electrical, thermal, and phonon escape noise sources, we estimate a phonon trapping factor approaching 90% for our best performing TES architecture." (Abstract; Sec. IV; Fig. 7)

**Internal evidence.** The review reproduces the Fig. 7 bands with σ² = σ0²/κ(X)² + (1-X) J0 E, κ(X) = 0.36 + 0.64X, J0 = 1.22 meV (the printed 1.22 × 10³ is consistent only if in µeV). MC's 34 meV gives X = 0.87 (∆E0 = 19 meV) or 0.88 (21 meV). The star lies just below the 90% band. X is an interpolation parameter between two model limits, not a measured phonon fraction, and it attributes all excess over the thermodynamic terms to phonons.

**Literature.** κ and J0 are attributed to Kozorezov et al. [C-005], and the hybrid model to the authors' earlier paper [C-006]; neither was opened, so their transfer to this film stack is unchecked.

**Alternatives.** The model puts zero-photon noise near 23 meV (measured 32.5-38). Reading the excess as κ ≈ 0.55-0.65 gives X ≈ 0.3-0.45, where Eq. 1 predicts 62-72 meV for one photon (measured 34), so the model cannot fit both. In favour: the 25 meV one-photon excess in Fig. 3 matches the model's J term at X = 0.88 (25.5 meV), but the 2- and 3-photon widths (39.7, 41.4) stay below the 48 and 55 meV that term would give.

**Standard practice.** P-5, P-11 depart: no uncertainty on X, no independent measure of κ, no sensitivity to J0 or κ0.

**Strongest reading.** Under the model's assumptions and literature inputs, TES MC's resolution corresponds to X ≈ 0.87-0.88.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 1, Fig. 7, Figs. 3, 4
- **Would settle it:** A direct measurement of κ (electrothermal-feedback pulse energy divided by photon energy) on each device.
- **Summary:** A model-dependent fit value, not an established phonon-trapping factor.

### C-05: Trapping rises with isolation

**Claim (verbatim).** "Plotting the measured E/∆E resolving power of the TES MC, TES M, and TES S device configurations on the energy resolution model curves of Fig. 7 demonstrates a trend of higher predicted phonon trapping with greater isolation of the TES from the substrate." (Sec. III C, p. 6; Fig. 7)

**Internal evidence.** Fig. 7 places S, M, MC near 50%, 75-77%, 88%. Removing measured noise in quadrature leaves 45, 29 and 27 meV (S, M, MC). Using the paper's κ for each assigned X (0.68, 0.84, 0.94) leaves 31, 22 and 26 meV. The membrane step (S to M) survives both; the cut-out step (M to MC) does not appear: most of 40 to 34 meV matches the drop in ∆E_noise from 28 to 21 meV.

**Literature.** A thin membrane strengthening phonon trapping is demonstrated for MKIDs by de Visser et al. [C-002].

**Alternatives.** Device-to-device differences in noise, Tc, C and α; S also differs in having an SiO2 layer and substrate under the film.

**Standard practice.** P-7 departs: one device per design.

**Strongest reading.** Membrane release is associated with much less excess broadening; an added benefit of the cut-outs for phonon trapping is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 7; C-002
- **Would settle it:** Several M and MC devices with baseline widths, or the same device before and after cutting.
- **Summary:** The membrane effect is visible; the cut-out effect is not separated from noise.

### C-06: Theory and measurement agree better with isolation

**Claim (verbatim).** "As the device becomes increasingly isolated from the phonon system of the substrate, it appears that the theoretical and measured ∆E are in better agreement." (Sec. IV, p. 7)

**Internal evidence.** ∆E_meas/∆E_noise from Table I: S 1.80, M 1.43, MC 1.62; differences 24, 12, 13 meV. Agreement improves from substrate to membrane but not from M to MC.

**Literature.** Not needed.

**Alternatives.** As C-05. The sentence before the claim (Sec. IV, p. 7) already scopes it to membrane (MC and M) against substrate (S), which Table I supports; the claim is hedged ("it appears").

**Standard practice.** P-6, P-7: ordering in the text does not match the table for the two membrane devices.

**Strongest reading.** The membrane devices agree with the noise-based value better than the substrate device.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I
- **Would settle it:** Repeat devices with uncertainties on ∆E_noise.
- **Summary:** Holds for membrane against substrate, not for increasing isolation among membrane devices.

### C-07: Acoustic mismatch for TES S

**Claim (verbatim).** "The increased resolution of the device scheme that is not suspended on membranes (TES S), compared to previous literature, is likely a result of acoustic mismatch between the W TES film and the SiNx substrate" (Sec. III C, p. 6)

**Internal evidence.** Asserted. TES S also differs from earlier devices in Tc and patterning. Scaling the quoted 200 meV at about 180 mK by (105/180)^1.5 gives 89 meV, so lower Tc alone does not account for 54 meV, but no test of the interface is made.

**Literature.** Kaplan's acoustic-matching work [22] was not opened.

**Alternatives.** Lower noise, different κ from the SiNx/SiO2 stack, electron-beam patterned edges.

**Standard practice.** No control film on a different underlayer.

**Strongest reading.** An underlayer effect is a reasonable hypothesis, worded as 'likely'.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III C
- **Would settle it:** Same W film at the same Tc on bare Si and on SiNx/SiO2/Si.
- **Summary:** No measurement tests the proposed mechanism.

### C-08: Tc rise from stress relief

**Claim (verbatim).** "The trend of increased TES superconducting transition temperature (Tc) with increased device isolation via membranes and cutouts is thought to be a result of reduced film stress" (Sec. III C, p. 6)

**Internal evidence.** Tc = 105, 109, 114 mK for S, M, MC, one device each, no uncertainty, no stress measurement.

**Literature.** Lita et al. relate W Tc to stress set by substrate and coating, on wafers, not released membranes [C-004].

**Alternatives.** Wafer position and film non-uniformity; thermometry scatter between cooldowns.

**Standard practice.** P-2, P-7 depart.

**Strongest reading.** The order of Tc follows isolation in three devices; the text already says 'thought to be'.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; C-004
- **Would settle it:** Tc on several devices per design from one wafer, with stress data.
- **Summary:** Three single-device Tc values and no stress measurement.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-04
- Registry changes made in this phase: none
