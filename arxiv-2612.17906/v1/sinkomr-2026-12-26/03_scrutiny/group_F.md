# Phase 3: Group F

### F-01: Freeze-out in the interlayer causes the degradation

**Claim (verbatim).** "causing the anomalous behavior" (Abstract (last words of the freeze-out sentence); Secs. 3.5, 3.6, 4)

**Internal evidence.** The chain is: oxidized TiN freezes out, so under negative top bias the layer depletes and takes about 1.9 V from the HZO. No measurement on the capacitor shows the layer's voltage drop, capacitance or depletion against temperature. An estimate with the paper's own numbers goes against a resistive freeze-out: taking 9×10¹⁰ Ω/sq over 20 nm gives ρ ≈ 2×10⁵ Ω·cm; through d = 2.4 nm and A = 3.9×10⁻⁴ cm² that is R = ρd/A ≈ 120 Ω, or 0.1 V at the 1 mA switching current, and a dielectric relaxation time ρε0ε of about 0.1 µs (ε = 5). Holding 1.86 V would need ρ ≈ 3×10⁶ Ω·cm. A depletion or contact barrier not captured by a lateral ρ could still do it, but that is not what the TLM measures. The 1.86 V is also read at −100 °C, where the paper's own ratio law gives only about 3×10³ times the room-temperature resistance, against 8.2×10⁹ at 98 K.

**Literature.** A rise of coercive bias on cooling is inferred, from field-dependent measurements, for epitaxial HZO with no TiN [C-014]; TiN/HZO/TiN with other processing works at 4 K [C-002].

**Alternatives.** Trapped charge and imprint frozen at low temperature, a polarity-dependent barrier at the TiN side, leakage or contact changes, or slower switching kinetics at a pinned interface. None is tested (P-8). The reversed-bias test is not shown (C-04).

**Standard practice.** Needs a control with the same stack and suppressed oxidation, C–V and frequency dependence against temperature, and a thickness series (P-13).

**Strongest reading.** Something on the TiN-bottom side produces a one-sided coercive shift on cooling (C-08); depletion of a frozen-out interlayer is a hypothesis.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Fig. 2c, Fig. 4, Sec. 3.5; C-002
- **Would settle it:** Pt/HZO/TiN with an oxidation barrier or in-situ TiN, plus C–V against temperature and frequency; if the shift persists without TiOxNy the mechanism is falsified.
- **Summary:** The mechanism is proposed, not tested, and the measured resistivity would not sustain the voltage drop.

### F-02: Interlayer thickness 2.4 nm

**Claim (verbatim).** "we obtain dTiOx Ny ≈ 2.4 nm which aligns well with previous reports" (Sec. 3.5, p. 14)

**Internal evidence.** Recomputed: C_int = (1 + 0.94/1.86)×0.48 = 0.72 nF; d = ε0εA/C_int = 0.478ε nm. The algebra is right. The inputs are not fixed: ε = 5 is taken from [54]–[56] (not confirmed here [C-015, C-016]); the temperature and bias at which C_tot was measured are not given; V_HZO is set to the −25 °C negative coercive value, which contains the built-in offset. Sweep (nm): ε = 5, 10, 30, 100 gives d = 2.4, 4.8, 14, 48. With V_HZO taken as the half-width 2.0 V, d = 0.35ε. With the −175 °C shift (3.0 V), d = 0.55ε. If C_tot were the HZO capacitance alone (interlayer conducting when measured), d = 1.4ε.

**Literature.** The abstracts of [54]–[55] mention a low-k interfacial layer and electrode effects but give no permittivity for TiOxNy [C-015, C-016].

**Alternatives.** Any series element or charge-trapping shift would give a number of the same order.

**Standard practice.** Independent thickness (TEM) and permittivity (P-4).

**Strongest reading.** The estimate shows that a few-nanometre series dielectric could hold the voltage if ε is small; it does not measure a thickness.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.5; C-015
- **Would settle it:** TEM thickness of the interlayer and C_tot against temperature.
- **Summary:** The thickness follows from an assumed permittivity and unstated measurement conditions.

## Group F summary

- Verdicts: 0 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01
- Registry changes made in this phase: none
