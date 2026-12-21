# Group C: Tests of the transport mechanism (contacts, position, bias)

### C-01: Schottky devices show prolonged transients with ns tails

**Claim (verbatim).** "In Schottky-type architectures, interfacial built-in electric fields drive directional drift separation, resulting in prolonged transient traces with nanosecond tails indicative of trap-assisted recombination [10]." (Results, p. 6)

**Internal evidence.** Fig. 2b shows one WSe2/Au trace that stays at 0.82–1.0 of its peak from 20 to 350 ps, i.e. a response much longer than the window. That observation is shown, for one device. That the device is Schottky-contacted is asserted (no I–V), and the attribution to built-in-field drift and trap-assisted recombination is not tested.

**Literature.** [10] (C-005, full text) is a steady-state scanning-photocurrent study of multilayer MoS2 ("we employ scanning photocurrent microscopy to identify the nature of photocurrent generated in multilayer MoS2 transistors"). It contains no time-resolved data, so it does not support "nanosecond tails indicative of trap-assisted recombination".

**Alternatives.** The slow WSe2 response may reflect the material (different band gap, defect density, thickness) rather than the contact type; no same-material Schottky device is shown.

**Standard practice.** Same-material, same-geometry control with only the contact changed (P-6), with I–V showing each contact type (P-26).

**Strongest reading.** One WSe2/Au device shows a transient that does not decay within 350 ps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b; C-005
- **Would settle it:** A MoS2 device with a deliberately Schottky contact (or the same flake with two contact types), with I–V.
- **Summary:** A slow WSe2/Au trace is shown; its cause is untested and ref. [10] has no time-resolved data.

### C-02: Ohmic devices show clean single-exponential decays without slow tails

**Claim (verbatim).** "the Ohmic devices exhibit clean single-exponential decay profiles free of slow drift tails (Fig. 2b)" (Results, p. 6)

**Internal evidence.** The MoS2/Au trace in Fig. 2b decays much faster than the WSe2 trace, but it levels off at ≈ 0.12 ± 0.02 of its peak from ≈ 200 to 350 ps; the 0 µm trace in Fig. 2c keeps ≈ 20–25 pA (≈ 10 % of peak) from 250 to 400 ps; in Fig. 1b the MoS2 trace is still ≈ 0.15 at 150 ps where a 48.5 ps single exponential would be exp(−150/48.5) = 0.045. Part of this level may be an offset (Fig. 1b reads ≈ 0.15 before t = 0), but the paper does not say, and no residuals of a single-exponential fit are shown. Only one Ohmic device trace is shown in Fig. 2b ("devices" in the text).

**Literature.** Not applicable.

**Alternatives.** A slow component of ≈ 10 % (photoconductive, bolometric or trap-related) or a lock-in offset; the data cannot distinguish them as presented.

**Standard practice.** Fit residuals, and the baseline before t = 0 subtracted and stated (P-9, P-10).

**Strongest reading.** The MoS2/Au transient decays mostly within ≈ 100–150 ps, with a residual of ≈ 10 % of unknown origin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; Fig. 2c; Fig. 1b
- **Would settle it:** Baseline-corrected traces over ≥1 ns with single- vs bi-exponential fit residuals.
- **Summary:** The MoS2/Au decay is fast but leaves a ~10 % plateau; single-exponential form is not demonstrated.

### C-03: No Schottky barrier, so the pulse is decoupled from field-driven drift

**Claim (verbatim).** "The absence of a Schottky barrier directly verifies that the ultrafast transient pulse is decoupled from electric-field-driven drift [16]." (Results, p. 6)

**Internal evidence.** The absence of a Schottky barrier is not measured (A-01, A-02). The contrast in Fig. 2b compares MoS2/Au with WSe2/Au, so contact type and material change together. A difference in decay shape between two materials cannot verify that one of them has no built-in field.

**Literature.** [16] is a review of contacts to 2D semiconductors (C-017, record only); a review cannot verify a property of these devices.

**Alternatives.** A built-in field at the MoS2/Au edge driving a photovoltaic current whose decay is set by recombination or trapping, as in prior MoS2 work (C-003).

**Standard practice.** P-6 and P-26: barrier measured, and the contact varied with the material fixed.

**Strongest reading.** The MoS2/Au device's transient is faster and cleaner than that of a WSe2/Au device.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** A-01, C-01, C-02
- **Basis:** paper: Fig. 2a–b; Results p. 6; C-003
- **Would settle it:** Barrier height of the MoS2/Au contact (temperature-dependent I–V) and a same-material Schottky control.
- **Summary:** No barrier is measured and the control changes material as well as contact, so drift is not excluded.

### C-04: Peak current falls with distance; lifetime constant at ~44.6 ps

**Claim (verbatim).** "While the peak photocurrent decreases exponentially as the excitation beam moves away from the junction into the TMDC channel, the extracted relaxation lifetime remains virtually constant at ~44.6 ps across the entire spatial profile (Fig. 2d)." (Results, p. 6)

**Internal evidence.** The lifetime constancy is shown in the inset of Fig. 2c (not in Fig. 2d, as the text says): 38–50 ps (±2 ps) from −5 to +5 µm, mean ≈ 44 ps. The amplitude on the MoS2 side (Fig. 2d) goes 235, 225, 162, 35, 13, 13, 0 pA at 0–6 µm: a step-like fall between +2 and +3 µm, not a demonstrated exponential. Fig. 2c and Fig. 2d disagree at +4 µm: the 4 µm trace in Fig. 2c peaks at ≈ 80 pA, while Fig. 2d gives 13 pA (P-16, P-18). On the Au side the current stays at 98–200 pA from −1 to −4 µm.

**Literature.** Not applicable.

**Alternatives.** Not applicable to the observation itself (see C-05 for its interpretation).

**Standard practice.** Spot size stated; amplitudes in Fig. 2c and 2d taken from the same traces (P-27, P-16).

**Strongest reading.** The decay time is constant within ±12 % over ±5 µm while the amplitude falls by an order of magnitude on the MoS2 side within ≈ 3 µm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c inset; Fig. 2c traces; Fig. 2d
- **Would settle it:** Amplitudes and lifetimes extracted from the same set of traces, with the spot profile.
- **Summary:** Lifetime constancy is shown (38–50 ps); exponential fall is not, and Figs. 2c and 2d disagree at +4 µm.

### C-05: Position invariance excludes channel-length-dependent transit

**Claim (verbatim).** "Because transit delays in conventional drift- or cold-diffusion-limited models scale linearly or quadratically with distance [5], this spatial invariance of the relaxation lifetime demonstrates that carrier extraction does not involve channel-length-dependent transit." (Results, p. 6)

**Internal evidence.** For position to test transit, the carriers that make the signal must be generated at the beam position. Fig. 2d does not show that. The MoS2-side amplitude falls from ≈ 96 % to ≈ 15 % of peak between +1 and +3 µm. The spot is not stated (P-27); a diffraction-limited spot (NA 0.5 at 680 nm: FWHM ≈ 0.51λ/NA = 0.69 µm) would not reach the edge from +1 µm, so read with such a spot the 96 % at +1 µm would favour the paper. But with the pump 2–4 µm onto the 200 nm Au electrode, which is opaque, the current is still 29–77 % of peak (68–180 pA of 235 pA, Fig. 2d) with the same lifetime; for any mechanism, that requires either a spot whose wings reach the edge from several µm or a signal from heating of the Au. With a spot of that extent, every position samples the same edge carriers and the same lifetime, whatever the transport mechanism. Without the spot profile, the scan does not show that the carriers crossed a known, varying distance.

Quantitatively, if carriers were generated where the beam is, the paper's own mechanism would not give position invariance: with Dhot = 10 × Dcold ≈ 26 cm² s⁻¹ (D-02; Dcold from B-04), transit over 4 µm takes (4 × 10⁻⁴ cm)²/(2 × 26 cm² s⁻¹) ≈ 3 ns; transit shorter than the ≈ 45 ps lifetime over 4 µm needs D ≳ (4 × 10⁻⁴)²/(2 × 45 × 10⁻¹²) ≈ 1.8 × 10³ cm² s⁻¹.

**Literature.** [5] (C-001) is a mobility calculation and says nothing about transit-time scaling. Najafi et al. (C-015), on silicon, report a transient diffusivity "up to 1,000 times higher than the room temperature value" for under 200 ps, i.e. of the order needed; nothing of this kind is measured for TMDCs here.

**Alternatives.** Local generation at the edge by the spot tail; signal from heating of the Au electrode. Neither is excluded.

**Standard practice.** Spot profile measured, and the edge-to-spot distance varied beyond the spot tail, or channel length varied (P-27, P-8).

**Strongest reading.** The decay time does not depend on where within ±5 µm the beam is placed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** C-04
- **Basis:** paper: Fig. 2c inset; Fig. 2d; Methods p. 11 (NA 0.5, Ni/Au 10/200 nm); C-001; C-015
- **Would settle it:** The spot profile, and the lifetime measured with the spot fully off the edge (amplitude vs distance compared with the spot tail), or vs channel length.
- **Summary:** The amplitude profile follows the spot; position scans then sample the same edge carriers, so transit is not tested.

### C-06: Slow component is linear in bias and reverses sign

**Check.** Fig. 3f shows Islow linear through the origin from −1 to +1 V (≈ −520 to +450 pA), and Figs. 3a–d show the slow component changing sign with bias. The observation is plain. The Islow values in Fig. 3f (≈ ±150 pA at ±0.3 V) are about twice the slow-component levels in Figs. 3a and 3c (≈ +90 and −80 pA); the quantity plotted in Fig. 3f is not defined (Q-12), which does not affect linearity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3f shows a linear, sign-reversing slow component; the plotted quantity is not defined.

### C-07: Fast component is bias-immune in polarity, amplitude and lifetime

**Claim (verbatim).** "the fast component exhibits complete bias immunity: its polarity, amplitude, and relaxation lifetime remain virtually unchanged regardless of the sign or magnitude of the applied bias (Fig. 3c-f)." (Results, p. 6)

**Internal evidence.** Polarity: positive at ±0.3 V (Figs. 3a, 3c). Amplitude: Fig. 3e gives 150–168 pA over −1 to +1 V, ≈ 157 ± 6 pA, with values for V > 0 about 8 pA (5 %) above those for V < 0. Lifetime: no panel shows it; Fig. 3e's caption says "response time" but its axis is "PTE Current (pA)" (P-18). Figs. 3a and 3c disagree with 3e: the fitted Ifast peaks at ≈ 160 pA at +0.3 V and ≈ 128 pA at −0.3 V (20 % lower), whereas 3e gives ≈ 160 pA at both. The fitted sum in Fig. 3a overshoots the data peak by ≈ 10–15 pA and runs 10–20 pA below the data from 50 to 150 ps, so the split into Ifast and Islow depends on the fit model (P-11).

**Literature.** Not applicable.

**Alternatives.** Not applicable to the observation; the decomposition model is the main uncertainty.

**Standard practice.** Lifetime vs bias plotted; fit residuals; consistent amplitudes between panels.

**Strongest reading.** The fitted fast-component amplitude changes by ≤ 10 % between −1 and +1 V and keeps its sign.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; Fig. 3c; Fig. 3e (axis vs caption)
- **Would settle it:** Fast-component lifetime vs bias, with fit residuals and amplitudes taken from the same fits as Fig. 3e.
- **Summary:** Amplitude is near bias-independent (Fig. 3e); lifetime vs bias is not shown, and panels a/c disagree with e.

### C-08: Position-independent and bias-immune response rules out drift-limited transport

**Claim (verbatim).** "Spatial scanning and bias-dependent measurements show that this response is position-independent and bias-immune, ruling out conventional drift-limited transport" (Abstract, sentence 4)

**Internal evidence.** What is shown: a decay time that does not change with beam position (C-04) and a fast-component amplitude that changes by ≤ 10 % over ±1 V (C-07), on one MoS2/Au device. Bias immunity of the amplitude is real evidence against a current driven by the applied field. It does not exclude a current driven by a built-in contact field, whose decay is set by recombination or trapping rather than transit (C-003 reports such ps responses in MoS2), and the position test does not vary the transit distance (C-05). The amplitude response is not "position-independent": it changes by an order of magnitude (Fig. 2d).

**Literature.** C-003 (ps response limited by recombination and defect capture, not transit).

**Alternatives.** (a) Built-in-field photovoltaic current at the edge with recombination-limited decay; (b) photothermoelectric current following a thermalized temperature; (c) device RC (A-04).

**Standard practice.** P-8, P-12: tests whose outcomes differ between the alternatives (gate dependence of sign and amplitude; fluence and temperature dependence; distance beyond the spot).

**Strongest reading.** The fast zero-bias component is not a photoconductive response to the applied bias, and its decay time does not depend on beam position within ±5 µm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** C-04, C-05, C-07
- **Basis:** paper: Fig. 2c–d; Fig. 3e–f; C-003
- **Would settle it:** Gate- and temperature-dependent zero-bias transients, plus the lifetime with the spot beyond the edge's reach.
- **Summary:** Evidence excludes photoconductive drift in the applied field, not built-in-field or recombination-limited currents.

## Group C summary

- Verdicts: 1 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04, C-05, C-07, C-08
- Registry changes made in this phase: none
