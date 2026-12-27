# Group G: Simulated imaging

### G-01: Normal incidence

**Claim (verbatim).** "Simulated imaging shows that normal-incidence X-ray microscopy cannot distinguish the two bubble states." (Abstract)

**Internal evidence.** Fig. 8(a, b) look the same at 50 nm FWHM. No difference image or noise level is given. Physically, normal-incidence XMCD measures the depth integral of mz, and the mz profiles are close (Fig. 3c, f), with a slight non-circularity of type 2 (Fig. 1g-i) that 50 nm blur removes.

**Alternatives.** At finer resolution or high signal-to-noise the outline difference might be seen.

**Strongest reading.** As written, at the simulated resolution.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(a, b)
- **Summary:** The blurred normal-incidence images are visually identical.

### G-02: Tilted differential contrast

**Claim (verbatim).** "In contrast, the differential contrast from opposite tilts in the xz plane separates them clearly" (Abstract)

**Internal evidence.** Fig. 8(c, d) differ clearly. ΔI30 measures the depth integral of mx. The type 2 wall orientation at D = 0 is arbitrary in a continuum film, and only one is shown. My derivation for an ideal wall: mx(φ) = -sin φ for type 1 and -sin φ · sign[sin(α-φ)] for type 2 with net wall moment at angle α. The first is odd under φ → φ+π and the second even for every α. So the two remain different by symmetry for any orientation.

**Alternatives.** Noise, and a weaker type 2 signal, could blur the distinction; no noise is modelled (P-12).

**Strongest reading.** For noiseless images at 50 nm resolution of these states, the separation is clear and, by the parity argument, not specific to the orientation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(c, d)
- **Summary:** The two signatures differ by symmetry; noise was not modelled.

### G-03: Four lobes

**Claim (verbatim).** "Whereas the type 1 bubble exhibits a predominantly two-lobed, dipolar-like contrast, the type 2 bubble produces a four-lobed pattern." (Sec. III G)

**Internal evidence.** True of the state shown, whose wall moment points along +y. By the formula under G-02, α = 0 (moment along x) gives mx = |sin φ|: two lobes of the same sign, not four. The paper does not say the pattern depends on orientation (P-13).

**Strongest reading.** Four lobes when the type 2 wall moment is perpendicular to the tilt plane.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 1(k), 8(d)
- **Would settle it:** ΔI30 for the state rotated by 90°.
- **Summary:** The four-lobed pattern holds only for one in-plane orientation of the type 2 state.

### G-04: LTEM

**Check.** Fig. 8(e, f) show a symmetric ring against a ring split into two sectors. Rotating the state rotates the normal-incidence image, so the result does not depend on orientation. No noise is modelled.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The simulated Fresnel images differ strongly.

### G-05: MFM

**Check.** Fig. 8(g, h) differ slightly, and the caution is stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A modest, hedged statement matching the figure.

### G-06: Testable route

**Claim (verbatim).** "These results offer an experimentally testable route to resolving hidden bubble topology in ferrimagnetic thin films." (Abstract)

**Internal evidence.** The virtual images [C-009] give distinct signatures for the two simulated states in tilted XMCD (Fig. 8c, d) and LTEM (Fig. 8e, f), with instrument settings stated (Sec. II G). The tilted-beam difference follows from symmetry (G-02) and the LTEM result does not depend on orientation (G-04).

**Alternatives.** The images are noiseless and use 50 nm blur, against 65 nm in the cited measurement [C-001].

**Standard practice.** Feasibility at experimental resolution and noise (P-12) would strengthen it.

**Strongest reading.** As written: a proposed, testable route. The paper offers the simulations as a reference for further experiments (Sec. III G) and does not claim a feasibility study. Whether the measured DyCo3 textures, with a much wider wall, are such bubbles is a separate question, counted under F-02.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8, Secs. II G, III G; C-001
- **Summary:** The simulations give distinct, testable signatures; noise and experimental resolution were not modelled.

## Group G summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
