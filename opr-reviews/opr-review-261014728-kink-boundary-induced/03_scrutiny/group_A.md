# Group A: Samples and kink structure

Re-read before this group: Results pp. 3–4, Fig. 1(a, b), Fig. 3(a), Experimental details (growth).

### A-01: CVD growth and kink formation by stress relaxation

**Claim (verbatim).** "High-quality FTS nanosheets are synthesized via chemical vapor deposition, where stress relaxation during growth leads to the formation of a cusp-like kink-band boundary at the center of the flake." (Introduction, p. 2)

**Internal evidence.** The growth recipe is given (precursors, masses, gases, 520 °C for 5 min, fan cooling). Fig. 1(a) TEM/FFT and Fig. 1(b) AFM show a nanosheet with a ridge, and Fig. 1(c) shows a sharp transition with zero resistance, which supports "high-quality". The mechanism ("stress relaxation during growth") is asserted: no growth series, no comparison of cooling rates, no statistics on how often kinks form, and the Results only say "controlled growth conditions" without stating which conditions produce a kink. Whether the kink could also form during transfer or device fabrication is not discussed.

**Literature.** The CVD route follows [32] (record matches; not opened in this run). Not needed for the verdict.

**Alternatives.** Folding or buckling during cooling (thermal-expansion mismatch with SiO2), during transfer, or during lithography would give a similar ridge. Nothing in the paper distinguishes these.

**Standard practice.** A growth-mechanism claim would normally be backed by varying the condition said to cause it (P-44). Composition is nominal (P-45); a note, not needed for this claim.

**Strongest reading.** CVD gives superconducting FeTe0.7Se0.3 nanosheets, some of which contain a tall ridge with asymmetric flanks; the cause of the ridge is a plausible but untested suggestion.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Experimental details p. 10; Fig. 1(a, b)
- **Would settle it:** a growth series showing kink yield and geometry against cooling rate or the controlled condition, with kinks imaged before any transfer or processing.

### A-02: Crystalline continuity across the boundary

**Check.** The Fig. 1(a) inset shows lattice fringes running through the dashed boundary region at the 10 nm scale and a single-crystal FFT along [001]. This is on a flake transferred to a Cu grid, not on a measured device, and the area contributing to the FFT is not stated (P-38, P-39), but the observation as written is shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-03: AFM thickness and asymmetric slopes

**Check.** Fig. 1(b) shows a ~60 nm step in region 2 and a ~1600 nm peak in region 1, with the left profile decaying over ~3 µm and the right over ~1 µm. Tip shape and mode are not stated (P-40), so the steep right flank may be tip-limited, but the left/right difference is far larger than such an effect. Which flake (D1 or another) was imaged is not stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-04: Curved quasi-two-dimensional superconductor

**Claim (verbatim).** "the kink is formed by a continuous FTS nanosheet rather than a bulk volume, therefore can be regarded as a curved, quasi-two-dimensional superconductor." (Results, p. 3)

**Internal evidence.** The cross-section in Fig. 3(a) shows a continuous sheet folded into a tent shape, so "continuous nanosheet rather than a bulk volume" is shown geometrically. "Quasi-two-dimensional superconductor" is a statement about superconducting dimensionality; the flake is 60 nm thick (Fig. 1b), and no comparison of thickness with the coherence length, no anisotropy of Hc2, and no thickness dependence is given. The BKT analysis (B-02, B-03) is the only further support and does not establish two-dimensionality by itself.

**Literature.** None cited for it.

**Alternatives.** A 60 nm sheet may behave as a thin three-dimensional anisotropic superconductor; geometric thinness alone does not make the superconductivity two-dimensional.

**Standard practice.** Dimensionality is normally shown by the angular dependence of Hc2 (Tinkham-like cusp) or thickness relative to ξc (P-47). The paper has the angular Rω data (Fig. 3d) but does not analyse them this way.

**Strongest reading.** The kink is a continuous curved sheet; that it is a two-dimensional superconductor is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b), Fig. 3(a)
- **Would settle it:** the angular dependence of Hc2 from the Fig. 3(d) data compared with 2D (Tinkham) and 3D anisotropic forms.

### A-05: Nonuniform strain governed by curvature

**Claim (verbatim).** "The formation of the three-dimensional kink boundary introduces spatially nonuniform strain governed by the local curvature on either side of the ridge." (Results, p. 3)

**Internal evidence.** The only evidence is geometry: asymmetric AFM profiles (Fig. 1b) and two radii of curvature, R1 = 550 nm and R2 = 90 nm (Fig. 3a). No strain is measured anywhere: no Raman shift map, no nano-beam or 4D-STEM diffraction, no geometric phase analysis of the HRTEM image. Recomputed: the elastic bending strain at the surface of a plate is about t/2R. For t = 60 nm and R2 = 90 nm this is ~33 %, far beyond any elastic limit; even for a sheet a third as thick it is ~10 %. Such curvature must therefore be accommodated largely by interlayer slip, dislocations or kink-band formation (the paper itself uses "kink-band"), so the actual lattice strain, and its gradient, cannot be read off the curvature.

**Literature.** In the precedent the paper cites for strain-gradient nonreciprocity, ref. [13], the strain gradient was measured by X-ray reciprocal-space mapping and STEM strain mapping [C-005].

**Alternatives.** The curvature could be relaxed almost entirely by slip between van der Waals layers, leaving little elastic strain; local strain could be concentrated at the cusp; the asymmetry could be in thickness or defect density rather than strain.

**Standard practice.** Strain claims in layered materials and films are normally measured on the region that produced the data (P-41, T-VAN-DER-WAALS 3 and 5, T-THIN-FILM-GROWTH 5). This is the gap the claim needs closed.

**Strongest reading.** The kink has strongly asymmetric curvature, so the lattice is deformed nonuniformly in some way; whether this is an elastic strain gradient, and its size and direction, are not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b), Fig. 3(a), no strain measurement anywhere; C-005
- **Would settle it:** a spatially resolved strain map (Raman or nano-beam/4D-STEM diffraction) across the kink of a measured device.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-03, A-04, A-05
- Registry changes made in this phase: A-01 headline flag set to no (its abstract sentence is judged as headline claim F-02)
