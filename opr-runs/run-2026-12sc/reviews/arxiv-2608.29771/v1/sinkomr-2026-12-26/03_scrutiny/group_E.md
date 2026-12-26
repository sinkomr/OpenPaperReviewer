# Phase 3: Group E, In-plane fields and simulation

### E-01: Five times larger in-plane

**Claim (verbatim).** "This is about five times larger than the maximum switching current observed during out-of-plane field sweeps." (Results, p. 5)

**Internal evidence.** Fig. 5a peak ≈ 130 ± 10 nA; Fig. 2d switching ≈ 33 nA, ratio ≈ 4. Fig. S4d at 0 V: 82/21 ≈ 3.9. With the stated 100 nA the ratio is 3.

**Literature.** Not applicable.

**Alternatives.** Different criteria or cooldowns.

**Standard practice.** State the criterion.

**Strongest reading.** In-plane maximum exceeds out-of-plane by a factor of 3-4.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; paper: Fig. 2d; paper: Fig. S4d
- **Would settle it:** Both values with a stated criterion.
- **Summary:** The plotted data give a ratio of about three to four, and the in-plane maximum is nearer 130 nA than 100 nA.

### E-02: Evidence for multidomain remanence

**Claim (verbatim).** "The difference in maximum switching current between the out-of-plane and in-plane field sweeps provides further evidence that the contacts do not necessarily relax into a purely uniform in-plane magnetized state at zero applied field." (Results, p. 5)

**Internal evidence.** The z data at Bcomp are not at zero applied field.

**Literature.** Orbital pair breaking differs between axes, as the paper notes on p. 5.

**Alternatives.** Residual non-uniform z field at compensation; different cooldown.

**Standard practice.** Zero-field comparison after stated z and in-plane histories.

**Strongest reading.** The z-history data keep a non-uniform field.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 5a
- **Would settle it:** Ic at zero field after z saturation and after in-plane saturation in one cooldown.
- **Summary:** The two sweeps differ in field axis as well as magnet state, and no magnetization state is measured.

### E-03: Sign of in-plane shifts

**Claim (verbatim).** "for By sweeps the shift has the opposite sign, while for Bx sweeps the compensation field remains close to zero." (Results, p. 5)

**Internal evidence.** All in-plane maps carry rightward arrows. By features sit at about +0.09, +0.05 and +0.02 T; Bx features near zero.

**Literature.** Not applicable.

**Alternatives.** A static offset, far too small to give 0.09 T. A By response asymmetric about zero implies a magnetized state (time-reversal symmetry), so the mirrored result is expected on the reverse sweep, though not shown.

**Standard practice.** Both sweep directions (P-19).

**Strongest reading.** For upward sweeps, By maxima are at positive field and Bx maxima near zero.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a-c
- **Would settle it:** Downward Bx and By sweeps for the three devices.
- **Summary:** The offsets are shown for upward sweeps (Figs. 5a-c); the mirrored downward result is expected by symmetry but not shown.

### E-04: By regime with slope above 1/alpha

**Claim (verbatim).** "during By sweeps the condition dM/dB > 1/α can be satisfied, corresponding to regime 2 of the effective field model" (Results, p. 6)

**Internal evidence.** Three crossings are predicted and one is seen; the paper attributes the missing ones to stray-field inhomogeneity (p. 6), untested. The positive offset on an upward sweep must be the middle or upper crossing. The text says regime 2 is in Fig. 4c; it is Fig. 3c.

**Literature.** Not applicable.

**Alternatives.** A feature set by the domain state near the coercive field rather than by cancelling a uniform y field. Any cancellation needs Bcomp = αM ≤ αM_s. For long electrodes magnetized along y only the far ends carry magnetic charge, giving a gap field of a few percent of µ0M (own estimate), so αM_s would be ~0.01 T, well below the 0.09 T seen.

**Standard practice.** Magnetization data or micromagnetics.

**Strongest reading.** A positive offset whose cause is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; paper: S5
- **Would settle it:** By sweeps in both directions with a micromagnetic model of the electrodes.
- **Summary:** The predicted extra crossings are not seen, the offset exceeds what a thin-film y stray field is likely to give, and no magnetization data test the regime.

### E-05: 2D top view for thin films

**Claim (verbatim).** "the two ferromagnetic leads were modeled using a top-view 2D geometry consisting of two rectangles, which provides an excellent approximation for thin films." (Supplement S5)

**Internal evidence.** 2D in xy means invariance along z. For a film of thickness t, the gap-centre field of x-magnetized edges, (2µ0M/π)·arctan(t/g), is identical to that of z-magnetized edges, so αx ≈ αz ≈ 0.13 µ0. Fig. 5e gives ≈0.35 T at 6e5 A/m, αx ≈ 0.46 µ0.

**Literature.** Textbook magnetostatics (own derivation, checkable).

**Alternatives.** The authors could say Fig. 5e is used only for signs (p. 6). But the By offsets (0.02-0.09 T) need a stray field at least that large. Ni overlapping the flake changes the geometry, not this: in any cross-section uniform along y, x and z coefficients are equal in size at every point outside the magnets.

**Standard practice.** A 3D simulation.

**Strongest reading.** Signs may be right; in-plane magnitudes are not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: S5; paper: Fig. 3b; paper: Fig. 5e
- **Would settle it:** 3D simulation with the real thickness and lengths.
- **Summary:** A top-view 2D model is one of infinitely thick bars; its x-field coefficient is over three times the paper's own cross-section z value, which it should match.

### E-06: Signs confirmed by simulation

**Claim (verbatim).** "Magnetization along the y-axis generates a magnetic field at the position of the 2DEG opposite to the magnetization direction, similar to the out-of-plane case, whereas magnetization along the x-axis produces a field in the same direction" (Results, p. 6)

**Internal evidence.** Across the gap (x) the field is along M; along the gap (y) the return field opposes M. Fig. 5e labels y positive and x negative (see E-07).

**Literature.** Standard magnetostatics.

**Alternatives.** None.

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d
- **Summary:** The signs follow from magnetostatics for this geometry, although the legend of Fig. 5e shows the reverse.

### E-07: Fig. 5e confirms behaviour

**Claim (verbatim).** "Finite-element simulations of the magnetic field distribution and the resulting effective field, shown in figure 5(e), confirm this behavior." (Results, p. 6)

**Internal evidence.** Legend: blue B2DEG^y rises with M; orange B2DEG^x falls.

**Literature.** Not applicable.

**Alternatives.** Swapped legend labels.

**Standard practice.** Matching legend.

**Strongest reading.** The physics in the text is right; the figure legend is not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5e
- **Would settle it:** A corrected legend.
- **Summary:** As labelled, Fig. 5e shows y parallel and x antiparallel, the opposite of the text.

### E-08: Engineerable anisotropy

**Claim (verbatim).** "anisotropic magnetic hysteresis of the switching current can be engineered through the geometrical design of the contacts." (Results, p. 6)

**Internal evidence.** All three devices share the same electrode layout; no geometric variable is changed.

**Literature.** Shape anisotropy makes the expectation reasonable.

**Alternatives.** The x-y difference within one geometry may reflect shape anisotropy, as the paper argues; flake-to-flake differences.

**Standard practice.** Vary aspect ratio.

**Strongest reading.** A plausible design proposal.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5a-c, S1
- **Would settle it:** Devices with different electrode aspect ratios, swept both ways.
- **Summary:** Only one contact geometry was made, so the effect of changing it is not shown.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
