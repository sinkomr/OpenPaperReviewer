# Group A: Sample, fabrication and stress measurement

Re-read: pp. 3–5, Fig. 1 (rendered at 100 and 200 dpi), Fig. S1.

### A-01: pillar dimensions

**Check.** Fig. 1a shows a smooth cylindrical pillar; against the 10 μm scale bar it is roughly 5–6 μm wide and about two diameters tall, consistent with the stated ~6 μm × ~12 μm. The crystallographic orientation of the pillar axis is not stated (P-43), which matters for later claims, not for this one.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: no deformation after many compressions

**Claim (verbatim).** "After our scanning SQUID experiment compressed the pillar many times, the pillar shows no deformation." (p. 4, Fig. 1b caption)

**Internal evidence.** Fig. 1b (after the experiment) shows the pillar intact, same shape as Fig. 1a, at the same magnification. SEM at this resolution would reveal buckling, fracture or slip bands of tens of nm and more; it cannot reveal a residual strain of order 10^-4.

**Literature.** Not needed: post-mortem SEM is the usual first check in micropillar compression.

**Alternatives.** None needed for the claim as written ("no deformation" visible in SEM).

**Standard practice.** Micropillar studies normally also show load–displacement (or stress–strain) curves on loading and unloading to establish elasticity (P-46); the paper shows loading only. That is a gap for claims about superelastic domain switching (Group E), not for this observation.

**Strongest reading.** No plastic deformation or fracture visible at SEM resolution after repeated loading.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-03: stress from cantilever capacitance

**Claim (verbatim).** "The capacitance signal (displacement of the flexible cantilever) was used to calculate the force exerted on the pillar, and thus the stress." (p. 5)

**Internal evidence.** The principle is stated. Not stated: the cantilever spring constant and how it was obtained, the capacitance-to-displacement conversion, the area used (nominal 6 μm diameter, or the actual contact area), the zero of force, and the uncertainty (P-21, P-22, P-32). The stress traces in Fig. 2 rise from 0 to ~0.1 GPa over ~2 V and show a step-like, "unstable" low-stress region (Fig. S1).

**Literature.** The paper cites its scanner paper [47] for the instrument, not for the force calibration.

**Alternatives.** The capacitance can change for reasons other than cantilever bending (thermal drift after the pulse tube is switched off, chip tilt, friction or slip at the contact). Nothing in the paper excludes these at the few-MPa level.

**Standard practice.** A calibrated spring constant (e.g. against a reference load or by resonance), a stated area, and an uncertainty are normally given. The method as described is sound in principle; the absolute stress values carry an unstated and possibly large uncertainty.

**Strongest reading.** Force was inferred from cantilever deflection; relative stress along each sweep is meaningful; absolute values are uncalibrated in the text.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; Fig. 2; Fig. S1
- **Would settle it:** The cantilever calibration (spring constant with uncertainty, method) and the area used.

### A-04: maximum strain ~0.1%

**Claim (verbatim).** "because the maximum stress achieved in this experiment is on the order of 0.1 GPa and the Young’s modulus of strontium titanate is on the order of 100 GPa [52,53], the maximum strain in our pillar is on the order of 0.1%." (p. 5)

**Internal evidence.** 0.1 GPa / 100 GPa = 0.1%: arithmetic correct. Stress carries the calibration gap of A-03.

**Literature.** Hameed et al. [41] give an elastic Young's modulus of ~270 GPa for 0.2% Nb-doped SrTiO3 along a cubic axis at 300 K [C-009]; with that value, 100 MPa gives ≈0.037%. [52,53] were not opened. The order of magnitude is right but the paper's figure is an upper estimate.

**Alternatives.** Domain switching itself would add a non-elastic strain of up to c/a−1 = 0.056% (ref. [54] as cited), comparable to the elastic strain.

**Standard practice.** An order-of-magnitude estimate is acceptable for a statement worded "on the order of".

**Strongest reading.** Maximum elastic strain of a few ×10^-4, i.e. ≤0.1%.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-05: carrier concentration 6.4×10^19 cm^-3

**Check.** Herrera & Sochnikov [37] report "carrier concentration at 300 K ... 6.4 ∙ 10^19 cm^-3" for SrTi1-xNbxO3, x = 0.004 [C-003]. The paper does not say whether its crystal is from the same batch or was measured itself; the nominal composition is the same.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-06: 3-minute stable window

**Claim (verbatim).** "The temperature of the sample stage remained stable for around 3 minutes after the pulse tube was turned off: enough time for one measurement." (p. 5)

**Internal evidence.** Asserted; no temperature-vs-time trace is shown, no thermometer or its location is named (P-34, P-35, P-36). The stage temperature is not the pillar temperature once the pillar is in contact with the SQUID chip.

**Literature.** Not needed.

**Alternatives.** The stage may be stable while the sample (attached via a ~30 μm thinned crystal on a clamp) or the SQUID chip drift.

**Standard practice.** A temperature log over the measurement window and the thermometer used are normally given.

**Strongest reading.** The stage temperature was, by the authors' report, stable for about 3 minutes.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-07: signal represents the pillar's superconducting strength

**Claim (verbatim).** "This susceptibility signal represents the superconducting strength of the material comprising the pillar." (p. 5)

**Internal evidence.** The pickup loop (20 μm diameter) is three times wider than the pillar (6 μm) and sits at the top of a pillar that stands on the superconducting Nb:SrTiO3 crystal at the milled corner (Fig. 1c). The approach curve (Fig. 2, 0–4 V) grows smoothly over several volts of piezo travel from ~50 μm away, unlike the Ti control (Fig. 3), where the signal appears abruptly within the last few tenths of a volt before contact. This suggests that much of the SrTiO3 approach signal comes from material larger or farther away than the 6 μm pillar tip. No estimate is given of how much of the signal is from the pillar versus the base and the surrounding crystal (P-25, P-29), and no field-coil current, frequency or conversion to a volume susceptibility is given (P-23, P-30).

**Literature.** Scanning-SQUID susceptometry measures the mutual-inductance change from all diamagnetic material within roughly a pickup-loop radius; the paper cites [51] for such sensors but does not apply a model.

**Alternatives.** Signal from the base and sample corner; a change in the SQUID–base geometry (chip tilt as the cantilever bends) would change the signal without any change in the pillar.

**Standard practice.** A model of the coupling (or a measurement on a reference geometry) showing what fraction of the signal comes from the pillar.

**Strongest reading.** The signal includes the pillar's diamagnetic response, together with an unquantified contribution from surrounding superconducting material.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; Fig. 2 (approach curves 0–4 V); Fig. 3 (approach curves)
- **Would settle it:** A model or measurement of the pickup-loop coupling to pillar versus base (for example, the signal measured over the base next to the pillar at the same height, and a finite-element mutual-inductance calculation).

## Group A summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-04, A-07
- Registry changes made in this phase: none
