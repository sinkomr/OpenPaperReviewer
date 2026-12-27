# Phase 5: Methods deep-dive

## Topic 1: Time-resolved X-ray diffraction (XFEL and synchrotron)

**What the paper does.** At SACLA (10 keV, 30-fs pump, 30 Hz) the (0 0 9) profile is fitted per delay by a coupled θ-2θ scan, while the (1/3 1/3 14.5) superlattice is recorded at a fixed angle as a region-of-interest sum, with pump-on and pump-off on alternate shots (Methods pp. 25-27). At PF-AR (15 keV, 100-ps pulses, 945 Hz) profiles are fitted from rocking scans, with on/off acquired on alternate X-ray pulses. Position, height and width of (0 0 9) are all shown with fit-error bands (SI Figs. 4, 5), the 1σ bands are propagated fit uncertainties, and the superlattice's own width is declared unusable (SI Fig. 5f). The ΔI/I of the XFEL superlattice includes any change of peak position or width because it is a fixed-angle ROI sum, but the SR superlattice gives only peak-height changes.

**What standard practice requires.** Estimation of the sensitivity of each reflection to the proposed displacements, the film thickness and pump penetration depth for the strain interpretation, and comparable excitation conditions where two data sets are combined. The benchmark for strain generation (Thomsen et al. 1986) was reachable only as an abstract [C-043]; the review of pump-probe practice that the checklist named (Buzzi et al.) was read in full via its arXiv version and does not discuss these points [C-052], so P-23 and P-24 stay unverified judgements.

**Assessment.** Sound for the quantities as measured (clear shifts, widths and heights shown, linear amplitude scaling at two delays) and gap for the combination: the XFEL and SR data differ in pump angle (1° vs 15°), repetition rate and spot sizes; the XFEL Δq at 50 ps (≈ -0.72e-3 Å-1) and the SR Δq at 0.2-1 ns (≈ -1.2e-3 Å-1) are not mutually consistent (E-06), and the central comparison (F-02) joins an XFEL time to an SR time. The film-averaged (0 0 9) shift cannot be faster than the sound transit (B-01).

**Claims affected.** B-01, B-02, C-03, E-06, E-07, F-02, F-03.

**What would close it.** An SR or XFEL data set in a single geometry and repetition rate covering 1 ps to 1 ns, with the thickness and penetration depth stated.

## Topic 2: Excitation conditions, absorbed fluence and heating

**What the paper does.** Fluences of 3.7 mJ cm-2 (XRD) and 3.2 mJ cm-2 (SHG) at 1.55 eV are quoted as incident fluence; no reflectance, penetration depth, absorbed fluence, heat capacity or temperature rise is given. All measurements are at room temperature, with the superlattice intensity at ≈ 38% of its low-temperature value (A-09). Linear amplitude scaling is shown at 150 fs and +15 ps and for delay scans to 3 ps (SI Figs. 6, 7); the SHG saturates above ≈ 3 mJ cm-2.

**What standard practice requires.** An estimate of the temperature rise from the absorbed fluence, with the dynamics checked at several fluences and base temperatures for each timescale claimed, particularly near a thermally driven order (unverified judgement; P-24).

**Assessment.** Gap. My estimate (E-02, recomputed in Phase 7) is that a +41-46 K rise reproduces the 1-ns suppression through the static curve of SI Fig. 2b; that needs an absorbed fraction of about 0.31-0.42 for the stated 100-nm film, against a single-pass estimate of 0.19-0.32 from the bulk optical conductivity (central ΔT ≈ 27 K, which accounts for about two thirds of the suppression; assumptions in E-02); at 945 Hz the average heating is larger than at 30 Hz. The paper does not discuss this (its SI p. 9 mentions lattice heating only for a (0 0 9) Debye-Waller term), and the slow response has no fluence series.

**Claims affected.** A-05, E-02, E-03, F-01, F-03.

**What would close it.** The absorbed-fluence and ΔT estimate, an SR fluence series to 100 ns, and a base-temperature series (e.g. 100 K, where the static intensity is flat).

## Topic 3: Time-resolved SHG as a polarization probe

**What the paper does.** Pump and probe polarised along a (d11), probe at ~1300 nm, SH at ~650 nm in reflection, 1 kHz, PMT detection, a 100-fs IRF, no error bars (SI p. 14), no transient reflectivity control, and a 3.2 mJ cm-2 fluence in the saturated regime.

**What standard practice requires.** A relation between SH intensity and the order parameter, the exclusion of pump-induced linear-optical changes at ω and 2ω, and error bars (P-26). The benchmark (Fiebig et al. 2005) was reached as an abstract only [C-054] and does not decide the point; refs. 22 and 8 both use I_SH ∝ |P|² as a working assumption [C-001, C-050], and ref. 8 adds that χ(2) is mostly electronic in character and that the probe reflectivity changed by 7% within 350 fs [C-050].

**Assessment.** Gap. The SHG drop is a useful proxy of the polar state, but it is not tied to η (C-04, C-05), differs in size and fluence dependence from the superlattice (A-05, C-04), and its sampling and noise are not documented for a test of oscillation (D-08).

**Claims affected.** C-01, C-04, C-05, D-08, E-03, E-04, F-01, F-04.

**What would close it.** Transient reflectivity at 650 and 1300 nm under the same pump, SHG error bars, and a stated model of I_SH versus η.

## Topic 4: Coherent-oscillation analysis

**What the paper does.** A background-plus-damped-cosine model convolved with a 30-fs Gaussian is fitted to the ROI trace; the background is one monotonic exponential; only T, τ and φ are reported, with statistical standard errors; the FFT is of the residual (Methods p. 28; Fig. 3).

**What standard practice requires.** Report all fitted parameters including the background time, test robustness to the background model and to t0, and assign the mode by symmetry-resolved spectroscopy, calculation or Q-dependence (P-27, P-28). The DECP and impulsive pictures are described in Zeiger et al. (abstract only, [C-040]) and in Stevens, Kuhl and Merlin (abstract only, [C-042]); Rettig et al. (full text, [C-041]) separated the charge-order parameter and the lattice mode directly in a different system.

**Assessment.** Gap and sound in part. The oscillation is visible in the raw trace and in three fluences (SI Fig. 7); its parameters, the sub-100-fs step and the cosine phase depend on a background that cannot describe the electronic partial recovery that SHG shows (C-02, D-02). The assignment to an in-plane shear (D-05, D-06) rests on a frequency analogy and a null of unquantified sensitivity.

**Claims affected.** C-02, D-01, D-02, D-03, D-05, D-06, D-07, D-08.

**What would close it.** The background time and amplitude reported, a fit with a background that allows partial recovery, a t0 calibration, a structure-factor calculation, and either Raman/DFT or the Q dependence of the oscillation.

## Topic 5: Sample growth and static characterization

**What the paper does.** One sputtered film on YSZ(111) of ~100 nm, Fe/Yb = 1.94 by X-ray fluorescence, c = 25.11 Å from a least-squares fit, a θ-2θ scan, a φ scan, the charge-order superlattice versus temperature and SHG polarimetry (SI Notes 1, 2). The static data show the expected structure, a minority 60°-twin fraction and Fe3O4 and YbFeO3 reflections (SI Fig. 1).

**What standard practice requires.** The thickness measured and stated with its uncertainty, the phase fractions quantified, and a statement of whether the secondary phases contribute to the probes.

**Assessment.** Sound for the identification of the phase and orientation (A-01) and gap for quantification: the thickness is asserted (A-03), the twin and secondary-phase fractions are not given, and the main-text statement of twin-free growth does not match the SI (A-02).

**Claims affected.** A-01, A-02, A-03, A-09, B-02, F-05.

**What would close it.** X-ray reflectivity thickness and the volume fractions.

## Topic 6: Uncertainties, statistics and replication

**What the paper does.** Timescales are given as "~100 fs", "~15 ps" and "~1 ns" without uncertainties, apart from the fit values of the oscillation (statistical only); the shaded bands are fit-propagated 1σ (XRD), SHG has none; the number of scans or shots averaged is not stated; one film is measured.

**What standard practice requires.** Uncertainties on headline quantities, with systematic contributions, and a statement of independent samples or scans (P-3, P-4, P-19).

**Assessment.** Gap, mild for single-valued observations that are plain in the figures, larger for the sub-100-fs step, the ~1-ns timescale and the oscillation parameters.

**Claims affected.** B-02, C-02, D-01, E-01.

**What would close it.** Fitted time constants with uncertainties, the number of scans, and a repeat film.

## Topic 7: Consistency between techniques and data sets

**What the paper does.** Three experiments are compared (XFEL, SR, SHG) with different fluences, geometries, repetition rates and spot sizes.

**Assessment.** Gap: see Topics 1-3; the main internal cross-checks are the XFEL/SR Δq mismatch (E-06), the SHG and superlattice differing in magnitude and fluence dependence (C-04), and Δc/c and Δq arithmetic (B-04), which are consistent. The recomputations of f, Δc/c, v_s, acoustic frequency and shear-mode examples all agree with the paper (B-02, B-04, D-01, D-04, D-10).

**Claims affected.** B-04, C-04, E-06, F-06.

**What would close it.** A common-geometry data set.

## Topic 8: Data and code availability

**What the paper does.** "Available ... upon reasonable request"; no custom code; fit models described in Methods (p. 28).

**Assessment.** Gap: the data are not in a repository, and the fit model's parameters are partly unreported, so an independent reanalysis (of the ~100-fs step, the oscillation and the ~1-ns timescale) cannot be made from the paper alone.

**Claims affected.** C-02, D-01, D-02, E-01.

**What would close it.** A repository deposit of the delay scans and fit code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topic 4; C-02, D-01 |
| P-3 | Uncertainty on headline quantities | departs | Topic 6; B-02, C-02, E-01 |
| P-4 | Uncertainty propagated | departs | B-02, D-02 |
| P-5 | Calibration described | departs | A-03, A-04, Topic 2 |
| P-6 | Control where effect absent | departs | C-04; Topic 3 |
| P-7 | Alternatives tested | departs | C-04, D-08, E-02, F-01 |
| P-8 | Processing steps described | complies | Topic 1; SI Note 3 |
| P-9 | Raw next to processed data | complies | Fig. 2b, 3a; SI Figs. 4, 5 |
| P-10 | Robustness to processing choices | departs | C-02, D-01, D-02 |
| P-11 | Evidence proportional to claim | departs | F-01, F-04 |
| P-12 | Independent lines of evidence | departs | C-03, F-01 |
| P-13 | Conclusions match results | departs | C-05, F-01, F-04 |
| P-14 | Values beyond established limits | complies | A-06, B-04, D-10 (no value beyond a limit found) |
| P-15 | Same value everywhere | departs | A-02, A-09, E-06, F-02 |
| P-16 | Derived numbers recomputable | complies | B-02, B-04, D-01, D-04, D-10 |
| P-17 | Figures show what text says | departs | E-06, E-01 |
| P-18 | Separate panels show separate data | complies | Fig. 2a/SI Fig. 4c, Fig. 2e/SI Fig. 5b are declared reproductions; Fig. 2b/3a/SI Fig. 7 consistent |
| P-19 | Sample size and unit of replication | departs | Topic 6; F-05 |
| P-20 | Effect sizes with uncertainty | departs | E-07 |
| P-21 | Analysis choices disclosed | not enough detail to tell | Topic 6 (scans, ROI) |
| P-22 | Scatter fits measurement | not enough detail to tell | C-01 (no SHG error bars); D-06 |
| P-23 | Strain with thickness, depth, sound velocity | departs | B-01, B-02, A-03 |
| P-24 | Absorbed fluence, heating, fluence dependence | departs | Topic 2; A-05, E-02 |
| P-25 | Time zero, comparability between datasets | departs | E-06, F-06 |
| P-26 | SHG linear-optics control, depth, relation to order | departs | C-04, C-05 |
| P-27 | Fit robustness, t0, phase meaning | departs | C-02, D-02 |
| P-28 | Mode assigned independently, structure-factor sensitivity | departs | D-05, D-06 |

## Effect on verdicts

No verdict changed in this phase; the verdicts of Phase 3 stood. (Phase 7 later changed D-09, D-06 and F-02; see `07_verification.md`.)
