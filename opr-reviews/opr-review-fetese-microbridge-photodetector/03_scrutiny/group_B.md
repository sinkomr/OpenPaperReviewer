# Group B: Photoresponse and reset time

Passages re-read: p. 3–5; Fig. 2 (rendered at 110 dpi and panels b, c at 300 dpi); Fig. 4d; reading-list references [14], [40], [45], [47] (see 04_references/).

### B-01: The response is a transient switch to a resistive state

**Claim (verbatim).** "When biased near its critical current, the microbridge transiently switches to a resistive state upon absorbing photons, producing a voltage pulse." (p. 3)

**Internal evidence.** The device has a hysteretic I–V at low temperature (Fig. 1d), the switching rate at 50 nW rises steeply with bias above ≈8 µA (Fig. 4d), and the output pulses are short and positive (Fig. 2). These are what a resistive switch would give. What is not shown is the size of the pulse against the size a full switch should produce: with ≈89% of a 22 µA bias diverted into 50 Ω (the paper's own fraction), the pulse at the load would be ≈1 mV before amplification, but no amplifier gain is given (P-41), so the 3.5 mV peak in Fig. 2 cannot be compared. In Fig. 2b the peaks at 3.7 K and 10.1 K are ≈3.5 and ≈3.1 mV although the bias currents differ by about a factor of two (0.9 × 24.8 µA vs 0.9 × ≈11.8 µA); a full switch would make the amplitude scale with Ib. Fig. 4c shows the amplitude growing continuously with optical power.

**Literature.** In a switching nanowire the output amplitude is set by the bias and load [C-003]; the paper itself cites this (D-03).

**Alternatives.** (1) A non-switching kinetic-inductive or bolometric response, whose amplitude grows with absorbed energy; the paper notes that at a fixed trigger level part of the rate rise with bias "may also reflect the growth of the pulse amplitude with bias" (p. 9), so Fig. 4d does not by itself exclude this. (2) Partial switching of a small region, which the paper allows for. Nothing in the main text distinguishes these from a full switch.

**Standard practice.** Calibrated pulse amplitude compared with Ib × Rload, and its scaling with Ib at fixed optical energy (P-22, P-41).

**Strongest reading.** Optical pulses produce a fast, bias-dependent transient in a hysteretic superconducting bridge, consistent with a transition of at least part of the channel to a resistive state; a transition across the channel is inferred, not demonstrated.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; Fig. 4c; Fig. 4d; p. 9; C-003
- **Would settle it:** pulse amplitude referred to the device (gain-calibrated) versus Ib at fixed optical energy, compared with Ib × Rload × Rs/(Rs + Rc + Rload).

### B-02: The 2.2 GHz oscillation is readout ringing

**Check.** Fig. 2a,b show oscillations of ≈0.5–1 mV before the pulse at the same period (≈0.45 ns) as after it, so their origin in the readout is well supported for the pre-pulse part. The statement that they "do not change with bias current, temperature, or optical power" is asserted without a figure. The ringing is not small next to the 30% threshold used for τ30 (see B-03).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-03: Measured τ30 = 206 ± 12 ps at 3.7 K and 268 ± 13 ps at 10.1 K

**Claim (verbatim).** "Averaged over many pulses, τ30 = 206 ± 12 ps at 3.7 K and τ30 = 268 ± 13 ps at 10.1 K (Figure 2c)." (p. 5)

**Internal evidence.** Fig. 2c plots ≈204 ps at 3.7 K and ≈267 ps at 10.1 K, consistent with the text within reading precision. The single-shot traces give 194 and 245 ps, within one to two standard errors. The definition follows [C-005], which uses the same 30% criterion. Three weaknesses: the number of pulses averaged is not given (P-15); the error bars are standard errors, which do not include systematic effects of the readout; and the 30% level (≈1.05 mV for the 3.5 mV peak) lies inside the ≈0.5–1 mV ringing, so the crossing time depends on the ringing phase (P-14). In Fig. 2b the 3.7 K trace falls to a trough at ≈+0.35 ns and climbs back to ≈1.1 mV (≈31% of peak) at ≈+0.6 ns.

**Literature.** Same definition as [C-005].

**Alternatives.** The number could be set by the readout's impulse response: the pulse FWHM (≈0.25 ns) is comparable to half the ringing period (≈0.23 ns). This affects what the number means (B-04), not whether it was measured.

**Standard practice.** State the number of pulses, the readout bandwidth and sampling rate (P-39, P-42), and show that τ30 is insensitive to the threshold choice (P-14).

**Strongest reading.** The recorded output pulses fall to 30% of their peak in ≈0.2 ns at 3.7 K and ≈0.27 ns at 10.1 K on average, with an unquantified systematic uncertainty from ringing.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; Fig. 2c; p. 5; C-005

### B-04: The device resets in ≈206 ps (sub-nanosecond reset)

**Claim (verbatim).** "Under pulsed 531 nm illumination, the device resets on its own, without a shunt resistor or an added series inductor, with a reset time of 206 ps at 3.7 K (Figure 2)" (p. 3)

**Internal evidence.** The paper's own estimates bracket the issue. The intrinsic L/R time is ≈1–9 ps (B-06), 20–200 times shorter than τ30, so the paper concludes that "The measured τ30 is therefore not solely an L/R time" and that readout response, parasitics and electrothermal relaxation cannot be separated (p. 5), and it lists "the acquisition bandwidth and packaging, which may limit the reported reset times" (p. 9). The bandwidth of the oscilloscope chain used for Fig. 2 is not stated in the main text (the time-tagger chain is ≈1 GHz). The pulse in Fig. 2b has the shape of one lobe of a band-limited response, with ringing at the same period on either side. Recovery of the ability to switch again is shown only on the 400 ns scale of the laser period (Fig. 3 counts, Fig. 4b pulse train).

**Literature.** In the cited reset-time literature the falling edge of the output tracks the return of current into the device, with time constant set by inductance and load [C-003, C-001], and "reset" or recovery is tested as recovery of detection probability after an event [C-003, C-001]. [C-001] also notes its lumped model is acceptable only when recovery is longer than the line delays, "normally on the order of a few nanoseconds", a condition not met at 200 ps. [C-005] uses the same 30% output-pulse convention for cuprate detectors, so the paper's usage has precedent.

**Alternatives.** (1) The decay is the readout chain's impulse response; nothing in the main text excludes this. (2) A slower device-current recovery hidden by AC coupling or a high low-frequency cutoff in the amplifier; amplifier passband not stated, so not excluded. Alternative (1) would mean the device is faster than reported; alternative (2) slower.

**Standard practice.** Compare the pulse with the impulse response of the chain measured with a fast reference source, and measure recovery directly by double-pulse or rate-dependent switching probability (P-54, P-25, P-39). The paper names double-pulse measurements as future work.

**Strongest reading.** The output pulse decays to 30% within ≈0.2–0.27 ns, an upper bound on the electrical current return only if the readout passes the slow components; the device does not latch and switches again on the next laser pulse 400 ns later. A device reset time of ≈200 ps is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5; p. 9; Fig. 2b; C-001; C-003
- **Would settle it:** a double-pulse measurement of switching probability versus pulse separation from ≈0.1 to 10 ns, together with the measured impulse response of the readout chain.

### B-05: Low square count plus CPW readout permits a fast reset

**Claim (verbatim).** "The low square count of the Fe(Te,Se) microbridge, combined with an impedance-matched coplanar-waveguide readout geometry, permits a fast reset." (p. 5)

**Internal evidence.** The paper's own estimate (B-06) puts the inductive limit at 1–9 ps, which shows that low Lk is not what limits the observed 206 ps. "Permits" is true in the weak sense that a large Lk would have made reset slower (for 1000 squares at 44 pH the L/R time would be ≈0.1–1 ns), but the measured value is not evidence of it. No device with a different square count or readout is compared.

**Literature.** Reset ∝ Lk/R is established [C-003].

**Alternatives.** The measured value is set by readout or parasitics (paper's own words, p. 5).

**Strongest reading.** The low kinetic inductance removes the inductive limit from the picture; it does not explain the measured value.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-003
- **Would settle it:** τ30 measured on bridges of different square count with the same readout.

### B-06: Lk ≈ 0.37 nH; inductive τ30 ≈ 1–9 ps

**Check.** Recomputed: Lk□ = ħR□/(π∆) = (1.055 × 10⁻³⁴ × 417)/(π × 1.99 × 10⁻³ × 1.602 × 10⁻¹⁹) = 43.9 pH; × 8.4 = 0.369 nH. τ30 = ln(10/3) × 0.369 nH / 450 Ω = 1.20 × 0.82 ps = 0.99 ps; with 50 Ω, 8.9 ps. All agree. The formula is the T ≪ Tc limit of the Mattis–Bardeen expression in [C-002]. It ignores geometric inductance of the CPW taper and wire bonds, which would only add to Leff, and it uses a single-gap BCS form for a multiband material (A-08), adequate for an estimate.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-07: τ30 constant to 8 K, rising above

**Check.** Fig. 2c: 204–218 ps from 3.7 to 8 K (scatter within ±12 ps error bars), then 244 ± 12 ps at 9 K and 267 ± 13 ps at 10.1 K. The 10.1 K point is ≈52 ps above the 8 K point, ≈3 combined standard errors; the 9 K point ≈1.7. The description fits the plot. Only SEM error bars are given (P-17).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-08: Rise above 8 K reflects effects other than Lk

**Check.** Follows from B-06: even a several-fold rise in Lk near Tc keeps the inductive time at a few to tens of ps, far below the ≈60 ps rise observed. The paper does not identify the other effects, and says so.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-09: Fast photodetection above liquid-helium temperature, up to at least 10.1 K

**Claim (verbatim).** "Here, we demonstrate fast photodetection above liquid-helium temperature in an exfoliated, hexagonal boron nitride (hBN)-encapsulated microbridge of the iron-based superconductor Fe(Te,Se)." (Abstract)

**Internal evidence.** At 10.1 K the paper shows single-shot pulses with sub-ns width (Fig. 2a,b), arrival-time histograms with 370–470 ps FWHM (Fig. 3), pulse trains locked to the 2.5 MHz laser (Fig. 4b) and switching rate vs bias (Fig. 4d). Three independent kinds of record (oscilloscope traces, time-tagger histograms, count rates) agree that the device responds to each sufficiently strong optical pulse within ≈1 ns. "Photodetection" here means detecting ≈10^4-photon pulses (D-04), which the abstract itself states two sentences later.

**Literature.** Fe-based photoresponses reported before were bolometric and slower [C-015, C-017] (see E-06).

**Alternatives.** Sample heating by the laser (average 50–170 nW) raising the true device temperature above the stage temperature would make the true operating temperature higher, not lower; temperature readout and thermalization are not described (P-49), a note only.

**Strongest reading.** As written: an exfoliated, hBN-capped Fe(Te,Se) bridge gives fast (sub-ns) optical pulse responses at stage temperatures up to 10.1 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a,b; Fig. 3a,c; Fig. 4b,d

## Group B summary

- Verdicts: 6 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04 (E-04), B-06 (E-05), B-09 (E-08)
- Registry changes made in this phase: none
