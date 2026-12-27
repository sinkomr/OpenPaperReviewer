# Group F: Mechanism and simulation

Re-read before this group: Sec. 5 pp. 15-17, Eqs. (8)-(11), Fig. 6b-c (enlarged), Table 3 (S3); reference [46] Sec. III (Eqs. 3.11-3.12).

Derived quantities used below, from Table 3: g/2π = 73.3 MHz; Δ/2π = fq − fr = 8755 − 5773.5 = 2981.5 MHz; g²/Δ = 1.802 MHz; ζ/2π = −g⁴/Δ³ = −(1.802 MHz)²/2981.5 MHz = −1.09 kHz; transmon dispersive shift χ ≈ (g²/Δ)·α/(Δ + α) = 1.802 × (−130/2851.5) = −82 kHz; κ/2π = fr/QL = 90 kHz. Resonator thermal occupation nr = 1/(e^(hfr/kBT) − 1) with hfr/kB = 0.277 K: 3.13 at 1.0 K, 4.03 at 1.25 K. Measured dressed shift (Fig. 6b): Δf ≈ −0.99 × 10⁻⁵ × 5.7717 GHz ≈ −57 kHz at 1.0 K; ≈ −79 kHz at 1.25 K.

### F-01: Kramers-Kronig link between detuning and inverse Q

**Claim (verbatim).** "The correlated temperature dependences of the resonance detuning and inverse Q-factor are consistent with their interpretation as the dispersive and dissipative components of a common causal response connected by the Kramers-Kronig relations." (Sec. 5, p. 15)

**Internal evidence.** The evidence is that Δf/f0 and Δ(1/QL) share one temperature dependence (E-07, E-10). Their visual overlap in Fig. 6b depends on the independently chosen right-hand axis. No quantity tested by a Kramers-Kronig relation is computed.

**Literature.** None cited for the step.

**Alternatives.** Kramers-Kronig relations connect the real and imaginary parts of a response function across frequency at a fixed temperature; they do not require, and are not tested by, two fitted parameters having the same temperature dependence. Any single thermally activated cause (for example the thermal population of the qubit, which both pulls the resonator and broadens it) produces correlated shifts in both, causal or not in the KK sense.

**Standard practice.** To invoke KK, one would compare the measured frequency dependence of the complex response with its KK transform, or show that the ratio of the two changes matches a model of a single susceptibility.

**Strongest reading.** Both quantities share a thermally activated dependence, pointing to a common cause; KK relations are not shown to be involved.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 5 p. 15, Fig. 6b
- **Would settle it:** a model of the coupled susceptibility that predicts the measured ratio Δ(1/QL)/(Δf/f0) as a function of temperature.

### F-02: Detuning proportional to thermal resonator occupancy via the third-order term

**Claim (verbatim).** "As a result, to leading nonlinear order, the measured resonator transition frequency detuning is proportional to the occupancy n. For a resonator dominated by thermal occupancy, the temperature-dependent contribution to the frequency shift is therefore proportional to ⟨n⟩ ∼ nB (ω, T )" (Sec. 5, p. 15)

**Internal evidence.** Eq. (9) gives ωr,σz(n) = ωr + ζ + σz[χ + ζ(2n+1)], so the n-dependent part is 2σzζn. With the paper's own parameters |2ζ| = 2.18 kHz per photon, so thermal photons at 1.0 K (nr = 3.13) shift the resonator by ≈6.8 kHz, and at 1.25 K (nr = 4.03) by ≈8.8 kHz: about 12% and 11% of the measured ≈57 and ≈79 kHz. The sign is also wrong. The qubit sits above the resonator, the dressed line lies below the bare one (B-01), so the ground state corresponds to σz = −1 in Eq. (9); with ζ < 0 the term −ζ(2n+1) is positive, raising the frequency as n grows (the familiar approach to the bare frequency with photon number, the start of punchout). Fig. 6b shows the dressed frequency falling. Finally, the fit prefers ffit = 9.3 GHz, near fq, not the fr that nB(ωr) would give (E-07, E-09). The paper's own QuTiP check (Sec. 5, p. 17, modification 2) reports that the model without the third-order term still gives the temperature dependence.

**Literature.** [46] Eq. (3.11) is reproduced correctly, with ζ = −g⁴/Δ³, for a two-level qubit [C-004]. A transmon is not a two-level system: its dispersive shift involves the anharmonicity (here χ ≈ −82 kHz, not g²/Δ = 1.8 MHz), so Eqs. (8)-(9) are applied outside the system they were derived for (P-35).

**Alternatives.** Thermal excitation of the transmon. With the |1⟩ state, the resonator moves from ωr − g²/Δ to about ωr + g²/Δ − 2g²/(Δ + α), i.e. down by ≈2|χ| ≈ 160-170 kHz, the observed sign and order of magnitude; its population follows the qubit frequency, as ffit does. This mechanism is in the QuTiP model through the transmon collapse operators, so the simulation (F-03) may well be right for a different reason than Eq. (9).

**Standard practice.** An analytic mechanism is normally checked for size and sign against the measured effect with the device parameters (P-4, P-34).

**Strongest reading.** Eq. (9) is a correct expansion for a two-level qubit; for this device the resulting resonator-photon term is about an order of magnitude too small and of the opposite sign to the measured shift.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (9), Table 3, Fig. 6b, Sec. 5 p. 17; C-004
- **Would settle it:** a QuTiP run with the transmon collapse operators fixed at zero temperature and only the resonator thermal, compared in sign and size with Fig. 6b.

### F-03: Simulation reproduces the Bose-Einstein dependence, ffit = 9.97 GHz

**Check.** Fig. 6c shows simulated points following a Bose-Einstein curve to ≈1.3 K, with the stated ffit and R². Table 3 gives the inputs, which match Qubit 3 (fr, fq, EC = |α|, γ1 ↔ T1 = 1/(2π × 80 kHz) = 2.0 µs). The magnitude also matches roughly: simulated Δf/f0 ≈ −1.33 × 10⁻⁵ at ≈1.07 K against ≈ −0.99 × 10⁻⁵ measured at 1.0 K. The code is not available (P-2), so the simulation cannot be rerun; the reported outputs are internally consistent. The drive amplitude (0.01 photons) differs from the stated experimental occupancy (E-02), which matters little if both are far below the critical photon number (Δ/2g)² = (2981.5/146.6)² ≈ 414.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-04: Simulation replicates the correspondence of detuning and inverse Q

**Claim (verbatim).** "The simulation also replicates the close correspondence between the detuning and the change in inverse Q-factor." (Sec. 5, p. 16)

**Internal evidence.** In both Fig. 6b and 6c the blue and red series overlap, but on independently scaled axes. Reading the axes: in the data, at ≈1.25 K, Δ(1/QL)/(Δf/f0) ≈ 2.95/1.37 ≈ 2.2; in the simulation, at ≈1.3 K, ≈7.6/1.73 ≈ 4.4. So the simulation predicts about twice as much added loss per unit of frequency shift as was measured. The shapes match; the ratio does not, and the overlap on the plots hides this.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Plot simulation and data on common axes, or state the ratio (P-5).

**Strongest reading.** Detuning and inverse-Q change share one temperature dependence in both data and simulation; their ratio differs by a factor of about two.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b, Fig. 6c
- **Would settle it:** data and simulation for both quantities on common axes.

### F-05: Bose-Einstein-like dependences consistent with a driven open-system circuit-QED model

**Claim (verbatim).** "The dressed-resonance frequency shift and inverse quality-factor change exhibit Bose-Einstein-like temperature dependences, consistent with a driven open-system circuit-QED model." (Abstract)

**Internal evidence.** E-07, E-10 (Bose-Einstein-like dependence over 50 mK to ≈1.25 K) and F-03 (simulation with the device's parameters gives the same form, ffit about 7% above the measured value, and a frequency shift of the same size). The loss amplitude is overestimated by about a factor of two (F-04), and the analytic explanation offered alongside is not right for this device (F-02), but neither affects "consistent with" for the simulation.

**Literature.** The Hamiltonian (Eq. 11) and the thermal collapse operators are standard forms of circuit QED and open-system theory; the verdict does not depend on any outside source.

**Alternatives.** A Bose-Einstein-like form is generic for thermal activation (E-08). The simulation is a stronger test because its parameters are fixed by the device.

**Standard practice.** A comparison on common axes and an extension to 2 K would make the consistency quantitative (P-12).

**Strongest reading.** As written, for 50 mK to ≈1.25 K, with consistency in form and in the size of the frequency shift.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b-c, Table 3

### F-06: Both model modifications still give temperature-dependent detuning and loss

**Claim (verbatim).** "In both cases, the model still produces changes in both resonance detuning and inverse Q-factor with temperature." (Sec. 5, p. 17)

**Internal evidence.** No figure, numbers or supplementary section shows the two modified runs.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Show the modified runs, at least as curves on Fig. 6c (P-15).

**Strongest reading.** Asserted only. If shown, modification (1) and (2) would also bear on F-02.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 5 p. 17
- **Would settle it:** the simulated Δf/f0 and Δ(1/QL) for both modifications.

### F-07: Truncation convergence within 5%

**Check.** S3 states Nq = 8, Nr = 12 retain over 95% of the thermal populations at 1 K and agree within 5% with Nq = 9, Nr = 13. Check: the resonator thermal distribution with nr = 3.13 at 1 K retains 1 − (n/(n+1))^12 = 1 − 0.758^12 ≈ 0.964 of its weight in 12 Fock states, consistent with "over 95%". Note that at 2 K (nr = 6.7) the same truncation would retain only ≈0.81, so this convergence statement covers the simulated range (to ≈1.3 K), not 2 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group F summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-03 (F-05)
- Registry changes made in this phase: none
