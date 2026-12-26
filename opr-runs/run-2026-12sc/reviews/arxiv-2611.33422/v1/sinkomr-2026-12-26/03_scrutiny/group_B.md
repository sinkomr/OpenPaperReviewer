# Group B: Intensity and width modulations

Values below are digitized from the embedded Fig. 3 images (reading uncertainty about ±0.005 Å⁻¹). Group velocities |v| come from Eq. 2 with Table II, on the contour 50 meV below E_F at k_z = 0.

### B-01: intensity modulations

**Claim (verbatim).** "we report on periodic modulations of the spectral intensities … of quasiparticles on the Fermi surfaces" (Abstract)

**Internal evidence.** Intensity around the contour varies in Fig. 3b (minimum/maximum 0.73, measured from the zero of the width axis it is drawn against) and Fig. 3f (0.81), with visible periodicity: every 45° in BKBO, every 90° in BPBO. The intensity axis has no scale or zero, so the contrast is not quantitative. The maps in Fig. 2 show the pattern directly.

**Literature.** Intensity modulation around a Fermi contour is routine in ARPES [C-001].

**Alternatives.** Matrix elements and zone-neighbour overlap can produce it; that bears on its origin (C-01), not on its presence.

**Standard practice.** Film count and repeat maps are not stated (P-13).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Periodic intensity variation is visible in both samples.

### B-02: scattering-rate modulations

**Claim (verbatim).** "we report on periodic modulations of the … scattering rates of quasiparticles on the Fermi surfaces" (Abstract)

**Internal evidence.** What is measured is the MDC momentum width, and it is modulated. For a Lorentzian MDC, width = 2|Σ''|/v [C-001], so a rate follows only after multiplying by the local velocity. The paper does not do this. Its own Table II gives |v| = 4.5 eV Å along ΓX and 6.7 eV Å along ΓM for BKBO (ratio 0.67), and 11.8 against 8.1 eV Å for BPBO (1.46).

For BKBO the measured width ratio ΓX/ΓM is 1.48 and the inverse-velocity ratio 1.48: width × v is 1332 meV along ΓX and 1338 meV along ΓM, with 7% rms scatter around the whole arc, against 14% for the width. For BPBO the measured ratio is 0.79 and velocity alone predicts 0.68; width × v is about 15% higher along ΓX than ΓM, the reverse of the width.

**Sensitivity.** The result depends on the fitted velocities. The published fit to calculated bands [C-006] gives a BKBO velocity ratio of 1.23 in place of 1.48, which would leave about a 1.2 ratio in the rate. The BPBO fit also has a squarer contour (k_F 0.56 to 0.62 π/a) than the circle of points drawn in Fig. 3e (0.53), so its velocities are the less secure.

**The authors' best reply.** For a Lorentzian spectral function at fixed ω the MDC peak height is 1/(π|Σ''|) whatever the velocity, so the intensity modulation would itself show a modulated Σ''. That needs a constant matrix element, which is not established (C-01), and widths set by lifetime rather than resolution or k⊥ broadening. The two routes also disagree for BPBO with the Table II velocities (higher intensity along ΓX, yet larger width × v there); they agree in sign if the velocity anisotropy is halved. For BKBO, width × v does not follow the 45° intensity period. The paper argues for rates from widths (p. 3), and neither route is carried through.

**Alternatives.** (i) Band velocity: not addressed. (ii) k⊥ broadening of a three-dimensional state [C-002], which also adds a direction-dependent width: not addressed. (iii) Overlap with the neighbouring sheet near ΓX in BKBO: discussed. The widths × v, about 1.3 eV and 2.8 eV at 50 meV binding energy, are far too large to read as lifetime broadening without first removing (ii) and resolution.

**Standard practice.** Convert width to Σ'' with the velocity (P-15) and assess k⊥ broadening (P-16).

**Strongest reading.** The momentum widths vary periodically around the contour. Width × v still varies (about 1.1 to 1.6 eV in BKBO, about 15% between ΓX and ΓM in BPBO), but whether that is a periodic rate modulation depends on velocities that are not shown to be accurate enough.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, 3f; Table II; C-001
- **Would settle it:** Σ''(φ) = v(φ)·width/2 with v measured from the same spectra on each cut, with resolution and k_z broadening assessed.
- **Summary:** Widths were never divided by band velocity, which accounts for much or all of their modulation.

### B-03: intensity inversely correlated with scattering rate

**Claim (verbatim).** "we observe intensity modulations on the Fermi surfaces of both compounds that are inversely correlated with quasiparticle scattering rates" (p. 2)

**Internal evidence.** Taking the plotted width as the rate, the correlation coefficient with intensity is +0.05 for BKBO (−0.60 if ±15° around ΓX is excluded) and −0.50 for BPBO. After multiplying by the Table II velocities it is −0.29 for BKBO and +0.40 for BPBO: the sign reverses in the sample where the anticorrelation looked cleanest. With half the velocity anisotropy the BPBO value is about −0.09, so no clear anticorrelation survives there either.

**Literature.** As B-02 [C-001].

**Alternatives.** As B-02. An anticorrelation inferred from peak height alone would be automatic (height 1/(π|Σ''|)), not a second observation, and would assume C-01.

**Standard practice.** As B-02 (P-15).

**Strongest reading.** Intensity and raw momentum width are anticorrelated over parts of the contour (B-04).

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Fig. 3b, 3f; Table II; C-001
- **Would settle it:** as B-02.
- **Summary:** The anticorrelation is with momentum width; with rates from the paper's velocities it weakens or reverses.

### B-04: BKBO widths anticorrelated

**Check.** Digitized Fig. 3b: the correlation is −0.60 outside ±15° of ΓX and −0.84 outside ±30°, so "over much of the φ range" holds for the plotted widths; over the whole arc it is near zero.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** True of the plotted widths away from ΓX.

### B-05: BKBO positive correlation at 0°, 90°, 180°

**Check.** Fig. 3b shows intensity and width maxima together at the three angles (for 150–190°, r = +0.72).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 3b.

### B-06: overlap artifact

**Claim (verbatim).** "the positive intensity-width correlations may be artifacts of overlapping spectral weight from adjacent Fermi surfaces in the extended zone scheme" (p. 3)

**Internal evidence.** The Table II contour has a second crossing at 1.19 π/a on the ΓX ray, about 0.27 Å⁻¹ beyond the first, comparable to the width, so overlap is plausible. The width maximum there is also what the velocity minimum gives (B-02), without overlap.

**Alternatives.** Velocity minimum along ΓX; not discussed.

**Standard practice.** A two-peak fit on the ΓX cuts would test it (P-6).

**Strongest reading.** Overlap may raise intensity and width near ΓX; its share is not separated from the velocity effect.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table II; Fig. 3b
- **Would settle it:** two-peak MDC fits near ΓX.
- **Summary:** Plausible, but the velocity minimum also widens the peaks there.

### B-07: BPBO "strictly" anticorrelated

**Claim (verbatim).** "In the case of BPBO, the MDC peak intensities and widths appear to be strictly anticorrelated along φ, exhibiting a fourfold symmetry and no evident regions of positive intensity-width correlation." (p. 3)

**Internal evidence.** In Fig. 3f the width has a local maximum at φ ≈ 180° (about 0.29 Å⁻¹, against 0.25–0.27 on either side) next to an intensity maximum, the two rising together from about 165° to 180°. For 20–70° the correlation is +0.42 (+0.73 for 25–65°), and the width spike near 220° (0.40 Å⁻¹) breaks fourfold symmetry. Overall r = −0.50.

**Alternatives.** Noise or a local sample or detector feature.

**Standard practice.** Quote a correlation measure (P-12).

**Strongest reading.** Predominantly, not strictly, anticorrelated, with approximate fourfold structure.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3f
- **Would settle it:** reword, or show the symmetrized data with its residuals.
- **Summary:** Fig. 3f has a common intensity and width maximum near 180°.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
