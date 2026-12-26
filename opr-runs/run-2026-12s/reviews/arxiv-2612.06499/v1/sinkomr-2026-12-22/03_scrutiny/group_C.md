# Group C: Depth structure at D = 0

### C-01: Cylindrical core

**Check.** Fitted R runs from 63.96 to 64.78 nm, about 1.3 % (Fig. 4d), below the 5 nm depth step and close to the 1 nm in-plane cell.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** R varies by under 1 nm through the film.

### C-02: Twisting helicity

**Claim (verbatim).** "a helicity that twists through the film thickness, driven by the depth-dependent demagnetising field." (Abstract)

**Internal evidence.** Fig. 4(f) shows γ rising monotonically from ≈0.12π to ≈0.88π at D = 0, and Fig. 1(d-f) agrees. With no DMI, the demagnetizing field is the only term that depends on z. The sense (inward at the bottom, outward at the top for a +z core) is what the stray field of the core requires.

**Literature.** Bloch-centre, Néel-surface walls from dipolar fields are established [C-005, C-007, C-008].

**Alternatives.** None credible.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(f); C-005
- **Summary:** Shown in the simulation and consistent with established work.

### C-03: Span of γ

**Check.** 0.88π - 0.12π = 0.76π (±0.03π, read from Fig. 4f), matching 3π/4. The end values are layer centres, 2.5 nm inside each surface.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the plot.

### C-04: Wall width variation

**Claim (verbatim).** "The domain-wall width w, shown in Fig. 4(e), also varies only slightly with depth." (Sec. III B)

**Internal evidence.** Fig. 4(e) shows w = 10.2 nm in the outer layers and 5.9 nm in the central ones, a ratio of 1.7 (a 73 % change). The same sentence group calls R's 1.3 % variation small. The depth variation (4.3 nm) is about six times the change of ⟨w⟩ with D (0.7 nm, Fig. 5c) that the paper treats as a result.

**Literature.** Depth-dependent bubble wall width is reported [C-005].

**Alternatives.** None: the figure is direct. The two values are near sqrt(A/Ku) = 6.0 nm and sqrt(A/Keff) = 10.2 nm (my estimate), consistent with a large local change in the demagnetizing contribution.

**Strongest reading.** w varies strongly and symmetrically with depth.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(e)
- **Would settle it:** nothing further is needed; the text should match the figure.
- **Summary:** Fig. 4(e) shows w changing from 5.9 to 10.2 nm, not slightly.

### C-05: Why mx misfits

**Claim (verbatim).** "This depth-dependent structure is not fully captured by the analytical profile, which assumes a constant helicity. The difference is particularly visible in mx because this component is small near the central layer." (Sec. III B)

**Internal evidence.** The fit is made separately in each layer (Sec. II D), with its own γ, so variation between layers cannot cause a misfit within one layer. In Fig. 4(a) the peak heights agree (±0.19) but the data have much broader tails than the fit: a difference of radial shape.

**Alternatives.** A long-range radial stray-field component in mx, with a length scale unlike that of the wall, which a single-γ sech-type wall cannot describe. A radius-dependent γ within the layer would do the same.

**Strongest reading.** The one-γ ansatz misses the mx tails.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II D, Fig. 4(a)
- **Would settle it:** plot the fit residual and γ(ρ) within the central layer.
- **Summary:** A per-layer fit cannot misfit because helicity differs between layers.

### C-06: Depth of the plotted line scan

**Claim (verbatim).** "Figure 4(a)–(c) shows the magnetization line scan at the central layer (z = 22.5 nm), together with the best-fit analytical profile." (Sec. III B)

**Internal evidence.** By Eq. (7), mx at x > 0 is -sin θ cos γ. Fig. 4(f) gives γ ≈ 0.44π at z = 22.5 nm, so mx(x>0) should be about -0.19. Fig. 4(a) shows about +0.19, which needs γ ≈ 0.56π, the value at z = 27.5 nm (the layer Fig. 1 calls central).

**Alternatives.** Either the panels show z = 27.5 nm, or the z axis of Fig. 4(f) or the sign convention is reversed. A reversal would be unphysical for the stray field (C-02), so the label is the likelier error.

**Strongest reading.** The scan is of one of the two central layers.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (7), Fig. 4(a, f)
- **Would settle it:** the authors' layer index for Fig. 4(a-c).
- **Summary:** The sign of the plotted mx matches γ at z = 27.5 nm, not 22.5 nm.

## Group C summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
