# Phase 5: Methods deep-dive

## Topic 1: Site-resolved spectroscopy and site assignment

**What the paper does.** 32x32 maps over 3x3 nm2; Te and U sites by peak and valley detection, b-Te as minima between Te atoms; site averaging (Supp. Fig. 3).

**What standard practice requires.** Site assignment independent of the spectra, and a check that site contrast is not a set-point effect.

**Assessment.** Sound on assignment: it uses topography acquired with each map, and the Te1/Te2 ambiguity is stated. Gap: no set-point dependence or normalization procedure is given.

**Claims affected.** B-01, C-01.

**What would close it.** Set-point series; state the normalization.

## Topic 2: Gap-depth reduction

**What the paper does.** Mean of (coherence peak minus minimum) at both polarities (Fig. 2a); shaded bands in Figs. 2c, 3b.

**What standard practice requires.** Uncertainties and robustness to the definition [C-016].

**Assessment.** Gap. The bands are not defined; the depth mixes peak sharpening and zero-bias filling; no zero-bias conductance or peak-normalized version is given. The trends are large against the marker size.

**Claims affected.** C-03, C-04, C-07, C-08.

**What would close it.** Define the bands; plot zero-bias conductance normalized to a fixed bias per site.

## Topic 3: Field series, controls and reversibility

**What the paper does.** Same defect-free area at six fields; ±a polarity on line cuts; return to zero field and second tip on sample #2.

**What standard practice requires.** A control in which the proposed cause is absent.

**Assessment.** Sound: reversibility, polarity symmetry and a second tip make an instrumental accident unlikely. Gap: no control separates a Zeeman mass on surface states from orbital, magnetization or pair-breaking effects, and the second sample has Te sites only.

**Claims affected.** C-06, F-01, F-02.

**What would close it.** Field rotation at fixed magnitude on one area against a computed selection rule; U-site data on sample #2.

## Topic 4: Energy resolution

**What the paper does.** 300 mK, 40 μV lock-in modulation, W tips.

**What standard practice requires.** A stated total resolution compared with the energy scale claimed.

**Assessment.** Gap. 3.5 kT = 90 μeV; with modulation about 110-135 μeV (amplitude convention unstated). The level shift at 0.8 T is 46 μeV for g = 2. The model curves are not broadened. Superconducting tips have been used on this surface [C-015]; in the reviewer's judgement they would also give finer resolution here.

**Claims affected.** E-05, E-07, F-02.

**What would close it.** Broadened model curves; measurement with a superconducting tip or at lower temperature.

## Topic 5: Vortex and out-of-plane analysis

**What the paper does.** c*-averaged line cuts at ±0.8 T in a defect-rich strip; b* data in Supp. Fig. 8.

**What standard practice requires.** Fits of core profiles; separation of current-induced Doppler effects.

**Assessment.** Sound: both polarities and matched positions. Gap: ξ is read by eye; Te sites only; no orbital analysis.

**Claims affected.** D-01, D-02, D-04, D-05, D-08.

**What would close it.** Profile fits; U-site spectra; current-distribution analysis.

## Topic 6: Model calculation

**What the paper does.** Surface Green functions on the ref. 43 model [C-001] with a Zeeman term, B/Δ = 0, 0.1, 0.5.

**What standard practice requires.** The perturbation stated (operators, g values, orbitals), checked against symmetry, and compared with data on matched axes.

**Assessment.** Gap: the Zeeman term is not specified; the field-to-B/Δ conversion is not given; no broadening; no c* or b* calculation. The B3u panel opens a gap at Γ under a field that preserves the surface mirror, which a two-state model with the representations of [C-001] would not allow (reviewer's derivation, claim D-06).

**Claims affected.** E-04, E-05, E-06, E-07, D-06.

**What would close it.** Publish the Hamiltonian and parameters; add c* and b* fields.

## Topic 7: Replication, statistics and availability

**What the paper does.** Two samples; no counts of maps or regions; no data or code statement.

**What standard practice requires.** Counts of independent samples and accessible data [C-017].

**Assessment.** Gap.

**Claims affected.** C-06, C-01.

**What would close it.** A table of samples, tips, regions and field sequences; deposit spectra and model code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Code and model detail | departs | Topic 6 |
| P-3 | Uncertainties on depths | departs | Topic 2 |
| P-4 | Uncertainty in comparisons | departs | D-02, D-05, E-07 |
| P-5 | Calibration, resolution | not enough detail to tell | Topic 4 |
| P-6 | Control measurement | departs | Topic 3 |
| P-7 | Expectation-driven choices | not enough detail to tell | Topic 7 |
| P-8 | Alternatives measured | departs | F-02 |
| P-9 | Processing described | not enough detail to tell | Topic 1 |
| P-10 | Unprocessed spectra shown | not enough detail to tell | averaged spectra and line cuts only |
| P-11 | Other processing choices | departs | Topic 2 |
| P-12 | Strength of tier-3 evidence | departs | F-01 |
| P-13 | Independent methods | departs | one technique plus one model |
| P-14 | Conclusions matched to results | departs | F-03, F-05 |
| P-15 | Values against limits | complies | D-02: ξ near published values |
| P-16 | Same values everywhere | departs | A-03, A-04 |
| P-17 | Recomputable numbers | departs | C-03 (C-09 complies) |
| P-18 | Figures match text | departs | C-07, E-04, E-06 |
| P-19 | Separate data separate | complies | Figs. 1c and 3f zero-field cuts compared by eye; S2 says it replots Fig. 1e |
| P-20 | Sample counts | departs | Topic 7 |
| P-21 | Effect sizes with uncertainty | departs | Topic 2 |
| P-22 | Selection rules | not enough detail to tell | D-01, D-07 |
| P-23 | Scatter against noise | not enough detail to tell | Figs. 2c, 3b have one point per field |
| P-24 | Resolution against Zeeman scale | departs | Topic 4 |
| P-25 | Tip and set-point effects | departs | Topic 1 (second tip done) |
| P-26 | Orbital and magnetization effects | departs | Topic 5, F-02 |
| P-27 | Direction selection rule | departs | D-06 |
| P-28 | Broadened theory overlay | departs | E-05, E-07 |

## Effect on verdicts

No verdict changed.
