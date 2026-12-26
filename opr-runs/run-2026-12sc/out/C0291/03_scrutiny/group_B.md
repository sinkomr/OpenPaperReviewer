# Group B: TLS and device geometry (devices A-C)

### B-01: upshift shrinks with overlap

**Claim (verbatim).** "We find that the magnitude of the frequency upshift decreases with increasing overlap area, indicating that TLS coupling is sensitive to the local electric-field distribution" (p. 4)

**Internal evidence.** Fig. 3b: rise by 1.5 K of about 4.3e-4 (A), 2.7e-4 (B), and a maximum of 0.6e-4 (C) before turning down. Part of C's small value is the competing downturn, but its TLS curve (Fig. S5c) is also the smallest. Flakes also differ in thickness (200, 328, 111 nm) and frequency (6.9 to 5.6 GHz).

**Alternatives.** Device-to-device differences in interface quality; three devices cannot separate these (P-11).

**Strongest reading.** In three devices the upshift falls monotonically with overlap; a field-distribution cause is plausible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, Table S1
- **Would settle it:** repeat devices at one area, or one flake trimmed to several areas.
- **Summary:** Monotonic trend in three devices that also differ in thickness and frequency.

### B-02: quality of the QP plus TLS fit

**Claim (verbatim).** "The model reproduces the measured behavior well" (p. 4)

**Internal evidence.** Fig. S5: B and C follow the model to within about 0.2e-4. A misses at low temperature: near 0.15 K the model is about -0.75e-4 and the data about -0.15e-4, and it stays about 0.6e-4 to 0.8e-4 off up to 0.4 K. The prefactor A of Eq. (16) is not reported; Δ0 = 479, 1449, 503 carry no units and vary threefold for one material; no uncertainties are given for Δ0 (P-14).

**Literature.** The TLS frequency form is standard [C-013].

**Alternatives.** A second low-temperature contribution in A.

**Strongest reading.** A two-component form describes B and C well and A only above about 0.6 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5; Eqs. 15-17
- **Would settle it:** residuals, all fit parameters with units and uncertainties.
- **Summary:** Good for B and C; clear misfit for A below 0.5 K; gap parameters not interpretable.

### B-03: QTLS rises with area

**Check.** Fig. S5 gives 884, 1776, 4293 for A-C. The ordering follows the visible upshift amplitudes, so it survives the misfit in A, although A's value is uncertain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, Fig. S5
- **Summary:** Fitted QTLS increases across the three devices.

### B-04: Ceff linear in flake size

**Claim (verbatim).** "The resulting capacitance Ceff increases approximately linearly with flake size" (p. 4)

**Internal evidence.** Table S1: increments are 2.0e-3 pF/µm² from A to B, 0.92e-3 from B to C and 4.1e-3 from C to D. Ceff per series-combined area (from the two plate areas) is 6.4, 5.8, 6.4 and 7.8 mF/m². Ceff is a calculated parallel-plate value whose permittivity is said to be calibrated per device by the reference frequency, a step that is not described (P-3).

**Strongest reading.** Ceff increases with flake area.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1, Fig. 3c
- **Would settle it:** the plate formula inputs (thicknesses, permittivities) per device.
- **Summary:** Monotonic but not linear; calculated, not measured.

### B-05: frequency lowered by capacitive loading

**Claim (verbatim).** "larger flakes predominantly increase the effective capacitance, resulting in a lower base-temperature resonance frequency consistent with capacitive loading" (p. 4)

**Internal evidence.** fres falls 6.91, 6.31, 5.60 GHz as Ceff rises: the direction is right. Recomputing with the paper's Eq. (7), -ax = tan x, a = Ceff/(C'l), taking Z0 = 50 Ω and the hybrid line length equal to the reference quarter-wave length (both assumed, neither stated), gives 6.70, 5.72, 5.17 GHz for A-C and 5.08 GHz for D, against measured 6.91, 6.31, 5.60, 5.14 GHz (-3, -9, -8, -1 %). A positive series Lk lowers the computed values further. Matching each device would need Z0 = 42, 25, 21, 39 Ω at that length.

**Alternatives.** Line lengths that differ per device, or smaller capacitances than listed.

**Strongest reading.** Frequency falls monotonically with overlap, qualitatively as capacitive loading predicts. The listed values do not reproduce it quantitatively under the stated model and these assumptions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S1, Eqs. 5-7
- **Would settle it:** Z0, each line length, and the computed beside the measured frequency.
- **Summary:** Right trend; quantitative model with listed Ceff misses by up to 9% under stated assumptions.

### B-06: geometry isolates the intrinsic response

**Claim (verbatim).** "By engineering the device geometry to suppress parasitic two-level-system losses that dominate dissipation in microwave circuits, we isolate the intrinsic material response." (Abstract)

**Internal evidence.** The dispersive TLS upshift shrinks from A to C (Fig. 3b) and is not visible in D (Fig. 4d). Loss does not follow: Table S1 lists Qint = 12510, 21507, 10680 and 2803 for A, B, C, D. The device used for the headline has the largest overlap and the lowest Qint, about 4 to 8 times below the others. No power dependence of loss, the usual TLS signature, is shown for D (P-14). Residual TLS in D is not fitted or bounded.

**Literature.** TLS shifts and their temperature form are established [C-013]; that does not say what causes the remaining loss here.

**Alternatives.** D's loss may come from the flake (quasiparticles, subgap states), the interface or heating. Each would also affect whether the frequency shift is "intrinsic". Nothing separates them (P-5).

**Standard practice.** Showing isolation would normally need a loss and frequency budget: TLS bound from power dependence, a flake-free or conventional-superconductor control with the same geometry, and reproduction in a second large-overlap device.

**Strongest reading.** Larger overlap reduces the TLS-type dispersive upshift in this device series. It is not shown that TLS loss is what was reduced in D, or that what remains is intrinsic.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table S1, Fig. 3b, Fig. S6
- **Would settle it:** power- and temperature-dependent Qint for A-D and a second large-overlap device.
- **Summary:** TLS upshift shrinks with area, but device D has the lowest internal Q and no isolation test.

## Group B summary

- Verdicts: 1 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05
- Registry changes made in this phase: none
