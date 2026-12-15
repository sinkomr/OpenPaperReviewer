# Phase 3: Group E: Magnetic field experiments

### E-01: 9 T broadens the transition

**Check.** Fig. 4a (300 nm, 172.9 mW/cm2): the 9 T curve falls gradually from about 90 K to zero near 60 K, versus a sharp fall near 80 K at 0 T, so broadening and a lower Tc-zero are shown. Tc-onset values are not given. Both curves are under illumination; no dark 9 T curve is shown, so the reader cannot tell what part of the broadening is the ordinary dark-state field response of YBCO. The field orientation is not stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-02: one bump at 0 T, two at 9 T

**Claim (verbatim).** "Analysis of the first derivative of the R-T curves (dR/dT) reveal a single bump-like feature at H = 0 T, whereas two distinct bumps emerge at H = 9 T." (p. 8; Fig. 4a)

**Internal evidence.** In Fig. 4a the 9 T dR/dT curve (green, right axis) has a peak of about 0.11 ohm/K near 66 K and a broad plateau of about 0.08-0.10 ohm/K from roughly 70 to 78 K before decaying. The second 'bump' is a shoulder, not a separate maximum. The smoothing and differentiation method (window, step) is not stated, and the derivative of a broadened transition is sensitive to both.

**Literature.** None cited for the feature.

**Alternatives.** A shoulder in dR/dT of an in-field R(T) in a thin film can arise from inhomogeneity, from the dark vortex-state response of YBCO (field-dependent transition structure in dark epitaxial films is documented, Koch et al., C-013, abstract), or from processing choices.

**Standard practice.** The feature should be shown robust to the derivative method and compared with the dark film at 9 T. (Checklist items: P-9, P-11, P-23.)

**Strongest reading.** At 9 T the dR/dT curve has one peak and a broad shoulder; 'two distinct bumps' overstates the shoulder.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** Raw R-T data at 9 T with the differentiation parameters, in the dark and under illumination.

### E-03: two humps from irradiated and unirradiated regions

**Claim (verbatim).** "the appearance of two humps in the 300 nm YBCO film likely arises from contributions from both the intrinsic superconducting film and the region within the laser penetration depth, with the magnetic field further enhancing photon-induced vortex–antivortex pairs22,23 and amplifying the difference between the intrinsic superconducting YBCO and the laser-irradiated region." (p. 9)

**Internal evidence.** The argument is that only the top 75 nm or so is suppressed by light. If so, at H = 0 T the dark underlayer (about 225 nm, dark Tc-zero 81-85 K in the paper's own figures) would carry current in parallel and the film's resistance would reach zero near that temperature. Instead, at 172.9 mW/cm2 Fig. 4a (0 T) reaches zero only near 77-78 K (Tc-zero lowered by about 9 K, Fig. 2g), which implies the whole thickness is affected: a film-wide effect such as heating rather than a top-layer effect. No depth-resolved measurement is made.

**Literature.** Ref 22 (Kadin et al., abstract, C-005) proposes photon-assisted vortex-antivortex pair creation in two-dimensional superconductors near a vortex-unbinding transition, a theory proposal. Ref 23 (Walko et al., abstract, C-006) compares photon and thermal pair creation with 850 nm light in two-dimensional films and junction arrays. Neither concerns a 300 nm c-axis YBCO film at 9 T, and neither abstract mentions field enhancement. Ref 21: see C-10.

**Alternatives.** (a) The dark response of YBCO to 9 T: field-dependent transition structure is standard in dark epitaxial films (Koch et al., C-013); no dark 9 T curve is shown. (b) Inhomogeneous illumination or thermal gradients. (c) a-axis grains (Fig. 1e). None is tested.

**Standard practice.** A dark control at the same field and orientation (P-27), and a depth-resolved or multi-thickness measurement. (Checklist items: P-6, P-8, P-27.)

**Strongest reading.** At 9 T under light the 300 nm film shows a dR/dT peak and a shoulder; their origin is not established and the top-layer account does not fit the zero-field transition.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, Fig. 2g, p. 9; C-005; C-006; C-013
- **Would settle it:** A dark 9 T R-T curve on the same film with the same contacts and field orientation; and the field series on films of several thicknesses.

### E-04: 9 T does not change Rn in the 15 nm film

**Check.** Fig. 4b (15 nm) shows the 0 T and 9 T R-T curves converging by about 85-100 K at about 40 ohm, so 9 T does not change the normal-state resistance under illumination. The comparison with 'the dark condition' cannot be checked: no dark curve appears in Fig. 4 (both curves are under 172.9 mW/cm2). For the 300 nm film (Fig. 4a) the two curves also approach one another at 90 K (about 1.67 and 1.72 ohm), so the 'contrast' between the films is not evident in the normal-state values.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4b
- **Would settle it:** A dark 9 T R-T curve of the 15 nm film with the same contacts.

### E-05: single dR/dT bump in the 15 nm film

**Check.** Fig. 4b: dR/dT at 0 T has one peak (about 3 ohm/K near 72 K); at 9 T it is a single broad bump (about 1.6 ohm/K near 66 K). The description is accurate. The transition at 9 T in this film is broad (about 20 K wide), so a weak second structure might not be resolved.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03, E-05
- Registry changes made in this phase: none
