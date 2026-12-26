## Group F: Energy, comparisons and significance

### F-01: 1.5 fJ per bit at 1 ns

**Claim (verbatim).** "the potential of an ultralow write power of 1.5 fJ/bit at 1 ns pulse width for a typical industrial-level device dimensions" (Abstract; Conclusion; Fig. 4b)

**Internal evidence.** No nanosecond pulse or nanoscale device was measured. The number is Eq. (2) with Ic = 4.0 mA (the right-cross Ic0), w0 = 2 μm, L = 100 nm, w = 50 nm, and reproduces only with d = 4 nm and Pt conductivity: (2000 A/m)^2 x 5e-15 m2 x 1e-9 s / (3.3e6 x 4e-9) = 1.5e-15 J. This puts all the current through the Pt resistance; a parallel Pt/FGT bilayer gives 0.8 fJ (1.0 fJ with 4.6 mA), so that choice is conservative by about 2. The larger issues are Ic0 itself (E-01; refit would raise the energy about 1.8-2 times), Eq. (1) used at τ = τ0 where thermal activation does not apply, linear scaling of a multidomain micrometre result to a 50 nm bit, and use of a switching that reverses a few percent. The measured pulses were 67-400 μs; with an assumed 150-200 Ω device path, 3 mA for 200 μs is about 0.3 μJ.

**Literature.** Ref. 55 shows Jsw rising steeply at sub-ns to ns widths [C-002].

**Alternatives.** Not applicable (projection).

**Standard practice.** P-16, P-17. A measured nanosecond switching is needed for "potential" to be quantitative.

**Strongest reading.** A back-of-envelope scaling estimate under stated idealizations.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-01
- **Basis:** paper: Eqs. (1), (2), Fig. 3d; C-002
- **Would settle it:** Nanosecond switching of a sub-100 nm Fe3GaTe2/Pt bit with measured energy.
- **Summary:** An extrapolation over five decades in time and about forty-fold in width; not established.

### F-02: 40 times below W/CoFeB

**Claim (verbatim).** "40 times lower than the industrially optimized W/FeCoB device" (Abstract; p. 4)

**Internal evidence.** Inputs for the W/CoFeB energy (thickness, conductivity) are not stated. Using ref. 55's own values (290 μA for 1 ns and a 50 nm track, ρ = 160 μΩ cm, 3.5 nm W) on the same 100 x 50 nm channel gives E = I^2 R τ = (2.9e-4)^2 x 914 Ω x 1e-9 = 77 fJ, about 50 times 1.5 fJ; with the paper's W conductivity 3e5 S/m about 110 times.

**Literature.** Ref. 55 values are measured on fabricated 60 nm MTJs at ns and sub-ns pulses with Δ = 48 [C-002]; its "jc0 = 1.3e8" matches its measured 1 ns density (126 MA/cm2), not a zero-temperature value.

**Alternatives.** A measured nanoscale value against an unmeasured extrapolation from a different material and device.

**Standard practice.** P-17, P-12.

**Strongest reading.** If the extrapolation held, the projected energy would be lower than W/CoFeB.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** F-01
- **Basis:** paper: Eq. (2); C-002
- **Would settle it:** Measured ns write energy on like-for-like bits of equal Δ.
- **Summary:** Compares an unestablished projection and unstated inputs with measured devices.

### F-03: why Pt beats W

**Check.** Pt is more conductive than W. The 1.6e6 (ħ/2e) S/m spin Hall conductivity is reached in Pt/NiO stacks [C-008], not measured at this Pt/FGT interface. The authors' cited review estimates β-W write power at only 1.4 times clean-limit Pt [C-007], so the size of the advantage depends strongly on the Pt quality.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007; C-008
- **Would settle it:** Harmonic Hall measurement of this device.
- **Summary:** Direction plausible; the torque efficiency of this interface was not measured.

### F-04: magnetization as a reason for low power

**Check.** Switching current scales with the areal moment Ms t. The paper's numbers give 200 x 37 = 7400 against 1300 x 1 = 1300 (emu/cm3 x nm): the Fe3GaTe2 bit carries about 5.7 times more moment per area, the opposite of an advantage. (The 200 emu/cm3 room-temperature value was not located in ref. 15, which quotes 417 at 3 K [C-009].)

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 1, 4; C-009
- **Would settle it:** Compare Ms t Hk of the two bits.
- **Summary:** By areal moment the FGT bit is heavier, not lighter.

### F-05: orders of magnitude below 2D transistor logic

**Claim (verbatim).** "3-5 orders of magnitude smaller than van der Waals semiconductor-based charge transistor logic devices (typically 1-100 pJ/bit)" (Conclusion)

**Internal evidence.** Compares the projected 1.5 fJ with measured chip-level figures.

**Literature.** Ref. 58 reports 0.644 pJ per bit programming energy of a 2D flash memory, below the quoted 1 pJ floor and not logic [C-010]; ref. 59 reports switching energy of about 100 pJ for a 2D CMOS computer [C-011, abstract].

**Alternatives.** Differences in node size and integration level.

**Standard practice.** P-9.

**Strongest reading.** The cited 2D electronics report about 0.6-100 pJ on measured circuits.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** F-01
- **Basis:** C-010; C-011
- **Would settle it:** Like-for-like measured energies.
- **Summary:** Projection for an unbuilt bit against measured chips; one cited figure is below the stated range.

### F-06: potential for dense, ultralow-power, scalable computing

**Claim (verbatim).** "These results suggest a great potential of van der Waals magnets in dense, ultralow-power, scalable in-memory computing technologies" (Abstract; Conclusion)

**Internal evidence.** One exfoliated flake device with 2 μm features; no scaled, repeated, endurance or speed data.

**Literature.** Wafer-scale FGT/Pt switching at sub-ns widths has been reported by others with a graded film [C-004, abstract].

**Alternatives.** Not applicable.

**Standard practice.** P-10, P-13.

**Strongest reading.** A room-temperature field-free partial-switching logic proof of principle that motivates further work.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1-4; C-004
- **Would settle it:** Array of patterned, grown-film devices with full switching, ns pulses and endurance.
- **Summary:** Prospect only: density, power and scalability are not demonstrated.

## Group F summary

- Verdicts: 0 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01
- Registry changes made in this phase: none
