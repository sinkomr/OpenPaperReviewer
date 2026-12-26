# Group B: Simulated pressure and flow

### B-01: Fig. S7 is close to linear from 1 to 10 sccm

**Check.** Fig. S7 is close to linear from 1 to 10 sccm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S7
- **Summary:** Fig. S7 is close to linear from 1 to 10 sccm.

### B-02: Simulated sample pressure

**Claim (verbatim).** "At MFC flow rates of 3 and 10 sccm, the simulated pressure at the sample surfaces reaches ~5, and ~20 kPa, respectively." (Results, p. 10; Fig. 2a)

**Internal evidence.** Fig. 2a reads about 5.5 and 20 kPa. Independent estimate (calculation): for choked flow of N2 through the 90 µm square orifice, p0 = Q / (Cd A G sqrt(RT/M)), with Q = 1.81e-3 Pa m3/s (1 sccm at 293 K, sccm referred to 273 K), A = 8.1e-9 m2, G = 0.685, sqrt(RT/M) = 295 m/s. This gives p0 = 1.1 kPa at 1 sccm for Cd = 1 and 1.8 kPa for Cd = 0.6, so 3-6 kPa at 3 sccm and 11-18 kPa at 10 sccm.

**Literature.** No outside source is used.

**Alternatives.** Channel height, orifice size and discharge coefficient uncertainties change the value; the estimate omits channel resistance, which would raise it. It is therefore an order-of-magnitude lower bound: the simulated pressure in the channel beside the orifice at 1 sccm (about 5-6 kPa, Fig. 2b) is several times higher than it, and it cannot by itself choose between low and high sample pressures.

**Standard practice.** No mesh-convergence or uncertainty information is given; slip at Knudsen number near 0.1 is not discussed (optional at this level).

**Strongest reading.** The simulated sample pressure is in the low kPa per sccm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Summary:** Matches the figure; a choked-orifice estimate, a lower bound, gives the same order.

### B-03: P/P∞ stays at 0.76-0.87 × 10^5 from 3 to 10 sccm

**Check.** P/P∞ stays at 0.76-0.87 × 10^5 from 3 to 10 sccm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2a, S4, S7
- **Summary:** P/P∞ stays at 0.76-0.87 × 10^5 from 3 to 10 sccm.

### B-04: About 2 kPa over 0.022 Pa at 1 sccm is 9e4, nearly five orde

**Check.** 1.7-2 kPa (Figs. S7, 2b) over 0.022 Pa (Fig. S4) at 1 sccm is 7-9 × 10^4, nearly five orders, as a simulation result.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. S4
- **Summary:** 1.7-2 kPa over 0.022 Pa at 1 sccm is 7-9 × 10^4, nearly five orders, as a simulation result.

### B-05: Fig. 2b shows a gradual fall followed by a 50-70% dip under 

**Check.** Fig. 2b shows a gradual fall followed by a 50-70% dip under the orifice.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** Fig. 2b shows a gradual fall followed by a 50-70% dip under the orifice.

### B-06: Gas-equivalent membrane thickness

**Claim (verbatim).** "corresponds to an equivalent SixNy thickness of ~9 nm at the center." (Results, pp. 10-11; Fig. 2e)

**Internal evidence.** Calculation from the paper’s figures. Fig. 2d: n at the sample about 1.35-1.5e24 m^-3 (3 sccm). Upper bound, holding that density over the whole 300 µm column of Fig. 2c: N = 1.35-1.5e24 × 3e-4 = 4.1-4.5e20 m^-2; O2 mass 5.31e-26 kg gives 2.2-2.4e-5 kg/m2; divided by 3100 kg/m3 (SiN) gives 7-8 nm. With the measured fall-off of Fig. 2c (about 0.35 Pa m at 3 sccm, integrating the profile) N = 8.6e19 m^-2 and the equivalent is about 1.5-2 nm (gas cooling in the plume would raise it somewhat). Per unit mass, elastic scattering by O and by Si3N4 differ by roughly 10%, so the choice of equivalence does not close the gap.

**Literature.** No outside source is used.

**Alternatives.** A different, unstated equivalence convention or density normalisation (Eqs. 8-10) could produce 9 nm; the method is not given.

**Standard practice.** State the conversion.

**Strongest reading.** The gas adds far less scattering than the 50 nm window, so the conclusion drawn from it holds.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Fig. 2d, Fig. 2e
- **Would settle it:** State the conversion from nA to SiN thickness and tabulate nA in absolute units.
- **Summary:** The paper’s own density profile gives about 1.5-2 nm; even a uniform column at the sample density gives under 8 nm.

### B-07: Colour values suggest roughly 5-15 K under the orifice in an

**Claim (verbatim).** "the simulated temperature distribution (Figure S8) shows only a few kelvin changes at the sample surface" (Results, p. 11; Fig. S8)

**Internal evidence.** Reading the colour scale of Fig. S8b gives about 280 K at the channel sides and roughly 265-272 K at the bottom surface under the orifice (±5 K).

**Literature.** None.

**Alternatives.** Colour-map reading is coarse.

**Standard practice.** Give the number.

**Strongest reading.** The simulated gas cools by of order 10 K at the sample.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. S8
- **Would settle it:** Quote the simulated minimum temperature at the bottom surface.
- **Summary:** Colour values suggest roughly 5-15 K under the orifice in an unheated gas simulation.

### B-08: Temperature control under flow

**Claim (verbatim).** "indicating that the temperature at the sample can be well controlled by the microheater circuit." (Results, p. 11)

**Internal evidence.** The gas is modelled as adiabatic (p. 19) and no heater appears in the model. Fig. S9e shows the heater power at 200 °C rising from about 9 mW at 0.1 sccm to about 29 mW at 3 sccm, so gas cooling is a large load. Methods say chips were calibrated "at the desired flow rate or elevated pressure" with vendor software, with no procedure or accuracy.

**Literature.** None.

**Alternatives.** A resistance-calibrated closed loop can hold the heater temperature; the sample temperature across the window can still differ from calibration.

**Standard practice.** A temperature calibration under flow with stated uncertainty (P-2).

**Strongest reading.** Temperature may well be controlled; the figure offered does not show it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S8, Fig. S9e, Methods p. 19
- **Would settle it:** Calibrate sample temperature under flow (for example by a known phase transition or in situ thermometry) in both configurations.
- **Summary:** An adiabatic simulation without a heater does not test temperature control.

### B-09: Simulated pressure is higher and projected density lower nea

**Check.** Simulated pressure is higher and projected density lower near the edge; stated with a temperature proviso.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 2e
- **Summary:** Simulated pressure is higher and projected density lower near the edge; stated with a temperature proviso.

## Group B summary

- Verdicts: 6 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04
- Registry changes made in this phase: none
