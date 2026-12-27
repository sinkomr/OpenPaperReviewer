# Phase 5: Methods deep-dive

## Topic 1: Device design, fabrication and cavity characterisation

**What the paper does.** Si nanobeam cavities (36-hole defect, lattice constant tapered from 221 to 235 nm, 700 nm wide, 220 nm thick) are patterned in SOI, released, and stamped by flip-chip with PMMA onto the edge of 75–100 µm SiC pedestals (SI Sec. 1). Cavity Q and η_CW come from Lorentzian fits of reflection spectra with a Fabry–Perot background (Fig. 2c, Fig. S3c); FDTD with Tidy3D is used for Q, mode profile and F_P (SI Sec. 2); the as-fabricated hole distortion is measured by SEM and fed back into the simulation (Fig. S3a).

**What standard practice requires.** Reflection fits with the background modelled, simulation with measured geometry, and quoted Q with fit uncertainty. A Purcell-factor claim also needs the simulated F_P as a function of position, since the emitter position is not controlled [C-005 for a comparable SiC nanobeam work].

**Assessment.** Sound. Q, η_CW and linewidth recompute (A-02); the as-fabricated simulation is a good practice. Gaps: F_P against depth is given as two numbers and not plotted (A-04); the SI text gives 7 × 10⁵ for the plateau Q while Fig. S3a and the main text give 7 × 10⁴ (Q-2); the implant fluence differs between sections (A-05).

**Claims affected.** A-02, A-03, A-04, A-05, A-06.

**What would close it.** A plot of F_P versus depth and lateral position; a corrected SI text and table.

## Topic 2: Optical chain, calibration and the photon budget

**What the paper does.** A fully fibre-coupled setup is described component by component (SI Sec. 3.1, Fig. S4). Component transmissions are given in SI Table 3, and a photon budget derives η_fibre ≈ 0.22, a total detection of 0.0108 and P_GS1–ES1 ≈ 0.25 (SI Sec. 6).

**What standard practice requires.** Stated reference planes for all optical powers; a budget whose components multiply to its total [checklist card C-UNCERTAINTY; arithmetic].

**Assessment.** Gap. The entries of Table 3 multiply to 0.0595, not the stated 0.0108 (F-04); the reference plane of the quoted powers (nW at the fibre input, or at the device) is not stated; the SNSPD efficiency is "not known precisely". The directly measured link factors (η_CW, waveguide–fibre) are reasonable.

**Claims affected.** F-01, F-02, F-04, C-06.

**What would close it.** A corrected Table 3; stated power reference planes; an absolute count-rate calibration.

## Topic 3: Ensemble Purcell characterisation (Sample A)

**What the paper does.** The cavity is swept across the ZPL while ZPL and PSB counts and decay times are recorded (Figs. 2d, S5, S6), the ZPL spectrum is resolved with a tunable filter (Fig. 2e), and an F_P bound from the ratio of count increases is given (SI Sec. 4.1).

**What standard practice requires.** On/off-resonance detuning of the same system with lifetime and spectral branching, and separation of excited population from rate enhancement [C-005].

**Assessment.** Sound for the qualitative demonstration: the detuning series includes the off-resonance baseline (≈ 160 ns, consistent with 167 ns in [15]), and the lifetime change tracks the cavity line in the ZPL channel only. The quantitative F_P bound rests on an equal-population assumption stated by the authors, with an unexplained factor-3 mismatch between the ZPL:PSB ratio and D = 0.25 (Q-11).

**Claims affected.** B-01, B-02, B-03, B-04, B-05.

**What would close it.** Excitation-power dependence at fixed detuning to separate population from rate effects.

## Topic 4: Transient spectral hole burning

**What the paper does.** Carrier plus two EOM sidebands, 27 frequencies in a 60 µs window, 1 µs excitation and collection, with a power series (SI Sec. 4.3, Fig. S7); the Lorentzian fit width is reported as HWHM 25 ± 3 MHz and called a homogeneous linewidth of 50 MHz.

**What standard practice requires.** The method of [38] reports the fitted width as an upper bound on the homogeneous plus spectral-diffusion linewidth, with a stated convention and the zero-power limit [C-004].

**Assessment.** Mostly sound; the power series is shown, and the authors say the 50 MHz is not a lower limit. Gap: the label "homogeneous" and the convention between hole width and linewidth (B-07).

**Claims affected.** B-06, B-07, B-08, B-09.

**What would close it.** The zero-power extrapolation and an explicit statement that the value is an upper bound on a width that includes diffusion.

## Topic 5: Single-emitter identification and g⁽²⁾

**What the paper does.** A pulsed g⁽²⁾ on a single SNSPD, with a full derivation of the dead-time-corrected two-emitter threshold (0.346), a background correction, per-cycle model-free uncertainties, and a flatness check of the mean profile (SI Sec. 7.1).

**What standard practice requires.** A threshold derived for the actual detector and window; reporting of background; a normalisation robust to bunching [C-009, Brouri et al. 2000: abstract only, which does not address the threshold; unverified].

**Assessment.** Sound, and thorough. The dead time is taken at the datasheet's upper bound (conservative); the zero-delay value is 40 standard deviations below the threshold; the normalisation is made at large delays and so is conservative in the presence of bunching. Gaps: the background rate and signal-to-background ratio are not stated in the main text, and the cause of the bunching is not settled (D-08).

**Claims affected.** D-02, D-06, D-07, D-08.

**What would close it.** The stated count rates and background; g⁽²⁾ with an applied field.

## Topic 6: Attribution of the single-emitter lifetime

**What the paper does.** Compares the SE1 decay time (109 ns) with the literature 167 ns [15], computes F_P from Eq. (7), and checks it against a Q-scaled simulation (F_P ≈ 30) and the ensemble bound (≤ 38) (SI Sec. 6.1).

**What standard practice requires.** The same emitter measured with the cavity on and off resonance [C-005], or a stated control on emitters in the same sample away from the cavity.

**Assessment.** Gap. The control is absent for SE1 and SE2, although the apparatus tunes cavities by nanometres; the estimates that "agree" are not independent and span a decade through η_QE.

**Claims affected.** D-05, F-02, F-03.

**What would close it.** The SE1 lifetime with the cavity detuned; a same-sample unstamped control.

## Topic 7: Linewidth and spectral-diffusion analysis

**What the paper does.** Time-resolved PLE of SE1 with repump triggered by a signal threshold (Fig. 4a), a cumulative Lorentzian fit (750 MHz) and a selection of drift-free scans (675 MHz), comparison with the 1.45 MHz limit and with literature values, and an attribution of the excess to spectral diffusion from impurities and implantation damage.

**What standard practice requires.** Exclusion of the intrinsic contributions of the system (hyperfine and spin structure at the applied field, phonon dephasing, power broadening) before attributing a width to the environment [C-001, C-002].

**Assessment.** Gap. No magnetic field or hyperfine analysis is given though of the two benchmarks the paper cites, one attributes the width to 16 unresolved hyperfine levels [C-002] and the other to unresolved spin states in addition to strain and spectral diffusion [C-001]; provenance of the 675 MHz value is unclear (E-01); a same-sample control is absent (E-05).

**Claims affected.** E-01, E-03, E-04, E-05, G-02.

**What would close it.** Linewidth against applied field and temperature; the unstamped-emitter control.

## Topic 8: Charge dynamics and repump

**What the paper does.** Ionize–repump–check cycles on SE1 with histograms and a threshold; efficiency fitted as a function of pulse energy; ionization decay against power; a post-repump spectral shift and recovery (SI Sec. 5).

**What standard practice requires.** A charge-readout fidelity with the threshold choice; a comparison with the alternative repump wavelength for any comparative claim.

**Assessment.** Largely sound and well documented, with the error bars shown. Gaps: one emitter, one device; no readout-misclassification rate; the comparison with visible or UV repump is asserted (C-07); the scatter of Fig. 3c is larger than the stated exponent uncertainty (C-06).

**Claims affected.** C-01 to C-08, E-06.

**What would close it.** A second emitter or device; the cavity drift and temperature under both repump wavelengths.

## Topic 9: Replication, statistics and availability

**What the paper does.** Shows one cavity on Sample A and one on Sample B with SE1 and, in the SI, SE2; Fig. 3a identifies two emitters; no statement on the number of cavities, emitters or regions searched; no data or code availability statement.

**What standard practice requires.** The unit of replication stated (the emitter or cavity), its number, and the selection rule; a data availability statement [checklist card C-AVAILABILITY].

**Assessment.** Gap. Reasonable for a letter-length demonstration, but the scalability language (G-01) is not supported by device statistics, and no data are deposited.

**Claims affected.** G-01, D-01, D-02, E-05.

**What would close it.** A table of the devices measured with Q, η_CW, yield and emitter counts; a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9 |
| P-2 | Code or analysis detail | departs | Topic 9; D-06 (analysis detailed, code absent) |
| P-3 | Uncertainty on each quantity | departs | E-01, D-02; Topic 5 |
| P-4 | Uncertainty carried into derived values | departs | F-02, F-03 |
| P-5 | Calibration described | departs | Topic 2; F-04 |
| P-6 | Control comparison | departs | D-05; Topic 6 |
| P-7 | Protection against expectation | not enough detail to tell | D-01; E-01 |
| P-8 | Alternatives tested | departs | E-03, D-05, D-08 |
| P-9 | Processing steps described | departs | E-01 (selection rule); Topic 7 |
| P-10 | Unprocessed data shown | complies | C-01 (histograms); D-04 |
| P-11 | Robustness to processing | not enough detail to tell | D-02, E-01 |
| P-12 | Evidence matches claim size | complies | no tier-3 claims; Topic 3 |
| P-13 | Independent lines of evidence | departs | B-03 (several); D-05 (one); G-01 |
| P-14 | Conclusions matched to results | departs | G-01, G-02, E-05, F-02 |
| P-15 | Values beyond established limits | complies | none found; F_P within simulation |
| P-16 | Same values everywhere | departs | A-05, E-01, Q-2, Q-17 |
| P-17 | Numbers recomputable | departs | F-04, G-03; others recompute |
| P-18 | Figures show what text says | departs | E-01 (Fig. S8), B-07, C-04 (cross-references) |
| P-19 | Separate measurements, separate data | complies | no duplicated panels found |
| P-20 | Independent units stated | departs | D-01, G-01 |
| P-21 | Effect sizes with uncertainties | complies | D-02, B-06 |
| P-22 | Analysis choices disclosed | departs | D-01, E-01 |
| P-23 | Scatter fits the measurement | departs | C-06 |
| P-24 | On/off-resonance lifetime | departs | D-05 (ensemble complies: B-03) |
| P-25 | F_P from same-defect parameters | departs | F-03 |
| P-26 | Population vs rate separated | departs | B-04 (acknowledged) |
| P-27 | TSHB convention and power dependence | departs | B-07 |
| P-28 | Other linewidth contributions excluded | departs | E-03 |
| P-29 | Same-sample control for coherence | departs | E-05 |
| P-30 | Threshold for actual detector | complies | D-06 |
| P-31 | Normalisation robust to bunching | complies | D-02 |
| P-32 | Repump efficiency and mechanism | not enough detail to tell | C-01, C-05 |
| P-33 | η_QE and D from same defect | departs | F-02, F-03 |
| P-34 | Budget product reproduces total | departs | F-04 |

## Effect on verdicts

No verdict changed.
