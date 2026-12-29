# C Josephson transport and temperature

### C-01: Device matrix

**Claim (verbatim).** "We fabricated Josephson junctions by coupling ZrTe5 to two different superconductors, Al and NbN, with junctions oriented along the a- and c-axes" (5 Results, Fig 3a–c, Methods p9)

**Internal evidence.** The SEM and circuit overlays in Fig. 3 show two a-axis bridges and a c-axis bridge. Methods names both stacks.

**Literature.** C-038 is a different implementation. Contact identity comes from p9.

**Alternatives.** The two patterned Al widths differ. Orientation and material vary together.

**Standard practice.** P-16, P-20. Report the matrix as paired conditions.

**Strongest reading.** Two Al/a junctions and one NbN/c junction were fabricated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: 5 Results, Fig 3a–c, Methods p9; C-038
- **Summary:** Two Al/a junctions and one NbN/c junction were fabricated.

### C-02: Critical current

**Claim (verbatim).** "a well-defined critical current" (5 Results, Fig 3a–d)

**Internal evidence.** In Fig. 3a–c low-T plateaus near zero voltage give way to finite slopes on both polarities. Panel d orders the currents 3 > 1 > 2 at base.

**Literature.** C-038 uses switching transport for this observable.

**Alternatives.** Rounding can shift thresholds, but the cold plateau disappears on warming.

**Standard practice.** P-10, P-18. A criterion is optional for presence and necessary for precision.

**Strongest reading.** Each sample has a resolvable operational critical current.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: 5 Results, Fig 3a–d; C-038
- **Summary:** Each sample has a resolvable operational critical current.

### C-03: Josephson coupling

**Claim (verbatim).** "induced superconductivity in all junctions" (6 Results, Figs 3–5)

**Internal evidence.** Both Al devices and the NbN device lose the zero-voltage branch with T and modulate it with field. A weak link between ordered banks permits a phase-dependent current along either axis. The observed areas of a few µm² from perpendicular interference are reasonable for the micron electrode spans. At 20 mK kBT ≈1.72 µeV. For 17 nA, ℏIc/2e ≈5.6×10⁻²⁴ J ≈35 µeV, some twenty thermal units, sufficient for a visible branch. Fig. 3a–c differ in slopes, noise and current ranges.

**Literature.** C-011 and C-038 offer Josephson comparators without certifying these devices.

**Alternatives.** An isolated lead transition cannot explain multiple field periods across the gap. The micrographs disfavor a visible short. Current through an interfacial layer would still be proximity transport in the hybrid.

**Standard practice.** P-6, P-13, P-16. Switch distributions and contact blanks would refine the assignment. Field and temperature tests suffice for the operational claim.

**Strongest reading.** All three displayed hybrids support Josephson coupling through the contacted region.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: 6 Results, Figs 3–5; C-011; C-038
- **Summary:** All three displayed hybrids support Josephson coupling through the contacted region.

### C-04: Thermal model

**Claim (verbatim).** "the discrete level spacing δE of the Andreev bound states sets the relevant energy scale" (6 Results, Fig 3d)

**Internal evidence.** The p6 exponent is dimensionless. With δE = πℏv/L for a clean normal-incidence ladder, the exponent becomes −2πkBTL/ℏv. This fixes a scale under the stated idealization.

**Literature.** C-036 treats quantized levels, the C-037 abstract confirms rapid thermal decay in the pure sandwich (coefficient unverified) and C-038 distinguishes the slope scale from the spacing by 2π².

**Alternatives.** Different path lengths weight modes differently. C-045 gives a different diffusive scale.

**Standard practice.** P-15, P-28. Use this as a regime prediction, with the high-T restriction in Fig. 3d.

**Strongest reading.** The formula is a useful clean long-link thermal scale.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: 6 Results, Fig 3d; C-036; C-037; C-038
- **Summary:** The formula is a useful clean long-link thermal scale.

### C-05: Exponential intervals

**Claim (verbatim).** "All three junctions exhibit this exponential temperature dependence." (6 Results, Fig 3d)

**Internal evidence.** The caption limits fits to higher T. Dev 3 is flat within scatter below ~200 mK, compatible with low-T saturation. Interpolating the plotted trend at 250 and 450 mK gives about 108 ±6 and 22 ±5 nA. Thus T₀ ≈ 200 mK/ln(108/22) = 126 ±18 mK and 2π²kBT₀ ≈0.21 ±0.03 meV. This is a reading tolerance, with no allowance for criterion or T calibration. For comparison Dev 1 falls from ~30 ±2 to 6 ±2 nA (100–250 mK) over ~150 ±10 mK, T₀ ≈93 ±21 mK. Dev 2 drops from ~11 ±1 to 2 ±0.6 nA (50–200 mK) over ~150 ±10 mK giving ~88 ±17 mK. All have the correct decreasing sign. Dashed curves have neither residuals nor quoted slopes.

**Literature.** C-038 includes low-T saturation. C-045 reproduces an apparent exponential over finite ranges.

**Alternatives.** A decaying diffusive curve can fit on a limited span. Thermal rounding can bias the last points. The high-T caption already answers the plateau objection.

**Standard practice.** P-3, P-11, P-28, P-29. The high-T shapes stand as observations. The abstract uses them diagnostically, making fit stability essential.

**Strongest reading.** All three display high-temperature decays approximated by exponentials over the selected intervals.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: 6 Results, Fig 3d; C-038; C-045
- **Would settle it:** Release criterion-dependent log-current fits with errors and common-range diffusive residuals.
- **Summary:** All three display high-temperature decays approximated by exponentials over the selected intervals.

### C-06: Bulk path length

**Claim (verbatim).** "the estimated mean free path is too short to support ballistic transport over the junction length" (6 Results, Note 2)

**Internal evidence.** Note 2 and dimensions in Table S1 are unavailable. The 2 µm SEM bars give no transport lifetime. One needs ℓ = vFτtr along the current axis and L on the same device.

**Literature.** C-034 concerns separate specimens and C-038 a length series in graphene.

**Alternatives.** Hall mobility can average over parallel bands and quantum and transport lifetimes need not agree.

**Standard practice.** P-4, P-17, P-28. A numerical ℓ/L comparison needs device linkage.

**Strongest reading.** The bulk length comparison remains unaudited.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: 6 Results, Note 2; C-034; C-038
- **Would settle it:** Supply Note 2 with directional mobility, band inputs and dimensions for every bridge.
- **Summary:** The bulk length comparison remains unaudited.

### C-07: Diffusive exclusion

**Claim (verbatim).** "is incompatible with a trivial diffusive transport scenario" (7 Results, Fig 3d)

**Internal evidence.** The only cited discriminator in the sentence is Fig. 3d. Allow Ic ∝ T^(3/2) exp(−a√T). Fix a from the Dev 3 endpoints above. In kelvin units a ≈ [ln(108/22)+1.5 ln(0.45/0.25)]/(√0.45−√0.25) ≈14.5 K⁻¹ᐟ². At 0.35 K this predicts ~47.5 nA versus ~48.7 nA for the endpoint exponential, inside the visual tolerance. At 300, 340, 380 and 420 mK, the two curves differ by about 1.4, 1.3, 0.9 and 0.4 nA, respectively. This comparison tests the specificity of the thermal shape. A fit of the absolute scale would require normal resistance, contact and gap data.

**Literature.** C-045 after Eq. 3 explicitly finds this degeneracy in ordinary diffusive junctions. C-038 adds a cavity cross-check absent here.

**Alternatives.** The diffusive example alone defeats the claimed incompatibility. Finite gap variation adds flexibility.

**Standard practice.** P-8, P-29. A concrete countermodel addresses the exclusion even without supplementary bulk estimates.

**Strongest reading.** The asserted incompatibility conflicts with a diffusive temperature curve that mimics the reported decay.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: 7 Results, Fig 3d; C-045; C-038
- **Would settle it:** Use a length series with independently measured diffusivity to test L⁻² versus L⁻¹ energy scaling.
- **Summary:** The asserted incompatibility conflicts with a diffusive temperature curve that mimics the reported decay.

### C-08: Carrier assignment

**Claim (verbatim).** "the supercurrent is predominantly carried by topological surface states rather than bulk channels" (6 Results, Fig 3d)

**Internal evidence.** The SdH traces show an available competing pocket. Even if the assumed dirty bulk were demonstrated, a Josephson current need not travel ballistically. The junctions have no resolved band labels.

**Literature.** C-038 benchmarks a conventional ballistic channel. C-045 establishes diffusive coupling. C-024 supplies a plausible side band.

**Alternatives.** Ordinary accumulation layers could be cleaner than the interior. The temperature shape leaves bulk diffusion available too.

**Standard practice.** P-8, P-13, P-34. A quantitative channel partition is needed because support for an available channel is weaker than support for dominance.

**Strongest reading.** A surface contribution is plausible. Its fraction and topological identity are unresolved.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: 6 Results, Fig 3d; C-038; C-045; C-024
- **Would settle it:** Deplete the bulk while tracking a separately characterized side band and its critical current.
- **Summary:** A surface contribution is plausible. Its fraction and topological identity are unresolved.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-03, C-05, C-07, C-08
- Registry changes made in this phase: none
