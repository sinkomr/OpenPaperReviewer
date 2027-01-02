# Phase 5: methods deep-dive

## Topic 1: helicity-resolved transient reflectance as a valley readout

**What the paper does.** Fits the pump-induced change of the AP resonance in each helicity and takes |Δf| ~ |f| (Methods 6).

**What standard practice requires.** A finite response proportional to carrier density in each valley, with saturation shown. A non-polarized state at ν = −2 responds in both helicities (ED Fig. 10 of the paper).

**Assessment.** Gap. The contrast and time resolution are good, and static data (ED Fig. 7) reproduce the window. But in the window both transient channels are dark, and saturation is suggested by ED Fig. 2g-l but not quantified, while Methods 4 states linear growth.

**Claims affected.** A-04, B-02, B-05, B-06.

**What would close it.** Amplitude-versus-fluence curves per state and helicity; fitted static oscillator strengths in the window.

## Topic 2: data processing

**What the paper does.** Removes zero-signal regions before fitting and plots Δf = 0 and ⟨Sz⟩ = 0 there (Methods 6).

**What standard practice requires.** Values that are not fitted are marked as such, with the criterion for removal.

**Assessment.** Gap. The removal is disclosed in Methods, but the plots (Figs. 2, 3, ED Fig. 4) look like measured zeros. ED Fig. 4 shows only processed traces.

**Claims affected.** B-02, B-06, B-07.

**What would close it.** Plot unfitted regions as upper limits on each Δf; give raw maps for ED Fig. 4.

## Topic 3: optical excitation and probe back-action

**What the paper does.** Argues against probe switching by a fluence comparison (Methods 7).

**What standard practice requires.** A probe-power series; [23] finds loops unaffected only at a few nW or less [C-006, C-007].

**Assessment.** Gap. The comparison mixes single-pulse and 10 s fluences, the threshold flux is about 100× too low, and the quoted probe power (200 nW) disagrees with the pulse energy and fluence (60-70 nW).

**Claims affected.** C-01, C-03.

**What would close it.** Loops at probe powers down to a few nW.

## Topic 4: magnetic field, history and replication

**What the paper does.** Sweeps in both directions; spot map on D1; one device per outlying twist angle.

**What standard practice requires.** Stated field calibration and remanence at mT level, number of loops, and zero-field-cooled data.

**Assessment.** Gap. Loops are reproduced on two devices and six spots, a strength. Remanence, sweep rate and loop selection are not stated, and the window does not always include zero field.

**Claims affected.** B-04, B-08, C-07.

**What would close it.** Loop statistics with a measured zero of field; more devices.

## Topic 5: filling and twist angle

**What the paper does.** Gate conversion from PL insulating states (Methods 3).

**Assessment.** Gap for D3 and D4 (extrapolated from 0 to −1 although gate efficiency changes beyond −1); D1 is anchored at ν = −2.

**Claims affected.** A-05, C-07.

**What would close it.** An uncertainty on ν and gate-voltage series of loops.

## Topic 6: calculations

**What the paper does.** Band-max ED (9-16 sites), 36-site product-state ED with scaled intervalley coupling λ, Hartree-Fock.

**What standard practice requires.** Finite-size and truncation checks, and a physical estimate of any tuning parameter [C-004].

**Assessment.** Sound as exploration, with finite-size limits stated. Gap in how it is summarized: sector energies are presented as FTI versus PVP; the product-state basis cannot describe intervalley coherence, which the Hartree-Fock result finds for λ about 0.5-0.95; no field-scale estimate is made.

**Claims affected.** D-02, D-03, D-05, E-02.

**What would close it.** Finite-size scaling of the NP ground state with band mixing; an estimate of λ.

## Topic 7: availability

**What the paper does.** Main-figure data deposited at figshare [65]; other data on request; no code statement.

**Assessment.** Partly sound. The deposit could not be checked here (no Crossref record; DataCite host blocked).

**Claims affected.** None.

**What would close it.** Deposit of the Extended Data, raw spectra and fitting code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | not enough detail to tell | Topic 7 |
| P-2 | Uncertainties and calibration | departs | A-01, B-04; Topic 4 |
| P-3 | Controls where effect absent | departs | C-07 |
| P-4 | Alternatives tested | departs | E-02 |
| P-5 | Processing and zeros visible | departs | Topic 2 |
| P-6 | Evidence fits tier-3 claim | departs | E-02, E-03 |
| P-7 | Internal consistency | departs | A-04, B-04, B-08 |
| P-8 | Replicates and selection | departs | Topic 4 |
| P-9 | Dark versus balanced signal | departs | B-02, B-05 |
| P-10 | Probe back-action | departs | Topic 3 |
| P-11 | Saturation shown | departs | A-04 |
| P-12 | ED robustness | complies | D-01 |
| P-13 | FTI at physical coupling | departs | D-02, D-05, E-02 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changed A-04, C-06 and E-02 (see 07_verification.md).
