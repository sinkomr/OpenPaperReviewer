# Group C: Crystal structure (XRD)

Re-read before this group: §2 XRD paragraph and Eq. (1); §3 p. 8; Fig. 3 at native resolution.

### C-01: Texture transition from (200) to (111)

**Claim (verbatim).** "caused a texture transition from a dominant (200) to (111) orientation" (Abstract; §3 p. 8; Fig. 3)

**Internal evidence.** Fig. 3 shows all six films. At 5.0 and 7.0 × 10⁻³ mbar the (200) peak is several times stronger than (111). At 9.0 × 10⁻³ they are of similar height. At 1.0, 1.5 and 1.8 × 10⁻² mbar (111) dominates, and (200) is weak or barely visible. In a powder of rock-salt NbTiN, (200) and (111) are of comparable intensity, so a reversal this large is a genuine change in preferred out-of-plane orientation and not a structure-factor effect. The progression is monotonic over six films.

**Literature.** A (200) → (111) switch with decreasing ion/atom energy is well known for sputtered rock-salt nitrides. The paper's own earlier HiPIMS work also discusses (200) texture [C-001].

**Alternatives.** A symmetric θ–2θ scan sees only grains with planes parallel to the surface, so it cannot give the texture strength or the in-plane distribution (P-30). That limits how far the texture can be quantified, not the direction of the change.

**Standard practice.** Texture is usually quantified with texture coefficients, rocking curves or pole figures (P-30). For the qualitative claim made, these are optional.

**Strongest reading.** The claim as written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: Peaks below reference at low pressure, shifting up with pressure

**Check.** From Fig. 3 the (111) peak moves from ~35.35° (5 × 10⁻³ mbar) to ~35.85° (1.8 × 10⁻² mbar), against a dashed reference at ~35.6°. The (200) peak at low pressure (~40.9°) lies below its reference (~41.4°). The direction and size of the shift are clear. No angle standard or displacement correction is mentioned (P-31), but a 0.5° shift is far larger than typical displacement errors for a flat film on Si.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-03: Lattice parameter 4.40 → 4.34 Å

**Check.** Recomputed from peak positions read off Fig. 3 with λ = 1.5406 Å: (111) at 35.35° gives a = 4.39 Å, (200) at 40.9° gives 4.41 Å, and (111) at 35.85° gives 4.34 Å. These agree with the stated ~4.40 and ~4.34 Å. The paper does not say which peak or method was used and gives no uncertainty (P-21). The agreement makes this a plain supported value.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-04: Compressive stress at low pressure relaxing towards tensile

**Claim (verbatim).** "suggesting an enlarged out-of-plane lattice spacing. This is commonly associated with compressive in-plane stress caused by energetic particle bombardment ... indicating a reduction of compressive stress and a possible transition towards tensile stress." Conclusion: "reduced compressive stress" (§3 p. 8; §4)

**Internal evidence.** The only evidence is the out-of-plane lattice spacing from the symmetric scan (C-02, C-03). No stress measurement is reported: no sin²ψ, no wafer curvature, no in-plane lattice parameter (P-27). The Introduction promises that the design allows the effect of pressure on "residual stress ... to be directly evaluated" (§1 p. 3), but stress is never measured directly. The texture also changes across the series (C-01), so different reflections, with different elastic constants, are compared at the two ends.

**Literature.** Windischmann's review supports the general picture: "compressive stress, observed in zone T-type, dense films, is interpreted in terms of the atomic peening mechanism" and tensile stress in porous zone-1 films by grain-boundary relaxation, with pressure a controlling parameter [C-004]. Hoffman's review concerns the same pressure-driven stress reversal in magnetron-sputtered films [C-005]. These make the interpretation plausible; they do not show it for these films.

**Alternatives.** (1) Composition: with the N₂ fraction fixed, the N₂ partial pressure rises ~3.6× over the series (A-01). Ref. [24], cited by the paper, reports that "Excessive or insufficient N concentration in NbTiN leads to sublattice expansion or distortion" [C-003]. A change in N/(Nb+Ti) or in Ti/Nb would shift the lattice parameter at zero stress. (2) Trapped Ar or interstitials from energetic bombardment expand the lattice independently of macroscopic stress. (3) The vacancy population itself, which the paper says changes (group D), also alters the lattice parameter. Nothing in the paper separates these from stress, and composition is not measured (P-26).

**Standard practice.** A stress claim normally rests on sin²ψ XRD or substrate-curvature measurement, together with measured composition (P-27, P-26).

**Strongest reading.** The out-of-plane lattice spacing falls from ~4.40 to ~4.34 Å as pressure rises. That is consistent with relaxation of compressive stress, but equally consistent with a change in stoichiometry or in point-defect or Ar content.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §3 p. 8, Fig. 3, §4; C-003; C-004
- **Would settle it:** sin²ψ (or wafer-curvature) stress measurement for each film, with measured N/(Nb+Ti) and Ti/Nb.

### C-05: Crystallite size 18 → 36 nm

**Claim (verbatim).** "The estimated crystallite size shows an increasing trend with deposition pressure, increasing from approximately 18 nm at lower pressures to around 36 nm at higher pressures." (§3, p. 8)

**Internal evidence.** No per-sample values are given. Reading FWHMs from Fig. 3 (~0.4° for (200) at 5 × 10⁻³ mbar, ~0.2° for (111) at 1.8 × 10⁻² mbar) and applying Eq. (1) with K = 0.9 gives ~21 nm and ~42 nm. That agrees with the stated range within the precision of reading a plot. Which peak was used, and whether the instrumental broadening was subtracted, are not stated (P-32). The low- and high-pressure values come from different reflections, i.e. different crystallographic directions, because the dominant peak changes.

**Literature.** The Scherrer method is standard [30]; its limits for nanocrystalline material are the subject of that reference, which was not opened.

**Alternatives.** Peak width also comes from microstrain. The paper itself argues that compressive stress from atomic peening is highest at low pressure (C-04), and peening also produces inhomogeneous strain, which broadens peaks. A fall in microstrain would narrow the peaks without any change in crystallite size. The paper does not separate the two, for example by Williamson–Hall analysis using (111)/(222) or (200)/(400).

**Standard practice.** Size claims from broadening normally remove the instrumental profile and separate size from strain (P-32).

**Strongest reading.** The XRD peaks narrow by about a factor of two with pressure. This is consistent with larger coherent domains, a smaller microstrain, or both.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3 p. 8, Eq. (1), Fig. 3
- **Would settle it:** Williamson–Hall or Warren–Averbach analysis using higher-order reflections from the measured 20–95° range, after subtracting an instrumental profile from a standard.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (texture as an alternative in E-03), C-04 (headline stress statement), C-05 (bears on D-06 and E-04)
- Registry changes made in this phase: none
