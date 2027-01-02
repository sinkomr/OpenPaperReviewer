# 03 Scrutiny, group D

### D-01: measurements validate the quantum-metric footprint

**Claim (verbatim).** "We experimentally validate this quantum metric footprint by measuring nonlinear transport in thin films of elemental bismuth" (Abstract)

**Internal evidence.** The evidence is one device, one substrate, one frequency. No thermal estimate, frequency sweep or substrate comparison is given; in- and out-of-phase parts were recorded (p. 8) but are not reported. The Peltier stage fixes the substrate temperature, not the local oscillation.

**Literature.** A current I₀ sin ωt heats a resistor at 2ω; with dR/dT ≠ 0 this gives V3ω = ½ β V1ω ΔT2ω, with β the temperature coefficient [C-004]. Theory for superconducting films on insulating substrates finds it dominates intrinsic nonlinearity over most temperatures [C-005]. The estimate of negligible heating in ref [15] is for Si at 787 Hz [C-001] and does not transfer.

**Alternatives (calculation).** From Fig. 3(c): β = ΔR/(R ΔT) ≈ −2.8×10⁻³ K⁻¹. Measured V3ω/V1ω = 2.5×10⁻⁴ at 74 µA needs ΔT2ω ≈ 0.18 K. Power: I²R = 6-12 µW (peak or rms current, unstated). So a thermal impedance of only 1.6-3×10⁴ K/W at 75 Hz suffices. For a line source on a substrate, |Z| = |½ln(D/b²) − ½ln 2ω + 0.92 − iπ/4|/(πlκ) [C-004], with l ≈ 34 µm and b ≈ 0.95 µm (read from Fig. 3a), and assumed Kapton values κ = 0.12-0.4 W/mK, ρc = 1.55×10⁶ J/m³K (reviewer's assumption, not checked): Z ≈ 1-3×10⁵ K/W and predicted V3ω ≈ 130-740 µV, against 40 µV measured. A finite-strip calculation, with varnish taken as a second half-space of the same κ, gives 60-680 µV. Film conduction (healing length about 4 µm) and leads lower it somewhat more. Even the smallest value exceeds the signal; κ near 2 W/mK, far above the assumed range, would be needed to bring the largest line-source value down to it. Its sign matches positive σ3, since β < 0.

The temperature dependence also follows: V3/V1³ ∝ Z β/R, and β/R ∝ dσ/dT, constant because σ(T) is linear (Fig. 2e). From Fig. 3, R(3)/R(1)³ = 1.02-1.04 (arbitrary units) over 283-333 K, constant to about ±1.5%.

**Standard practice.** Frequency dependence, out-of-phase component, high-conductivity substrate, width dependence (P-4, P-5, P-11). The paper already has films on Si/SiO2.

**Strongest reading.** A longitudinal, roughly cubic 3ω voltage is measured whose origin is not identified; self-heating is a sufficient candidate.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3, Fig. 2(e), p. 7-8; C-004; C-005
- **Would settle it:** Same Hall bar on Si/SiO2 or sapphire, plus a frequency sweep with in- and out-of-phase parts: a thermal signal drops strongly, depends logarithmically on frequency and has a small out-of-phase part (phase of order 5-15°).
- **Summary:** Resistive self-heating of a narrow Bi strip on polyimide is estimated to give a 3ω voltage exceeding the one measured, and nothing excludes it.

### D-02: transport completely dominated by surface states

**Claim (verbatim).** "we conclude that the third-harmonic transport of our bismuth thin films is completely dominated by the contribution of the surface states." (p. 5)

**Internal evidence.** The stated reason is that σ_x;xxx rises with T "precisely as" n. It does not (D-03). n is a bulk density from the two-band fit (B-03), not a surface density. No thickness, capping or gating study of the 3ω signal is shown.

**Literature.** Ref [15] argued surface origin for THz third harmonic from thickness dependence [C-001]; that does not transfer to this low-frequency signal.

**Alternatives.** Self-heating (D-01) reproduces σ_x;xxx ∝ σ_xx; bulk Dirac terms are not bounded by data.

**Standard practice.** Thickness series of the 3ω signal (P-4, P-5).

**Strongest reading.** Surface contributions are not excluded.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: p. 5, Fig. 2(g), Fig. 3(f)
- **Would settle it:** 3ω versus thickness and top-surface treatment, after heating is removed.
- **Summary:** The argument from temperature dependence fails, and no measurement separates surface from bulk.

### D-03: σ3 follows the electron density precisely

**Claim (verbatim).** "the nonlinear conductance σx;xxx [Fig. 3(f)] increases with temperature precisely as the concentration of n-type carriers" (p. 5)

**Internal evidence.** Fig. 3(f): 8.07 (283 K) → 8.83×10⁻⁷ Am/V³ (323 K), +9.4±0.6%. Fig. 2(g), interpolated: n = 8.9 → 11.0×10¹⁹ cm⁻³, +23±2%. The conductivity of Fig. 2(e) over the same range rises about 10%.

**Literature.** None needed.

**Alternatives.** Both rise with T; a common sign is not proportionality. Fig. 2(g) may also be another film (B-03). p. 7 says a single-carrier density was also obtained for the polyimide film; it is not shown in the main text and could behave differently.

**Standard practice.** Plot one against the other (P-9).

**Strongest reading.** Both σ3 and n increase with temperature.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(f), Fig. 2(g)
- **Would settle it:** σ3 plotted against n of the same film.
- **Summary:** From 283 to 323 K σ3 rises 9% while n rises 23%; σ3 instead tracks the linear conductivity.

### D-04: model value close to the data and above bulk estimate

**Claim (verbatim).** "This value is remarkably close to our experimental data, and significantly larger than the values expected from the 3D bulk Dirac electrons of Bi" (p. 5)

**Internal evidence (calculation).** Fig. 3(g) assumes α_R = 0.5 eVÅ, m* = 0.01 me, τ = 12 fs, l_d = 5 nm. These give k0 = 2m*α_R/ħ² = 1.3×10⁷ m⁻¹, n0 = k0²/4π = 1.4×10⁹ cm⁻², and a Rashba energy m*α_R²/2ħ² = 0.16 meV, against k_BT = 26 meV at 300 K. The quoted 10⁻⁶ corresponds to n_c ≈ 0.2 n0 ≈ 3×10⁸ cm⁻², a value not measured or stated. The curve spans 0 to more than 9×10⁻⁶, so some density matches any nearby value. Finite temperature and m* = 0.01 me (against 0.1 me used on p. 4) are not discussed in the main text. The bulk estimate is in the missing supplement.

**Literature.** None checked for these parameters.

**Alternatives.** Agreement by choice of density.

**Standard practice.** Independent surface parameters and finite-temperature evaluation (P-8).

**Strongest reading.** Some Rashba parameter set gives the observed order of magnitude.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(g) caption, p. 5
- **Would settle it:** Measured surface density, α_R and m* with a 300 K calculation.
- **Summary:** The model uses assumed parameters and densities far from any measured quantity, and its value varies from zero to above 9×10⁻⁶ across the plot.

### D-05: mobility independence implies geometric origin

**Claim (verbatim).** "the fact that the conductance ratio σx;xxx /σx;x is independent of mobility [see the Supplemental Material] strongly points toward a purely geometric origin of the measured signal." (p. 5)

**Internal evidence.** The mobility plot is in the Supplemental Material. In the main data σ3/σ is nearly constant with T (D-01), while the fitted mobilities change by up to 35%.

**Literature.** Heating gives V3ω set by β and the thermal impedance [C-004].

**Alternatives.** Self-heating; any mechanism linear in τ, including extrinsic ones.

**Standard practice.** Scaling analysis must include thermal and disorder terms (P-5, P-11).

**Strongest reading.** The ratio varies little over the measured range.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-004
- **Would settle it:** The scaling data plus the thermal controls of D-01.
- **Summary:** Self-heating also predicts a ratio σ3/σ set by dσ/dT, not mobility; the data are in the missing supplement.

### D-06: Drude term four orders below, confirming geometry

**Claim (verbatim).** "This is unambigously confirmed by our theoretical estimates, which place the nonlinear Drude contribution of the Rashba surface states four orders of magnitude below the QMQ term" (p. 5)

**Internal evidence.** Fig. 3(g) plots 10⁴×NLD; at n_c/n0 = 0.2 the two model terms differ by more than 10⁴. It rests on the parameters of D-04.

**Literature.** None needed.

**Alternatives.** Heating (D-01) and disorder terms are absent from the model.

**Standard practice.** P-5.

**Strongest reading.** Within the assumed model the Drude term is small.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(g)
- **Would settle it:** As D-01 and D-04.
- **Summary:** A model comparison between two terms cannot confirm the origin of a measured signal, since other origins are not in the model.

### D-07: Rashba surface states expected on Bi

**Check.** Schindler et al. describe Bi as a higher-order topological insulator, trivial in the usual Z2 sense, with metallic surface states not protected by its symmetries [C-006]; ref [15] describes Rashba-split surface states [C-001]. The "higher-order" property itself is not what produces them. The publisher record carries two corrections.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-006; C-001
- **Summary:** Spin-orbit-split surface bands on Bi(111) are consistent with Bi being topologically trivial in Z2.

## Group D summary

- Verdicts: 1 Supported, 0 Partially Supported, 5 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03
- Registry changes made in this phase: none
