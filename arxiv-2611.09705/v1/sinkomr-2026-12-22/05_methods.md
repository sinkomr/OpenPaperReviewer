# Phase 5: Methods deep-dive

## Topic 1: Cavity transmission and finesse

**What the paper does.** Angle-resolved transmission of both bands, with k = 0 and NA-integrated cuts (Fig. 1c,d).

**What standard practice requires.** Fit function, linewidths and mode spacing, mutually consistent.

**Assessment.** Gap. Using NA-integrated finesse for a filled-aperture experiment is a sound choice. Fits are not shown and the 2.18 eV values are inconsistent with the mode spacing.

**Claims affected.** A-02, A-03, D-05.

**What would close it.** A table of linewidths, mode spacings and fits.

## Topic 2: SHG spectroscopy and fitting

**What the paper does.** Narrow pulsed source, stabilised power, one Lorentzian per state without background, power series (p. 3, p. 6).

**What standard practice requires.** Stated fit model, residuals, check of interference between resonances, power normalisation [C-001].

**Assessment.** Sound for the power law and state identification at low and middle n. Gap at the weakest states: no background term, no residuals, no fit table.

**Claims affected.** B-02, B-03, B-04, E-02.

**What would close it.** Fit table with uncertainties and residuals.

## Topic 3: Definition of the enhancement factor

**What the paper does.** Two ratios between pump detunings (p. 4–5), compared with Eq. (1) [C-006].

**What standard practice requires.** Enhancement measured against a matched reference without the resonance, or a model of the same ratio that is measured.

**Assessment.** Gap. The measured ratios are not the modelled quantity, the two methods depend differently on the pump lineshape (method 1: about 56 in the Airy estimate, more from Fig. 1d; method 2: strongly lineshape-dependent), and the off-resonance data are not shown. Airy estimate: with ρ = 0.465, the resonant/anti-resonant pump intensity squared is ((1+ρ)/(1−ρ))⁴ = 56, against 1/(1−ρ)⁴ = 12.2 relative to a single pass.

**Claims affected.** D-01, D-02, D-03, D-06.

**What would close it.** Absolute reference on the same crystal; SH-detuning scan.

## Topic 4: Phase matching and design

**What the paper does.** States a 20 µm coherence length and a π phase offset in the DBR (p. 1).

**What standard practice requires.** Refractive indices and the round-trip SH phase, including its variation along the wedge.

**Assessment.** Gap: no numbers, and Θ is never measured.

**Claims affected.** A-07, D-06.

**What would close it.** Transfer-matrix or analytic phase calculation with indices.

## Topic 5: Strain and temperature

**What the paper does.** Attributes a 1 meV blue shift to strain and a 50 µeV red shift to heating (p. 4, p. 7).

**What standard practice requires.** Calibrations with sources.

**Assessment.** The strain attribution is reasonable [C-004]; the 3 GPa estimate is too large [C-005]; the heating data are not shown.

**Claims affected.** A-08, A-09, B-06.

**What would close it.** Expansion values used and shift-versus-power data.

## Topic 6: Data availability

**What the paper does.** Gives a data DOI.

**What standard practice requires.** A resolving archive.

**Assessment.** Gap: HTTP 404 on 2026-12-22.

**Claims affected.** E-04.

**What would close it.** Release of the deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | E-04; Topic 6 |
| P-2 | Analysis repeatable | not enough detail to tell | Topics 1, 2 |
| P-3 | Uncertainties stated | complies | D-02 |
| P-4 | Uncertainties propagated, assumptions | departs | D-02, D-05 |
| P-5 | Calibration described | not enough detail to tell | Topic 2 |
| P-6 | Matched reference | departs | D-02; Topic 3 |
| P-7 | Selection guarded | not enough detail to tell | D-03 |
| P-8 | Alternatives tested | departs | D-01, C-05 |
| P-9 | Processing and raw data | not enough detail to tell | Topic 2 |
| P-10 | Robust to fit choices | not enough detail to tell | Topic 2 |
| P-11 | Independent evidence | departs | D-01 |
| P-12 | Conclusions match results | departs | E-03 |
| P-13 | Values beyond limits | departs | A-07, A-08 |
| P-14 | Same values everywhere | departs | A-02 |
| P-15 | Numbers recomputable | departs | D-04, D-05 |
| P-16 | Figures match text | departs | A-05, C-03 |
| P-17 | Distinct panels distinct data | complies | Figs. 2a, 3a,b differ in envelope and noise |
| P-18 | Sample/state numbers | departs | D-02 |
| P-19 | Effect sizes with uncertainties | complies | D-02, D-05 |
| P-20 | Analysis choices disclosed | departs | D-02, D-03 |
| P-21 | Scatter consistent with errors | not enough detail to tell | C-01 |
| P-22 | Q, finesse, spacing consistent | departs | A-02 |
| P-23 | Enhancement versus matched reference | departs | D-01, D-02 |
| P-24 | Phase matching quantified | departs | A-07 |
| P-25 | Power scaling checked | complies | B-05 |
| P-26 | State assignment at high n | not enough detail to tell | B-02, E-02 |

## Effect on verdicts

No verdict changed.
