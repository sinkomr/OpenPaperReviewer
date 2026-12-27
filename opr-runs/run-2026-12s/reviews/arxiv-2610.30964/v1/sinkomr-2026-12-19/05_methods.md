# Phase 5: Methods deep-dive

## Topic 1: Open-aperture Z-scan and its model

**What the paper does.** A 1030 nm, 370 fs, 100 kHz beam focused by a 150 mm lens to a waist of 31 µm; OA scans at ten intensities from 18 to 125 GW/cm² on a 0.18 µm film on z-cut quartz (p. 7, 18–19). Scans are fitted with a saturable 2PA plus 3PA model (SI Eq. 8–9), one parameter set per scan (SI Table 1); a ln|1 − T_OA| against ln I slope analysis is shown for two intensities (Fig. 2b–c).

**What standard practice requires.** Calibration of intensity with a reference sample, a scan of the bare substrate, the linear transmission at the laser wavelength (needed for L_eff), a single set of intensity-independent coefficients fitted to all scans with uncertainties, and a stated saturation intensity if saturation is in the model. Z-scan reference: [C-010], not opened (unverified judgement). The graphene benchmark the paper uses [C-004] reports Is next to β, the measured α, and a solvent-only control.

**Assessment.** Gap. The method is standard and the scans shown are of good signal-to-noise, but α0 at 1030 nm, Is, uncertainties, a reference sample and a substrate scan are missing, the fit coefficients depend on I0 (Table 1), and T_OA > 1 at a sub-gap wavelength is not explained.

**Claims affected.** B-03, B-04, B-05, B-06, B-07, E-02.

**What would close it.** Linear transmission at 1030 nm; a global fit of all scans; a CS2 or bare-substrate scan; tabulated Is with uncertainties.

## Topic 2: Closed-aperture Z-scan and n2

**What the paper does.** Closed-aperture scans at six intensities shown (ten in Fig. 3b), divided by the OA trace, fitted with the small-phase formula (SI Eq. 16); n2 against I0 in Fig. 3b. No aperture transmittance S and no ΔT_p−v is given. Traces are offset with no y scale.

**What standard practice requires.** The small-phase condition (|Δφ0| of order 1 or below) for the formula used, S and ΔTp−v reported, and n2 constant at fixed conditions for a Kerr response (SI Eq. 16 itself defines n2 as a coefficient).

**Assessment.** Gap. Read as labelled, the n2 axis implies Δφ0 of 12 to 36 rad (C-08), outside the formula's validity; the sign reversal itself is visible in the traces (C-03). The same plot shows n2 varying linearly with I0, which the text takes as a Kerr signature and which by the paper's own definition is not (C-05).

**Claims affected.** C-03, C-04, C-05, C-07, C-08.

**What would close it.** n2 with ΔTp−v, S and Δφ0 stated; fits of Δn = n2 I + n4 I²; scans at one intensity on a reference sample.

## Topic 3: Thermal and cumulative effects

**What the paper does.** The argument against heating is the symmetry of the closed-aperture traces and ΔZp−v = 4.9 against 1.7 Z0 = 5.1 (p. 9), and the linear dependence of n2 on I0 (p. 11).

**What standard practice requires.** For a 100 kHz, 370 fs source on a thin film on a thick substrate, a repetition-rate or chopper test, or a thermal-diffusion estimate. My estimate: pulse energy 0.1–0.7 µJ (from I0, w0 = 31 µm, 370 fs; the paper gives none), average power 10–70 mW, and w0²/4D of 0.3–2.4 ms for D = 1–8 × 10⁻³ cm²/s (assumed), 30–240 times the 10 µs pulse spacing.

**Assessment.** Gap. Trace symmetry is compatible with a local response; it does not exclude accumulated heating.

**Claims affected.** C-02, C-05, E-03.

**What would close it.** CA scans at the highest intensities at 1 kHz and 100 kHz on one spot.

## Topic 4: Transient absorption: calibration and fitting

**What the paper does.** 100 fs, 1 kHz Ti:sapphire system with an OPA pump at 1030 nm, a Helios spectrometer and a white-light probe; intensities 76.4–254.7 GW/cm²; bi-exponential fits at 515 nm (Fig. 4, SI Table 2) with a third component mentioned but not tabulated (pp. 11–12, 19).

**What standard practice requires.** Pump spot size, pulse energy and the intensity definition; time-zero and chirp correction; carrier density from the absorbed fluence [C-009 gives an example]; stated fit bounds and tests of the number of components.

**Assessment.** Gap. None of these is stated. The fits themselves have small formal uncertainties (SI Table 2), and the observed qualitative change of the slow component and its amplitude between 95.5 and 127.3 GW/cm² is large relative to them; there are only five intensities and the pairs t2, A2 are model dependent.

**Claims affected.** D-01, D-02, D-05, D-06, D-07, D-08, E-04.

**What would close it.** The TA beam parameters, additional intensities between 95 and 127 GW/cm², and the fit with the third component.

## Topic 5: Carrier density and the Mott criterion

**What the paper does.** Cites a Mott density of about 9 × 10¹⁸ cm⁻³ to a textbook and a paper [45, 46] and equates I > I_P with a density above it (p. 12). No density is computed.

**What standard practice requires.** A density from the absorbed fluence and film thickness [C-009 does this], and an identification of the exciton Mott transition by spectra and not only by threshold behaviour [C-005]. The Mott criterion a_B n^(1/3) ≈ 0.25 gives 2 × 10¹⁸ to 1.6 × 10¹⁹ cm⁻³ for 2.0 to 1.0 nm (my calculation, assumed radii).

**Assessment.** Gap. The estimate of n_M is plausible in order of magnitude; the mapping of I_P to n_M cannot be satisfied with the paper's own absorption numbers (E-02), and the spectral evidence for exciton ionization is absent.

**Claims affected.** E-01, E-02, E-03, E-04, E-05.

**What would close it.** An absorbed-energy-density estimate for each intensity with uncertainty; exciton-line spectra against intensity.

## Topic 6: Sample preparation and linear characterization

**What the paper does.** A stated spin-coating recipe (precursor concentration and solvents, volumes, speed, anti-solvent timing, anneal) in a nitrogen glovebox; profilometer thickness with a step edge; absorption, PL, XRD and SEM (pp. 5–6, 18; SI S1–S4).

**What standard practice requires.** The recipe, thickness, absorption, XRD and SEM are the usual set.

**Assessment.** Sound for the recipe and thickness (A-01, A-03, A-05). Gaps: no reference overlay in the XRD, a Tauc "bandgap" below the exciton peak (A-04), PL origin inferred (A-07), and the number of films not stated.

**Claims affected.** A-02, A-04, A-06, A-07.

**What would close it.** Reference XRD overlay; exciton peak and an independently determined binding energy in place of a Tauc gap; the number of films used for each measurement.

## Topic 7: Consistency between the techniques

**What the paper does.** Presents the Z-scan (18–125 GW/cm², 370 fs, 100 kHz, 31 µm) and the TA (76–255 GW/cm², 100 fs, 1 kHz) as probing "the same excitation intensities" (Abstract).

**What standard practice requires.** A common density scale, or the same instrument (D-08).

**Assessment.** Gap (D-08). Beam parameters also have an internal discrepancy (B-01, "diameter" against Z0 = 3 mm).

**Claims affected.** B-01, D-08, D-02, E-03, E-04.

**What would close it.** Pump spot size and pulse energy for TA; density estimates for both.

## Topic 8: Availability of data and code

**What the paper does.** "The datasets analyzed in the current study are available from the corresponding authors upon reasonable request." No code statement. The SI gives the model equations (SI Eq. 3–16).

**What standard practice requires.** Data in a repository or a stated reason (the FAIR principles and the reproducibility manifesto are the benchmarks named in the checklist card).

**Assessment.** Gap: on-request only; the key fit parameters (Is, α0) that a reader needs to reproduce Table 1 are missing from the SI.

**Claims affected.** B-05, B-06 (reproducibility).

**What would close it.** Deposit the raw Z-scan and TA traces with the fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topics 1, 8; B-06 |
| P-3 | Uncertainties stated | departs | Topics 1, 2; B-06, C-08 |
| P-4 | Uncertainty carried through | departs | Topic 5; E-02 |
| P-5 | Calibration described | departs | Topics 1, 4; B-01, D-08 |
| P-6 | Control where effect absent | departs | Topic 1; B-03 |
| P-7 | Order, repeats, blinding | not enough detail to tell | Topic 1; B-03 |
| P-8 | Alternatives tested | departs | Topics 3, 5; E-03 |
| P-9 | Processing steps described | departs | Topics 1, 2; B-05 |
| P-10 | Raw next to processed | departs | Topic 2; C-03 |
| P-11 | Robustness to processing | departs | Topic 4; B-05, D-02 |
| P-12 | Evidence matches tier-3 claims | departs | E-02 to E-05 |
| P-13 | Independent lines of evidence | departs | E-03, D-07 |
| P-14 | Conclusions match results | departs | E-03, E-04, F-01 |
| P-15 | Values beyond limits | departs | B-06, C-08 |
| P-16 | Same values throughout | departs | B-01, D-08 |
| P-17 | Numbers recomputable | departs | B-06, C-08, E-02 |
| P-18 | Figures show what text says | departs | B-02, A-02 |
| P-19 | Separate panels, separate data | complies | Figs. 2a, 3a, 4a |
| P-20 | Number of films and spots | departs | Topic 6 |
| P-21 | Effect sizes, not thresholds | departs | B-02, E-03 |
| P-22 | Analysis choices disclosed | departs | B-02, B-05 |
| P-23 | Scatter fits measurement | complies | Figs. 2b–c, 3b |
| P-24 | Reference and substrate scans | departs | Topic 1; B-06 |
| P-25 | Small-phase validity | departs | Topic 2; C-08 |
| P-26 | Thermal test at high repetition rate | departs | Topic 3; C-02 |
| P-27 | OA model fully specified | departs | Topic 1; B-05, B-06 |
| P-28 | Same intensities and density in both experiments | departs | Topic 7; D-08 |
| P-29 | Mott transition: density plus spectral signature | departs | Topic 5; E-03 |
| P-30 | Selection rules for 2PA | departs | B-08 |
| P-31 | Band gap above 1s energy | departs | A-04 |
| P-32 | Reversibility and damage shown | departs | F-01 |
| P-33 | Stability of the TA fits | departs | Topic 4; D-02 |

## Effect on verdicts

No verdict changed.
