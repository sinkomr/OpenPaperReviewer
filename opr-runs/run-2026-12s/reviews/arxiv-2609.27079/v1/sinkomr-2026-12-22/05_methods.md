# Methods deep-dive

## Topic 1: trARPES acquisition and energy scale

**What the paper does.** 6.2 eV probe, 1.55 eV pump at 250 kHz, 20-120 µJ/cm2, resolution 200 fs, 50 meV, 0.2 deg (p. 11); 110 K and 300 K.

**What standard practice requires.** A stated energy reference and stability, pump-on heating and space charge considered, and a repeat or repetition-rate check when signal survives between pulses [C-010].

**Assessment.** Sound: time, fluence and two-temperature series; pump-off reference. Gap: E_F referencing, drift, space charge and average heating are not described, while conclusions rest on 4-20 meV differences.

**Claims affected.** B-05, D-02, E-03.

**What would close it.** E_F monitored on a metal reference across delays and temperatures.

## Topic 2: Peak fitting and dispersion extraction

**What the paper does.** One or two Lorentzians on a "linear" (p. 5) or "polynomial" (p. 14) background; a Mexican-hat function on a linear background; double exponentials (Figs. 2, 3, 6, 8). The number of peaks is given as two initially and one later (p. 5-6), two for Δt < 3.00 ps (p. 14), while Fig. 2 shows two up to 27 ps.

**What standard practice requires.** Stated functions, resolution and Fermi treatment, uncertainties, and robustness [C-010].

**Assessment.** Gap. At late delays two overlapping components sit at nearly one energy, so their separation is model-dependent. Functions, windows and uncertainties of positions are not given; Fig. 6 reconstructions show fit quality, not uniqueness.

**Claims affected.** C-01, C-02, D-01, D-02.

**What would close it.** Raw EDC stacks and fits with one and two peaks at all delays with covariances.

## Topic 3: Controls and alternatives

**What the paper does.** Pump-off spectrum, 300 K series, off-Γ cut, fluence series, valence-band SPV check.

**What standard practice requires.** A test whose outcome differs between condensate and carrier accumulation [C-014].

**Assessment.** The controls are real strengths, but none is discriminating. The 300 K control uses a different fit model, and its late-time drift is as large as the one read as a gap. No temperatures between 110 and 300 K, no undoped or other-composition sample.

**Claims affected.** C-04, D-02, D-03, F-01, F-02.

**What would close it.** Temperature series through 150 K and a threshold search in fluence.

## Topic 4: Sample description

**What the paper does.** Flux growth; Hall data against nominal d (Fig. 1a); d = 0.3.

**What standard practice requires.** One measured composition per crystal [C-003].

**Assessment.** Gap: two compositions given (A-03); composition analysis, crystal count and cleave count not stated.

**Claims affected.** A-02, A-03.

**What would close it.** EDX or equivalent on the measured crystals.

## Topic 5: Uncertainty and replication

**What the paper does.** Uncertainties on time constants only.

**What standard practice requires.** Uncertainties on each headline quantity.

**Assessment.** Gap: none on Δ, EB, Tc, 70% or 25 meV.

**Claims affected.** B-02, C-05, D-01, D-02, D-03.

**What would close it.** Peak-position errors from repeated scans and fits.

## Topic 6: Data availability

**What the paper does.** Data stated to be on Zenodo [50].

**Assessment.** Stated; not opened (host blocked in this run). No analysis code is mentioned.

**Claims affected.** none.

**What would close it.** Code and raw spectra in the deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | not enough detail to tell | Topic 6 |
| P-2 | Uncertainties on key numbers | departs | Topic 5 |
| P-3 | Energy reference and fit model | departs | Topics 1, 2 |
| P-4 | Control without signature | not enough detail to tell | Topic 3; C-04 |
| P-5 | Ordinary alternatives tested | departs | Topic 3; F-01 |
| P-6 | Fit choices and robustness | departs | Topic 2 |
| P-7 | Tier-3 evidence proportionate | departs | D-02, D-03, F-02 |
| P-8 | Independent lines of evidence | departs | F-01 |
| P-9 | Conclusions match results | departs | F-02, F-03, D-05 |
| P-10 | Internal consistency | departs | A-03, C-05; Topic 2 |
| P-11 | Sample and repeat numbers | departs | Topic 4 |
| P-12 | Scatter against uncertainty | not enough detail to tell | E-01; no error bars |
| P-13 | Expected exciton signature | departs | C-02, D-01 |
| P-14 | Gap shown directly, plausible size | departs | D-02 |
| P-15 | Thermal effects separated from coherence | departs | C-06 |
| P-16 | SPV bounded at needed precision | departs | B-05 |

## Effect on verdicts

No verdict changed.
