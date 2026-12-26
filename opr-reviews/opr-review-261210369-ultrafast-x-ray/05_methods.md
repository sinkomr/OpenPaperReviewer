# Phase 5: Methods deep-dive

## Topic 1: THz field at the sample and its normalization

**What the paper does.** The THz waveform is measured by EO sampling in 170-µm GaP "at the sample position" (Methods p. 15; Fig. 1 caption); peak fields of 0.14, 0.3, 0.4 and 0.42 MV/cm are quoted. Every coefficient (d33, r33, Q33) and the dielectric comparison of Suppl. Note 9 divide by these free-space values. The spot profile is measured (Fig. 1d). The incidence angle on the z-cut sample appears only in Suppl. Note 5 (58.6° to c).

**What standard practice requires.** Coefficients per internal field, with the Fresnel transmission and, for oblique p-polarized incidence on a z-cut, the normal component fixed by continuity of D (P-34, P-37). With ε33 = 28.6 [C-006], the internal c-axis field in the XRD geometry is at most ~0.06 of the incident field (~0.10 with the paper's own n ≈ 4.2 at 1.7 THz); at normal incidence on the x-cut it is ~0.32–0.38.

**Assessment.** Gap. The normalization is not stated, differs between the two samples by a factor of roughly 3–6, and is large enough to account for the "smaller than static" d33 and most of the "eightfold" Q33 departure.

**Claims affected.** B-04, B-05, D-04, E-04, E-06, F-01.

**What would close it.** The internal field for each geometry, derived from the measured waveform with the THz dielectric tensor and incidence angle, stated with its uncertainty and used throughout.

## Topic 2: Time-resolved X-ray diffraction as used

**What the paper does.** SACLA BL3, 10 keV, 10 fs, 39-µm spot, MPCCD, shot-by-shot timing correction (~20 fs); ROI-integrated (0012) intensities; rocking curves at ±0.14 MV/cm and 0 at an unstated delay; 3-D reciprocal-space maps by a stated transformation (Methods pp. 16–18). Bragg angle φ0 = 31.3724°, Q(0012) = 5.276 Å⁻¹.

**What standard practice requires.** Delay of every static-like scan; probed (extinction/absorption) depth; I0 normalization and its noise; number of shots per point; angular calibration (P-24, P-41, P-44, P-45); for a strain claim, consistency with acoustic propagation (P-38; [C-010]).

**Assessment.** Sound for timing and for the reciprocal-space procedure, which is described in enough detail to reimplement. Gap for the delay of the rocking curves, the probed depth, normalization, statistics, and the acoustic-timescale question. A further open point: with λ = 1.23984 Å, φ0 = 31.3724° implies d(0012) = 1.191 Å (c ≈ 14.3 Å), whereas the reviewer recalls c ≈ 13.86 Å for LiNbO3 (unverified; no source opened), which would place the Bragg angle near 32.5°. This would indicate an angular offset or a different photon energy; it does not affect relative shifts materially (cot changes by 4%).

**Claims affected.** B-03, B-04, B-07, C-11, C-14.

**What would close it.** State the delay; rocking curves at several delays; probed depth; I0 monitor and error bars; angle calibration.

## Topic 3: Processing of the delay trace

**What the paper does.** Subtracts a·E(t) + b·E²(t), built from the free-space waveform, from ΔI/I0 at one angle; fits the residual with a damped sine; fits the whole trace with Eq. (1) (pp. 7–8). Only ω and τ are reported, without uncertainties; t_on, t_phase and ϑ are free or set without stated values.

**What standard practice requires.** A stated model with all parameters and uncertainties, residuals, a check that results do not depend on the subtraction model, and convolution with the actual driving field (P-9, P-11, P-28, P-46–P-50).

**Assessment.** Gap. The residual's frequency coincides with the drive's peak, and the drive rings for 8 ps; with an instantaneous model built on the free-space waveform, residuals at the drive's dominant frequency are expected whenever the true response is non-instantaneous or the internal waveform differs. The polarity test (Fig. S2) is a useful control but is not a fit.

**Claims affected.** C-02, C-05, C-10, C-11.

**What would close it.** A linear-response fit with the internal field, parameter uncertainties, and a pump-spectrum change.

## Topic 4: Dielectric function and polariton dispersion

**What the paper does.** FTIR reflectivity along c (BL43IR), KK analysis, and a Lorentz fit with ε∞ = 7 and four oscillators at 1.3–4.1 THz taken from ISRS literature with Δε = 1 fixed (Suppl. Note 4, Table S1, Fig. S3); dispersion via Eq. (S4).

**What standard practice requires.** Measured range, reference, KK extrapolations and their effect (P-30); oscillators justified by data (P-46, P-49).

**Assessment.** Gap. The measured spectrum starts near 5 THz; the region containing 1.7 THz is entirely model. The inserted oscillators conflict with the measured A1 spectrum in [40] (C-007), and the model's static limit (18.5) conflicts with the ε33 = 30 used elsewhere.

**Claims affected.** C-09, C-10, C-12, D-07.

**What would close it.** THz-TDS of the same crystal along c below 5 THz.

## Topic 5: Optical transmission as an electro-optic measurement

**What the paper does.** Measures probe intensity through a 0.5-mm x-cut crystal with a Si photodiode and band-pass filter; converts ΔT/T to Δn/n by a two-surface Fresnel formula; computes r33 (Suppl. Notes 6–8).

**What standard practice requires.** Index changes measured as phase (interferometry or polarization with balanced detection, as in [30], C-008); controls for beam deflection, spectral shift and polarization effects; account of THz–optical walk-off [C-005] (P-29, P-33, P-35).

**Assessment.** Gap. The method cannot distinguish an index change from other causes of intensity change, and the needed Δn (≈ 0.09) is 14 times the static Pockels change; the printed Δn/n has the wrong sign for the stated formula; the r33 values do not reproduce exactly from stated fields.

**Claims affected.** D-02 to D-07, F-01, F-02.

**What would close it.** A phase-resolved EO measurement with controls.

## Topic 6: THz-modulated SHG

**What the paper does.** Transmission SHG through 0.5 mm, probe ∥ c; quadratic probe-power check (Fig. S6); THz polarization dependence matched to 3m symmetry (Fig. S7, Eqs. S5–S12).

**What standard practice requires.** Origin of the signal shown by power law and symmetry (P-35): done. Separation of electronic EFISH from ionic contributions and account of phase mismatch over a thick crystal (P-33): not done.

**Assessment.** Sound for the origin of the SH signal and its symmetry; gap for converting ΔI_SH into ΔP3/P_S.

**Claims affected.** E-01 to E-06.

**What would close it.** See E-05.

## Topic 7: Uncertainty, replication and statistics

**What the paper does.** No uncertainty on any reported quantity; no error bars; one crystal of each cut; number of scans and shots not given (P-3, P-4, P-20, P-21, P-50, P-51).

**What standard practice requires.** Uncertainties on fitted and derived quantities, propagated, and replication across scans or samples.

**Assessment.** Gap throughout.

**Claims affected.** All quantity claims: B-02, B-04, C-02, D-04, E-06.

**What would close it.** Uncertainties from repeated scans and propagated through each derived coefficient.

## Topic 8: Consistency between techniques and samples

**What the paper does.** Combines strain from the z-cut XRD sample (oblique incidence, 0.14 MV/cm) with SHG from the x-cut sample (normal incidence, 0.3 MV/cm) by linear scaling (E-06); uses ε33 = 30 in Notes 9–10 but a model with static limit 18.5 in Note 4; quotes fields of 0.4 and 0.3 MV/cm in Note 6 but r33 values that imply ~0.46 and ~0.33 MV/cm.

**What standard practice requires.** Same normalization across samples; consistent material constants (P-16, P-17).

**Assessment.** Gap.

**Claims affected.** D-04, E-04, E-06, C-09.

**What would close it.** A table of every input value with its source and normalization.

## Topic 9: Availability

**What the paper does.** No data or code statement; requests for materials to the corresponding author; supplementary URL left blank (P-1, P-2).

**Assessment.** Gap.

**Claims affected.** none directly.

**What would close it.** Deposit of the diffraction images, delay traces and optical data with analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9 |
| P-2 | Code / analysis detail | departs | Topic 9; RSM described (Topic 2) |
| P-3 | Uncertainties stated | departs | Topic 7 |
| P-4 | Uncertainty propagation | departs | Topic 7; B-04, E-06 |
| P-5 | Calibration described | not enough detail to tell | Topics 1, 2 |
| P-6 | Null comparison | complies | polarity reversal (C-05, D-01); no null for ΔT mechanism (D-03) |
| P-7 | Protection against expectation | not enough detail to tell | Topic 3 |
| P-8 | Alternatives tested | departs | B-03, C-10, D-03, E-05 |
| P-9 | Processing steps described | departs | Topic 3; C-11 |
| P-10 | Unprocessed data shown | complies | Figs. 2a,b, 3a raw traces shown |
| P-11 | Robustness to processing | departs | Topic 3 |
| P-12 | Tier-3 evidence strength | departs | D-05, D-07 |
| P-13 | Independent lines of evidence | departs | F-01, D-07 |
| P-14 | Conclusions match results | departs | F-01, F-03 |
| P-15 | Values beyond limits | departs | D-02, D-05 |
| P-16 | Same value everywhere | departs | D-02 sign; Topic 8 |
| P-17 | Recomputable numbers | complies | B-03, B-04, B-07, C-12, E-03, E-06 recompute; D-04 within ~15% |
| P-18 | Figures show what text says | departs | C-11 ("purple line in Fig. 2a"); Fig. S1 labels |
| P-19 | Separate measurements distinct | complies | Fig. S2a vs Fig. 3a: S2a stated to be an expanded view of the same data; S2b distinct |
| P-20 | Sample size stated | departs | Topic 7 |
| P-21 | Effect sizes with uncertainty | departs | Topic 7 |
| P-22 | Analysis choices disclosed | departs | Table S1 inserted oscillators; Eq. (1) parameters |
| P-23 | Scatter fits measurement | not enough detail to tell | no noise level given; Fig. 4f scatter |
| P-24 | Peak-shift calibration | not enough detail to tell | Topic 2 |
| P-25 | Excitation dependence | departs | B-01 (three points); D-01, E-01 linear series comply |
| P-26 | Sample stability | not enough detail to tell | Topic 7 |
| P-27 | Time zero / IRF | complies | A-02, A-03 |
| P-28 | What a decay time measures | departs | C-02 |
| P-29 | Assignment of transient features | departs | D-03 |
| P-30 | KK range and extrapolations | departs | Topic 4 |
| P-31 | Polarization vs crystal axes | complies | Methods; Suppl. Note 9 |
| P-32 | Coefficient definition | departs | D-04 (incident field, effective) |
| P-33 | Phase matching / walk-off | departs | D-03, E-05 |
| P-34 | Pump characterized at sample | departs | Topic 1 (free-space only) |
| P-35 | Origin of detected signal | departs | ΔT/T (D-03, Topic 5); the SHG signal complies (E-01, E-02, Topic 6) |
| P-36 | Optical damage / photorefraction | not enough detail to tell | not discussed |
| P-37 | Internal THz field | departs | Topic 1 |
| P-38 | Strain vs acoustic propagation | departs | B-03, C-14 |
| P-39 | Intrinsic oscillation frequency | departs | C-02, C-07, C-10 |
| P-40 | Beam dose / damage | not enough detail to tell | not discussed |
| P-41 | Region probed | departs | Topic 2 |
| P-42 | Instrument resolution | complies | C-12 (Bragg width used); B-07 |
| P-43 | Background subtraction | not enough detail to tell | ROI integration only |
| P-44 | I0 normalization | not enough detail to tell | Topic 2 |
| P-45 | Instrument configuration | complies | Methods pp. 15–17 |
| P-46 | Model form justified | departs | Topics 3, 4 |
| P-47 | Parameter correlations | departs | Topic 3 |
| P-48 | Residuals shown | departs | Topic 3 |
| P-49 | Fixed parameters | departs | Table S1 (ε∞, Δε fixed) |
| P-50 | Fitted uncertainties | departs | Topic 7 |
| P-51 | Number of samples | departs | A-01, Topic 7 |
| P-52 | Comparison with other labs | departs | B-05, E-06 (6 vs 16 pm/V spread not used) |

## Effect on verdicts

No verdict changed.
