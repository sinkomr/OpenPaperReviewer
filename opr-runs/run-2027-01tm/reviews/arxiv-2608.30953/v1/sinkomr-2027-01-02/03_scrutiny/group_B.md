## Group B: SP-FMR

### B-01: polarity reversal

**Check.** Figs. 1b,c and 2a–h show the signal inverting between 0° and 180° at the same field, and Fig. 1d shows it nearly vanishing at 90°. The legends of Fig. 1c,d both read φ = 0° (should be 180° and 90°).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The odd-in-field symmetry is visible in Figs. 1 and 2.

### B-02: fit quality

**Check.** The two-Lorentzian fits follow the data in all panels of Fig. 2; small misfits are visible on the flanks in Fig. 2c,h and do not affect peak heights materially.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fits follow the spectra.

### B-03: bilayer currents about twice the Py reference

**Check.** Printed I_S are 183.9–233.1 nA against 112 nA for one Py(7) film (Fig. 2), a ratio of 1.6–2.1. There is one reference device and no stated replication (P-11).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The printed amplitudes show the stated excess over the single Py reference.

### B-04: the excess is a MoTe2 spin-to-charge contribution

**Claim (verbatim).** "This enhancement clearly indicates an additional spin-to-charge conversion contribution associated with the MoTe2 layer." (§2.1, p. 4)

**Internal evidence.** The excess (≈ 70–120 nA) is clear. But spin absorption by MoTe2 should broaden the Py resonance. Fits to the Fig. 2 image give a full width of about 66 Oe for the Py reference; bilayers range from about 54 to 84 Oe, narrower at 3, 4, 10 and 20 nm and wider at 5, 8 and 15 nm (±5 Oe). No linewidth analysis is given (P-15).

**Literature.** Spin pumping into a spin sink is normally evidenced and quantified by the added damping [C-010].

**Alternatives.** A changed Py self-conversion or rectification signal when Py grows on MoTe2 rather than SiO2 (the resonance field also moves from 1.02 to about 0.98 kOe); a different drive field or linewidth. The Au-spacer sample (129 nA, Fig. 8f) shows that the excess depends on what lies under the Py, which is consistent both with a MoTe2 contribution and with an interface-dependent Py signal. The Co/Py reference subtraction does not test this.

**Standard practice.** Linewidth against frequency, and a control underlayer with weak spin-orbit coupling.

**Strongest reading.** Py on MoTe2 gives about 1.6–2.1 times the current of Py on SiO2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-010
- **Would settle it:** Damping of Py(7) with and without MoTe2 from broadband FMR, with a MgO or SiO2/Cu underlayer control.
- **Summary:** The excess current is real, but no added damping shows spins entering MoTe2 and Py growth changes are not excluded.

### B-05: amplitude independent of thickness

**Check.** Recomputed from the seven printed values (3–20 nm): mean 214 nA, standard deviation 18 nA, linear slope 1.1 ± 1.2 nA/nm. The scatter is far larger than the ±3–5 nA error bars of Fig. 3a (χ² ≈ 180 for 6 degrees of freedom), so sample-to-sample variation dominates and a trend below about 3 nA/nm (2σ) could not be seen. The claim as worded allows for such variation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** No trend in raw amplitude; device scatter of about 9% dominates the quoted errors.

### B-06: large, thickness-independent conversion and torque efficiencies (abstract)

**Claim (verbatim).** "Thickness-dependent measurements reveal large spin-to-charge conversion and spin-torque efficiencies that are essentially independent of MoTe 2 thickness" (Abstract)

**Internal evidence.** For spin-to-charge conversion only a raw peak current is shown (Fig. 3a). No efficiency (θ_SH or λ_IREE) is computed, and the current is not normalized to the injected spin current, which depends on linewidth and rf field; digitized widths vary from about 54 to 84 Oe between devices (P-14). For spin torque see E-02: the plotted ξ_FMR does not follow from the printed amplitudes.

**Literature.** Extraction of a conversion efficiency from spin pumping uses the damping increase and the cone angle [C-010].

**Alternatives.** Thickness independence of a current also follows from a Py-side signal, from a bulk diffusion length below about 1 nm, or from compensation between linewidth and efficiency.

**Standard practice.** Spin current from measured damping and rf field, then efficiency per thickness.

**Strongest reading.** The raw SP-FMR peak current shows no trend with MoTe2 thickness from 3 to 20 nm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-02
- **Basis:** paper: Figs. 2, 3a, 7a
- **Would settle it:** Conversion efficiency per thickness from measured damping and rf field.
- **Summary:** Only the raw current is shown to be thickness independent; no conversion efficiency exists and the torque part fails (E-02).

### B-07: resonance field and linewidth unchanged

**Check.** Digitized from Fig. 2: H_r is 1.02 kOe for Py, 0.97–0.99 kOe for most bilayers and 1.04 kOe at 8 nm; full widths range from about 54 to 84 Oe (±5 Oe). The values are similar in order of magnitude but not unchanged.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Would settle it:** A table of fitted H_r and ΔH.
- **Summary:** Resonance field and width vary by roughly 7% and 50% between devices.

### B-08: Pt spin diffusion length 1.1 nm

**Claim (verbatim).** "Fitting the data in Fig. 3(b) with 𝐼𝑃𝑒𝑎𝑘 ∝ tanh(𝑡𝑃𝑡 /2𝜆𝑆 ) yields a spin diffusion length of 𝜆𝑆 = (1.1 ± 0.1) nm." (p. 5)

**Internal evidence.** The stated function has no offset, yet the curve starts at the Py value (112 nA). Read from the drawn curve (≈ 111, 181, 221, 240, 249 nA at 0, 1, 2, 3 nm and saturation), offset + A·tanh(t/2λ) gives λ ≈ 0.9 nm at all three points, not 1.1 nm. The Pt spectra (Fig. A.3) are absent.

**Literature.** Not needed for the check.

**Alternatives.** The drawn curve and the label may come from different fit runs.

**Standard practice.** State the full fit function and fit parameters (P-10).

**Strongest reading.** λ of about 1 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** The fit function, offset and parameter values.
- **Summary:** The drawn curve corresponds to about 0.9 nm and the offset used is not stated.

### B-09: interface or short length scale

**Check.** This sentence names both readings the data allow: an interface, or a length shorter than the range studied. With Pt's own λ of about 1 nm, a bulk process with a similar length would also look flat from 3 nm up.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Correctly hedged statement of what a flat dependence allows.

## Group B summary

- Verdicts: 5 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05, B-06
- Registry changes made in this phase: none
