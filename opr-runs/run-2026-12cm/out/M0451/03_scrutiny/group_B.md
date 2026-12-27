# Group B: Confinement and the zone-edge population

### B-01: Confinement changes the distribution

**Claim (verbatim).** "At these longer times the momentum distribution depends qualitatively on the confinement." (Abstract)

**Internal evidence.** Row-averaged profiles made for this review from Fig. 2 (figures/fig2_profiles.png) give, at 6 ms, OD at abs(p)=1 relative to the central peak of about 0.65 at 203 Hz and 0.35 at 102 Hz, with similar differences at 8 and 10 ms.

**Literature.** None needed.

**Alternatives.** Density, trap depth and x confinement change together with z (B-03); the claim as worded says only "confinement".

**Standard practice.** Single images per point; repeats would give an uncertainty. (Checklist P-15.)

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** At 6–10 ms the 203 Hz profiles carry far more weight near the zone edge than the 102 Hz profiles.

### B-02: A peak at the zone edge

**Claim (verbatim).** "With stronger confinement in the lattice direction, there is a peak in the momentum distribution at the Brillouin zone edge." (Abstract)

**Internal evidence.** No line profile is shown. Averaging 91 pixel rows of the Fig. 2(b) panels gives a monotonic fall from the central peak through abs(p)=1 up to 4 ms, and a plateau or a bump of order 10% or less, on one side more than the other, at 6–10 ms (figures/fig2_profiles.png). Excess weight relative to 102 Hz is clear.

**Literature.** No outside result is needed.

**Alternatives.** A broad distribution overlapping the central and 2 hbar kL features gives a shoulder without any zone-edge accumulation.

**Standard practice.** 1D profiles averaged over repeats, with a background model (P-14, P-15).

**Strongest reading.** With the stronger trap there is excess population around abs(p) = hbar kL, seen as a shoulder or weak plateau.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b)
- **Would settle it:** Repeat-averaged profiles with uncertainties showing a maximum at abs(p) = hbar kL.
- **Summary:** Line profiles show a shoulder or plateau at the zone edge, not a clear peak.

### B-03: Attribution to lattice-direction confinement

**Claim (verbatim).** "Varying the confinement along the lattice direction affects the equilibrium momentum distribution significantly." (Sec. II, p. 5)

**Internal evidence.** The text states the same beam sets z and x confinement, so both change. Density and trap depth then change too. Fig. 2 still evolves up to 10 ms and no criterion for equilibrium is given.

**Literature.** None needed.

**Alternatives.** A shallower trap lets fast atoms leave (the recoil energy is about 700 nK against a cloud at about 160 nK; depths are not given), which would remove zone-edge population at 102 Hz. Lower density would weaken collisional redistribution.

**Standard practice.** Vary one factor at fixed others. (Checklist P-6, P-8.)

**Strongest reading.** Changing the perpendicular-trap power changes the long-time distribution.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II (x confinement changes with the same beam)
- **Would settle it:** Change z confinement at fixed depth and density, for example with a second beam.
- **Summary:** The setting changes z, x, density and trap depth together, and equilibrium is not demonstrated.

### B-04: Second-zone-centre population

**Check.** Near q = 0 the occupied dressed branch is mainly the static first excited band, whose components are at ±2 hbar kL (this review's plane-wave calculation), where Fig. 2 has side peaks. The band the paper calls lowest is the upper curve drawn in Fig. 1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Summary:** Consistent with the plane-wave make-up of dressed states near q = 0.

### B-05: Uncertainty-principle width

**Claim (verbatim).** "This would be predicted by basic uncertainty principle arguments." (Sec. III, p. 7)

**Internal evidence.** For a single molecule at 203 Hz, sqrt(hbar m w/2) = sqrt(1.05e-34 × 2.0e-26 kg × 1276 s^-1 / 2) = 3.7e-29 kg m/s = 0.06 hbar kL. A condensate is larger in space and narrower still in momentum. Fig. 2 widths are of order hbar kL.

**Literature.** None needed.

**Alternatives.** The extra width more likely comes from kinetic energy gained by motion in the trap and from collisions.

**Standard practice.** An order-of-magnitude estimate. (Checklist P-20.)

**Strongest reading.** Broadening with tighter trapping is plausible for dynamical reasons.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: trap frequencies, Sec. II
- **Would settle it:** Replace with an estimate that includes the dynamics.
- **Summary:** The harmonic-oscillator momentum width is about 0.06 hbar kL, far below the widths seen.

### B-06: Standing-wave scattering

**Claim (verbatim).** "the maximum exists because interference between the two primary peaks creates a standing wave, and the resulting density modulation is strong enough to scatter atoms" (Sec. III, p. 7; Conclusion ("may be caused"))

**Internal evidence.** With clusters at ±hbar k*, scattering gives ±3 hbar k*. Fig. 6 gives 3p0 = 0.64±0.04 hbar kL at 203 Hz, where the edge feature appears, and 1.01±0.07 at 102 Hz, where it does not. Peak positions in the 7 ms images are nearer 0.3–0.4 hbar kL for both traps (3k* about 0.9–1.2), which does not separate them either. Energy: the zone edge lies about 0.57 ER (8 kHz) above the minima (this review's Floquet calculation), while the estimated chemical potential is 1–2 kHz, so a mean-field grating is off resonance (reviewer estimate).

**Literature.** No source opened in this run supports or excludes this mechanism in this regime.

**Alternatives.** Elastic collisions, heating, band excitation from the drive.

**Standard practice.** A prediction that differs between mechanisms, such as feature position against k*. (Checklist P-8, P-9.)

**Strongest reading.** A candidate, offered as one of two explanations (Sec. III, p. 7, "We propose two explanations"), called challenging to distinguish (p. 8) and hedged in the Conclusion ("may be caused").

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(e),(f) p0
- **Would settle it:** Vary the final frequency to move k* and check whether the feature tracks 3k*.
- **Summary:** The paper's own p0 values put 3k* at 0.64 for the trap with the edge feature and 1.0 for the trap without.

### B-07: Survival where 3k* meets the edge

**Claim (verbatim).** "the split condensate survives best in conditions where 3k∗ nearly matches the zone edge" (Sec. III, p. 8)

**Internal evidence.** No scan of conditions against survival is shown. Fig. 6(f) gives 3p0 = 0.64 for the 203 Hz trap whose split persists to 10 ms.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Show the scan.

**Strongest reading.** An unreported laboratory observation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(f)
- **Would settle it:** Survival time against k*.
- **Summary:** No survival-versus-k* data are shown.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
