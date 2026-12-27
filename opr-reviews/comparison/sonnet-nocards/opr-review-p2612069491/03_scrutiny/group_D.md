# Phase 3: Scrutiny, Group D: Magnetic field under illumination

### D-01: Fig

**Check.** The 9 T R-T curve in Fig. 4a starts to fall at about 85 K and reaches zero near 60 K, against a sharp transition near 80 K at 0 T, as described. Field orientation relative to the film is not stated (a note).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: The 9 T derivative shows one peak near 66 K and a shoulder near 72-75 

**Claim (verbatim).** "Analysis of the first derivative of the R-T curves (dR/dT) reveal a single bump-like feature at H = 0 T, whereas two distinct bumps emerge at H = 9 T." (p.8, Fig. 4a)

**Internal evidence.** In Fig. 4a the green 9 T dR/dT has a clear maximum near 66 K (about 0.1 ohm per K) and a broad shoulder or plateau near 72-75 K (about 0.07). A two-peak structure is not clearly resolved. Derivative step size and smoothing are not stated.

**Literature.** None.

**Alternatives.** Derivative noise; ordinary broad field-broadened transition (grain and intergrain parts).

**Standard practice.** Features in a derivative should be shown robust to smoothing (P-11).

**Strongest reading.** Under 9 T the dR/dT curve is broader and has a peak and a shoulder; the shoulder as a separate bump is not established.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** Derivative from raw data at several smoothing widths, and dark 9 T for comparison.

### D-03: In Fig

**Check.** Fig. 4b shows the red (9 T) and black (0 T) curves merging above about 85 K near 36-41 ohm. 'Relative to the dark condition' is imprecise because the 0 T curve is itself taken under illumination.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-04: The arithmetic (75/300 = 25%) agrees, but ref

**Claim (verbatim).** "The penetration depth of the 532 nm laser in YBCO has been reported to be 70–80 nm21. Consequently, the 15 nm YBCO film is fully penetrated by the laser, whereas only approximately one-fourth of the 300 nm YBCO film is penetrated." (p.9)

**Internal evidence.** Recomputation: 70-80 nm divided by 300 nm is 23-27%, i.e. 'approximately one-fourth', and 15 nm is far below 70 nm. The value comes only from ref. 21.

**Literature.** Li et al. [C-004, abstract] concerns Raman studies of laser-written patterns and oxygen-content change at power densities of mW per square micrometre; the abstract does not give an optical penetration depth at 532 nm. The full text was not opened, so the 70-80 nm figure is not verified. 'Penetration depth' is also ambiguous between absorption depth and the depth sampled by Raman scattering.

**Alternatives.** Not applicable.

**Standard practice.** State the absorption coefficient and reflectance at 532 nm and the source (P-26).

**Strongest reading.** If the cited value holds, a 15 nm film is fully illuminated and a 300 nm film is illuminated to about a quarter; the value is unverified.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p.9; C-004 (abstract only)
- **Would settle it:** Open ref. 21, or measure transmission and reflectance of the films at 532 nm.

### D-05: No dark 9 T curve is shown, and a 9 T field creates far more vortices 

**Claim (verbatim).** "the appearance of two humps in the 300 nm YBCO film likely arises from contributions from both the intrinsic superconducting film and the region within the laser penetration depth, with the magnetic field further enhancing photon-induced vortex–antivortex pairs22,23" (p.9)

**Internal evidence.** No 9 T curve without light is shown for either film, so the two-feature structure cannot be assigned to the light. The proposal needs the unilluminated bottom layer to remain superconducting while the top 75 nm is suppressed, yet no depth-resolved measurement is shown. Nine tesla induces a high density of field-created vortices; the paper gives no estimate of photon-induced pair density against that.

**Literature.** Kadin et al. (ref. 22) and Walko et al. (ref. 23) were reached by record only (title: photon-assisted vortex depairing in two-dimensional superconductors; photon-induced vortex-antivortex pair creation in superconducting films), so what they report is unverified here; their titles indicate a two-dimensional film regime.

**Alternatives.** Two-step field-broadened transition seen without light (grain and intergrain parts, or thickness-dependent vortex pinning); lateral inhomogeneity from the beam profile; heating.

**Standard practice.** A dark 9 T control and a depth-resolved test (several thicknesses) are the minimum (P-6, P-13).

**Strongest reading.** Under illumination the 300 nm film has a broad two-component transition at 9 T; the cause is not identified.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02, D-04
- **Basis:** paper: p.9; no 9 T dark control shown
- **Would settle it:** Dark R-T and dR/dT at 9 T and at several fields, and the same under illumination.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02, D-05
- Registry changes made in this phase: none
