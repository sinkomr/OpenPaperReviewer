# Group B

### B-01: Fast change then plateau

**Check.** Fig. 2a shows a prompt spike, a sub-ps to few-ps change and a slowly varying level to about 20 ps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in the plotted traces.

### B-02: Valley at 0.56 ± 0.04 mJ/cm2 in polarimetry

**Claim (verbatim).** "It is interesting to observe a valley-like fluence-dependence with a threshold of 0.56 ± 0.04 mJ/cm2 at all representative delay times." (p. 3, Fig. 2b)

**Internal evidence.** Fig. 2b has a smooth valley at all five delays. Digitized from the 400 dpi crop, a parabola through the three lowest points puts the minimum at 0.50, 0.46, 0.42, 0.42 and 0.40 mJ/cm2 for 2.5 to 12.5 ps (about ±0.03). None reaches 0.52. No method for obtaining 0.56 or ±0.04 is given; the curves are labelled guides to the eye. The points are spaced 0.1 mJ/cm2 apart.

**Literature.** No outside source is involved.

**Alternatives.** A smooth minimum arises from two contributions of opposite slope, for example a saturating negative term and a rising positive term, with no threshold.

**Standard practice.** A stated definition of threshold, a fit and its uncertainty (P-2).

**Strongest reading.** Δθ against fluence has a minimum near 0.4 to 0.5 mJ/cm2 at each delay.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** The definition and fit that give 0.56, with the tabulated data.
- **Summary:** A valley is present, but at 0.40 to 0.50 mJ/cm2, not at 0.56 ± 0.04.

### B-03: Δθ proportional to P squared

**Claim (verbatim).** "∆θ ∝|P |2" (p. 3)

**Internal evidence.** Δθ is a pump-induced change and is zero without pump (Fig. 2b, first point, before offsets), while P is not zero. The relation can only hold for differences: Δθ proportional to P(F)^2 - P(0)^2.

**Literature.** Follows from the equilibrium relation [C-004] if carriers are negligible.

**Alternatives.** Carrier anisotropy (A-04).

**Standard practice.** The static rotation and calibration would fix the proportionality (P-13).

**Strongest reading.** If only the order parameter changes, Δθ tracks the change of P^2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3, Fig. 2b
- **Would settle it:** Write the relation for the change and give the static rotation.
- **Summary:** As written it cannot hold; it holds at most for the change in P squared, subject to A-04.

### B-04: Polarization falls to near zero

**Claim (verbatim).** "the in-plane ferroelectric polarization first decreases to a near-zero minimum" (p. 3)

**Internal evidence.** For a 45° probe the rotation is A/4 rad, A = (R_perp - R_par)/R; Fig. 3b gives A about 0.023 unpumped, 5.8 mrad. That is a bulk value, while the pump changes a layer about 31 nm deep (p. 3). With an assumed 800 nm probe and n = 2.36, removing all anisotropy in an exponential layer changes the signal by about 57% of it, 3.3 mrad (84% at 400 nm). Fig. 2b changes by at most 0.88-0.98 mrad, three to five times less. At 0.30 mJ/cm2, Fig. 3b implies -3.2 mrad and Fig. 2b shows -0.8 to -0.9. Fig. 3 itself (b, c, and the 90% drop in d) is compatible with a large surface suppression; Fig. 2b is not, unless wavelength, spot or calibration differ.

**Literature.** [26] measures a 10% drop in SHG intensity of a BaTiO3 film at 2.7 mJ/cm2 with 266 nm pumping, a few percent in polarization [C-001]; a film differs from a crystal, so this is a comparison of scale only.

**Alternatives.** A calibration factor in the polarimeter; different probe wavelengths or spots in Figs. 2 and 3; a competing carrier response; a non-exponential suppression profile. The paper addresses none of these.

**Standard practice.** Calibrated static rotation on the measured spot; an order-parameter-specific probe (P-6, P-10, P-13).

**Strongest reading.** The optical anisotropy changes non-monotonically with fluence and, in the reflectometry, is strongly reduced near 0.6 mJ/cm2. A near-zero polarization is not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 3b, 3d; p. 3
- **Would settle it:** SHG or diffraction at the same fluences on the same crystal, or a calibrated polarimeter trace with the static rotation at the same probe wavelength.
- **Summary:** Polarimetry and reflectometry disagree on the size of the change by a factor of several, so a near-zero polarization is not established.

### B-05: Recovery above the valley

**Check.** Δθ returns towards zero at high fluence (about -0.07 mrad at 2.2 mJ/cm2 for 7.5 ps), so the recovery of the signal is shown. Reading it as recovery of P needs A-04. Fig. 3d at 2.2 mJ/cm2 recovers to only about two thirds of its 0.05 mJ/cm2 value, so the two readouts differ in size.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 3d
- **Would settle it:** An order-parameter-specific probe above the valley.
- **Summary:** The signal recovers; that P recovers is not separately shown.

### B-06: Phase transition proposed

**Claim (verbatim).** "we propose that the threshold-like behavior may involve a phase transition" (p. 3)

**Internal evidence.** A smooth minimum in one optical signal. The number of unit cells under the probe (2e11) shows the signal is macroscopic, not that a transition occurred; domains or a spatial fluence profile can also average.

**Literature.** [22] and [23] predict non-polar states in calculation [C-002] [C-008].

**Alternatives.** Competing contributions of opposite sign; domain disorder; carrier response.

**Standard practice.** A symmetry probe (SHG, diffraction), and a non-analytic or critical feature such as threshold scaling or slowing down (P-6).

**Strongest reading.** A phase transition remains a possibility to test.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. 2b
- **Would settle it:** SHG polarimetry or diffraction across the valley.
- **Summary:** Stated tentatively; nothing shown distinguishes a transition from a smooth crossover or cancellation.

### B-07: Valley unchanged across delays

**Check.** The valley is present at all five delays, but its fitted position drifts from 0.50 (2.5 ps) to 0.40 mJ/cm2 (12.5 ps), slightly more than the reading uncertainty. Traces in Fig. 2a end near 20 ps, so "tens of picoseconds" is at the edge of the data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 2b
- **Would settle it:** Fit each delay and report the minima with uncertainties.
- **Summary:** Shape persists; position drifts by about 0.1 mJ/cm2.

## Group B summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04
- Registry changes made in this phase: none
