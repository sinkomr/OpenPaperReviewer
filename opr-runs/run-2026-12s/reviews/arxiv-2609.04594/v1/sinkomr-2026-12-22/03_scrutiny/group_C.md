# Group C: Speed and energy

### C-01: An extrapolation over four decades in pulse width to an unbuilt cell, with resistance not given.

**Claim (verbatim).** "This result suggests an ultralow power of 0.85 (0.36) fJ/bit at 1 ns pulse width and an industrial-level current channel dimension of 50×100 nm2." (p. 2)

**Internal evidence.** E = I^2 R τ with I scaled by width (50 nm / 5 µm) gives 37 and 24 µA. Both energies imply R = 0.85 fJ/((37 µA)^2 x 1 ns) = 621 Ω (resistivity about 155 µΩ cm for a 50 nm x 5 nm x 100 nm channel), so the arithmetic is self-consistent, but R, resistivity and formula are not given. The data span 50 µs to 10 ms; 1 ns lies more than four decades below. These are also energies (fJ), not power.

**Literature.** Time-resolved SOT switching shows an intrinsic regime at short pulses where I_c rises as 1/τ, separate from the thermally assisted regime where a logarithmic law applies [C-004].

**Alternatives.** Above the thermal-law value, a 1/τ term would raise I_c, and the energy, at 1 ns.

**Standard practice.** No short-pulse measurement, no scaled device, no uncertainty (P-12).

**Strongest reading.** Under width scaling, the thermal law held to 1 ns and an assumed resistance, a threshold write would cost below 1 fJ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2, Fig. 1d; C-004
- **Would settle it:** Switching-probability measurements at nanosecond pulses on a scaled device.
- **Summary:** An extrapolation over four decades in pulse width to an unbuilt cell, with resistance not given.

### C-02: No sub-fJ operation was demonstrated; the gates' own inputs, scaled the same way, cost about 1 to 4 fJ or fall below threshold.

**Claim (verbatim).** "demonstrate an initialization-free, low-power, programmable spin-orbit torque logic device that is capable of the complete set of 16 Boolean logic operations within a single device with only three inputs and ultralow power of < 1 fJ/bit" (abstract)

**Internal evidence.** This block judges the energy figure. Nothing was measured below 50 µs or on a 50 x 100 nm cell. With the paper's scaling and R = 621 Ω: the -8 mA input becomes 80 µA and 4.0 fJ; +4 mA becomes 40 µA and 1.0 fJ; -2 mA becomes 20 µA (0.25 fJ), which is below the paper's own 1 ns downward threshold of 24 µA (2.4 mA scaled), so the gate would not switch. The logic encoding therefore does not operate at the condition used for the figure.

**Alternatives.** Re-optimized, smaller input currents at 1 ns could be chosen, since the thresholds (3.7 and 2.4) differ from the quasi-static ones.

**Standard practice.** A demonstration needs the logic run at the quoted pulse width (P-12).

**Strongest reading.** An extrapolated threshold write energy of roughly 0.4-0.9 fJ for a hypothetical scaled cell; not the energy of the demonstrated logic.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 2, Fig. 1d, Figs. 2-4
- **Would settle it:** Logic truth tables measured with 1 ns pulses on a scaled cell, with measured resistance.
- **Summary:** No sub-fJ operation was demonstrated; the gates' own inputs, scaled the same way, cost about 1 to 4 fJ or fall below threshold.

## Group C summary

- Verdicts: 0 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
