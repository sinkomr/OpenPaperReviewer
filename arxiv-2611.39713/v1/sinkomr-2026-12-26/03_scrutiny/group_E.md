# Group E: Superconducting-junction model and outlook

### E-01: Junction becomes capacitance

**Claim (verbatim).** "single-electron tunneling is blocked and the junction turns from a resistance into a capacitance Cdyn = ℏ/(2RJ ∆)" (Sec. VI; Eq. A35)

**Internal evidence.** Eq. A4 gives |I| = V(Delta - sqrt(Delta^2 - w^2))/(RJ w), about Vw/(2 RJ Delta). My check: the Kramers-Kronig partner of the BCS I-V, sqrt(Delta^2 - V^2)/R inside the gap, gives a susceptance of magnitude w/(2 R Delta). The sign convention in the appendix looks inconsistent (with exp(-iwt) a capacitor current is -iwCV) but does not change the magnitude.

**Literature.** Standard photon-assisted tunneling theory (not opened here).

**Alternatives.** Andreev processes are higher order in transparency.

**Standard practice.** Valid for kT and eV_rf well below Delta (see E-05).

**Strongest reading.** As written within linear response.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. A4
- **Summary:** Independently recovered from the Kramers-Kronig response of an NIS junction.

### E-02: Kinetic inductance set by coherence length

**Claim (verbatim).** "a kinetic inductance Lk set by the phase stiffness of the condensate. Notably, Lk depends on ξ rather than on the tip radius; for a bulk sample, Lk ≈ ℏ/(2π2 σD ∆ξ)" (Sec. VI; Eqs A34, A40)

**Internal evidence.** Dirty-limit sheet kinetic inductance is hbar R/(pi Delta) [C-008]. Integrating the resistivity-equivalent over a hemisphere from radius xi gives hbar/(2 pi^2 sigma Delta xi).

**Literature.** [C-008].

**Alternatives.** The cutoff at xi is approximate, so the prefactor is order-unity accurate.

**Standard practice.** The 2D form (A33, A38) is larger than the same construction by about pi to 2 pi.

**Strongest reading.** As written, for the 3D bulk case.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. A40; C-008
- **Summary:** Matches the hemispherical spreading integral of the dirty-limit kinetic inductivity with an inner cutoff at xi.

### E-03: Series resistance from conversion

**Claim (verbatim).** "In series with the junction, the sample adds a resistance, because the injected quasiparticle current converts into supercurrent only within about a coherence length ξ of the tip" (Sec. VI; Eqs A27, A41, Table I)

**Internal evidence.** For rt much less than xi, the exact line of A27 gives R = 1/(2 pi sigma rt), its approximation is written as I pi sigma / rt, and A41 and Table I give 1/(2 pi^2 sigma rt). The hemispherical spreading resistance is 1/(2 pi sigma a).

**Literature.** Not checked against an outside source.

**Alternatives.** A voltage from charge-imbalance conversion at low frequency need not be dissipative in the way the circuit drawing suggests.

**Standard practice.** None.

**Strongest reading.** A conversion-region voltage in series with the junction of order rho/(2 pi rt) follows from the model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Eqs A27, A41, Table I
- **Would settle it:** Correct A27, A41 and Table I and state the real and imaginary parts at T = 0.
- **Summary:** The appendix gives inconsistent 3D prefactors and does not discuss subgap dissipation.

### E-04: Both terms sensitive close to tip

**Claim (verbatim).** "Both terms are most sensitive to the superfluid weight close to the tip." (Sec. VI; Appendix A4)

**Internal evidence.** A51 subtracts the dimensionless K1^2 from 1/r^2, and A52 subtracts a 1/r^2 squared-type term without xi^2. Restoring xi factors gives the Table II powers only for r << xi; at r >> xi the reactive weight falls as r^-2 (2D) and r^-4 (3D). The text before Table II also mixes ln and power laws.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** P-7.

**Strongest reading.** Both weights decrease with distance from the tip.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs A46-A52, Table II
- **Would settle it:** Restore the missing factors and state the range of validity of Table II.
- **Summary:** The qualitative statement holds for r much less than xi; the formulas are dimensionally incomplete.

### E-05: Same linear-response configuration as Fig. 4a

**Claim (verbatim).** "This is the same zero-bias, linear-response configuration as in Fig. 4a." (Sec. VI, p. 6)

**Internal evidence.** Fig. 4a: Pin = -30 dBm without the 30 dB attenuator, so up to 1 uW reaches the chip. Lumped estimate (mine): C = 0.516 pF, L = 220 nH, bias tee 100 pF and 120 nH, loss resistance set to give the -3 dB dip. |V_tip| is about 0.22 V peak per 1 uW incident (stable to about ±10 % over loss resistances of 4-15 ohm). Simple check: V = I/(w C), I = 2 V+/(50 + 9 ohm) = 0.34 mA, 1/(wC) = 700 ohm, V = 0.24 V. Even with 20 dB of unstated cable loss it is 22 mV, against Delta of order 1 meV and hbar w/e = 1.8 uV.

**Literature.** None needed.

**Alternatives.** The estimate fails only if more than about 45 dB were lost between VNA and chip, which the measured reflection depth and 40 dB return amplifier make implausible but which the paper does not state.

**Standard practice.** P-9.

**Strongest reading.** Fig. 4a is a zero-DC-bias configuration; on a linear normal junction it behaves linearly. It is not linear response for a gapped junction.

**Defence check.** "Configuration" could mean only zero bias with the DC line off, at a lower power. Fig. 3b goes to -55 dBm behind the attenuator, where the same estimate gives about 0.4 mV peak before cable loss, but the error bars there (about 0.5 dB) exceed the whole junction signal. The Fig. 4a setting itself is the highest-power one.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a caption, Sec. II, Fig. 2
- **Would settle it:** State the RF amplitude at the tip; to reach eV << Delta the power must drop by about 50 dB or more from this setting, with the matching noise analysis.
- **Summary:** At the Fig. 4a power the tip RF swing is of order 0.1 V, far above any superconducting gap.

### E-06: Superconducting response resolved on scale xi

**Claim (verbatim).** "Read out through the tunnel junction, the superconducting response would thus be resolved on the scale of ξ, nanometers to tens of nanometers, rather than on the 100 nm scale of the capacitive channel." (Sec. VI, p. 6)

**Internal evidence.** For RJ = 1 MOhm, Delta = 1 meV, f = 433 MHz: Cdyn = hbar/(2 RJ Delta) = 0.33 aF, |1/(w Cdyn)| = 1.1 GOhm. The geometric Cts (tens of aF, the capacitive channel) is in parallel and about a hundred times larger, so most current into the sample does not pass through the junction. Lk for sigma = 1e6 S/m, xi = 10 nm is 3 pH (w Lk = 9 mOhm). The change of input admittance from a series Zs is of order (wC)^2 Zs, with C = 30 aF about 7e-15 S per ohm, while 0.015 dB corresponds to roughly 1e-7 S of junction conductance (from the step data). The paper itself notes the sample terms are small compared with the junction impedance.

**Literature.** None needed.

**Alternatives.** Very resistive samples (kOhm to MOhm local impedance) would change the estimate; these are not superconducting.

**Standard practice.** P-6, P-9.

**Strongest reading.** The appendix gives the length scale of the sample terms in an idealized circuit; it does not show they can be read out.

**Defence check.** Sec. VI says the sample terms are small compared with the junction impedance at the setpoints used. The sentence assessed here still concludes that the response would be resolved. Lowering RJ to 10 kOhm raises Cdyn a hundredfold and leaves the series correction many orders below detection, because it is set by the parallel capacitances and terms in ohms or less.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, Eq. A35
- **Would settle it:** A signal-to-noise budget for Zs in series with Cts and Cdyn at the usable RF amplitude.
- **Summary:** The sample terms are many orders below detection, and the tip capacitance bypasses the junction over the 100 nm scale.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
