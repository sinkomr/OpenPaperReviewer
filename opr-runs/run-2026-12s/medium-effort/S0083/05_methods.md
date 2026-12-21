# Phase 5: Methods deep-dive

## Topic 1: On-chip time-domain sampling and the instrument response

**What the paper does.** LT-GaAs photoconductive gate (<2 ps stated), 680 nm, 80 MHz, 1 kHz chopped pump, lock-in readout, delay line, zero bias (Methods p. 12; Fig. 1a).

**What standard practice requires.** An independent measurement of the system response (reference excitation of known speed, line-length variation, de-embedding) before an intrinsic device time is claimed [C-002 shows the device response is analysed against drift and recombination].

**Assessment.** Gap. The gating principle is sound and gives picosecond access that a DC circuit cannot; the response of the line, pads and electrode, time-zero definition and the kernel of "deconvolution" are not given.

**Claims affected.** A-01, A-03, B-01, B-02, C-02.

**What would close it.** A reference-source response and the deconvolution kernel.

## Topic 2: Contacts and device fabrication

**What the paper does.** EBL, thermal evaporation of Ni/Au (MoS2) and Ag (MoSe2), stated "Ohmic" (p. 12). WSe2/Au "Schottky" comparison device is not described.

**What standard practice requires.** I–V and barrier characterization [C-003].

**Assessment.** Gap: no electrical characterization; [C-003] reports disorder and pinning at typical metal–semiconductor interfaces.

**Claims affected.** A-02, B-04, D-02.

**What would close it.** I–V data of every device in the figures.

## Topic 3: Waveform fitting and the 3-dB bandwidth

**What the paper does.** Exponential fits, "Deconvolution", FFT of background-subtracted pulses, bandwidth read at a 0.5 amplitude level (Fig. 1c).

**What standard practice requires.** Fit model, window and uncertainties; a stated bandwidth convention; consistency of bandwidth with the time constant.

**Assessment.** Gap, quantified in B-02: the bandwidth ratio (1.7) disagrees with the lifetime ratio (3.4), and 3 dB of amplitude is 0.707.

**Claims affected.** B-01, B-02, D-04.

**What would close it.** Table of fit parameters and the noise floor of the FFT.

## Topic 4: Spatial and bias scans

**What the paper does.** Spot scans (−6 to +6 µm) with lifetime and peak current; bias scans (±1 V) with a two-component fit (Figs. 2, 3).

**What standard practice requires.** Plot every quantity claimed (lifetime vs bias), a metal-only control, arrival time vs position.

**Assessment.** Partly sound: the scans are informative, the bias dependence of amplitude and the linear slow component are clearly shown. Gap: lifetime vs bias is missing (caption/axis mismatch), Au-side signal not discussed, panels disagree by ≈25 pA (3c vs 3e) and ≈55 pA (3a vs 3f).

**Claims affected.** C-01 to C-05, D-01, D-02.

**What would close it.** The missing panel and a control with a bare metal gap.

## Topic 5: Pump-probe spectroscopy and its assignment

**What the paper does.** 400 nm pump, 680 nm probe at the A exciton, bi-exponential fit, three thicknesses; "τph-ph" assigned (Fig. 4a,c).

**What standard practice requires.** Define the extracted component; justify the assignment of the decay to phonon–phonon scattering against recombination, annihilation and heating; give fluence and power dependence [C-001 attributes ps lifetimes of MoS2 devices to recombination and Auger scattering].

**Assessment.** Gap: τph-ph is not derived from the plotted kinetics; the plotted kinetics fall with thickness while Fig. 4c rises (E-02); no fluence.

**Claims affected.** E-02, E-03, F-01.

**What would close it.** Fit table, definition of τph-ph, fluence dependence.

## Topic 6: Excitation density

**What the paper does.** 1 mW, 80 MHz, NA 0.5, 680 nm; no fluence stated.

**Assessment.** Calculation: pulse energy 12.5 pJ; Airy-disc spot radius 0.61λ/NA = 0.83 µm (area 2.2 µm²) gives 0.57 mJ/cm²; a spot between FWHM (0.7 µm) and twice that diameter gives roughly 0.2–2.4 mJ/cm²; at 1.82 eV (2.9e-19 J) that is 2e15 photons/cm² per pulse (range 0.7e15–8e15), with an absorbed part of 10–30% (assumption) i.e. 1e14–1e15 cm⁻² per pulse. This is a strongly interacting regime and heats the spot (average power 1 mW). Sensitivity: the spot size sets the result linearly with its area; absorbed fraction another factor 3. The regime is expected to change both lifetimes and thermal gradients; no power dependence is shown.

**Claims affected.** B-01, D-01, E-03.

**What would close it.** A power dependence of amplitude and lifetime.

## Topic 7: Replication and statistics

**What the paper does.** One device per curve; no counts; error bars only in Fig. 4c "from exponential fits".

**Assessment.** Gap: the unit of replication is unknown, so device-to-device scatter is not accounted for. P-16.

**Claims affected.** B-01, E-02, E-04.

**What would close it.** At least three devices per condition.

## Topic 8: Data availability

**What the paper does.** Data on request; no supplementary files; no code.

**Assessment.** Gap relative to C-AVAILABILITY; raw traces would let readers test B-01 and E-02.

**Claims affected.** all quantitative ones.

**What would close it.** A repository with the traces and fits.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis detail | departs | Topic 8; B-02 |
| P-2 | Uncertainties on quantities | departs | B-01; E-02 |
| P-3 | Instrument response | departs | Topic 1; A-01 |
| P-4 | Control absent in effect | departs | A-01; C-02 |
| P-5 | Alternatives tested | departs | C-02; D-01; E-03 |
| P-6 | Processing steps described | departs | Topic 3; B-01 |
| P-7 | Robustness to processing | departs | B-02 |
| P-8 | Evidence vs tier-3 claims | departs | D-01; E-03; F-01 |
| P-9 | Independent lines of evidence | departs | D-01; F-01 |
| P-10 | Conclusions match results | departs | D-04; F-01; F-02 |
| P-11 | Values beyond limits | not enough detail to tell | D-01; D-03 |
| P-12 | Same values everywhere | departs | B-01 (48.5 vs 44.6); C-05 |
| P-13 | Recomputable numbers | departs | B-02 |
| P-14 | Figures show what text says | departs | C-04; E-01; E-02 |
| P-15 | Separate panels are separate data | complies | Fig. 1b, 2b, 3 differ in noise and fine detail |
| P-16 | Sample size stated | departs | Topic 7 |
| P-17 | Effect sizes with uncertainty; choices disclosed | departs | C-04; E-02 |
| P-18 | Device vs circuit response | departs | A-01 |
| P-19 | Ohmic contact shown | departs | A-02; D-02 |
| P-20 | Pump-probe assignment | departs | E-02; E-03 |
| P-21 | 3-dB convention | departs | B-02 |

## Effect on verdicts

No verdict changed.
