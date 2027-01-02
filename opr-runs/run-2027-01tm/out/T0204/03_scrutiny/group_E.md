## Group E: Exclusion of artefacts

### E-01: Artificial effects excluded

**Claim (verbatim).** "We have excluded the impact of these artificial effects on the measurement of the higher odd-order NLHE" (p. 7; the effects named are capacitive coupling, contact junctions and Joule heating)

**Internal evidence.** Supplementary Note 3. Sound: the harmonics do not change from 17 to 137 Hz (capacitive coupling), and a series 2 kΩ resistor shows none (source and lock-in). DC two-probe I–V curves look linear (Supplementary Fig. 14), which excludes strong rectifying contacts, though a 1% nonlinearity would not be visible there.

The heating arguments do not exclude heating. (i) "No specific periodicity": a heating-induced change of an anisotropic resistance has the anisotropy's periodicity. (ii) No sign change across neutrality: this addresses thermoelectric voltages, not a change of resistance with temperature. (iii) Independence of the data sampling interval (1–20 s): the temperature oscillation follows the 46 Hz power oscillation and has settled long before one sampling interval, so no dependence is expected either way. (iv) Linear DC I–V and ohmic contacts: too coarse.

**Literature.** Li et al. state that they excluded heating in their third-harmonic study, citing another work; the method is not described in the text read [C-002].

**Alternatives.** Estimate: with R(t) = R0[1 + αΔT(t)] and ΔT(t) = ΔT̄(1 − cos 2ωt), V3ω/V1ω = |α|ΔT̄/2. The ratio 18.5 µV/2.0 mV needs |α|ΔT̄ ≈ 0.019, or ΔT̄ ≈ 0.9–1.6 K for |α| = 0.012–0.02 K⁻¹ read from Fig. 1c. The sample dissipates about 62 nW at 5 µA. Whether that raises the lattice or electron temperature by about 1 K cannot be told from the paper. The estimate assumes the transverse voltage has the temperature coefficient of Rxx. Fig. 1f, read coarsely at fixed gate between 2 and 6 K, gives a similar range (about 0.01–0.025 K⁻¹). Weak heating with constant α would give V3ω ∝ I³, which the traces do not follow (B-02); heating fits them only if ΔT or α changes appreciably over the sweep. An author could argue this against heating, but it has not been tested.

**Standard practice.** R(I) at d.c. against R(T), longitudinal third harmonic against the same model, or a thermometer (P-20).

**Strongest reading.** Source, lock-in and capacitive artefacts are excluded.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Supplementary Note 3, Supplementary Figs. 6, 13–15; Fig. 1c
- **Would settle it:** V3ω_xx at each angle and differential resistance against d.c. current, compared with Rxx(T).
- **Summary:** Instrumental and capacitive origins excluded; heating is not.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
