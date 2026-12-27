# Group D: Zero-field transport

Re-read before this group: Sec. II.C, Sec. III.D (first part), Fig. 5 (viewed at 600 dpi and read off the axes).

### D-01: Superconductivity retained after patterning

**Claim (verbatim).** "All measured devices exhibited a superconducting transition within the same temperature range, indicating that superconductivity is retained after electron-beam lithography and pattern transfer." (Sec. III.D)

**Internal evidence.** Fig. 5(a): four-terminal R(T) of three patterned and one unpatterned 500-nm-wide strip on HSQ11 all fall to zero on the plotted scale below ~12 K; Fig. 5(b) shows zero-voltage branches at 3.2 K; the HSQ14 device in Fig. 6 is also superconducting (TC = 12.2 K). The residual resistance is not stated numerically (P-23), but the zero-voltage branch in the I-V is unambiguous.

**Literature.** Epitaxial NbN films from the same growth retain high TC at these thicknesses (ref. 7 abstract) [C-009].

**Alternatives.** Superconducting leads shunting a normal patterned region: excluded by the four-terminal configuration and by the field-periodic response of the patterned region (Fig. 6).

**Standard practice.** Four-terminal zero resistance and I-V (P-23, P-26). Done; voltage-tap positions not shown (P-26), which is optional for this claim.

**Strongest reading.** As written, for four devices on HSQ11 and one on HSQ14.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5(a,b), Fig. 6

### D-02: Higher normal-state resistance from reduced cross-section

**Check.** Fig. 5(a) plateaus read as about 2.8 kΩ (unpatterned) and 4.4, 5.0 and 5.8 kΩ (patterned), ratios 1.6-2.0. A square mesh of ~20-nm wires at 70-nm pitch would raise the resistance of the patterned section by roughly a/w ≈ 3 (reviewer's estimate, ignoring node corrections), so the observed ratio implies that the voltage taps include unpatterned lengths or that the effective wire width is larger; the tap geometry is not given (P-27). The qualitative statement holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-03: TC values and no pronounced TC suppression

**Claim (verbatim).** "The extracted transition temperatures are TC = 12.7, 12.8, and 12.6 K for the three patterned devices, respectively, compared with TC = 12.865 K for the unpatterned reference. Thus, the transition temperatures remain close to that of the unpatterned reference, showing that the fabrication and patterning processes did not produce a pronounced suppression of TC." (Sec. III.D)

**Internal evidence.** Reading the fitted curves at half their plateau from Fig. 5(a) (axis 155 px/K at 600 dpi): about 12.5, 12.7 and 12.8 K for the three patterned devices and 12.9 K for the unpatterned one, agreeing with the quoted values within the ~0.1 K reading accuracy. The fits run below the data above ~13.5 K (the data keep rising), which affects R0 + ΔR but barely moves the midpoint. No fit uncertainties are given (P-45); the reference is a single device (P-47). The suppression is at most ~0.3 K (2%).

**Literature.** Not needed.

**Alternatives.** A Si cap or HSQ residue changing TC: not tested, but the effect is bounded by the small difference.

**Standard practice.** TC criterion stated (midpoint of a fit), which is good practice (P-24); uncertainties and more than one reference device would strengthen it (optional).

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5(a), Sec. II.C

### D-04: Switching currents 135 vs 63, 44, 42 µA

**Check.** Fig. 5(b) shows the unpatterned strip switching near 135-140 µA (positive branch) and the patterned ones near 40-65 µA. The paper says positive and negative sweeps were analysed separately (Sec. II.C) but gives one value per device. Ratios 0.31-0.47 are of the order of the conducting-width fraction w/a ≈ 20/70 ≈ 0.3 (reviewer's estimate), consistent with the stated interpretation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-05: Device-to-device variation

**Check.** Fig. 5 shows a spread of RN (4.4-5.8 kΩ, ~30%), TC (~0.3 K) and Isw (42-63 µA, ~50%) among three nominally identical patterned devices on one chip. The observation is shown; the suggested causes are offered as possibilities and not tested (P-48), which the paper does not claim.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group D summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01 (A-01, G-01)
- Registry changes made in this phase: none
