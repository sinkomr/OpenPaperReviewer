# Group A: Platform, contacts and device classification

### A-01: "Intrinsic", parasitic-free readout of the interfacial photoresponse

**Claim (verbatim).** "by combining on-chip terahertz optoelectronic sampling with thermally evaporated Ohmic contacts, we eliminate external parasitic delays and directly capture the intrinsic interfacial photoresponse in unencapsulated TMDCs under zero bias." (Abstract, p. 1)

**Internal evidence.** The paper shows the device layout (Fig. 1a) and normalized sampled waveforms (Fig. 1b). Nothing measures the readout's own response: no instrument response function (IRF), no pad capacitance or line impedance, no device resistance, and no deconvolution kernel, although the text says "Deconvolution yields" the lifetimes (p. 4). The visible rise is not sub-picosecond: in Fig. 1b the 10–90 % rise is ≈10 ps (±3 ps) for both traces, comparable to the 14.2 ps decay of MoSe2/Ag. Gate voltage, channel length and thickness, which would change the device resistance and so test an R·C origin, are not varied for the headline traces. For an example scale (speculation: R and C are not given), a channel resistance of 10 kΩ and a total capacitance of 5 fF give R·C = 50 ps, the size of the reported lifetimes.

**Literature.** [18] establishes LT-GaAs sampling as a technique (record only, not opened: unverified). [15] (opened, C-006) is a time-resolved photocurrent study that states the RC time and the instrument bound of its own circuit explicitly. [12] (C-004) contains no on-chip sampling.

**Alternatives.** (a) Circuit R·C or line dispersion setting the decay and rise; (b) PTE or heating of the metal; (c) photoconductive or photogating response. The paper excludes none of (a)–(c) by measurement.

**Standard practice.** A careful demonstration reports the IRF (P-24) and shows that τ does not follow R·C (P-25) and that the signal vanishes in a control without the TMDC (P-6).

**Strongest reading.** On-chip sampling of evaporated-contact MoS2 and MoSe2 devices at zero bias gives photocurrent waveforms that decay over tens of ps with a ≈10 ps rise.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b (rise ≈10 ps), p. 4 and Methods p. 12 (no IRF); C-006
- **Would settle it:** a measured IRF of the whole chain and the decay time versus gate voltage (device resistance) on the same device.
- **Summary:** waveforms are shown, but "intrinsic" and "eliminate external parasitic delays" are not demonstrated: no IRF, no R·C test, rise ≈10 ps.

### A-02: LT-GaAs resolution

**Check.** The carrier lifetime of LT-GaAs below 2 ps is a standard material property, cited to [18] (unverified, record only). That the assembled system has "sub-picosecond temporal resolution" is not measured: the rise in Fig. 1b is ≈10 ps, an upper bound on the readout bandwidth seen by this device. The statement matters for the 14.2 ps trace but does not change any conclusion by itself once A-01 is judged.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** the switch lifetime is plausible, the system resolution is not shown and the observed rise is ≈10 ps.

### A-03: Evaporated contacts are Ohmic and field-free

**Claim (verbatim).** "The thermally evaporated contacts ensure intimate metal-semiconductor interfaces with minimal interfacial defect states, thereby eliminating built-in electric fields and parasitic Schottky barrier effects." (p. 4)

**Internal evidence.** Asserted. The Methods (p. 11) give deposition rates and base pressure. No I–V curve, contact resistance, barrier height or temperature dependence is shown for any device. The metal touching MoS2 is a 10 nm Ni layer under 200 nm Au, which the paper calls "Au" in the device labels, the figure and the abstract. Eliminating a Schottky barrier is a property of the metal–semiconductor pair, the interface and the doping, and evaporation alone does not guarantee it; Fermi-level pinning is common at metal–TMDC interfaces.

**Literature.** [12] (opened, C-004) studies how sputtering versus evaporation changes the MoS2/Au interface and its optical absorption; it contains no Ohmic characterisation and no evaporated-contact data; its one I–V curve (Fig. S8, a sputter or transfer-Au sample, supplement not opened) is described as asymmetric because of Schottky junctions at the Au/MoS2 interfaces; it reports a ≈150 µs response. [16] (record only, unverified) is a review of contacts to 2D semiconductors.

**Alternatives.** A residual barrier or a depletion region at the contact gives a PV component with a built-in field; at zero bias it would be present and bias-independent at small bias.

**Standard practice.** Two-terminal I–V at room and low temperature on the measured devices (P-28).

**Strongest reading.** The devices were made by thermal evaporation of Ni/Au or Ag; their contact character is unmeasured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4, p. 11 (no I–V); C-004
- **Would settle it:** I–V curves, with temperature dependence, of the devices whose transients are shown.
- **Summary:** the Ohmic, field-free contact is asserted from the deposition method alone; no electrical characterisation.

### A-04: Single-exponential Ohmic traces

**Check.** In Fig. 2b the MoS2/Au trace falls from 1 to ≈0.1 by ≈150 ps and then stays at ≈0.1–0.13 to 300 ps (a pedestal); Fig. 1b shows a similar pedestal. No fit, residual or semi-log plot is given, so "single-exponential" is not demonstrated (a fit with an offset is needed to get ≈48 ps, my estimate from the trace). The Schottky comparison trace is of WSe2, which also shows no decay in the window, consistent with a slow current rather than a "nanosecond tail" (the window is 300 ps).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** the Ohmic trace decays quickly with a pedestal; single-exponential shape and absence of slow tails are not shown by a fit.

### A-05: Absence of a barrier "directly verifies" no drift

**Claim (verbatim).** "The absence of a Schottky barrier directly verifies that the ultrafast transient pulse is decoupled from electric-field-driven drift [16]." (p. 5)

**Internal evidence.** Fig. 2b compares a MoS2/Au device with a WSe2/Au device. They differ in semiconductor, contact stack and doping, not only in barrier height, and neither has an I–V curve. The Ohmic classification is A-03 (unsupported). No device pair differs by contact alone.

**Literature.** [10] (opened, C-005) shows that at a MoS2–metal contact the PV and hot-carrier PTE contributions both occur and depend on gate voltage (PV in accumulation, PTE in depletion); the paper keeps Vgate = 0 V in every dataset. [16]: not opened.

**Alternatives.** A zero-bias PV current from any residual band bending; PTE; circuit effects.

**Standard practice.** A same-material comparison of two contact types, with I–V, and a gate sweep (P-27, P-28).

**Strongest reading.** A WSe2/Au device behaves differently from a MoS2/Au device in Fig. 2b.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-03
- **Basis:** paper: p. 5, Fig. 2b; C-005
- **Would settle it:** MoS2 devices with Ohmic and Schottky contacts (I–V shown) in the same sampling setup, plus a gate sweep.
- **Summary:** the comparison uses a different semiconductor with no I–V, so it cannot verify that drift is excluded.

## Group A summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-03, A-05
- Registry changes made in this phase: none
