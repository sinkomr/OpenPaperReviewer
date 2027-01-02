# Phase 3: Group D, Switching and junction integrity

### D-01: STT switching

**Claim (verbatim).** "Current-control of the magnetisation by spin-transfer torque is demonstrated in devices with larger diameter." (Abstract; p. 6, Fig. 5g)

**Internal evidence.** Fig. 5g: switching probability goes from 0 to 100 % at about ±0.46 V for opposite polarities with a fixed −48 mT bias, between the two resistance states (TMR 83 %), over 200 sweeps.

**Literature.** STT switching of CoFeB/MgO junctions is established.

**Alternatives.** Joule heating or voltage-controlled anisotropy alone would not give opposite final states for opposite polarity at a fixed field.

**Standard practice.** More than one device would show how typical this is (P-14). The abstract says 'devices'; one is shown and the conclusion says 'a larger device' (wording). 

**Strongest reading.** STT switching is demonstrated in a device from the run.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Bipolar, reproducible switching under fixed field is shown.

### D-02: Which device was switched

**Claim (verbatim).** "for a device from the electrodeposition integration process." (p. 5, Fig. 5g caption)

**Internal evidence.** R_min ≈ 3.2 kΩ gives D_elec = 45 nm, matching the label. The largest via listed is 34 nm and the largest ECD point in Fig. 5f is about 43 nm. No nominal size is given for this device. The uncertainty of ± 1.3 nm is not explained.

**Literature.** Not applicable.

**Alternatives.** An overgrown or merged pillar, a shunted junction, or a via size not listed.

**Standard practice.** State the via size and resistance history of the device.

**Strongest reading.** The device is from the ECD wafer, as the caption says, but is not typical of its devices.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5f,g
- **Would settle it:** Nominal via size and SEM image of the switched device.
- **Summary:** The device is larger than every ECD point in Fig. 5f and than the 28-34 nm vias.

### D-03: Δ and Vc0

**Claim (verbatim).** "from the fitting of the switching probability we can further obtain the critical switching voltage (Vc0 ) and the associated thermal stability factor (∆)." (p. 6, Fig. 5g)

**Internal evidence.** Δ = 43 and V_c0 = 0.68 V are printed in the panel; no function, attempt time or uncertainty.

**Literature.** A thermally activated model with a squared barrier term and τ0 = 1 ns is used for field switching in [C-001].

**Alternatives.** Calculation: with 100 ns pulses, ln(τ/(τ0 ln 2)) = 4.97. A squared form, V50 = V_c0 (1 − sqrt(4.97/Δ)), gives 0.45 V for the printed values, close to the 0.46 V plotted. A linear form, V50 = V_c0 (1 − 4.97/Δ), with the same V_c0 would need Δ ≈ 15.

**Standard practice.** State the model and τ0, and ideally vary the pulse width (P-19).

**Strongest reading.** Δ ≈ 43 under a squared-barrier model, if that is what was fitted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5g; C-001
- **Would settle it:** The fit equation, τ0, fit uncertainties and data at two or more pulse widths.
- **Summary:** The values depend on a fit function that is not stated; no uncertainties.

### D-04: Superparamagnetism of small devices

**Claim (verbatim).** "the very small devices show a superparamagnetic behaviour because of their smaller dimension." (p. 6)

**Internal evidence.** No time trace or loop is shown. The devices plotted in Fig. 5e,f all passed a coercivity > 1 mT screen, including those with D_elec < 10 nm.

**Literature.** Expected in general for very small volumes.

**Alternatives.** Failure to switch with STT could have other causes.

**Standard practice.** A loop or telegraph trace of one such device.

**Strongest reading.** Superparamagnetic behaviour is expected and may have been seen.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, p. 6
- **Would settle it:** R(H) or R(t) of a representative small device.
- **Summary:** No measurement of a small device showing superparamagnetism is presented.

### D-05: No effect of electrodeposition on transport

**Claim (verbatim).** "To further confirm that electrodeposition does not affect the transport properties of the magnetic tunnel junction, we switch magnetisation of the storage layer using spin-transfer torque." (p. 5-6)

**Internal evidence.** ECD devices reach TMR above 100 % and one switches by STT. There is no same-size, same-flow junction without the electrolyte step; the paper says no direct device-to-device comparison is made (p. 5), and it reports different TMR trends and contact resistance for the two flows.

**Literature.** None cited.

**Alternatives.** A change of R·A, damping, anisotropy or V_c0 by the wet step would be invisible in a single switching experiment.

**Standard practice.** Split-wafer comparison of R·A, TMR, coercivity and switching at matched sizes (P-7).

**Strongest reading.** Electrodeposition is compatible with working junctions: high TMR and STT switching survive it.

**Defence and severity.** The paper states that no direct device comparison is made (p. 5). Its conclusions claim only integration into a functional junction (abstract; conclusion) and retention of "essential transport properties" (end of the Introduction, p. 2), which TMR and switching show. Rewording this sentence leaves those standing, so the finding is Minor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5-6, Fig. 5e,g
- **Would settle it:** Matched-size devices from one wafer, with and without the electrolyte exposure.
- **Summary:** Junctions remain functional, but absence of an effect is not tested.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
