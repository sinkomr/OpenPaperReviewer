# Phase 3: Group D: Results

### D-01: Upper limit on χ

**Claim (verbatim).** "we set upper limits of χ < (1.6–1.9) × 10−9 at the 95% confidence level" (Abstract; Sects. 5, 7; Fig. 6)

**Internal evidence.** The statistics reproduce: an ideal radiometer estimate with the paper's template and cubic baseline, T_sys = 263 K (from Fig. 5) + 140 K and 3160 s gives σ = 1.2e-19 W; the limits imply about 1.7e-19 W. Eq. (1) is normalized with α = 1/3, 'assuming randomly oriented DPDM polarization' (Sect. 1); abstract, results and conclusion drop the condition.

**Literature.** Caputo et al. [C-001] treat random and fixed polarization as the two bounding cases and give the recipe for a fixed one.

**Alternatives.** With a fixed direction e, the signal scales as the 53 min average of (e·a)², a the antenna axis (horizontal, azimuth 97°, 35.03° N). Applying their Eq. (33) over an isotropic e gives an effective α = 0.031 instead of 0.333: the χ bound rises by 3.3, to about (5–6)e-9. The recipe reproduces their α ≈ 0.025 for zero duration.

**Standard practice.** A search of this length should state both cases (P-13). Orientation and location are already recorded, so no new data are needed.

**Strongest reading.** χ < (1.6–1.9)e-9 at 95% CL if the polarization is re-drawn every coherence time; about (5–6)e-9 if fixed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sect. 1, Eq. (1); C-001
- **Would settle it:** Quote the fixed-polarization limit computed from the recorded orientation and observing times.
- **Summary:** Holds only for randomly re-oriented polarization; a fixed polarization over 53 min weakens the limit about 3.3 times.

### D-02: Comparison with solar bounds

**Claim (verbatim).** "These limits are comparable to existing constraints from solar dark photons." (Abstract; Sect. 5)

**Internal evidence.** Fig. 6 shows this work at 0.16–0.19e-8 between the solar (≈0.18e-8) and XENON1T (≈0.145e-8) lines.

**Literature.** Vinyoles et al. give χm < 1.8e-12 eV at 3σ [C-006], χ < 1.8e-9 at 1.005 meV. An et al. [C-017] update the solar-emission bounds with XENON1T. The confidence levels differ (3σ, 90%, 95%), which does not change 'comparable'.

**Alternatives.** Fixed polarization (D-01) moves this work to about (5–6)e-9, above the solar and XENON1T lines and, as drawn in Fig. 6, above the cosmological limit near 4e-9. Solar bounds do not depend on the halo polarization.

**Standard practice.** The comparison should carry the polarization assumption.

**Strongest reading.** Comparable to solar bounds under the random-polarization assumption.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6; C-001; C-006
- **Would settle it:** Plot both polarization cases in Fig. 6.
- **Summary:** True for random polarization; with fixed polarization the limit is about three times weaker than the solar bounds.

### D-03: Existing constraints shown

**Claim (verbatim).** "Figure 6 shows the resulting upper limits together with existing constraints." (Sect. 5; Fig. 6)

**Internal evidence.** The direct-search legend lists [24]–[29]; [10] is cited in Sect. 1 but not plotted.

**Literature.** Ourahou et al. [C-008], a preprint, report χ < 8.7e-10 at 95% CL over 0.6–1.4 meV with ρ = 0.44 GeV/cm³ and a 2/3 polarization factor; rescaled to ρ = 0.39 this is about 9.2e-10, below this work. The review did not check their analysis.

**Alternatives.** The omission could reflect a judgement about that preprint; the paper does not say.

**Standard practice.** A comparison plot shows, or says why it omits, reported bounds at the same mass (P-9).

**Strongest reading.** Fig. 6 shows indirect constraints and several direct searches, not all reported ones.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, Sect. 1; C-008
- **Would settle it:** Add [10] to Fig. 6 or say why it is excluded.
- **Summary:** Fig. 6 leaves out the cited Ref. [10] bound near 1 meV, which is reported as stronger.

### D-04: Viability of the method

**Claim (verbatim).** "This shows that an SIS-mixer receiver is a viable platform for direct DPDM searches in the meV mass range." (Sect. 5; Abstract; Sect. 7)

**Internal evidence.** Calibration (Fig. 4), spectrum (Fig. 5) and a radiometer-consistent noise level show the chain working at 243 GHz.

**Literature.** SIS receivers of this noise class are established [C-010].

**Alternatives.** A HEMT or bolometric search could also reach this mass; the claim does not say SIS is the only route.

**Standard practice.** A demonstration needs a working, calibrated measurement, which is shown.

**Strongest reading.** Supported: feasibility does not depend on the polarization convention.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4, 5
- **Summary:** A calibrated SIS receiver took data and produced a consistent bound at 1 meV.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
