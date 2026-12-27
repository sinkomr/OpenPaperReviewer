# Scrutiny, group A: Devices and mechanics

### A-01: vdW self-tensioned strings

**Check.** SEM in Fig. 1d and the range of frequencies and stresses in Figs. 3b and F.1 show tensioned strings; Ref. [9] describes the self-assembly [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d; C-002
- **Summary:** Devices and tensions are shown, and Ref. [9] documents the process.

### A-02: Dilution and maximum Q

**Claim (verbatim).** "our most highly strained devices exhibit dilution factors up to DQ = Qm /Qint ≈ 30, reaching mechanical quality factors up to Qm = 26 × 10⁶" (p. 4; Fig. F.1)

**Internal evidence.** Fig. F.1 (read at 300 dpi) has points up to Q ≈ 26e6 near 230 and 320 MPa. 26e6/0.91e6 = 28.6, consistent with ≈30. The fitted curve at 320 MPa is about 2.1e7, so the maximum points lie above the model.

**Literature.** Dissipation dilution in strained strings is established [C-004].

**Alternatives.** A linewidth or ringdown artefact at high Q cannot be assessed because the Q measurement method is not stated.

**Standard practice.** How Q was measured, the number of devices and per-point uncertainties are only partly given (P-3, P-12).

**Strongest reading.** Q up to about 26e6 and D_Q about 30 relative to the fitted Q_int.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. F.1
- **Summary:** Fig. F.1 shows Q up to 26e6, and 26/0.91 = 29.

### A-03: Q_int about 1e6 after implantation

**Claim (verbatim).** "we measure an intrinsic material quality factor of Qint ≈ 10⁶ at 4K" (p. 4; SI F)

**Internal evidence.** A one-parameter fit to Fig. F.1 gives (0.91 ± 0.05)e6. Points scatter by about ±25 % around the curve.

**Literature.** The value is the same order as the 4-5 K values in Ref. [9] [C-002].

**Alternatives.** An error in the simulated D_Q would move Q_int in proportion.

**Standard practice.** The D_Q simulation inputs are not given.

**Strongest reading.** Q_int of order 1e6 at 4 K for these implanted strings.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. F.1, SI F
- **Summary:** The fit of about 20 points to Q_int D_Q gives 0.91e6.

### A-04: No degradation from implantation

**Claim (verbatim).** "we measure an intrinsic material quality factor of Qint ≈ 10⁶ at 4K, with no measurable degradation after high-energy ion implantation typically used for SiV formation" (p. 4; also p. 1 and p. 5)

**Internal evidence.** The only test is the comparison in SI F between implanted 217 nm strings and a different Ref. [9] geometry (A-05). No unimplanted string from the same chip and process is measured.

**Literature.** The thickness inset of Fig. 3c of Ref. [9] (electronic grade, 5 K) reads about 1.3e6, 2.8e6 and 6.5e6 at 100, 200 and 400 nm (reading uncertainty about ±20 %) [C-002]. At 217 nm this is about 3e6, three times the 0.91e6 found here.

**Alternatives.** The lower value could come from implantation damage, from processing differences between the two studies, or from width or clamp geometry. Nothing in the paper separates these. Implantation is at masked spots, two of which sit at the clamps where diluted loss concentrates.

**Standard practice.** A matched implanted/unimplanted pair is what this claim needs (P-5).

**Strongest reading.** Implanted strings reach Q_int ≈ 0.9e6 and Q up to 26e6 at 4 K. Whether implantation lowered Q_int is not determined. Not treated as headline: neither title nor abstract states it, and D-03 rests on measured Q, not on this comparison.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI F, Fig. F.1; C-002
- **Would settle it:** Q versus stress for unimplanted and implanted strings of identical geometry from the same chip and process run.
- **Summary:** No matched unimplanted control; the cited thickness data would predict a higher Q_int.

### A-05: Agreement with Ref. [9]

**Claim (verbatim).** "this Qint at 217 nm thickness and 200 nm width is consistent within 20% deviation compared to Ref [9]" (SI F, p. 9)

**Internal evidence.** With the paper's own numbers, 0.91e6 against 1.3e6 is 30 % lower (1.3/0.91 = 1.43). Surface-to-volume ratios 2(1/h + 1/w) are 0.024 nm^-1 (100 × 500 nm) and 0.0192 nm^-1 (217 × 200 nm): a 20 % difference, not the 10 % stated, and in the direction that should raise Q_int here, to about 1.6e6 for surface-limited loss.

**Literature.** Ref. [9] reports Q_int scaling with surface-to-volume ratio and, in its Fig. 3c inset, about 2.8e6 at 200 nm for electronic grade [C-002]. The paper compares with the 100 nm point only.

**Alternatives.** The inset devices may differ in width and finish. Applying the authors' own 10 % surface-ratio allowance in their favour still leaves 0.91 about 22 % below 1.17e6. Ref. [9]'s optical-grade point at 200 nm is lower (about 0.8e6), but these strings are electronic grade.

**Standard practice.** Compare at matched thickness, temperature and grade (P-15).

**Strongest reading.** Q_int here is of the same order of magnitude as in Ref. [9], lower than that work's trend for this thickness.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI F; C-002
- **Would settle it:** The Ref. [9] data at 200-217 nm, electronic grade, 4 K, compared directly, with widths stated.
- **Summary:** 0.91 is 30 % below 1.3, and Ref. [9] gives about 2.8e6 at 200 nm.

### A-06: SiV relaxation damping negligible

**Claim (verbatim).** "the theoretical impact of SiV-induced relaxation damping is also negligible (SI section F)" (p. 4; SI F)

**Internal evidence.** 5 spots × 3-5 SiVs × at most 1e-9 gives at most about 2.5e-8, against 1/Q_int ≈ 1.1e-6.

**Literature.** Not tested against literature.

**Alternatives.** Damage-related loss is a different channel and is covered by A-04.

**Standard practice.** The simulation is not described.

**Strongest reading.** Resonant SiV relaxation damping is small for the stated numbers.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI F
- **Summary:** With tens of SiVs the simulated loss stays well below 1/Q_int ≈ 1e-6.

### A-07: Stress quoted for the 810 kHz mode

**Claim (verbatim).** "mode at 810 kHz (∼ 500 MPa tensioned) is excited" (Fig. 3 caption, p. 4)

**Internal evidence.** σ = ρ(2Lf)^2 = 3515 kg/m^3 × (2 × 200e-6 m × 810e3 Hz)^2 = 3515 × (324 m/s)^2 = 3.69e8 Pa. Removing the stated 2-3 % Duffing shift lowers it to about 350 MPa. The largest clamp stress plotted in Fig. 3b is about 395 MPa.

**Literature.** Standard string relation.

**Alternatives.** A different length for this device would change the result, but 200 µm is the only length given.

**Standard practice.** Not applicable.

**Strongest reading.** The driven device is at about 0.35-0.4 GPa.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3 string formula; Fig. 3 caption
- **Would settle it:** The zero-drive frequency and length of the device in Fig. 3a.
- **Summary:** The paper's own string formula gives about 370 MPa at 810 kHz.

### A-08: Implantation energy

**Claim (verbatim).** "Samples were implanted with Si(29)+ at 90 keV" (SI A, p. 6)

**Internal evidence.** SI H (p. 11) gives depths of ~50 nm (76.5 keV) and ~65 nm (96.5 keV). The strain is evaluated at z0 ≈ 40 nm above mid-plane, while 217/2 − 50 = 58 nm and 217/2 − 65 = 43 nm.

**Literature.** Not applicable.

**Alternatives.** Two separate implant batches could explain both statements, but the paper does not say so.

**Standard practice.** Depth sets the dynamic strain, which is linear in z0.

**Strongest reading.** The implant energies are not unambiguous.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI A and SI H
- **Would settle it:** A table of energies and doses per device.
- **Summary:** SI H gives 76.5 and 96.5 keV, not 90 keV.

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
