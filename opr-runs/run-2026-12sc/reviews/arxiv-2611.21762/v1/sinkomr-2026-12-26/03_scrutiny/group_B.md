# Phase 3: Group B, Radiation-transport simulation

### B-01: NbN ionizing dose

**Claim (verbatim).** "For the estimated fluence corresponding to the 200-hour 210Po exposure, the air-inclusive Geant4 calculation predicts an average ionizing dose of 8.49 Mrad in the active NbN layer" (Abstract; Sec. III-A; Sec. IV)

**Internal evidence.** The conversion checks: 1.27e12 cm^-2 x 1762 eV x 1.602e-19 J/eV / (8.45 g/cm^3 x 5e-7 cm) = 84.9 J/g = 8.49 Mrad. A Bethe estimate of the NbN mass stopping power at 4.5 MeV (about 460 MeV cm^2/g, no shell corrections) is within 10 % of the implied 417 MeV cm^2/g. The fluence it multiplies is not established (A-02). No uncertainty is quoted.

**Literature.** Codes [35]-[37] are standard; not re-read.

**Alternatives.** Fluence lower by 2 or more gives about 4 Mrad or less.

**Standard practice.** An uncertainty dominated by the source term is needed (P-3, P-4).

**Strongest reading.** The dose per incident alpha is right; the accumulated dose is at most a few Mrad and is an estimate with no measured normalization.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-02
- **Basis:** paper: Sec. II-B, Eq. (1); Sec. III-A
- **Would settle it:** Flux measurement at the sample position (as for A-02).
- **Summary:** Per-particle dose checks out; the fluence scaling it is likely too high by at least two.

### B-02: NbN displacement damage

**Claim (verbatim).** "a displacement-damage estimate of 5.67 × 10^-7 displacements per atom." (Abstract; Sec. III-A)

**Internal evidence.** A Rutherford plus NRT estimate (Nb and N, Ed = 30 eV, no electronic partition of the recoil energy) gives about 4.6e-7 at 1.27e12 cm^-2, consistent with 5.67e-7. It scales linearly with the fluence (A-02) and as 1/Ed: 4.9e-7 (35 eV) to 8.5e-7 (20 eV). SRIM near the surface in Fig. 3b is about 2.3 times lower than Geant4.

**Literature.** NRT [41] is the standard conversion.

**Alternatives.** With a fluence lower by two or more the value is 3e-7 or less.

**Standard practice.** Model dependence is stated in Sec. II-C; a numerical range would be normal (P-3).

**Strongest reading.** Displacement damage in the NbN is below about 1e-6 dpa; the three-digit value is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-02
- **Basis:** paper: Sec. II-B; Sec. II-C; Fig. 3b
- **Would settle it:** Measured flux, and the DPA quoted with its code and Ed range.
- **Summary:** Order of magnitude holds; the value inherits the fluence problem.

### B-03: Plausible simulation output; physics list and cuts are not given.

**Check.** Delta electrons carry a large share of alpha stopping, so the split is plausible. It depends on production cuts and physics list, which are not stated (P-25), and it could not be recomputed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Sec. III-A
- **Summary:** Plausible simulation output; physics list and cuts are not given.

### B-04: Ed sensitivity

**Claim (verbatim).** "we adopted an effective baseline displacement threshold energy of Ed = 30 eV and evaluated the sensitivity of the result over the range 20-35 eV." (Sec. II-C, p. 4)

**Internal evidence.** No result for 20-35 eV appears anywhere in the paper.

**Literature.** None.

**Alternatives.** None needed: NRT scales as 1/Ed, so a reader can derive 4.9e-7 to 8.5e-7.

**Standard practice.** The range should be reported.

**Strongest reading.** The sensitivity follows from the NRT formula; the paper does not show it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Secs. II-C, III-A
- **Would settle it:** State the DPA at 20 and 35 eV.
- **Summary:** The stated sensitivity evaluation is never reported.

### B-05: Both profiles peak near 11.5 µm.

**Check.** Fig. 3b shows both codes peaking near 11.5 µm, far from the surface layer, as end-of-range nuclear stopping requires.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** Both profiles peak near 11.5 µm.

### B-06: Low DPA as explanation

**Claim (verbatim).** "This result provides a microscopic explanation for the measured stability of the superconducting and photon-counting properties after irradiation." (Sec. III-A, p. 5)

**Internal evidence.** The simulated DPA is small (B-02). No measurement varies DPA or locates damage.

**Literature.** Neutron data at far higher displacement levels [C-003] show only slight Tc change, which agrees that 1e-6 dpa should do little.

**Alternatives.** Room-temperature annealing of defects before cooldown would also give stability.

**Standard practice.** A dose series reaching a visible effect would test it (P-8).

**Strongest reading.** The low simulated DPA is consistent with the absence of a large change.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-003
- **Would settle it:** A fluence series up to where a change appears.
- **Summary:** Consistent with stability, not demonstrated as its cause.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: none
