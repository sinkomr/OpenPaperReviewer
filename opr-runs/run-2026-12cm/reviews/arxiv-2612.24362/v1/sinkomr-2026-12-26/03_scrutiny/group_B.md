# Group B: Dirac voltage and resistance

### B-01: Encapsulation moves VDirac toward zero

**Check.** Fig. 2 shows the peaks move from about 4 V to near 0 V, far larger than the spread. Al2O3 ALD encapsulation reducing doping is reported in the abstracts of refs. 13 and 14 [C-008, C-009].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shift from 3.90 V to about 0.2 V is large and visible in raw curves.

### B-02: Unencapsulated devices are p-doped

**Check.** A positive neutrality-point voltage in a back-gated device means net hole doping. The value matches the Fig. 2e legend (3.90 ± 0.39 V, N = 53).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Positive CNP implies net hole doping; value matches the figure.

### B-03: Seeded recipes give VDirac near 0.2 V

**Claim (verbatim).** "the metal-seeded encapsulation yields Dirac voltages centered close to zero, with VDirac of 0.18 (SD = 0.08) V for E2 and 0.20 (SD = 0.08) V for E3" (§3, p. 5; abstract)

**Internal evidence.** Fig. 2e legend and points agree with the text (0.18 ± 0.08 V, N = 110; 0.20 ± 0.08 V, N = 108). The sweep direction used for VDirac is not stated; hysteresis of 0.17–0.20 V is as large as the value itself, so '0.2 V' depends on that choice.

**Literature.** None needed.

**Alternatives.** Selection by the acceptance cuts (A-02) could act on the mean; the direction is not known.

**Standard practice.** State the sweep direction (P-22).

**Strongest reading.** Accepted seeded devices have mean VDirac ≈ 0.2 V under the sweep used. Direct ALD gives 0.27 V, so near-zero mean is not what separates the recipes; spread is (B-04).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Means match the figure; direct ALD (0.27 V) is nearly as close to zero.

### B-04: Seeding reduces device-to-device variability

**Claim (verbatim).** "Metal-seeded encapsulation yields near-zero Dirac voltages (~0.2 V) with reduced device-to-device variability" (Abstract; §4)

**Internal evidence.** SD falls from 0.38 V (E1) to 0.08 V (E2, E3). The E1 value includes four devices at 1.3–2.5 V; removing them (recomputed from the summary statistics and the read values) leaves about 0.28 V, still about 3.5 times larger. But E2 and E3 exclude 25 and 27 of 135 devices against 2 for E1. To bring E2's SD up to 0.38 V, the 25 excluded devices would need an rms offset of about 0.9 V from the E2 mean; whether they have it is unknown. In Fig. 2b and 2e the E1 devices also appear to group near 0 and near 0.5 V, which could reflect two chips or regions.

**Literature.** Refs. 13 and 14 support reduced doping by ALD, not this seeded-versus-direct contrast [C-008, C-009].

**Alternatives.** (i) Selection by acceptance cuts; (ii) chip-to-chip variation, with one recipe per chip; (iii) measurement order or ambient exposure. None is excluded.

**Standard practice.** Replicate chips and uncut distributions (P-16, P-18).

**Strongest reading.** Among accepted devices on the chips measured, seeded recipes show a clearly narrower VDirac distribution than direct ALD.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e; p. 4; p. 3
- **Would settle it:** Repeat on several chips per recipe, report all measured devices, and show per-chip VDirac distributions.
- **Summary:** Narrower spread holds for accepted devices; unequal rejection and unknown chip count limit it.

### B-05: Uniform interface as explanation

**Claim (verbatim).** "a trend consistent with the improved uniformity of the graphene-dielectric interface enabled by metal-seeded nucleation" (§3, p. 5)

**Internal evidence.** No morphology or spectroscopy is shown.

**Literature.** Ref. 23 reports pinhole-free films with an Al seed [C-004]; the abstract of ref. 21 concerns dielectric constant and morphology of seeded Al2O3 [C-005]. Neither links interface uniformity to VDirac spread in these devices.

**Alternatives.** Discontinuous direct-ALD film on E1 (ambient ingress) is a related but different explanation and is also untested.

**Standard practice.** Image the films (P-10).

**Strongest reading.** The narrower spread is compatible with a more uniform interface.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004, C-005
- **Would settle it:** AFM or TEM of E1 and E2 films, or Raman maps.
- **Summary:** Plausible and hedged; no interface or film measurement in the paper.

### B-06: Small devices and defects

**Claim (verbatim).** "Some of the devices with smaller channel dimensions show higher sheet resistance, likely due to the increased influence of local defects within the reduced channel area." (§3, p. 5)

**Internal evidence.** Fig. 2 overlays all sizes without labels. The Rsh of Fig. 2 is R W/L from the two-terminal current, with no contact correction described.

**Literature.** None cited.

**Alternatives.** The contact term 2Rc W/L grows as L shrinks and would raise the apparent Rsh of short channels with no defects. The 1.4 µm length correction is also proportionally largest at L = 5 µm, so its error matters most there.

**Standard practice.** Size-resolved plot (P-5).

**Strongest reading.** Some curves lie higher than the bulk; their sizes and the cause are not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; p. 3 (Rsh = Rchannel W/L)
- **Would settle it:** Plot Rsh against L and W, after removing contact resistance.
- **Summary:** Size dependence is not shown, and contact resistance is an untested ordinary explanation.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
