# Group G: Simulated imaging

Re-read before writing: Sec. II G (pp. 4–5), Sec. III G (pp. 10–11), Fig. 8 (page 10 rendered at 220 dpi); mag2exp paper [43] (C-007, full text).

### G-01: normal-incidence X-ray images are nearly indistinguishable

**Check.** Fig. 8(a,b) show the same bright disc of the same size for both states, as they must: in mag2exp the XMCD contrast is "only sensitive to the magnetization parallel to the propagation direction of the light" [C-007], so at normal incidence it is ∫mz dz, which B-01 shows is the same for both. Supported within the model.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### G-02: type 1 two-lobed, type 2 four-lobed differential contrast

**Check.** Fig. 8(c) shows one bright lobe at +y and one dark lobe at −y for type 1. Fig. 8(d) shows four weaker lobes of alternating sign on the diagonals for type 2, on the same colour scale. This is as described. It is also what one expects: for type 1 the Néel components of the two surface regions have opposite sign and largely cancel in projection, leaving the Bloch (tangential) part, whose mx ∝ y. For type 2 the wall's in-plane moment points mostly along +y (Fig. 3e), so mx is non-zero mainly near the Bloch lines.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### G-03: the ±30° differential contrast separates the two states clearly

**Claim (verbatim).** "In contrast, the differential contrast from opposite tilts in the xz plane separates them clearly" (Abstract; also Sec. III G and Conclusions)

**Internal evidence.** The evidence is one pair of images (Fig. 8c,d) for one type 1 and one type 2 configuration at D = 0, R ≈ 64 nm, with one orientation of the type 2 Bloch lines relative to the tilt axis, a 50 nm Gaussian blur, and no noise. Four things that would decide whether the separation is "clear" in an experiment are not examined.

1. **Orientation.** The four-lobed type 2 pattern comes from the Bloch lines lying away from the tilt (xz) plane, with the wall moment mostly along y (Fig. 3e). For a type 2 bubble rotated by 90° (wall moment along x), mx would be large over most of the wall, and the differential image would be a ring-like pattern, not four lobes. In experiment the orientation is not controlled. The opposite helicity of type 1 (degenerate at D = 0) flips the sign of Fig. 8(c), which is harmless.
2. **DMI.** Ref. [27] reports Néel walls in this film [C-002], i.e. finite D. With D > 0 the type 1 projection acquires a net radial component (mx ∝ x), rotating or reshaping the two-lobed pattern. The imaging is computed only at D = 0.
3. **Size and resolution.** The experimental radius is 35–42 nm and the STXM resolution in [26] was 65 nm [C-001]. The simulation uses R ≈ 64 nm and 50 nm blur. The four type 2 lobes are separated by roughly the bubble diameter, and at the experimental size they would be close to or below the resolution.
4. **Signal level.** The type 2 lobes in Fig. 8(d) are visibly weaker than the type 1 lobes, a fraction of the normal-incidence contrast (scale ±0.005 against ±0.02). No noise model or signal-to-noise estimate is given.

**Literature.** Tilted-geometry XMCD to access in-plane wall components is established (refs. [54]–[56], records checked, not opened; e.g. [54] [C-011, unverified]). The mag2exp X-ray module does not treat element-specific contrast [C-007]: "we use the approximation that the magnetization is not element specific". For a ferrimagnet imaged at the Co L3 edge this is adequate only if the Co sublattice follows the net magnetization rigidly, which the paper does not discuss.

**Alternatives.** The distinct symmetries could be specific to the one orientation simulated (point 1). Nothing in the paper tests this.

**Standard practice.** P-11, P-12: a claimed discriminator is normally shown to be robust to the uncontrolled variables (orientation, helicity, parameters, resolution, noise), for example over an ensemble of orientations.

**Strongest reading.** For these two relaxed D = 0 configurations, in this orientation, at R ≈ 64 nm, with 50 nm resolution and no noise, the ±30° differential images have different symmetries (two lobes against four). That the method separates type 1 and type 2 bubbles "clearly" under experimental conditions is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(c,d), Fig. 3(e), Sec. II G; C-001; C-002
- **Would settle it:** differential images for the type 2 state rotated in steps (0°–90°) about z, for type 1 and type 2 at a D that gives Néel-like walls, at R ≈ 40 nm with 65 nm blur and realistic noise.

### G-04: LTEM clearly distinguishes the two simulated wall structures

**Claim (verbatim).** "Under the present imaging conditions, LTEM therefore provides a clear distinction between the two simulated wall structures." (Sec. III G, p. 10)

**Internal evidence.** Fig. 8(e) shows a rotationally symmetric bright/dark ring for type 1. Fig. 8(f) shows the ring broken into two half-rings of opposite contrast for type 2. The difference is large and qualitative. The claim is explicitly limited to "the present imaging conditions". At normal incidence, Fresnel LTEM is sensitive to the curl of the projected in-plane magnetization, so it responds to the Bloch-like interior of these D = 0 walls. Néel walls give no normal-incidence LTEM contrast. That is why the abstract's "complementary fingerprint" holds at D = 0 but would need tilted LTEM for the Néel walls reported in [27] [C-002]. The paper does not say this.

**Literature.** mag2exp computes the LTEM phase from the projected magnetization with a Tikhonov filter [C-007]. The method is described (P-24). No electrostatic phase is included, which is the usual simulation idealisation.

**Alternatives.** None that would erase a difference this large under the stated conditions.

**Standard practice.** Adequate for a statement limited to the simulated conditions.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(e,f); C-007

### G-05: the MFM difference is subtler and tip-dependent

**Check.** Fig. 8(g,h) show nearly the same disc, with a faint extra feature at the type 2 wall. The paper's caution matches the figure.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group G summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: G-03, G-04 (H-01)
- Registry changes made in this phase: none
