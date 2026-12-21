# Group C: Lattice and magneto-structural coupling

Re-read: Sec. IV.B, Figs. 2(c,d), 3(a–c) (rendered at 300 dpi), Table II, SM Table I, SM Fig. 5.

Common to this group: SM Table I gives Rietveld GOF 61.8–66.4 and Rwp 14.2–15.5 % at every temperature, a negative Sr Uiso (−0.00095) at 15 K, an O1 Uiso that falls from 0.0128 (15 K) to 0.0023 (200 K) on warming, and O1/O2 Uiso constrained equal at 100–375 K. The refinement software, constraints, and the uncertainties of the oxygen coordinates are not given. Fig. 3(a,b) show no error bars. These bear on every quantity that depends on oxygen positions (P-17, P-26).

### C-01: Continuous evolution of a and c

**Check.** Fig. 2(c,d) and SM Fig. 5(a,b) show smooth a, c, c/a and V from 15 to 375 K with no discontinuity. Supported as an observation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: c-axis anomaly coinciding with TN

**Claim (verbatim).** "The c-axis lattice parameter exhibits a distinct anomalous response within the 200–240 K range, which coincides with the onset of antiferromagnetic (AFM) order at TN [38, 39]." (Sec. IV.B.1)

**Internal evidence.** Fig. 2(d) shows c(T) with a near-plateau between ~180 and ~240 K and a change of slope near 240–250 K; the error bars there (~0.0005–0.001 Å) are comparable to the size of the feature (~0.001–0.002 Å). SM Fig. 5(a), from the same data, is described as "smooth, conventional thermal contraction profiles across the bulk magnetic transition", which sits uneasily with "distinct anomalous response". The anomaly's onset (~240–250 K) matches the paper's TN of the minority component, not T3D ≈ 225 K of the main order.

**Literature.** [39] could not be opened [C-007]; [38] not read.

**Alternatives.** Point-to-point refinement scatter; temperature-dependent sample displacement in the cryostat.

**Standard practice.** P-16, P-26: the size of an anomaly should be compared with the scatter of the points around a smooth background.

**Strongest reading.** c(T) shows a change of slope of order 0.001 Å between ~180 and ~250 K, onset within ~10 K of the higher magnetic onset.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d); SM Fig. 5(a) caption; C-007
- **Would settle it:** c(T) residuals from a smooth (e.g. Einstein/Debye) background, with refinement uncertainties.

### C-03: Bond angle drops below ~250 K until 150 K

**Claim (verbatim).** "Below ∼ 250 K, the in-plane basal Ir − O1 − Ir bond angle drops sharply untill 150 K, signaling enhanced staggered octahedral rotations (Fig. 3(a)-inset)." (Sec. IV.B.1)

**Internal evidence.** The inset shows the angle stepping from ~164.0° to ~163.5° near 275–280 K, falling most steeply between ~250 and ~225 K, and levelling near 162.0–162.1° below ~200 K; the data start at ~162 K, not 150 K. The decrease therefore begins above 250 K and ends near 200 K.

**Literature.** Not needed.

**Alternatives.** Refinement scatter (see group note).

**Standard practice.** P-5, P-17.

**Strongest reading.** The Ir–O1–Ir angle decreases by ~2° between ~280 and ~200 K, most steeply between ~250 and ~225 K.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(a) inset
- **Would settle it:** the angle with error bars over the full 15–375 K range.

### C-04: Basal bond length increases below ~250 K

**Claim (verbatim).** "Concurrently, the basal bond length increases abruptly below ∼ 250 K before plateauing below ∼ 200 K (Fig. 3(b))." (Sec. IV.B.1)

**Internal evidence.** Fig. 3(b) shows d(Ir–O1) rising from ~1.9625 Å (245–270 K) to ~1.9645 Å (below ~230 K), a change of 0.002 Å (0.1 %), with point-to-point scatter of ~0.0005 Å and no error bars. The value is internally consistent with the rotation: with a = 5.4835 Å at 100 K, (a/√2)/2 / 1.9645 gives cos θ = 0.987, θ ≈ 9.3°, matching Fig. 3(a). The apical bond (SM Fig. 5(c)) scatters by ±0.015 Å from point to point, an indication of how well oxygen positions are determined in this refinement.

**Literature.** [18] reports an in-plane Ir–O of 1.981 Å at 4 K by single-crystal neutron diffraction [C-008], 0.017 Å longer than here.

**Alternatives.** Refinement scatter and correlations between O1 x and thermal parameters (group note).

**Standard practice.** P-17, P-26.

**Strongest reading.** The refined basal bond length shifts by ~0.002 Å near 240–250 K, a step a few times the visible point scatter, with no stated uncertainty.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b); SM Table I; SM Fig. 5(c); C-008
- **Would settle it:** refinement uncertainties on O1 x and d(Ir–O1) at each temperature.

### C-05: Thermal-expansion minima at 240 K and 210 K

**Claim (verbatim).** "The extracted αIr−O1 ... exhibit a sharp negative drop to its absolute minimum precisely at TN = 240 K. ... the derivative increases before showing a second pronounced dip around T2D−3D = 210 K. Crucially, this structural leveling directly matches the crossover to the 3D long-range antiferromagnetic interaction" (Sec. IV.B.1)

**Internal evidence.** αIr–O1 (Fig. 3(b) inset) is the point-to-point derivative of d(Ir–O1) at 5 K spacing, with no error bars. Each "minimum" is a single point; the scatter of α between neighbouring points elsewhere (e.g. 165–200 K: −2 to +2 × 10⁻⁵ K⁻¹) is comparable to the 210 K dip (−3.5 × 10⁻⁵ K⁻¹). A derivative amplifies refinement noise (C-04). The caption labels 210 K as "T3D", while the text calls it T2D−3D and gives T3D ≈ 225 K (P-3).

**Literature.** Not needed.

**Alternatives.** Noise in d(Ir–O1).

**Standard practice.** P-16, P-17: uncertainties propagated into a derivative, or a smoothed derivative with its uncertainty band.

**Strongest reading.** α is most negative near 240 K, where d(Ir–O1) steps (C-04); the 210 K dip is not distinguishable from scatter.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b) inset and caption; Sec. IV.B.1
- **Would settle it:** α with propagated uncertainties from repeated refinements or a denser temperature grid.

### C-06: θoct constant, then expanding below ~245 K

**Claim (verbatim).** "As shown in Fig. 3(a), θoct remains nearly constant upon cooling until it undergoes an abrupt, continuous expansion below ∼ 245 K." (Sec. IV.B.2)

**Internal evidence.** Fig. 3(a) (150–270 K) shows θoct ≈ 8.26–8.35° from 245 to 270 K and an increase to ~9.2° by 150 K, without error bars. The inset, from the same refinement, shows the Ir–O1–Ir angle stepping from ~164.0° to ~163.5° near 275–280 K, which corresponds to θ rising from ~8.0° to ~8.25° above the range plotted in the main panel; so θoct is not constant on cooling from 345 K, only between ~270 and 245 K.

**Literature.** [18] reports 11.8(1)° at 4 K [C-008]; the paper's 8.3–9.2° is ~3° smaller (see C-10).

**Alternatives.** Refinement noise; the ~275 K step.

**Standard practice.** P-17, P-26.

**Strongest reading.** The refined rotation increases continuously on cooling below ~245 K, by ~0.9° down to 150 K.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a) and inset; C-008
- **Would settle it:** θoct with uncertainties over 15–375 K.

### C-07: Fit TN = 243 K, β = 0.186

**Claim (verbatim).** "we perform a critical scaling analysis of the magnetically induced rotation-angle change using ∆θoct ∝ (TN − T)^2β. The fit yields TN = 243 K and β = 0.186" (Sec. IV.B.2)

**Internal evidence.** The fit (Fig. 3(a), legend Tc = 243.26 ± 2.26 K, β = 0.186 ± 0.022) covers ~150–270 K, i.e. down to T/TN ≈ 0.62, with a flat background above TN; the data have no error bars, so the stated uncertainties come from an unweighted fit whose method is not given. Several points between 160 and 205 K deviate from the curve by more than the scatter elsewhere. TN and β are strongly correlated in such fits (P-27); no correlation or range dependence is reported.

**Literature.** Not needed for the number itself.

**Alternatives.** An effective exponent from a wide range; a different background above TN changes β.

**Standard practice.** P-17, P-20, P-27.

**Strongest reading.** A power law with an effective exponent near 0.19 and onset near 243 K describes θoct(T) over 150–270 K.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a), Table II
- **Would settle it:** the fit with weighted points, residuals, and β as a function of the lower bound of the fit range.

### C-08: Structural exponent consistent with 2D XY h4

**Claim (verbatim).** "The fit yields TN = 243 K and β = 0.186, consistent with the critical exponent associated with the 2D XY h4 universality class." (Sec. IV.B.2; abstract: "the lattice distortion inherits the characteristic 2D XY-like critical behavior of the underlying antiferromagnetic order")

**Internal evidence.** β = 0.186 ± 0.022 lies inside the 2D XY h4 window. The abstract's version goes further: that the lattice "inherits" the critical behaviour of the AFM order. The paper's own AFM exponents are β1 = 0.25 ± 0.06 for the minority "2D" component and β2 = 0.36 ± 0.08 / 0.334 ± 0.007 for the majority 3D order (Table I). The structural exponent agrees with β1 within ~1σ and disagrees with the majority 3D exponents by 4–6σ (using the (3 2 4̄) value), while the structural onset (243 K) matches the minority component's TN (244 K). The c-strain fit (C-12) gives 0.258 ± 0.11 with its own problems. The fit range reaches T/TN ≈ 0.6 (C-07), so the value is an effective exponent.

**Literature.** 2D XY h4 systems show 0.125 ≤ β ≤ 0.23; the β value is non-universal within that window [C-009], so "consistent with" constrains little beyond "2D-like". The bulk magnetic order parameter of Sr2IrO4 has β = 0.18(1) [C-008] and 0.195(4) [C-002], both close to the paper's structural 0.186; that agreement, with outside magnetic data rather than the paper's own, is the strongest support for the claim.

**Alternatives.** An effective exponent from a broad fit; refinement noise (group note); coincidental agreement within a non-universal window.

**Standard practice.** P-9, P-15, P-20, P-36: "inherits" needs the structural and magnetic exponents measured on the same sample over the same reduced-temperature range and shown to agree.

**Strongest reading.** The octahedral rotation grows below ~243 K with an effective exponent ≈ 0.19 ± 0.02, in the 2D-like window and close to literature values of the Sr2IrO4 magnetic exponent; agreement with the paper's own magnetic exponents is only with the minority component.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, Table II, Fig. 3(a); C-002; C-008; C-009
- **Would settle it:** the structural and magnetic exponents fitted over the same reduced-temperature range on the same crystal, with range dependence.

### C-09: Quadratic coupling Δθoct ∝ M²

**Claim (verbatim).** "This behavior supports a quadratic coupling between the octahedral distortion and the magnetic order parameter (∆θoct ∝ M²), as expected from minimizing the magnetoelastic free energy within Ginzburg–Landau theory [25, 41, 42]." (Sec. IV.B.2; abstract: "spontaneous structural distortions scale quadratically with the magnetic order parameter")

**Internal evidence.** The quadratic relation is built into the fit form (TN − T)^{2β}: any power law fits it, and the "β" returned is then read as the magnetic β. Quadratic coupling is only tested if that β equals the magnetic β measured independently, or if Δθoct is plotted against the measured magnetic intensity I ∝ M² and found linear. The paper does neither explicitly. Comparing tables: 0.186 ± 0.022 vs β1 = 0.25 ± 0.06 (difference 1.0σ) but vs the majority β2 = 0.334 ± 0.007 (difference ~6σ). Since the 3D component carries 71 % of the magnetic intensity, Δθoct ∝ M²_total would have to follow mostly the 3D onset at 225 K, whereas it starts at ~243 K. The powder (structure) and crystal (magnetism) are different specimens from the same batch. The second piece of evidence, the c-axis strain, is not established (C-11, C-12).

**Literature.** ε ∝ M² is the standard lowest-order magnetoelastic result (E-01; SM Sec. II); the same SM derivation also yields mean-field β = 1/2, so it does not predict the exponent.

**Alternatives.** Linear coupling to M (would give an exponent β, read as β/2 under this fit form, i.e. a "magnetic" β ≈ 0.37); coupling to the minority component only; a structural precursor not tied to M.

**Standard practice.** P-7, P-9, P-15, P-27.

**Strongest reading.** The rotation onset coincides with the higher magnetic onset (~243 vs ~244 K) and its effective exponent, read as 2β, is compatible with the minority component's β1 within large uncertainties; a quadratic relation to the total order parameter is not tested.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Tables I–II, Fig. 2(a), Fig. 3(a); SM Sec. II
- **Would settle it:** Δθoct plotted against the measured (1 2 0) and (3 2 4̄) intensities on a common temperature grid, testing linearity.

### C-10: Near the ab-canted / c-collinear boundary

**Claim (verbatim).** "Moreover, the co-evolving octahedral rotation and tetragonal distortion (apical to basal bond length ratio) places this system near the phase boundary separating the ab-canted and c-collinear magnetic regimes (blue box in Fig. 1(e))." (Sec. IV.B.2)

**Internal evidence.** The blue box in Fig. 1(e) sits at ~8.5° and c/a ≈ 1.06, i.e. the paper's refined rotation (8.3–9.2°) and apical/basal ratio (1.06–1.077, SM Fig. 5(d)). The ratio scatters by ±0.008 between neighbouring temperatures (SM Fig. 5(d)), and the refinement shows the problems in the group note.

**Literature.** Single-crystal neutron diffraction gives a rotation of 11.8(1)° and apical/basal = 2.055/1.981 = 1.037 [C-008], which places Sr2IrO4 well inside the ab-canted region of the same diagram (Fig. 1(e), reproduced from [13]). [39] (not opened) is the other standard structural reference.

**Alternatives.** Systematic error in oxygen positions from laboratory-style X-ray Rietveld refinement of a heavy-atom compound (weak O scattering) with a poor fit (GOF ~65).

**Standard practice.** P-26: a structural model that departs from established refinements needs the refinement details and a demonstration that the oxygen parameters are determined.

**Strongest reading.** The paper's refined parameters, if accurate, would place the sample near the boundary; their accuracy is not shown and they differ from the neutron benchmark.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(e), Fig. 3(a), SM Fig. 5(d), SM Table I; C-008
- **Would settle it:** the refinement with oxygen-coordinate uncertainties, or a PDF/neutron cross-check of the rotation angle on the same batch.

### C-11: Δcmag develops near TN

**Claim (verbatim).** "As shown in Fig. 3(c), ∆cmag develops near TN and increases upon cooling" (Sec. IV.B.2)

**Internal evidence.** Δcmag is defined as c minus a linear fit to T > 340 K. The Fig. 3(c) inset shows the measured c falling below that line from about 325–340 K downward, with the gap widening steadily through 300 and 250 K. Using Fig. 2(d) and SM Table I: the line through c(340 K) ≈ 25.8061 Å and c(375 K) = 25.8036 Å has slope ≈ −7 × 10⁻⁵ Å/K, which extrapolates to ≈ 25.8089 Å at 300 K (measured 25.8073, Δ ≈ −0.0016 Å), ≈ 25.8125 Å at 250 K (measured ≈ 25.8086, Δ ≈ −0.004 Å) and ≈ 25.816 Å at 200 K (measured 25.8095, Δ ≈ −0.0066 Å). More than half of Δc at 200 K has accumulated above TN. The main panel of Fig. 3(c) does not plot Δcmag: its legend is "dc(T)/dT − High-T slope", in Å/K, with values 0.84–1.33 around a baseline of 1.0 — not a quantity of the size of dc/dT (~10⁻⁵ Å/K). Above TN this quantity scatters between 0.84 and 1.06 (280–300 K), comparable to the signal below TN.

**Literature.** [37] (the baseline procedure) not read; not needed for this check.

**Alternatives.** The steeper slope above 340 K (Fig. 2(d)) makes the linear baseline, not magnetism, produce Δc above TN.

**Standard practice.** P-5, P-13: a magnetic contribution defined by a background subtraction should be shown to be insensitive to the background choice, and the plotted quantity should match the text.

**Strongest reading.** The c-axis departs from a high-temperature linear extrapolation from ~330 K downwards; a feature near TN is visible only in the derivative-like quantity of the main panel, whose definition and units are unclear.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c) inset and legend; Fig. 2(d); SM Table I
- **Would settle it:** Δcmag(T) plotted directly with error bars for two or three choices of background (linear above 340 K, Debye–Grüneisen fit above 260 K).

### C-12: Δcmag ∝ (TN − T)^{2β}, β = 0.258, quadratic in M

**Claim (verbatim).** "following a critical scaling form ∆cmag ∝ (TN − T)^2β with β = 0.258. This behavior is consistent with a quadratic dependence on the AFM order parameter (∆cmag ∝ M²), providing further evidence of magnetostructural coupling" (Sec. IV.B.2)

**Internal evidence.** The fitted curve in Fig. 3(c) is drawn through the derivative-like quantity "dc(T)/dT − High-T slope", not through Δcmag (C-11). If the derivative of Δc were fitted with (TN − T)^{2β}, then Δc itself would scale as (TN − T)^{2β+1}, and β = 0.258 would not be the order-parameter exponent. If Δcmag was fitted (as the text says), the plotted panel does not show it. The fit uses ~8 points between 200 and 240 K; β = 0.258 ± 0.11 (43 %) cannot distinguish β1, the structural 0.186 or 3D values. Scatter above TN (0.84–1.06) is as large as the signal.

**Literature.** Not needed.

**Alternatives.** Background-choice artefact (C-11).

**Standard practice.** P-5, P-17, P-20, P-27.

**Strongest reading.** Something derived from c(T) changes below ~240 K; its functional form and exponent are not established.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c) legend and data; Table II
- **Would settle it:** the fit of Δcmag (not its derivative) with stated range and uncertainties, compared with the measured magnetic intensity.

## Group C summary

- Verdicts: 1 Supported, 7 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-09 (E-06, E-07, E-08), C-06 (E-08)
- Registry changes made in this phase: none
