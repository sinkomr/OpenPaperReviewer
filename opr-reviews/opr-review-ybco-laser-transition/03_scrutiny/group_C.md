# Group C: Wavelength dependence (300 nm)

Re-read: p. 5–6, Fig. 2(b–d) (zoomed at 300 dpi); p. 10.

### C-01: Ramp-rate control eliminates thermometry error

**Claim (verbatim).** "Control experiments with different ramping rates can eliminate the issue of inaccurate thermocouple temperature measurements (Fig. S5)." (p. 6)

**Internal evidence.** Fig. S5 is not available. Its title (p. 11) says it is a control "under 532 nm laser illumination at a power density of 172.9 mW·cm-2", i.e. one power only. Neither the thermometer's position relative to the film nor how the film is mounted is described (Fig. S1 not available).

**Literature.** Not needed for the logic.

**Alternatives.** Changing the sweep rate tests for thermal lag between thermometer and sample during a sweep. It cannot detect a steady-state offset: if the absorbed laser power keeps the film warmer than the thermometer by ΔT at fixed power, the offset is the same at every sweep rate and every R–T curve is shifted by ΔT. At 155.9 mW cm-2 the incident power on the 5.9 mm-radius spot is about 171 mW (Section 2 of `07_verification.md`), deposited on a sample at 70–90 K; the paper gives no estimate of the resulting rise.

**Standard practice.** The sample-to-thermometer path described and the temperature difference bounded from dissipated power and thermal resistance, or a thermometer on the sample (P-13, P-29; T-CRYOGENICS-THERMOMETRY 2). This is needed, not optional, because every illuminated Tc depends on it.

**Strongest reading.** If Fig. S5 shows rate-independent curves at 172.9 mW cm-2, sweep lag is excluded at that power; a steady-state heating offset is not addressed.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3 (spot size), p. 6, p. 11 (Fig. S5 title, power dependence)
- **Would settle it:** A thermometer on the film or the sample face of the substrate (or a Tc-shift calibration with an equivalent heater power in the dark), at each laser power used.

### C-02: Tc maximum at 800 nm

**Claim (verbatim).** "with increasing incident laser wavelength, the superconducting Tc first increases, reaches a maximum at λ=800 nm, and then decreases." (p. 6)

**Internal evidence.** Read from Fig. 2(d): Tc onset ≈ 87.05 K (dark), 86.7 (400), 86.7 (500), 86.85 (600), 86.85 (700), 86.95 (800), 86.8 K (900 nm); Tc zero ranges over 84.85–85.15 K under light. The whole wavelength effect is 0.25–0.35 K, and the 800 nm "maximum" exceeds its neighbours by 0.05–0.15 K. There are no error bars and one curve per wavelength. The power used is not stated (Q-7). The dark onset of "the 300 nm film" differs by about 1 K between Fig. 1(g), Fig. 2(d) and Fig. 2(g), and Rn differs by more than a factor of two between Fig. 2(c) and Fig. 2(f) (Q-3, Q-4), so the run-to-run spread is not small compared with 0.1 K.

**Literature.** None cited for the trend.

**Alternatives.** (1) Small heating that differs between wavelengths because absorptance or delivered power differs (no absorbed power given; P-28). (2) Drift or noise at the 0.1 K level. Nothing in the paper excludes either.

**Standard practice.** Repeated sweeps or both sweep directions with an uncertainty on Tc, and the absorbed power or photon flux held constant (P-3, P-16, P-28).

**Strongest reading.** In one sweep per wavelength at an unstated constant incident power, illumination lowered all three Tc values by 0.1–0.4 K relative to the dark, most at 400–500 nm. A maximum at 800 nm is not resolved.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b,d), Fig. 1(g), Fig. 2(g)
- **Would settle it:** Repeated wavelength sweeps at equal absorbed power with error bars on Tc.

### C-03: Tc trend opposite to Rn

**Check.** Fig. 2(c) has Rn highest at 400–500 nm (≈0.6145 Ω) and lowest at 800 nm (≈0.610 Ω); Fig. 2(d) has Tc lowest at 400–500 nm and highest at 800 nm. The inverse relation is visible. (It is also what a sample-temperature offset would produce; see C-04 and F-06.)

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-04: Shorter wavelength breaks pairs more effectively

**Claim (verbatim).** "A shorter laser wavelength corresponds to higher photon energy, which more effectively breaks Cooper pairs, thereby expectedly suppressing the superconducting Tc." (p. 6)

**Internal evidence.** Rests on C-02, i.e. on 0.1–0.3 K differences without uncertainty. At constant incident power, a 400 nm beam carries 2.25 times fewer photons than a 900 nm beam; every visible photon (1.4–3.1 eV) exceeds the gap by a large factor, so the paper needs to explain why energy per photon rather than absorbed power sets pair breaking. Absorbed power vs wavelength is not given.

**Literature.** Ref. [14], cited on p. 11 for vacancy formation "in the visible laser range", concerns keV electron irradiation [C-006].

**Alternatives.** The co-variation of Rn and Tc (C-03) is the signature of a small temperature offset that varies with absorbed power: a warmer film shows a higher resistance at the nominal 90 K and a lower apparent Tc. Nothing in the paper excludes this.

**Standard practice.** Equal absorbed power or equal photon flux across wavelengths; a heating estimate (P-28, P-29, P-5).

**Strongest reading.** Illumination at 400–500 nm lowered the apparent Tc slightly more than at 600–900 nm in this sweep; the cause is not identified.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 2(c,d), p. 6; C-006
- **Would settle it:** Tc and Rn vs wavelength at equal absorbed power, compared with the shift produced by an equivalent heater power in the dark.

### C-05: 900 nm anomaly from oxygen-vacancy level

**Claim (verbatim).** "A preliminary conjecture for this anomaly is that the photon energy of the 900 nm laser (1.38 eV) likely matches the energy level of oxygen vacancy defects in YBCO films7, triggering the selective excitation of defect-associated carriers." (p. 10)

**Internal evidence.** The "anomaly" is one point (900 nm) about 0.15 K below the 800 nm point, without uncertainty (C-02). The same paragraph says the feature "points to phonon-resonant effects", but 1.38 eV is far above lattice phonon energies in YBCO (the O(4) Raman line is near 500 cm-1, about 62 meV [C-003]). The paper labels this a conjecture.

**Literature.** Ref. [7] reports vacancy formation energetics from DFT and STEM [C-001]; a formation energy is the energy cost of creating a vacancy, not an optical transition that a photon of equal energy excites. The abstract does not give an optical level.

**Alternatives.** Noise or drift at the 0.1 K level; wavelength-dependent absorptance.

**Standard practice.** A feature resolved beyond the uncertainty, checked at neighbouring wavelengths (e.g. 850, 950 nm) (P-3).

**Strongest reading.** The 900 nm point lies slightly below the 800 nm point in one sweep.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 2(d), p. 10; C-001; C-003
- **Would settle it:** Repeated Tc measurements at closely spaced wavelengths around 900 nm with uncertainties, at equal absorbed power.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (F-06), C-02 (C-04, C-05)
- Registry changes made in this phase: none
