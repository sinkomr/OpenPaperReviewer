# Group A: Device and electrical characterization

Passages re-read: p. 3–4; Fig. 1 (rendered at 110 and 300 dpi, panels d–f inspected).

### A-01: Flake thickness 36 nm

**Claim (verbatim).** "Atomic force microscopy (AFM) gives a flake thickness of 36 nm (Supporting Information, section S2)." (p. 3)

**Internal evidence.** The only evidence is SI S2, which was not supplied and is not attached to the arXiv record. No AFM image or profile appears in the main text, and no uncertainty is given.

**Literature.** Not applicable.

**Alternatives.** Thickness of hBN-capped flakes by AFM can be biased by the hBN layer or by residues if measured through or next to the cap; nothing in the main text shows where the step was taken.

**Standard practice.** An AFM line profile across the bare flake edge with its uncertainty (P-46). Not visible here.

**Strongest reading.** The authors report a 36 nm thickness from AFM; it cannot be checked.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; SI S2 not supplied
- **Would settle it:** the AFM height profile of the measured flake (SI S2).

### A-02: Bridge geometry

**Check.** The 8 µm length is the CPW electrode gap by design (Fig. 1c inset), and the micrograph (Fig. 1b) shows a narrow flake across a tapered gap. The width 0.9–1.0 µm is stated without a scale bar or a stated method (P-47); the quoted range is consistent with the l/w ≈ 8.4 used later (8/0.95 = 8.4). The routine geometry is accepted; its 10% width range propagates to R□.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-03: Tc and RN from R(T)

**Check.** Fig. 1e shows a sharp transition with onset near 13–14 K and a logistic fit; the plateau above Tc sits at ≈3.8–3.9 kΩ, matching RN ≈ 3.9 kΩ. Tc agrees with the independent Ic(T) fit (13.3 ± 0.2 K, A-07) and with bulk values for this composition. Measurement current for R(T) is not stated (P-34), a minor omission.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-04: Contact resistance taken as the residual resistance

**Claim (verbatim).** "Subtracting the contact resistance Rc ≈ 0.4 kΩ, taken as the residual resistance below Tc in Figure 1e, leaves a microbridge resistance of ≈3.5 kΩ." (p. 4)

**Internal evidence.** Fig. 1e shows a flat residual of ≈400–450 Ω below ≈10 K, so Rc ≈ 0.4 kΩ is a fair reading of the plot and 3.9 − 0.4 = 3.5 kΩ is correct. However, the two-probe I–V (Fig. 1d, inspected at 300 dpi) does not show a 0.4 kΩ ohmic branch: at 3.7 K the low-voltage branch is curved and reaches Ic ≈ 25 µA only at roughly 15–20 mV, an average of ≈0.6–0.8 kΩ, with differential resistance growing with current. So either the contacts are non-ohmic, or part of the bridge dissipates before the switch. The four-probe zero-resistance evidence is on a different flake (SI S3, not supplied).

**Literature.** Not needed.

**Alternatives.** Part of the 0.4 kΩ residual could belong to the bridge (a weak or non-superconducting section) rather than the contacts; the main text cannot exclude this for Device 1.

**Standard practice.** Show that the contacts are ohmic under the conditions of use, or measure Device 1 in four-probe (P-32, P-48). The paper names the two-probe configuration as a main limitation (p. 9).

**Strongest reading.** The residual resistance below Tc is ≈0.4 kΩ at low current; attributing all of it to frequency-independent, current-independent contacts is an assumption that Fig. 1d does not bear out at currents near Ic.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; Fig. 1e; p. 9 limitations
- **Would settle it:** a four-probe or contact-end-resistance measurement on Device 1, or the I–V of the contacts alone across the current range up to Ic.

### A-05: Sheet resistance and resistivity

**Check.** Recomputed: 3.5 kΩ / 8.4 = 417 Ω/□; ρ = 417 Ω × 36 × 10⁻⁷ cm = 1.50 × 10⁻³ Ω cm = 1500 µΩ cm. Both agree. The values inherit the uncertainties of A-02 (≈±5% in w), A-04 (assignment of the residual) and A-01 (thickness, unseen; affects ρ only). No uncertainty is quoted (P-18).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-06: Ic, Ir and hysteresis

**Check.** Fig. 1d shows at 3.7 K a switch near 25 µA followed by a near-horizontal current plateau, and the separation between branches shrinks with temperature until the 10.1 K curve shows only a rounded kink near 12 µA, consistent with "nearly equal" Ic and Ir. Ir/Ic = 21.8/24.8 = 0.879, matching 0.88. The individual sweep directions cannot be distinguished in the figure, but the values are plausible readings. Ic criterion (P-52) is implicit (the switch).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-07: Ic(T) fit

**Check.** Fig. 1f data fall smoothly from ≈25 µA to ≈4 µA at 12.5 K, and the dashed curve passes through them. The fit is empirical (exponent p free), and zeros at 13–14 K are plotted as data; Tc = 13.3 ± 0.2 K agrees with R(T) within uncertainties. Recomputed check: Ic(10.1 K) = 27.2 × [1 − (10.1/13.3)²]^0.97 = 11.8 µA, consistent with "≈11 µA (≈0.9 Ic)" in Fig. 4d.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-08: Single effective gap from the BCS ratio

**Check.** 1.764 × kB × 13.1 K = 1.764 × 1.129 meV = 1.99 meV (agrees). The paper states it adopts a single effective gap "for simplicity" despite two optical gaps of ≈2.5 and 5.1 meV [25]; the record of [25] matches and carries a Publisher's Note (not opened, [C-022] unverified). As an order-of-magnitude input for Lk and photon-to-gap ratio (2.33 eV / 2 meV ≈ 1170, "roughly three orders of magnitude") it is adequate.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group A summary

- Verdicts: 6 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-04, A-05, A-06, A-08 (B-06, E-02, E-05)
- Registry changes made in this phase: none
