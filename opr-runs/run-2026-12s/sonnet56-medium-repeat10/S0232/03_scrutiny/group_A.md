# Group A: Data and reconstruction

### A-01: measurement temperature and phase

**Check.** 310 K is stated in the main text and supplement, with prior susceptibility and SANS work and an in-situ intensity check cited (Supp. p. 2–3; PDF p. 11–12). The in-situ data are not shown; nothing in the paper conflicts.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Routine condition, stated consistently and tied to prior characterization.

### A-02: neutron wavelength

**Claim (verbatim).** "Tomographic multi-projection small angle neutron scattering (SANS) measurements were performed on GP-SANS at the High Flux Isotope Reactor at Oak Ridge National Laboratory [52, 53] for a wavelength of 8 Å." (p. 3)

**Internal evidence.** The supplement (Supp. p. 2; PDF p. 11) gives a "central wavelength of 10 Å" and says the instrument parameters were the same for all measurements. Both cannot hold.

**Literature.** Not needed.

**Alternatives.** A typographical error in either place. The paper does not say which.

**Standard practice.** One value per setting (P-3).

**Strongest reading.** SANS tomography was done on GP-SANS at 8 or 10 Å.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3; paper: Supp. p. 2
- **Would settle it:** The instrument log value, used in the reconstruction's forward model.
- **Summary:** Main text says 8 Å; the supplement says 10 Å for all measurements.

### A-03: static configuration during rotation

**Check.** Rotating sample and magnet together keeps the field direction fixed in the sample frame (Supp. p. 2), which removes field rotation as a cause of change. Time stability over the count is assumed, not shown; a repeated zero-angle frame would show it. This is a note, not a reason to lower the verdict.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Co-rotation preserves field orientation; time stability is assumed.

### A-04: angular ranges capture the rocking curve

**Claim (verbatim).** "These ranges were chosen to capture the entire rocking curve peak and decay for each sample state." (Supp. p. 3)

**Internal evidence.** No rocking curve, count time or SANS residual is shown for any state.

**Literature.** Not needed.

**Alternatives.** Intensity may remain beyond ±5° in tilt, which is half the rotation range.

**Standard practice.** Show the rocking curves (P-14). This matters because the angular range sets the depth information available (P-24; Topic 1 of 05_methods.md).

**Strongest reading.** Ranges of ±10° and ±5° were measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supp. p. 2–3
- **Would settle it:** Rocking curves for each state on both axes.
- **Summary:** No rocking curves are shown for any state.

### A-05: Zeeman weight matched to magnetization

**Claim (verbatim).** "The selected values of h were chosen such that the average magnetization, ⟨mz ⟩, computed from the reconstruction matched those estimated from DC susceptibility measurements in [4]." (Supp. p. 4)

**Internal evidence.** Neither h nor target and achieved ⟨mz⟩ is given per state. Only the overall range 0 to −0.66 appears.

**Literature.** The method paper [C-001] shows that, for its own data, the defect density of the reconstruction changed with h: branching-plus-segmentation density ran from 220 to 106 µm⁻³ as h went from 0.50 to 0.87. The average ⟨mz⟩ changed too (0.25 to 0.48), which is why matching it matters, and why the matched values need reporting.

**Alternatives.** Not applicable.

**Standard practice.** Report h, ⟨mz⟩ and sensitivity to h (P-13, P-15).

**Strongest reading.** A matching procedure was used.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supp. p. 4; C-001
- **Would settle it:** A table of h, target ⟨mz⟩ and achieved ⟨mz⟩ for each reconstruction.
- **Summary:** The matched values are not reported, and earlier work shows features depend on h.

### A-06: reconstruction volume

**Check.** dx = 2π/(3.3 µm⁻¹ × 128) = 0.01488 µm; 128 dx = 1.90 µm and 512 dx = 7.62 µm, matching the stated volume. This is the grid size, not the resolution.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic agrees with the stated inputs.

## Group A summary

- Verdicts: 3 Supported, 0 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
