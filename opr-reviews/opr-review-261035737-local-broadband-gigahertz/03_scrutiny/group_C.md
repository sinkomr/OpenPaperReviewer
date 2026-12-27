# Group C: Local spectroscopy of the CPW resonator

Passages re-read: Sec. 3 pp. 6–7; Fig. 2 (zoomed at 300 dpi); SI 7.1, SI 7.3 (Figs. 7, 8), SI 7.6. Deep-dives [56] and [61] completed first.

### C-01: fr = 4.1024 GHz, Ql = 5030

**Check.** The −40 dBm trace in Fig. 2c has its minimum at about 4.1024 GHz and a full width of roughly 0.8 MHz, i.e. Q ≈ 5000, consistent with 5030. The fitting model, background treatment and uncertainty are not stated, and Qi and Qc are not separated (P-19). The design value was 4.8 GHz (SI 7.1); the 15 % downshift is not discussed, but kinetic inductance in a 50 nm Nb film is an ordinary cause and does not affect the claims.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: power-induced downshift and bifurcation in S21

**Check.** Fig. 2c shows the minimum moving from about 4.1024 GHz (−40 dBm) to 4.1019 GHz (−33 dBm) with an asymmetric line, and at −26 dBm a vertical jump at about 4.1007 GHz on the low-frequency side: the standard signature of a Duffing-like nonlinear resonator, as documented in the cited source [C-002]. The paper does not name a microscopic mechanism, which is consistent with the source's list of several.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-03: Ic reduction only at resonance; steps to n = 7

**Check.** Fig. 2e (−26 dBm, 4.100–4.105 GHz) shows Ic falling from about 76 µA off resonance to about 63 µA at the jump and a ladder of about seven step lines. "Only at the resonance" holds within this 5 MHz window; the 2–6 GHz sweep (SI Fig. 8, tip over the feedline) shows other dips from probe self-resonances, which the text treats separately.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-04: SOT spectroscopy reproduces the power-dependent resonance and bifurcation (headline H-2)

**Claim (verbatim).** "Upon increasing the microwave drive power, the same bifurcation behavior observed in the transmission measurements in Figure 2c is also reflected in the DC response of the SQUID in Figure 2d." Abstract: "local spectroscopy reproduces the power-dependent resonance and nonlinear bifurcation observed in microwave transmission measurements."

**Internal evidence.** Fig. 2c and 2d at the same three powers show the same qualitative evolution: a weak symmetric dip at −40 dBm (ΔIc ≈ 0.7 µA, just above the noise), an asymmetric dip at −33 dBm and a sharp low-frequency jump with a long high-frequency tail at −26 dBm. The amplitudes scale as expected between −33 and −26 dBm (factor 2.25, B-07). The SOT minima sit systematically lower in frequency than the S21 minima, by about 0.5–0.6 MHz at −40 and −33 dBm (≈4.1018 vs 4.1024 GHz; ≈4.1013 vs 4.1019 GHz) and about 0.2 MHz at the −26 dBm jump. That is close to a linewidth. The paper does not say whether S21 and SOT data were taken simultaneously or with the tip retracted, and does not discuss the offset.

**Literature.** The bifurcation phenomenology matches [C-002].

**Alternatives.** The offset could come from the probe perturbing the resonator (the tip at 2.9 K over the shorted end could warm the film locally or load it inductively), from thermal drift between measurements, or from frequency-calibration differences between VNA and source. None changes the qualitative reproduction; each matters if the technique is to be used for precise local spectroscopy (P-16).

**Standard practice.** A simultaneous S21 trace with the tip engaged vs retracted would test probe back-action. Optional for the claim as worded.

**Strongest reading.** As written, qualitatively: the SOT's DC response reproduces the power-dependent line shape and the bifurcation jump seen in S21, with an unexplained offset of up to ~0.6 MHz.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, 2d, 2e

### C-05: the SOT is a local broadband microwave probe (headline H-3, title)

**Claim (verbatim).** "The agreement between S21 measurements and the SQUID critical current demonstrates that the SOT can serve as a local broadband microwave probe." (Sec. 3, p. 6)

**Internal evidence.** The agreement in Fig. 2 spans 5 MHz around one frequency, so by itself it says nothing about bandwidth. Bandwidth is shown elsewhere: steps at 2.873 GHz (Fig. 1) and 4.10 GHz (Fig. 2), and an Ic response from 2 to 6 GHz (SI Fig. 8). That response is strongly non-uniform: five probe self-resonances between 2 and 3.1 GHz dominate, and the resonator line at 4.10 GHz is barely visible from the feedline. On locality, the paper's own Sec. 5 and SI 7.3 show pickup extending over tens to hundreds of micrometres ("the CPW resonance can be seen ... even when the tip is not positioned near the resonator"). The probe's spatial selectivity in Fig. 3 is of order 10–30 µm (line-scan widths), set by the leads, not by the 0.3 µm SQUID.

**Literature.** Earlier scanning SQUIDs imaged microwave fields "with a spatial resolution of about 15 µm" and up to 200 GHz [C-009, C-010], so "broadband" and tens-of-µm locality are not new in themselves; the novelty here is the DC-only readout in a tapping-mode SOT with topography.

**Alternatives.** None needed: the issue is the scope of the words, not the mechanism.

**Standard practice.** A broadband detector claim normally shows a calibrated, smooth frequency response; locality claims give a measured resolution (P-9, P-27).

**Strongest reading.** The SOT detects microwave signals by DC readout at least from 2 to 6 GHz, with a strongly frequency-dependent and uncalibrated response, and resolves a resonator's line shape with a spatial selectivity of tens of micrometres in the current probe geometry.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2d; SI 7.3 Fig. 8; Sec. 5 Fig. 4; C-009
- **Would settle it:** a calibrated frequency response across the claimed band and a measured spatial resolution for a known local source.

### C-06: Ic dips at 2–3.1 GHz are probe self-resonances

**Claim (verbatim).** "Between 2 and 3.1 GHz, several dips in Ic appear. As these frequencies are far away from the CPW resonance frequency, these resonances are attributed to self-resonances of the whole probe." (SI 7.3, p. 13)

**Internal evidence.** Fig. 8 shows dips at about 2.2, 2.4, 2.6, 2.9 and 3.1 GHz. The argument against sample-side origin is that the diode transmission (Fig. 7a) shows no matching peaks. Fig. 7a, however, starts at about 2.5 GHz, so the two lowest dips are outside the range checked, and "no correlation" is asserted, not quantified. Transmission measures power through the feedline, not the field at the probe's position; standing waves on a mismatched line (which Fig. 7a's ripple indicates) can change the local current at fixed position.

**Literature.** [C-007] shows GHz electromagnetic resonances in SQUID sensors, but excited internally, not as absorption of external fields; supports in part.

**Alternatives.** Standing waves on the feedline or sample-box modes; resonances of the probe wiring. Moving the probe and checking that the dip frequencies stay fixed would discriminate.

**Standard practice.** A position-independence check of the dip frequencies (P-7, P-27).

**Strongest reading.** The dips are not the CPW resonance, and their pattern is not mirrored in the 2.5–5 GHz transmission; a probe origin is plausible but not tested.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Fig. 7a, Fig. 8; C-007
- **Would settle it:** the 2–6 GHz Ic sweep repeated at two or more probe positions.

### C-07: resonator line seen non-locally from the feedline

**Check.** Fig. 8 shows a small dip at 4.10 GHz, labelled "non-local coupling", while the tip is above the feedline. Consistent with the long-range pickup discussed in Sec. 5. The tip's distance from the resonator in this measurement is not given.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-08: Fig. 2c axis "S21 · Pin"

**Claim (verbatim).** "c) S21 of the CPW resonator scaled by the input power as function of frequency from the linear (red curve, −40 dBm) to the non-linear regime (purple and blue curve −33 dBm and −26 dBm, respectively)." (Fig. 2c caption)

**Internal evidence.** At −26 dBm, Pin = 2.5 µW (SI 7.6: "all reported powers represent the power arriving at the waveguide"). For a passive device |ΔS21| ≤ 1, so S21·Pin cannot change by more than about 2.5 µW. The plotted dip reaches −6 µW; at −33 dBm (0.50 µW) it reaches −1.4 µW; at −40 dBm (0.10 µW) about −0.3 µW. The ratio is about 2.5–3 at every power, which suggests an unnormalised S21 (including gain or an arbitrary reference) rather than a physical power. The quantity plotted therefore cannot be read as defined.

**Literature.** Not applicable.

**Alternatives.** Uncalibrated VNA S21 with net gain in the chain; Pin defined at the source with a different offset. Either would remove the contradiction but is not stated.

**Standard practice.** State the reference plane and calibration of S21 (P-5).

**Strongest reading.** Fig. 2c shows relative changes in transmission whose line shapes are meaningful; the absolute scale is undefined.

- **Verdict:** Unsupported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c axis; SI 7.6
- **Would settle it:** the definition and calibration of the plotted S21 quantity.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-05 (F-02, F-04), C-07 (F-05)
- Registry changes made in this phase: C-08 added after checking the Fig. 2c axis against the stated powers
