# Methods deep-dive

## Topic 1: Photoluminescence and magneto-optics

**What the paper does.** CW and pulsed non-resonant PL, 0-9 T in Faraday geometry; σ+ and σ- by reversing the field (Sec. II.B). Spectra of three samples every 0.5 T.

**What standard practice requires.** Stated excitation power, polarization optics and intensity matching between the two field directions; checks of power dependence [C-011 for Zeeman splitting taken from the luminescence line].

**Assessment.** Sound: a dense field series on three structures, and one fixed optical path for both polarizations. Gap: no excitation power or carrier density, no analyser description, no statement of how intensities were matched between runs, no sign calibration.

**Claims affected.** B-02, C-01, C-04, D-02.

**What would close it.** Power and temperature series; description of the polarization analysis.

## Topic 2: Time-resolved PL

**What the paper does.** 40 MHz pulsed excitation, photomultiplier and time tagger; energy slices every 1 nm; convolution with a measured response (Fig. 5c).

**What standard practice requires.** Response width stated and lifetimes near it extracted by convolution, with limits of resolution given [C-002].

**Assessment.** Sound: the response is shown and convolved. Gap: its width is not stated; from Fig. 5c it is roughly 0.4 ns with satellite bumps, comparable to τdir, τloss and τs (0.2-0.4 ns), so their small quoted uncertainties rest on an exact response shape.

**Claims affected.** B-04, D-03.

**What would close it.** State the response width; show the parameter sensitivity to the response used.

## Topic 3: Rate-equation model and fitting

**What the paper does.** Eqs. 1-13; global fit at 0 T, simultaneous two-branch fits under field, then steady-state fits (Secs. III.C, III.D).

**What standard practice requires.** Uncertainties of model-derived quantities evaluated and expressed with their components [C-013]; in this reviewer's judgement also a list of free and fixed parameters, the grid, residuals and correlations.

**Assessment.** Sound: the equations are explicit, the model is called effective, and the 0 T global fit uses the whole energy-time map. Gap: energy grid, upper edge E_N and bin width are not given, although feeding enters the top bin and γhop grows exponentially with energy; free parameters of the steady-state fits are not listed; the upper spin-flip rate depends on ΔZ, which differs between the two analyses.

**Claims affected.** B-04, D-02, D-03, D-04.

**What would close it.** Release of code and data; a table of fixed and free parameters per fit; grid convergence.

## Topic 4: Consistency of numbers

**What the paper does.** Quotes values in text, tables and figures.

**What standard practice requires.** One value per quantity.

**Assessment.** Gap: Zeeman splitting 2.6 meV (p. 5), 1.29 meV (Fig. 6), 0.69 meV (Fig. 8b); l0 22-38 nm against 22-29 nm; dot density 2×10^-7 against 2.6×10^7 cm^-2; Sample C maximum 936 against 934 meV; QD lifetime about 1 ns (p. 4) against 431 ps (p. 1), with no source named for the former. Cosmetic: the text's Fig. 2 panel letters (d peak+5, e and f peak and below) do not match the printed labels, where (e) is peak+5 and (d) is the peak; the Fig. 7 caption names the line styles in an order that does not match the legend (dash-dot is 0 T, solid σ+, dashed σ-). Recomputed and agreeing: γhop(Eg), the Fock-Darwin curve, the g values from Fig. 8b.

**Claims affected.** A-01, A-02, C-02, D-02, D-07, A-10.

**What would close it.** Corrected values and labels.

## Topic 5: Samples and replication

**What the paper does.** One sample of each of three structures, growth parameters in Sec. II.A and Table I.

**What standard practice requires.** The number of independent samples and measurement positions stated.

**Assessment.** Sound: the growth is described and referenced. Gap: structure dependence rests on one sample each, with thickness and composition changing together; positions per sample are not stated.

**Claims affected.** D-11.

**What would close it.** A thickness series at fixed composition, or several positions per wafer.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data and analysis available or a reason why not [C-014].

**Assessment.** Gap.

**Claims affected.** B-04, D-02, D-03, D-04.

**What would close it.** Deposit the spectra, energy-time maps, response function and fitting code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code | departs | Topic 6 |
| P-2 | uncertainties on headline quantities | departs | B-04, D-02; D-03 has fit errors only |
| P-3 | controls and nulls | departs | A-09, B-02, D-05 |
| P-4 | processing and fitting described | departs | Topic 3 |
| P-5 | conclusions match results | departs | D-04; E-01 within the stated scope |
| P-6 | internal consistency | departs | Topic 4 |
| P-7 | sample count and scatter | not enough detail to tell | Topic 5; data scatter looks normal for counting noise |
| P-8 | g against line splitting | departs | C-02, D-02 |
| P-9 | diamagnetism against free exciton | departs | D-08 |
| P-10 | response-limited lifetimes | not enough detail to tell | Topic 2 |

## Effect on verdicts

No verdict changed in Phase 5.
