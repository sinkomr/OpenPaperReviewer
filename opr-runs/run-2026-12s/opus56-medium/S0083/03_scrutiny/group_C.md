# Group C: Transport mechanism

### C-01: Lifetime constant with position

**Claim (verbatim).** "the extracted relaxation lifetime remains virtually constant at ~44.6 ps across the entire spatial profile" (Results, p. 6 (cites Fig. 2d; the data are in the inset of Fig. 2c))

**Internal evidence.** The inset of Fig. 2c gives eleven lifetimes from 38 to 50 ps, a spread of about ±13% with no strong trend with distance. The smallest value is at the interface. The five traces shown have similar decays by eye. The text cites Fig. 2d, which shows amplitude. One inconsistency matters for the outer points: the 4 µm trace peaks at 82 pA in Fig. 2c, but Fig. 2d gives 12 pA there. The other four positions agree within about 15 pA.

**Literature.** Not needed for the observation.

**Alternatives.** What the constancy means is judged in C-03.

**Standard practice.** Error bars on the inset points are missing (P-3).

**Strongest reading.** The decay constant varies by no more than about ±13% as the spot moves ±5 µm across the junction.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c inset; Fig. 2d
- **Summary:** Eleven lifetimes lie between 38 and 50 ps with no strong distance trend; Fig. 2c and 2d disagree on the 4 µm amplitude.

### C-02: Exponential fall of the amplitude

**Claim (verbatim).** "the peak photocurrent decreases exponentially as the excitation beam moves away from the junction into the TMDC channel" (Results, p. 6; Fig. 2d)

**Internal evidence.** Going into the channel, Fig. 2d reads 235, 225, 162, 35, 12, 12 and −5 pA at 0 to 6 µm. The successive ratios are 0.96, 0.72, 0.22, 0.34 and 1.0. An exponential has a constant ratio. The profile is flat for 1 µm, then drops sharply between 2 and 3 µm. No fit is shown.

**Literature.** Not needed.

**Alternatives.** The shape is closer to a plateau with an edge. The channel length is not given, so the far contact may lie in the range.

**Standard practice.** A fit with a decay length, compared with the 1.7 µm diffraction-limited spot (P-13).

**Strongest reading.** The peak current falls from the junction into the channel and is near zero beyond 4 µm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Would settle it:** A finer scan with a fitted profile that includes the measured spot size.
- **Summary:** The Fig. 2d values stay flat to 1 µm and then drop sharply; their ratios are far from constant.

### C-03: Constant lifetime excludes transit

**Claim (verbatim).** "this spatial invariance of the relaxation lifetime demonstrates that carrier extraction does not involve channel-length-dependent transit" (Results, p. 6)

**Internal evidence.** Transit from a distance shows up as a delayed and broadened rise. The paper compares only decay constants, not arrival times. If carriers do travel 2–4 µm to the contact by any diffusion, fast or slow, distance should appear in the trace. Reaching 2 µm within the 45 ps lifetime needs D ≈ L²/2t = (2 × 10⁻⁴ cm)²/(90 ps) ≈ 440 cm²/s; 4 µm needs about 1800 cm²/s. With no visible delay the numbers are larger still. Constancy is therefore as hard on super-diffusion as on cold diffusion.

**Literature.** Such values are known only in very different systems: electronic heat in graphene spreads at about 2,000 cm²/s [C-014], and the fast hot-electron regime in gold reaches 95 cm²/s for a few picoseconds [C-006]. The paper's own figures give far less: mobilities below 100 cm²/Vs (p. 4) mean D below 2.6 cm²/s, and ten times that (p. 6) is 26 cm²/s, or about 0.5 µm in 45 ps.

**Alternatives.** (1) One local lifetime at the junction, excited by the wings of the spot and scattered light at every position; amplitude changes and shape does not. (2) A decay fixed by recombination. (3) Prompt circuit response to charge moving anywhere in the channel. At −4 µm the light falls on 200 nm of Au, which transmits essentially none of it, yet the current is about 100 pA with the same decay. That favours an indirect route such as (1). None is tested.

**Standard practice.** Rise time against position, and a reflection image or measured spot profile (P-17).

**Strongest reading.** The measured decay is not set by transit over the pump-to-contact distance.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c; Fig. 2d; p. 4; p. 6; C-006; C-014
- **Would settle it:** Arrival time against distance with a measured spot profile, including positions on the Au.
- **Summary:** Decay constants do not test transit, which appears as delay; stray light on the junction or recombination would also give a constant lifetime.

### C-04: Fast component amplitude and polarity under bias

**Claim (verbatim).** "the fast component exhibits complete bias immunity: its polarity, amplitude, … remain virtually unchanged regardless of the sign or magnitude of the applied bias" (Results, p. 6; Fig. 3c–f; abstract ("bias-immune"))

**Internal evidence.** Polarity: Fig. 3a and 3c show a positive fast component at both signs of bias. This part holds. Amplitude: Fig. 3e reads 150–168 pA over ±1 V, about ±6%, with the positive side some 10 pA above the negative side. The worked examples do not match it. The fitted Ifast in Fig. 3c peaks at 127 pA at −0.3 V, where Fig. 3e plots 160 pA; at +0.3 V Fig. 3a gives 161 pA and Fig. 3e 164 pA. So the two decompositions shown differ by 27%, against 2% in the summary plot. The fits are also poor where it matters: at −0.3 V the model lies up to about 40 pA above the data near 20 ps and about 20 pA below near 70 ps.

**Literature.** A photothermoelectric current, which needs no bias, is reported as dominant in single-layer MoS2 [C-010].

**Alternatives.** The split between a fast positive and a slow rising term is model-dependent, and errors in one feed the other. A photovoltaic term at one contact is also weakly bias dependent if the bias falls mainly across the channel.

**Standard practice.** Fit equation, parameter covariance and residuals (P-2, P-7).

**Strongest reading.** The fast component keeps its sign from −1 to +1 V, and its amplitude changes far less than the slow component's, by up to about 25%.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a; Fig. 3c; Fig. 3e; C-010
- **Would settle it:** All 21 fits with parameters, uncertainties and residuals.
- **Summary:** The sign holds, but the fitted amplitude at −0.3 V is 127 pA in Fig. 3c against 160 pA in Fig. 3e.

### C-05: Fast component lifetime under bias

**Claim (verbatim).** "its polarity, amplitude, and relaxation lifetime remain virtually unchanged regardless of the sign or magnitude of the applied bias" (Results, p. 6; Fig. 3 caption (e))

**Internal evidence.** The lifetime part is judged here. The caption calls Fig. 3e the "Extracted response time of the fast component", but its axis is "PTE Current (pA)". No plot of lifetime against bias exists. The two fits that are shown disagree with the claim. In Fig. 3a (+0.3 V) Ifast falls from 90 pA at 50 ps to 25 pA at 100 ps: τ = 50/ln(90/25) = 39 ps. In Fig. 3c (−0.3 V) it falls from 38 pA to 3 pA: τ = 50/ln(38/3.1) = 20 ps. That is a factor of two between ±0.3 V. The peak also moves from 16.5 to 12 ps.

**Literature.** Not needed.

**Alternatives.** The factor may reflect a poor fit at −0.3 V and not a real change. Either way the figure does not show an unchanged lifetime.

**Standard practice.** Lifetime against bias with uncertainties (P-13).

**Strongest reading.** No bias dependence of the lifetime is reported, and the two fits shown give about 40 and 20 ps.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; Fig. 3c; Fig. 3e and its caption
- **Would settle it:** A plot of the fitted fast lifetime against bias with uncertainties.
- **Summary:** Fig. 3e plots current, not time, and the two fits shown decay in about 40 ps at +0.3 V and 20 ps at −0.3 V.

### C-06: Slow component is photoconductive

**Check.** Fig. 3f is linear through zero over ±1 V within a few percent, and Fig. 3a–d show the sign change directly. The amplitudes in Fig. 3f (150 and −160 pA at ±0.3 V) exceed the slow peaks drawn in Fig. 3a and 3c (90 and −82 pA). A fit prefactor may be plotted, and the paper should say which.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3f; Fig. 3a–d
- **Summary:** Fig. 3f shows a linear, sign-reversing slow component, although its amplitude definition differs from Fig. 3a and 3c.

### C-07: Schottky comparison

**Claim (verbatim).** "The absence of a Schottky barrier directly verifies that the ultrafast transient pulse is decoupled from electric-field-driven drift" (Results, p. 6; Fig. 2a, b)

**Internal evidence.** The comparison changes the semiconductor as well as the contact: WSe2/Au against MoS2/Au. WSe2 has other carriers, defects and lifetimes, so the slower decay in Fig. 2b cannot be put down to the barrier. WSe2 fabrication and thickness are not described, and its Schottky character is asserted too.

**Literature.** Ref. 10, cited for "nanosecond tails indicative of trap-assisted recombination", is a scanning photocurrent study that reports the balance of photovoltaic and photothermoelectric currents; its abstract describes no time-resolved measurement. It finds that the photovoltaic effect dominates at the MoS2–metal interface in accumulation [C-011].

**Alternatives.** A built-in field at the MoS2 contact with a carrier lifetime of 50 ps would give the same MoS2 trace.

**Standard practice.** The same MoS2 flake with an Ohmic and a Schottky contact, or one contact tuned by the gate that Fig. 1a says is available (P-5).

**Strongest reading.** A WSe2/Au device on the same platform has a much longer transient than a MoS2/Au device.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-01
- **Basis:** paper: Fig. 2b; p. 6; p. 11; C-011
- **Would settle it:** The transient of one MoS2 flake as the gate moves its contact between accumulation and depletion.
- **Summary:** The control changes the material along with the contact, and the absence of a barrier in MoS2/Au is not shown.

### C-08: Hot-carrier super-diffusion as the mechanism

**Claim (verbatim).** "identifying hot-carrier super-diffusion driven by an interfacial electron temperature gradient as the operative mechanism" (Abstract; Results, p. 6; title)

**Internal evidence.** Super-diffusion means a spread that grows faster than t^(1/2). No spread is measured against time anywhere in the paper. No electron temperature, Seebeck coefficient or diffusion constant is measured or modelled either. The case rests on "barrier suppression, spatial lifetime invariance, and bias immunity" (p. 6), judged in A-01, C-03, C-05 and C-07.

The excitation also works against it. The photocurrent pump is 680 nm (1.82 eV), which the paper calls "resonant with the A-exciton transition" (p. 12), so carriers start near the direct band edge with little excess energy at K. In multilayers they can still gain energy by relaxing to the lower indirect valleys. The pump–probe data use 400 nm (3.1 eV), so the two experiments start from different distributions.

**Literature.** Refs. 14 and 21, the main support, do not match any work that could be found. Ref. 14's named first author has two papers that do image the spread: electronic heat in graphene, in the cited journal and year, at about 2,000 cm²/s [C-014], and hot electrons in gold, at 95 cm²/s for a few picoseconds, then 1.1 cm²/s [C-006]. Neither concerns a semiconductor like MoS2. Ref. 25 finds that carriers in few-layer MoS2 cool in about 0.6 ps [C-005], some 80 times shorter than the decay to be explained.

**Alternatives.** (1) Ordinary photothermoelectric current, already reported as dominant in single-layer MoS2 [C-010]; it needs a temperature gradient but no super-diffusion. (2) Photovoltaic current at the contact with a recombination-limited decay. (3) Cold diffusion from within ~0.1 µm of the edge. None is excluded.

**Standard practice.** Time-resolved microscopy of the carrier profile, with a fitted exponent (P-17), plus fluence and wavelength dependence.

**Strongest reading.** A zero-bias photocurrent appears at the junction, keeps its sign under bias and is compatible with a photothermoelectric origin. Super-diffusion is not tested, and no narrower form of it is shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 6; p. 12; Fig. 2; Fig. 3; C-005; C-006; C-010; C-014
- **Would settle it:** Time-resolved imaging of the carrier distribution in the MoS2 channel under the same 680 nm pump.
- **Summary:** No carrier spread, electron temperature or diffusion constant is measured, the pump is band-edge resonant, and key references cannot be found.

### C-09: Conventional drift excluded

**Claim (verbatim).** "ruling out conventional drift-limited transport" (Abstract)

**Internal evidence.** The bias data do separate two contributions. A component that reverses with bias (Fig. 3f) and one that keeps its sign (Fig. 3a, c) cannot both be drift in the applied field. So drift driven by the external bias is excluded as the source of the zero-bias signal, which is also clear from its being present at 0 V. Drift in a built-in contact field is a different matter. It needs no bias, sits at the junction, and is excluded only through the contact claims A-01 and C-07, which are not shown.

**Literature.** Ref. 10 reports that built-in-field photocurrent dominates at multilayer MoS2 contacts in accumulation [C-011]; ref. 9 reports the opposite balance for a monolayer [C-010]. Both effects are ordinary at these contacts.

**Alternatives.** Built-in-field photovoltaic current with a short carrier lifetime.

**Standard practice.** The gate dependence of the sign: the two effects respond differently to the gate (P-6). The devices have a gate, and only 0 V is reported.

**Strongest reading.** Drift in the applied field is not the source of the fast zero-bias current. Drift in a built-in contact field remains open.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a, c, f; Fig. 2b; C-010; C-011
- **Would settle it:** Gate dependence of the zero-bias transient, with the band alignment at the contact measured.
- **Summary:** Drift in the applied bias is excluded, but drift in a built-in contact field is not tested.

### C-10: Hot diffusion coefficient

**Claim (verbatim).** "these hot carriers possess a diffusion coefficient order of magnitude higher than that of cold band-edge carriers" (Results, p. 6)

**Internal evidence.** No diffusion coefficient is measured or quoted.

**Literature.** Both references fail the record check. No work titled "Observation of giant hot-carrier superdiffusion in semiconductors" was found, and pages 630–643 of the cited volume belong to an unrelated review. No work titled "Long-range hot-carrier transport in two-dimensional semiconductor heterostructures" was found, and pages 170–175 of the cited volume belong to an unrelated paper. The pages and first author of ref. 21 match a paper on ballistic carriers in a perovskite, over 150 nm within 20 fs [C-012]. The first author, journal, volume and year of ref. 14 match a paper on electronic heat in graphene (pages 1195–1200), which finds about 2,000 cm²/s in the diffusive regime and up to 70,000 cm²/s before momentum relaxation [C-014]. The same author has a paper on gold [C-006]. Fast hot-carrier transport is a real phenomenon in those systems; none of the three gives a value for a TMDC.

**Alternatives.** Not applicable to a cited statement.

**Standard practice.** A locatable source for the same material, or a measurement (P-17).

**Strongest reading.** Hot carriers can spread faster than cold ones in some materials. No value for MoS2 or MoSe2 is given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6; refs. 14 and 21, pp. 14–15; C-006; C-012; C-014
- **Would settle it:** Correct references, or a measured hot-carrier diffusion coefficient in MoS2.
- **Summary:** Neither cited reference could be found, and the nearest matches concern graphene and a perovskite.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 4 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (C-03, C-08), C-04 to C-07 and C-10 (C-08, C-09)
- Registry changes made in this phase: the bias-immunity sentence was split into C-04 (polarity and amplitude) and C-05 (lifetime); the abstract's mechanism sentence into C-08 and C-09
