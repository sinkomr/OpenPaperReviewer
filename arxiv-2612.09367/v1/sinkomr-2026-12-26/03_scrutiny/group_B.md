# Group B: edge supercurrent

### B-01: reconstructed current profile

**Claim (verbatim).** "The extracted Js(x) is clearly edge-dominated, exhibiting two pronounced peaks near x = ±1 μm." (p.7)

**Internal evidence.** Fig. 2c shows peaks of about 78 and 49 nA/µm. Dynes-Fulton needs an effective length to set the x scale; none is given, and a period of 2.0 mT with 2 µm path separation implies Leff = Φ0/(W ΔB) = 2.07e-15/(2e-6 × 2.0e-3) = 0.52 µm. The peak position at ±1 µm is therefore tied to the assumed Leff. Two narrow paths in the ratio 49/78 predict Ic,min/Ic,max = (78−49)/(78+49) = 0.23; Fig. 3e shows about 19.5/34 = 0.57. A skewed CPR raises this only to about 0.27 (τ = 0.805, both junctions alike in shape). The figure applies to the two peaks alone: the rest of the profile, weight spread out to ±4 µm and so partly outside the film, carries the remaining pedestal.

**Literature.** The inversion assumes a sinusoidal CPR and near-symmetric current, and widths and details from it are unreliable [C-001]. The paper argues for a skewed CPR.

**Alternatives.** A broad or third non-interfering component hidden by the sign-reconstruction step.

**Standard practice.** State Leff and algorithm; show the pattern recomputed from Js(x) beside the data (P-11).

**Strongest reading.** Slowly decaying lobes require current concentrated in separated regions; the quantitative profile is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b,c, 3e; C-001
- **Would settle it:** forward calculation of Ic(Bz) from Fig. 2c, with Leff stated.
- **Summary:** Edge weighting is indicated; peak ratio, scale and width rest on an unchecked inversion.

### B-02: supercurrent confined to edges in all five devices

**Claim (verbatim).** "For all five JJ devices with d = 10, superconducting quantum interference (SQI) patterns reveal a supercurrent confined to edges even in the bulk-conducting regime." (p.4)

**Internal evidence.** All five maps (Fig. 2b; ED Figs. 4c,e, 8a,f) oscillate over several periods without Fraunhofer decay, unlike JJ-40 (Fig. 4d). That excludes a uniform current. But the minima do not approach zero: min/max is about 0.57 (10A), 0.40 (10B), 0.68 (10C) and 0.75 (10D). For two point-like paths with sinusoidal junctions this means I2/I1 = 0.27, 0.43, 0.19, 0.14, i.e. strongly lopsided edges, or an extra non-interfering current. A skewed CPR also lifts the minima, but with equal edges it gives at most about 0.19 at τ = 0.805, 0.32 at τ = 0.965 and 0.50 at τ = 1 (my calculation with Eq. 1 at T = 0). It cannot by itself explain JJ-10A, 10C or 10D. JJ-10E shows alternating lobe heights, which two equal-period paths do not give. A profile is shown for JJ-10A only.

**Literature.** Edge peaks from such patterns are qualitatively reliable, detailed distributions are not [C-001]. Comparable work used gate tuning to compare edge and bulk regimes [C-008], [C-009].

**Alternatives.** Trivial edge conduction [C-007]; damage, redeposit or flux focusing at milled mesa edges; central paths. No control varies the edge preparation. The thickness series argues against a purely geometric artefact, since JJ-40 made the same way shows Fraunhofer behaviour.

**Standard practice.** Profiles and forward checks for each device, quantified edge fraction with uncertainty for d = 10 (P-10, P-11).

**Strongest reading.** In all five d = 10 devices the critical current has a large oscillating part from spatially separated paths, consistent with enhanced current near both edges, on top of a large pedestal. "Confined" to edges is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, 3e, ED Figs. 4, 8; C-001
- **Would settle it:** fits of each pattern with edge plus bulk components, with the non-oscillating fraction and its uncertainty.
- **Summary:** Patterns show non-uniform, edge-weighted current; large non-vanishing minima leave confinement unshown.

### B-03: two 1D channels

**Claim (verbatim).** "The supercurrent is carried by two 1D channels that form an intrinsic superconducting quantum interference device." (Abstract)

**Internal evidence.** The SQUID-like periodicity indicates two dominant separated paths. It does not measure their width or mode number. Ic reaches about 135 nA (10B), 152 nA (10C) and 145 nA (JJ-11) (ED Fig. 6). Two single modes carry at most 2eΔ/ħ [C-002]; 150 nA then needs Δ ≥ ħI/2e = 0.31 meV, a BCS Tc of at least 2.0 K, while Ic of these junctions vanishes at 0.5-0.85 K. For helical channels, as the paper proposes, each carries half as much and the required gap doubles (my derivation from the single-level current). With the full Nb gap (Tc 7.5 K, Δ ≈ 1.14 meV) the two-mode bound is about 550 nA, so the data do not exclude two modes; they require an induced gap the paper does not state. The width argument is B-04.

**Literature.** Supercurrent unit per mode eΔ0/ħ [C-002].

**Alternatives.** Multimode edge strips or a wider edge region; not excluded.

**Standard practice.** State the induced gap and compare Ic with the mode bound (P-13).

**Strongest reading.** Two dominant, spatially separated current paths form an effective interferometer in each device.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** B-02
- **Basis:** paper: ED Figs. 4, 6, 8; C-002
- **Would settle it:** induced-gap spectroscopy and an edge width or mode count measurement.
- **Summary:** Two separated paths are shown; their one-dimensionality is not.

### B-04: edge channel width 13 nm

**Claim (verbatim).** "we estimate the effective edge channel width as Wedge = WΔBSQUID/ΔBFraunhofer ≈ 13 nm" (p.7)

**Internal evidence.** The arithmetic holds: 2000 nm × 1 mT/160 mT = 12.5 nm. The inputs do not. The text puts the suppressions at 160 ± 20 and 520 ± 30 mT and the side-lobe centres at 330 ± 20 and 600 ± 20 mT. A Fraunhofer pattern of period ΔB has nodes at ΔB, 2ΔB, 3ΔB and side-lobe maxima near 1.43ΔB and 2.46ΔB, so ΔB = 160 mT predicts nodes 160, 320, 480 and maxima about 230 and 390 mT. The quoted numbers fit no single ΔB. In Fig. 2e, viewed at 300 dpi, the envelope falls smoothly and these nodes are not discernible; the field step is not stated, and with a 1 mT period a step of 0.5 mT or more would alias the oscillation.

**Literature.** Widths from interference patterns are poorly constrained [C-001].

**Alternatives.** Field dependence of the Nb contacts and of Leff, vortex entry, sampling beats.

**Standard practice.** Line cuts of Ic(Bz) showing the nodes, a fit and an uncertainty (P-2, P-5).

**Strongest reading.** Oscillations persist to several hundred mT, so the interfering paths are narrow compared with W; no number follows.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.7, Fig. 2e
- **Would settle it:** Ic(Bz) line data from 0 to 700 mT with step size.
- **Summary:** Quoted node and lobe fields are mutually inconsistent with one Fraunhofer period and not visible in Fig. 2e.

### B-05: agreement with calculated penetration depth

**Claim (verbatim).** "yielding a penetration depth of ≈16 nm, in good agreement with Wedge ≈ 13 nm determined in our experiments." (p.7-8)

**Internal evidence.** Fig. 2f is a calculation for an ideal ribbon; the experimental number is B-04.

**Literature.** As B-04 [C-001].

**Alternatives.** Coincidence of an ill-defined width with a model length.

**Standard practice.** Uncertainties on both.

**Strongest reading.** The calculated states decay over some 10-20 nm.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Fig. 2e,f
- **Would settle it:** as B-04.
- **Summary:** The experimental side of the comparison is not established.

## Group B summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04
- Registry changes made in this phase: none
