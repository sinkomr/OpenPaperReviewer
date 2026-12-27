# Phase 3: Group C, Contacts, spatial and bias tests, mechanism

### C-01: Clean single exponential, no slow tail

**Claim (verbatim).** "the Ohmic devices exhibit clean single-exponential decay profiles free of slow drift tails (Fig. 2b)." (Results, p. 6)

**Internal evidence.** Fig. 2b: the MoS2/Au trace levels at 0.11 to 0.13 from about 200 to 350 ps (with a comparable pre-pulse offset). Fig. 2c: the 0 µm trace stays near 25 pA to 400 ps, above its fitted curve. Fig. 3 requires two components, though at zero bias the slow amplitude in Fig. 3f is zero.

**Literature.** -

**Alternatives.** Offset or slow photoconductive or thermal contribution.

**Standard practice.** P-14.

**Strongest reading.** The decay is much faster than that of the WSe2 comparison device; a residual offset or tail of order 10% remains.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 2c
- **Would settle it:** Show pre-pulse-subtracted data on a log scale.
- **Summary:** A 10% plateau persists to 350-400 ps

### C-02: Schottky devices show nanosecond tails

**Claim (verbatim).** "In Schottky-type architectures, interfacial built-in electric fields drive directional drift separation, resulting in prolonged transient traces with nanosecond tails indicative of trap-assisted recombination" (Results, p. 6)

**Internal evidence.** Fig. 2b covers 350 ps; the WSe2/Au trace shows no decay at all, so no nanosecond time constant or trap-assisted mechanism is measured. The WSe2 device is not described in Methods.

**Literature.** Ref. 10 contains no time-resolved measurement [C-011].

**Alternatives.** Long-lived carriers in WSe2 unrelated to the barrier.

**Standard practice.** P-4.

**Strongest reading.** The WSe2/Au device's signal does not decay within 350 ps.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b; C-011
- **Would settle it:** Longer delay range, and I-V of the WSe2 device.
- **Summary:** No tail measured; cited source is steady state

### C-03: No barrier, therefore no drift

**Claim (verbatim).** "The absence of a Schottky barrier directly verifies that the ultrafast transient pulse is decoupled from electric-field-driven drift" (Results, p. 6)

**Internal evidence.** The absence of a barrier is not measured (A-02). The control changes the semiconductor (WSe2 for MoS2) together with the contact behaviour, so the difference cannot be assigned to the barrier.

**Literature.** Deposited contacts on MoS2 are reported to be pinned [C-004].

**Alternatives.** Different recombination lifetimes of WSe2 and MoS2 flakes.

**Standard practice.** P-4, P-5: same material with two contact types.

**Strongest reading.** Two different devices decay differently.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-02
- **Basis:** paper: Fig. 2a,b; C-004
- **Would settle it:** Ohmic and Schottky contacts on the same MoS2 flake.
- **Summary:** Barrier not shown absent; control confounded by material

### C-04: Exponential spatial fall-off into the channel

**Claim (verbatim).** "the peak photocurrent decreases exponentially as the excitation beam moves away from the junction into the TMDC channel" (Results, p. 6; Fig. 2d)

**Internal evidence.** Fig. 2d on the MoS2 side: 235, 225, 162, 34, 12 pA at 0 to 4 µm; successive ratios 0.96, 0.72, 0.21, 0.35, not exponential. In Fig. 2c the trace in the +4 µm legend colour peaks near 82 pA, while Fig. 2d gives 12 pA at +4 µm (the +2 µm trace, about 165 pA, agrees with Fig. 2d), so the two panels do not agree at that position. Light 4 to 5 µm onto 210 nm of metal still gives 37 to 98 pA, which light reaching MoS2 under that metal would not explain.

**Literature.** -

**Alternatives.** Large or misaligned spot, stray light, position calibration error.

**Standard practice.** P-14, P-15.

**Strongest reading.** The peak current falls as the spot moves into the channel.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2c, 2d
- **Would settle it:** Publish the traces behind Fig. 2d, the spot size and a reflection map for the edge position.
- **Summary:** Not exponential, and Fig. 2c and 2d disagree

### C-05: Lifetime independent of position

**Claim (verbatim).** "the extracted relaxation lifetime remains virtually constant at ~44.6 ps across the entire spatial profile" (Results, p. 6; Fig. 2c inset)

**Internal evidence.** The inset of Fig. 2c (not Fig. 2d) gives 38 to 50 ps at -5 to +5 µm with no uncertainties, including points where the signal is about 12 to 37 pA. Its label 44.6 ps differs from the 48.5 ps headline. Because the traces and Fig. 2d disagree (C-04), the positions of the fits are uncertain.

**Literature.** -

**Alternatives.** A spot-size-limited or circuit-limited decay would also be position independent.

**Standard practice.** P-2, P-12.

**Strongest reading.** The fitted decay time shows no monotonic trend with position, within about ±6 ps.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c inset
- **Would settle it:** Per-position fits with uncertainties and traces for all positions.
- **Summary:** Scatter of 38-50 ps without error bars

### C-06: No channel-length-dependent transit

**Claim (verbatim).** "this spatial invariance of the relaxation lifetime demonstrates that carrier extraction does not involve channel-length-dependent transit." (Results, p. 6)

**Internal evidence.** A decay time that does not move with spot position is evidence that it is not set by the transit distance from the spot. Channel length itself was not varied.

**Literature.** -

**Alternatives.** The same invariance is expected for any local time constant (recombination, trapping, circuit), including against diffusion to the contact.

**Standard practice.** P-5.

**Strongest reading.** The decay constant is not a distance-dependent transit time.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c inset
- **Would settle it:** Vary channel length.
- **Summary:** Holds for the decay constant only

### C-07: Slow component is photoconductive

**Claim (verbatim).** "The slow component scales linearly with the applied bias and reverses polarity under opposite voltages, consistent with conventional electric-field-driven photoconductive (PC) drift." (Results, p. 6; Fig. 3)

**Internal evidence.** Fig. 3f: linear in bias, sign reversing, zero at zero bias, as photoconduction requires. The amplitude in Fig. 3f (about +150/-160 pA at ±0.3 V) differs from the slow peaks in Fig. 3a,c (about 90 and -83 pA); whether f plots a fit prefactor is not said.

**Literature.** -

**Alternatives.** -

**Standard practice.** P-14.

**Strongest reading.** The slow component is odd in bias and linear.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3a, 3c, 3f
- **Would settle it:** Define the plotted amplitude.
- **Summary:** Linear and odd in bias; amplitude definition inconsistent

### C-08: Fast component keeps polarity and amplitude

**Claim (verbatim).** "the fast component exhibits complete bias immunity: its polarity, amplitude, and relaxation lifetime remain virtually unchanged…" (Results, p. 6)

**Internal evidence.** Fig. 3e shows a fitted fast amplitude of 150 to 168 pA, positive from -1 to +1 V, with positive-bias points mostly about 8 pA above negative-bias ones. The fast curves actually drawn in Fig. 3a and c peak at 161 pA (+0.3 V) and 126 pA (-0.3 V), while Fig. 3e gives about 160 pA at -0.3 V, so the authors' constancy plot does not match their own decomposition there. Fig. 3e is captioned 'response time' but shows current. The fit at -0.3 V misses the data by up to about 40 pA between 30 and 100 ps.

**Literature.** -

**Alternatives.** Fit degeneracy between two components with unconstrained time constants.

**Standard practice.** P-7, P-14, P-17.

**Strongest reading.** A fitted positive fast amplitude keeps its sign and is roughly constant (within about 10%) in Fig. 3e, subject to the fit model.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3a, 3c, 3e
- **Would settle it:** Global fit with stated constraints and residuals, or I(+V) ± I(-V) of the raw traces.
- **Summary:** Sign holds; plotted peak heights differ by about 25%

### C-09: Drift-limited transport ruled out

**Claim (verbatim).** "this response is position-independent and bias-immune, ruling out conventional drift-limited transport" (Abstract, p. 1)

**Internal evidence.** At zero bias there is no applied field, and the fast part does not reverse with bias, so it is not ordinary applied-field photoconduction. Built-in fields at the contacts are not excluded (A-02, C-03), and position and bias invariance are weaker than stated (C-05, C-08).

**Literature.** Photocurrent-autocorrelation work finds drift through built-in or applied fields setting picosecond responses in TMDC devices [C-006].

**Alternatives.** Built-in-field drift at a pinned contact; recombination-limited decay.

**Standard practice.** P-5.

**Strongest reading.** The zero-bias fast signal is not driven by the applied bias.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3
- **Would settle it:** Gate and temperature dependence, and symmetric contacts scanned across both electrodes.
- **Summary:** Applied-field drift excluded; built-in-field drift not

### C-10: Super-diffusion driven by electron temperature gradient

**Claim (verbatim).** "identifying hot-carrier super-diffusion driven by an interfacial electron temperature gradient as the operative mechanism." (Abstract, p. 1)

**Internal evidence.** No diffusivity, electron temperature, spatial broadening, fluence dependence, rise-time shift with position or photocurrent sign test is reported. A position-independent decay is not a signature of diffusion. Order of magnitude: cold D ≈ 1.3 cm2/s (μ = 50 cm2/Vs) gives sqrt(D·45 ps) ≈ 80 nm; even 100 times larger D gives 0.8 µm, while signals are seen 4 µm away; reaching 4 µm in 45 ps would need D of order 4000 cm2/s.

**Literature.** The diffusion sources cited as [14] and [21] were not found [C-014, C-015]. A measured hot-electron diffusion study concerns gold films and lasts a few picoseconds [C-010].

**Alternatives.** PTE with cooling in the lattice, built-in-field PV, photo-thermal effects in the metal or substrate, recombination-limited photocurrent, circuit response; none tested.

**Standard practice.** P-5, P-8, P-21.

**Strongest reading.** A zero-bias photocurrent localized near a contact is observed; its mechanism is open.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3; C-010
- **Would settle it:** Image carrier spreading directly, and measure pump-power dependence and the sign at the two contacts.
- **Summary:** No measurement discriminates super-diffusion from alternatives

### C-11: Hot-carrier diffusivity tenfold higher

**Claim (verbatim).** "these hot carriers possess a diffusion coefficient order of magnitude higher than that of cold band-edge carriers (Dhot ≫ Dcold)" (Results, p. 6)

**Internal evidence.** No measurement in the paper.

**Literature.** Neither [14] nor [21] could be located as cited [C-014, C-015]; a gold-film study reports fast early diffusion but is not about TMDCs [C-010].

**Alternatives.** -

**Standard practice.** P-21.

**Strongest reading.** Not established for these devices.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Would settle it:** Supply correct references or measure D.
- **Summary:** Cited sources not found; no measurement

### C-12: Fast lifetime does not change with bias

**Claim (verbatim).** "relaxation lifetime remain virtually unchanged regardless of the sign or magnitude of the applied bias (Fig. 3c-f)." (Results, p. 6; Fig. 3)

**Internal evidence.** No panel plots lifetime against bias; Fig. 3e, captioned 'response time', shows current. The only two fast components shown, digitized, have tail decay times of about 38 ps at +0.3 V and 23 ps at -0.3 V, and values at 50 ps of 90 and 38 pA.

**Literature.** -

**Alternatives.** Fit degeneracy; thermal or field-dependent lifetime.

**Standard practice.** P-7, P-14.

**Strongest reading.** Not established; the two biases shown differ.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3a, 3c, 3e
- **Would settle it:** Lifetime versus bias with uncertainties from a constrained global fit.
- **Summary:** The two plotted fast components have different decay times

## Group C summary

- Verdicts: 0 Supported, 7 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05, C-08, C-10
- Registry changes made in this phase: none
