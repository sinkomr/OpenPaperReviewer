# Group E: Domain-reorientation interpretation

Re-read: pp. 8–9, Fig. 4b, Fig. S1, p. 12; reference files `ref_65.md`, `ref_66.md`, `ref_72.md`, `ref_37.md`.

### E-01: step-like stress curve in SrTiO3

**Check.** Fig. S1 (left) shows the SrTiO3 stress trace rising in two plateaus (≈2 MPa, then ≈7 MPa with a small drop) between 4 and 5.3 V, against a smooth rise for Ti (right). The steps are visible above the scatter of the points. The caption calls the curve "typical"; only one is shown (P-18).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: the steps indicate domains reorienting

**Claim (verbatim).** "that is indicative of sizable tetragonal domains suddenly reorienting." (p. 18, Fig. S1 caption)

**Internal evidence.** A sudden release of force at fixed piezo voltage means the pillar–SQUID contact suddenly gave way by some nanometres. A 90° switch of the whole 12 μm pillar would shorten it by about 12 μm × 0.00056 ≈ 7 nm (using c/a from ref. [54] as cited), a plausible size. But the paper shows no estimate of the expected step size, no correlation of the steps with the susceptibility features, and no unloading.

**Literature.** Domain switching under stress in SrTiO3 is documented [C-006]; it is not evidence that these particular steps are domain switches.

**Alternatives.** Stick–slip or settling at the contact between a flat Si surface and the pillar top (tilt, roughness, FIB terraces); slip in the piezo scanner or cantilever mount; vibration after the pulse tube is switched off. The Ti trace is smooth, which argues against a purely instrumental cause, but the Ti contact geometry differs (tapered pillar, D-07). None is tested.

**Standard practice.** Hysteretic load–unload curves with steps on both branches, step sizes compared with the expected spontaneous strain, and a structural probe (P-26, P-27, P-33, P-45).

**Strongest reading.** The SrTiO3 stress trace shows sudden steps at a few MPa that the Ti trace does not; domain switching is one possible cause.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S1; Fig. 1d; p. 9
- **Would settle it:** Load–unload cycles showing reproducible, hysteretic steps of the size expected for 90° switching, ideally with in-situ structural imaging.

### E-03: instability and abruptness support domains

**Claim (verbatim).** "In addition, the suppression of the superconducting state is unstable, which is expected if it was dependent on a complex and mobile domain structure. The instability and abruptness of the switch to an enhanced susceptibility also supports the idea of a domain reorientation." (p. 9)

**Internal evidence.** The instability is real (B-08). Instability and abrupt switching are generic features of many contact and stick–slip processes, and of heating that changes as contact improves; they do not single out domain motion.

**Alternatives.** Contact instability, heating, noise; not excluded (B-04).

**Strongest reading.** The instability is compatible with, but not specific to, a mobile domain structure.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; p. 9
- **Would settle it:** Repeat sweeps showing the switching stress is reproducible and hysteretic, as expected for domain switching and not for random contact events.

### E-04: initial single domain with c parallel to the pillar axis

**Claim (verbatim).** "Under a 90-degree domain reorientation, the pillar would have an initial zero-stress state that is dominated by a single domain that has the tetragonal c-axis parallel to the pillar axis, see Fig. 4b." (p. 9)

**Internal evidence.** No measurement of the initial domain state is given. The crystallographic orientation of the crystal face and of the pillar axis is not stated (P-43); the mechanism needs the pillar axis to be along a pseudocubic <100> direction. Fig. 4b is a schematic. The sample was thinned from 0.5 mm to ~30 μm by hand polishing and milled at a corner, then cooled through 105 K; nothing is said about the domain state of the parent crystal.

**Literature.** [72] (BaTiO3 micropillars, abstract only) supports 90° switching in a different material; the initial-alignment detail could not be checked [C-007]. [65] could not be opened [C-005].

**Alternatives.** A multidomain initial state, or a single domain with c perpendicular to the pillar axis (which would give the opposite sequence under the paper's own logic).

**Standard practice.** Orientation from Laue or EBSD before milling; domain imaging (polarized light, micro-Laue as in ref. [55] of the paper).

**Strongest reading.** An assumption needed by the model, not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 3–4 (orientation not stated); p. 9; Fig. 4b
- **Would settle it:** The pillar-axis orientation and a measurement of the domain state at zero stress.

### E-05: reentrant behaviour suggests domain reorientation (headline)

**Claim (verbatim).** "This reentrant superconductivity suggests that the micropillar experiences a domain reorientation" (Abstract)

**Internal evidence.** The case rests on: the non-monotonic signal (B-10), the steps in the stress trace (E-01, E-02), the instability (E-03), and the known tendency of SrTiO3 domains to align with c perpendicular to compressive stress (E-07). There is no structural measurement on the pillar, the pillar orientation is not stated (E-04), and no unloading or hysteresis is shown (P-27, P-33). The first branch may be a contact effect (B-04); the size of the second is hard to reconcile with a superfluid-density change alone (B-06).

**Literature.** Chang [C-006]: under [001] stress at 2 K, only domains with c perpendicular to the stress remain, so stress-driven reorientation in SrTiO3 is established in bulk. Herrera & Sochnikov [C-003]: a bulk crystal of the same composition showed a decrease then a relative increase of Tc under [001] compression, which those authors attributed to a stress-induced polar transition. The same qualitative pattern therefore already has another proposed explanation, which the paper addresses only through the stress magnitude (F-14).

**Alternatives.** Contact effects and heating (first branch); coupling/geometry change (second branch); stress-induced polar instability (both, per [C-003]); real strain-tuning of Tc in a fixed domain state with competing strain couplings, which Dunnett et al. show can give either sign under uniaxial strain [C-002]. None is excluded by a measurement.

**Standard practice.** A tier-3 structural interpretation of a magnetic signal normally needs an independent structural probe or a discriminating prediction tested (P-10, P-11, P-26).

**Strongest reading.** Stress-driven 90° domain reorientation is a plausible hypothesis consistent with the sequence of features and with known SrTiO3 domain behaviour; the data do not single it out from the alternatives above.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; Fig. S1; pp. 3–4, 9; C-003; C-006
- **Would settle it:** A structural measurement of domain orientation in the pillar under load (e.g. in-situ micro-Laue or Raman), or load–unload hysteresis matching ferroelastic switching on pillars of two orientations.

### E-06: domains in small SrTiO3 samples completely reorient

**Claim (verbatim).** "Our results on our SrTi0.996Nb0.004O3 micropillar suggest that tetragonal domains in small SrTiO3 samples completely reorient under stress." (p. 12)

**Internal evidence.** One pillar; no structural probe; "completely" is inferred from the linear tail at 13–153 mK (B-09), which is not seen at other temperatures. Generalization to "small SrTiO3 samples" has no second sample behind it (P-37, P-38).

**Strongest reading.** Not more than E-05, for one pillar.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2; p. 12
- **Would settle it:** Several pillars, with a structural probe showing the final domain state.

### E-07: domains align with c perpendicular to compressive stress at tens of MPa

**Check.** Chang (abstract, [C-006]) reports that under [001] stress at 2 K "Only domains with axis along [100] and [010] are observed", i.e. c perpendicular to the stress. The stress magnitude ("dozens of MPa") is not in the abstract, and [65] could not be opened [C-005]. Supported for the direction; magnitude unverified.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-08: micropillar simulations show initial alignment parallel then perpendicular

**Claim (verbatim).** "including simulations on micropillars that reveal an initial domain alignment parallel to the pillar axis, but reorienting perpendicular to the pillar axis under compressive stress [72]." (p. 9)

**Internal evidence.** Depends on the content of [72].

**Literature.** The abstract of [72] [C-007] confirms phase-field simulations of 90° domain switching in BaTiO3 micropillars under compression; the initial alignment parallel to the pillar axis is not mentioned in the abstract, and the full text could not be reached.

**Strongest reading.** [72] simulated 90° domain switching in BaTiO3 micropillars; the initial-alignment detail is unchecked.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007
- **Would settle it:** Reading the full text of [72] (open access in PubMed Central).

### E-09: domains mobile at low temperatures

**Claim (verbatim).** "They are mobile even at low temperatures [59,64]" (p. 9)

**Internal evidence.** The claim matters because the experiment is at 13–424 mK.

**Literature.** Kityk et al. [C-012] (abstract): domain-wall motion causes giant elastic softening in SrTiO3 measured at 10–140 K, and "it can be suppressed with uniaxial compression". [59] was not opened. Neither abstract shows mobility at millikelvin temperatures.

**Strongest reading.** Domain walls in SrTiO3 are mobile under small stresses down to about 10 K.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-012
- **Would settle it:** A source showing domain-wall mobility below 1 K, or a measurement on the pillar.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 4 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-04, E-05
- Registry changes made in this phase: none
