# Methods deep-dive

## Topic 1: Two-pulse photocurrent correlation and its normalization

**What the paper does.** Plots I(τ)/I(−6.5 ps) and its value at τ = 0 (Figs. 1d,e, 2, 3d,e).

**What standard practice requires.** A ratio is meaningful only where the denominator is well above its uncertainty; incoherent saturating responses must be separated from coherent ones [C-004, C-005].

**Assessment.** Gap. The denominator is the separated-pulse current at τ = −6.5 ps; the single-pulse current passes through zero twice (Fig. 1c), so (if the baseline is twice it) the ratio changes sign and diverges for reasons set by the denominator. Raw numerator traces in pA are shown only in Fig. 3c. The delay scan itself is clean and resolves sub-ps structure, which is a sound result.

**Claims affected.** B-05, B-07, B-08, B-11, B-12, E-02.

**What would close it.** Publish I(τ) in pA with uncertainties; compare I(0) with the single-pulse current at twice the field.

## Topic 2: Field amplitude and waveform

**What the paper does.** EOS waveforms in free space (Fig. 2f inset); field quoted as E/Emax with Emax ≈ 80 kV/cm.

**What standard practice requires.** Field at the sample, with a fixed waveform when amplitude is scanned.

**Assessment.** Gap. No calibration, polarization or arm balance is given; the waveform differs between field settings; the back gate is doped Si of unstated conductivity.

**Claims affected.** A-02, B-03, B-10, C-02.

**What would close it.** Calibration, attenuator-based amplitude scan, substrate transmission measurement.

## Topic 3: Fourier analysis

**What the paper does.** Fourier amplitude of I(τ) (Figs. 2, 3c). Window, offset subtraction and padding are not stated.

**What standard practice requires.** A measured noise floor before weak peaks are assigned (reviewer judgement).

**Assessment.** Gap. No floor; Fig. 2f appears to plot the squared amplitude under an amplitude label; common minima across settings are not discussed.

**Claims affected.** C-01 to C-05, D-03, D-04.

**What would close it.** Blocked-arm spectra, repeated scans, processing parameters.

## Topic 4: Gate electrostatics

**What the paper does.** Dual-gate resistance map with D and n from linear combinations (Fig. 3a).

**What standard practice requires.** One calibrated (n, D, Δ) set per measurement.

**Assessment.** Partly sound: the neutrality ridge is clearly mapped. The quoted D values differ from the map markers, the heavily doped state sits at a much larger D than the lightly doped one, and the DC conductance unit is inconsistent with the resistance.

**Claims affected.** D-02 to D-07.

**What would close it.** A table of gate voltages, n, D and Δ with uncertainties.

## Topic 5: Simulation

**What the paper does.** Two-band semiconductor Bloch equations; equations and parameters in the supplement [C-006 for the framework].

**What standard practice requires.** Stated relaxation times, temperature and field, and quantitative overlay.

**Assessment.** Gap in what is shown: no parameters, no gate dependence, sign changes at 2.5–3.5× lower fields than measured.

**Claims affected.** E-01 to E-06, B-11.

**What would close it.** Gate-dependent runs with signed currents.

## Topic 6: Samples, statistics and availability

**What the paper does.** One device appears to be shown; error bars in Fig. 1 are unexplained; no data or code statement; no methods section; temperature not stated.

**What standard practice requires.** Number of devices and scans, definition of error bars, temperature, data availability.

**Assessment.** Gap. Temperature matters: ħω0 and the 3.5 meV gap equal kT at about 29 K and 41 K.

**Claims affected.** all quantitative claims.

**What would close it.** A methods section and a data repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties carried through | departs | B-07; Topic 6 |
| P-3 | Field calibrated at device | not enough detail to tell | A-02; Topic 2 |
| P-4 | Control without the effect | not enough detail to tell | A-04 |
| P-5 | Alternatives tested | departs | B-02, B-06 |
| P-6 | Processing described and robust | departs | Topic 3 |
| P-7 | Evidence proportional to claim | departs | B-06, C-03 |
| P-8 | Independent lines of evidence | departs | B-11 |
| P-9 | Values agree throughout | departs | D-08, D-02 |
| P-10 | Figures match text | departs | D-05, D-04 |
| P-11 | Devices and repeats stated | departs | Topic 6 |
| P-12 | Ratios well conditioned | departs | Topic 1 |
| P-13 | Heating separated from coherence | departs | B-06 |
| P-14 | Adiabaticity evaluated numerically | departs | B-10 |
| P-15 | Peaks against noise floor | departs | C-03 |
| P-16 | n, D, Δ consistent | departs | D-08 |
| P-17 | Simulation parameters and comparison | not enough detail to tell | Topic 5 |

## Effect on verdicts

No verdict changed at this stage (Phase 7 changes are logged in 07_verification.md).
