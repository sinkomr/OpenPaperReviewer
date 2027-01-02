# Phase 3: Group B, Band structure and DFT+U

### B-01: Strong anisotropy

**Claim (verbatim).** "We find a strongly anisotropic band structure" (Abstract; p. 5, Fig. 1d)

**Internal evidence.** Raw spectra show steep dispersion along ΓX and nearly none for the deep band along ΓY (Fig. 1d), and constant-energy maps show warped lines running along ky below −40 meV (Fig. 2a). Both are unprocessed intensity.

**Literature.** Consistent with the chain structure and with the DFT of the cited works.

**Alternatives.** Matrix elements change intensity, not band positions, so they cannot mimic the anisotropy.

**Standard practice.** Sound (P-9).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d, 2a
- **Summary:** Directly visible in the dispersion along and across the chains.

### B-02: Susceptible to density waves

**Claim (verbatim).** "a strongly anisotropic band structure susceptible to density wave instabilities" (Abstract; p. 8, Fig. 3d)

**Internal evidence.** The band structure is quasi-1D with extended flat parts (Fig. 2, 3a), and the Lindhard sum over the fitted band shows ridges at finite Qx (Fig. 3d) and peaks along Qy = 0 that grow toward van Hove filling (Fig. S4).

**Literature.** Johannes and Mazin argue that bare-susceptibility nesting usually does not predict where a CDW forms [C-008]; the paper says the same on p. 10.

**Alternatives.** A peaked χ0 does not by itself imply an instability, which needs matrix elements and interaction strength.

**Standard practice.** No phonon or interaction calculation is given; none is needed for the weak statement made (P-25).

**Strongest reading.** As written, read as a propensity.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, S4; C-008
- **Summary:** Quasi-1D contours and flat regions enhance the bare susceptibility; the wording claims a propensity, not an instability.

### B-03: DFT underestimates dispersion

**Check.** At −0.15 eV the U = 0 curve sits near ±0.138 Å⁻¹ and the data near ±0.078 Å⁻¹, a ratio of 1.8; the local slope ratio there is about 2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** Fig. 4a shows U = 0 momenta 1.6–1.8 times the measured ones at −0.1 to −0.15 eV.

### B-04: U of 2.5 eV matches valence bands

**Claim (verbatim).** "adding U ≈ 2.5 eV on Ta and Ir sites correctly reproduces the experimental valence band positions at Γ and at the same time improves the overall description of the experimental quasiparticle dispersion" (p. 6, Fig. 1d, S2)

**Internal evidence.** Fig. S2a shows the U = 2.5 eV heavy band at −0.33 eV on the intensity maximum, and U = 2.5–3 eV curves lie close to the data along ΓX (Fig. 4a). The paper calls this "a pragmatic way to tune" band positions.

**Literature.** Ekahana et al. report that a hybrid functional, without an adjustable U, describes monolayer TaIrTe4 better than PBE [C-005]. The paper does not discuss this.

**Alternatives.** Other corrections that shift the two valence bands relative to each other would fit as well.

**Standard practice.** A comparison with a hybrid functional would be good to have; it is not needed for the statement.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S2; C-005
- **Summary:** The heavy band at Γ matches near −0.33 eV and the dispersion improves; U is an empirical fit parameter, as the paper says.

### B-05: Dispersion still underestimated at U = 2.5

**Claim (verbatim).** "for U = 2.5 eV, which reproduces the relative energy position of the valence bands at Γ, our calculations still underestimate the quasiparticle dispersion" (p. 11, Fig. 4a)

**Internal evidence.** In Fig. 4a the U = 2.5 and 3 eV curves pass through S1 and through the right branches of all devices within the marker width. Only the S2 and S3 left branches are visibly steeper than theory.

**Literature.** None needed.

**Alternatives.** The residual difference is within the device and branch spread of A-07.

**Standard practice.** Velocities with uncertainties (P-3).

**Strongest reading.** U = 2.5 eV underestimates the velocity for some devices and branches, not clearly overall.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** Quote fitted velocities with uncertainties for data and theory.
- **Summary:** Holds against S2 and S3 left branches; the right branches and S1 agree with U = 2.5 eV.

### B-06: Light and heavy bands hybridize

**Check.** Fig. 1d shows the crossing of the dashed (no SOC) curves near ±0.065 Å⁻¹ at about −0.13 eV and the avoided crossing with SOC.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d
- **Summary:** The dashed curves cross and the solid curves avoid, as described.

### B-07: Origin of hashtag contours

**Check.** Fig. 2b and Fig. S1 show the band top moving down and flattening with ky.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b, 3a
- **Summary:** The sequence of cuts from Γ to Y shows the band top flattening near −60 meV.

## Group B summary

- Verdicts: 6 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
