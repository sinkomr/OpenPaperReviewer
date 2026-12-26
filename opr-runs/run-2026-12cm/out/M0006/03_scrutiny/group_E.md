# Group E: near alignment

### E-01: dense pattern at alignment, every 60°

**Check.** Figs. 2d, 5a,b and all twelve panels of Fig. S16 show it. Some features reach about ±1.5°, slightly beyond the stated ±1°.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The localized pattern recurs at every alignment shown.

### E-02: difference map shows the variation

**Claim (verbatim).** "Difference map between (a) and (b), highlighting the alignment-localized variation of the optical response." (Fig. 5c caption)

**Internal evidence.** Fig. 5c is dominated by adjacent red and blue vertical stripes, the signature of an offset along the angle axis. Reviewer's check: Figs. 5a,b were converted to values through the colour bar (saturated pixels clip) and correlated over |θ| < 1.5°. Correlation is 0.06 as plotted and 0.42 after shifting b by 0.28°; rms difference falls from 0.29 to 0.23 of the colour range. A real difference remains (0.42, against 0.65 outside |θ| = 2°). The paper does not say how θ = 0 is set.

**Literature.** None needed.

**Alternatives.** A true registry change can mimic a small shift in part of the pattern, but not explain an unknown angle zero.

**Standard practice.** Align the angle axes before subtracting and state the angle uncertainty (P-2).

**Strongest reading.** The two instances differ, by less than Fig. 5c suggests.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a–c, S16
- **Would settle it:** Difference maps after independent angle-zero determination, from the numerical data.
- **Summary:** A sizeable part of the difference map comes from a roughly 0.3° offset between the two angle axes.

### E-03: response strongly registry-dependent

**Claim (verbatim).** "Near alignment, the response becomes strongly registry-dependent" (Abstract)

**Internal evidence.** Registry is never measured, set or varied in the experiment. The evidence is that successive alignments differ (Figs. 5, S16) and that RCWA spectra depend on displacement. In the reviewer's reading of the 12 panels of Fig. S16 (method as E-02, best shift within ±0.8°) the median correlation between pairs is 0.40, but some pairs agree closely (0.83–0.86).

**Literature.** Displacement control of bilayer slab resonances is established in simulation [C-011].

**Alternatives.** Angle-sampling and angle-zero differences (step about 0.1°, fine structure on that scale), contact or gap changes between turns, drift of the probed spot. No repeat at the same registry sets the noise level.

**Standard practice.** Control or measure the offset, or show that returning to the same offset restores the spectrum (P-7, P-8).

**Strongest reading.** The fine structure at alignment varies between successive alignments, and lateral offset, which theory says matters there, is the leading explanation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, S16; C-011
- **Would settle it:** A sweep of lateral offset at θ = 0 with the piezo or XY stage, with the spectrum returning when the offset returns.
- **Summary:** Variation between alignments is shown; its attribution to registry is inferred, not measured.

### E-04: consistent with displacement-activated quasi-BICs

**Claim (verbatim).** "consistent with quasi-bound states in the continuum activated by lateral displacement." (Abstract)

**Internal evidence.** RCWA shows a narrow resonance near a/λ = 0.70 growing from zero with ΔX (Fig. 5e,g). The calculation is normal incidence, one linear polarization in and total reflectance; the measurement is crossed polarizers at NA 0.40. No measured feature is matched to a calculated one, and no linewidth or Q is extracted from data.

**Literature.** Quasi-BICs from symmetry breaking are established [C-006].

**Alternatives.** Ordinary guided resonances that also shift with offset (the paper's own Fig. 5e shows several).

**Standard practice.** Linewidth against the symmetry-breaking parameter, measured (P-9, P-11).

**Strongest reading.** Simulation shows displacement can turn a dark mode bright; the data do not contradict it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Fig. 5e–g; C-006
- **Would settle it:** Measured linewidth of an assigned resonance against a controlled offset.
- **Summary:** Established for the simulation only; no measured feature is identified as a quasi-BIC.

### E-05: incommensurate runout gives a new registry

**Claim (verbatim).** "Since the lateral runout after a 60° rotation is generally incommensurate with the lattice pitch, each return to rotational alignment realizes a different registry configuration" (p. 16)

**Internal evidence.** Runout is not measured at the scale of a = 400 nm. Runout is also not needed: rotating a triangular lattice by 60° about a point P away from a six-fold centre reproduces the lattice translated by (1 − R60)P, so registry changes even with a perfect axis, and then repeats every 360°. Reviewer's reading of Fig. S16, pairs one turn apart: 0.37, 0.34, 0.52, 0.84, 0.83, 0.75 (median 0.64, against 0.38 for other pairs), so several pairs nearly recur.

**Literature.** Geometry.

**Alternatives.** Random runout; non-reproducible contact.

**Standard practice.** Show the predicted recurrence or measure the offset (P-8).

**Strongest reading.** Registry is likely to differ between successive alignments.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 16, Fig. S16
- **Would settle it:** Tracking the lattice offset, and comparing instances 360° apart from the raw data.
- **Summary:** The stated cause was not measured and is not the only source of registry change.

### E-06: moiré period exceeds the interface

**Claim (verbatim).** "In this low-angle regime, the moiré period exceeds the physical dimension of the twisted interface" (p. 16)

**Internal evidence.** L = a/(2 sin(θ/2)) = 22.9 µm at 1°. From Fig. 1e the overlap is about 60–75 µm and the central disk about 33 µm (±5 µm). L exceeds 65 µm only below 0.35°, and 33 µm below 0.7°. It does exceed the roughly 20 µm collection spot for |θ| < 1°.

**Literature.** Ref. 43 studies confinement in finite one-dimensional moiré structures [C-007].

**Alternatives.** "Interface" may mean the probed area.

**Standard practice.** State the contact size.

**Strongest reading.** For |θ| < 1° the period exceeds the probed spot.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e; C-007
- **Would settle it:** The size of the contact region in the measured device.
- **Summary:** True of the collection spot, not of the imaged overlap over the whole ±1° range.

### E-07: dark BIC to quasi-BIC on registry breaking

**Claim (verbatim).** "several resonances acquire substantial optical contrast only at finite lateral displacement, suggesting a transition from a dark BIC to a radiative quasi-BIC upon registry-driven symmetry breaking." (p. 17)

**Internal evidence.** Fig. 5e–g shows the contrast onset. The paper names loss of the mirror Mz as the breaking. At k = 0, symmetry protection against normal-incidence radiation is set by in-plane symmetry (for example C2); a lateral offset removes that too (while keeping inversion through the midpoint), and the substrate and superstrate already break Mz.

**Literature.** Overvig et al. classify quasi-BIC selection rules by the in-plane symmetry broken, and note that a low-index substrate already breaks the vertical mirror "leaving only in-plane symmetries" [C-006].

**Alternatives.** Some dark modes may be interference-type rather than symmetry-protected.

**Standard practice.** Mode symmetry identified, Q against offset (P-9).

**Strongest reading.** Modes dark at zero offset become radiative with offset in the simulation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d–g; C-006
- **Would settle it:** Irreducible representations of the dark modes and Q(ΔX).
- **Summary:** The simulated activation stands; the protecting symmetry is not the mirror plane the text points to.

### E-08: dielectric asymmetry weakly lifts protection

**Check.** The text says "see SI"; no such discussion or calculation was found in the SI.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 17, SI S13
- **Would settle it:** The missing SI passage.
- **Summary:** The referenced SI material is absent.

### E-09: RCWA agrees with COMSOL

**Check.** No benchmark is shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI S13.7
- **Would settle it:** The overlaid spectra.
- **Summary:** The comparison is stated but not shown.

## Group E summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
