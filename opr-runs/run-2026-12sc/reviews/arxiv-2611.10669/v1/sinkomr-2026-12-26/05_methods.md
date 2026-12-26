# Phase 5: Methods deep-dive

## Topic 1: Angle alignment and out-of-plane leakage
**What the paper does.** Zero is the rotator angle of maximum Ic at 1.8 K, 1.4 T (Fig. S2); ΔBc2 is split into even and odd parts in tilt (Fig. 1d); origin shifts of ±0.2° are tested (Fig. S6).
**What standard practice requires.** Remove or bound the perpendicular field for each in-plane data set [C-001].
**Assessment.** Sound for locating the maximum and for the low-field decomposition. Gap: the diagnostic is not run on the high-field diode signal, and only ±0.5° and ±1° tilts test it (Fig. S9).
**Claims affected.** B-01, B-03, C-04, E-03.
**What would close it.** ΔJc(θ) in 0.1° steps at the high-field peaks, both current signs.

## Topic 2: Current-biased critical field and Tc
**What the paper does.** Bc2 at 0.95 Jc (Fig. 1d, S3) and Tc at 55.6 kA/cm² (Fig. 3), with the RN/2 criterion.
**What standard practice requires.** State that these are bias-dependent boundary points and compare them with Jc(T, B).
**Assessment.** Sound low-current null for Tc (Fig. S10). Gap: ΔBc2 is not compared with ΔJc/(dJc/dB), which reproduces it (−14 ± 3 mT predicted, −11.7 mT measured).
**Claims affected.** E-01, B-03, D-02.
**What would close it.** Overlay of ΔBc2 and ΔTc with the values predicted from the Jc map.

## Topic 3: Acquisition protocol and noise
**What the paper does.** Jc and Tc are the first points above RN/2.
**What standard practice requires.** Step sizes, waveform, sweep order, repeats, heating check at up to 280 kA/cm².
**Assessment.** Gap: none of these is given. The odd-in-field partners (Fig. S8) and low-current Tc null argue that the main signals are real. A common-mode 1–3 mT in Fig. S4 and an even part of order 10 mK in Fig. 3b show offsets that are not discussed.
**Claims affected.** C-03, D-01, B-07.
**What would close it.** Repeated sweeps with scatter, step sizes, measured remanent field.

## Topic 4: Data processing
**What the paper does.** Smoothing spline before decomposition; pointwise decomposition as a check (Fig. S5); numerical derivative dJc/dB.
**What standard practice requires.** Parameters stated.
**Assessment.** The pointwise check is good practice. The spline parameter and derivative method are not stated. The derivative axis unit (GA cm⁻² T⁻¹) is wrong. The Fig. S5 caption calls the points "decomposition curves obtained using the smoothing spline method" although the text says they are computed from the discrete data.
**Claims affected.** B-04, C-01.
**What would close it.** State the parameters; fix the unit and caption.

## Topic 5: Sample and dimensionality
**What the paper does.** One nominal [Nb/V/Ta]40 film; 2D-GL reading of Bc2∥.
**What standard practice requires.** Structural characterization or a citation to it for this growth; more than one device for a geometry-dependent mechanism.
**Assessment.** Gap: one device, no structural data, no thickness series. ξ(0) = 12.8 nm recomputes. A 120 nm film is many ξ thick.
**Claims affected.** A-05, C-08, C-09, E-02, E-07.
**What would close it.** Depth profile and a thickness or period series.

## Topic 6: Uncertainty and availability
**What the paper does.** No error bars; data "upon reasonable request"; no code.
**What standard practice requires.** Uncertainties on reported quantities and accessible data.
**Assessment.** Gap.
**Claims affected.** A-03, B-07, C-06.
**What would close it.** Error bars and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties stated | departs | Topic 6 |
| P-3 | Field, angle, temperature calibration | departs | Topics 1, 3; B-01 |
| P-4 | Null conditions shown | complies | D-03; Fig. S4 |
| P-5 | Alternatives measured | departs | C-08, C-09, E-02 |
| P-6 | Processing described | departs | Topic 4 |
| P-7 | Independent measurements | departs | E-01 |
| P-8 | Conclusions match scope | departs | B-03, E-03, E-04 |
| P-9 | Internal consistency | departs | B-05, B-07, C-05, C-07 |
| P-10 | Devices and repeats | departs | Topic 3 |
| P-11 | Scatter against noise | not enough detail to tell | Topic 3 |
| P-12 | Out-of-plane field bounded everywhere | departs | Topic 1 |
| P-13 | In-plane screening and vortex mechanisms | departs | C-09 |
| P-14 | Protocol and heating | departs | Topic 3 |

## Effect on verdicts

No verdict changed in this phase.
