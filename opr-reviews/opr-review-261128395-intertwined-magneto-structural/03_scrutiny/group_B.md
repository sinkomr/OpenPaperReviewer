# Group B: Magnetic order from resonant X-ray diffraction

Re-read: Sec. IV.A, Figs. 1(g), 2(a,b) (rendered at 300 dpi), Table I, SM Figs. 2–4.

### B-01: I ∝ M²

**Check.** Standard kinematic result for a magnetic Bragg peak; the paper's own SM Sec. II and the neutron work it cites use the same relation [C-008].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: (1 2 0) probes in-plane order, (3 2 4̄) probes 3D order

**Claim (verbatim).** "The (1 2 0) magnetic Bragg reflection is predominantly sensitive to in-plane antiferromagnetic (AFM) ordering periodicity [18, 31]. In contrast, the (3 2 4̄) magnetic reflection is sensitive to the three-dimensional antiferromagnetic ordering periodicity" (Sec. IV.A)

**Internal evidence.** The paper's own decomposition of the (1 2 0) intensity gives the "3D" component a weight of 0.71 and the "2D" component 0.29 (Fig. 2(a) legend), so by the paper's analysis (1 2 0) is dominated by the 3D order below 225 K. Both reflections have h + k + l odd.

**Literature.** [18] (read) gives the magnetic propagation vector (1,1,1); in that structure (1 2 0) and (3 2 4̄) are both 3D magnetic Bragg positions, and [18] does not single out (1 2 0) as an in-plane probe [C-008]. [31] (a theory paper) was not read. A reflection at l = 0 can additionally pick up intensity from 2D rods above T3D, which is the narrower statement that holds.

**Alternatives.** The two ω-components could be two crystallites with slightly different orientation and ordering temperatures, both giving 3D Bragg peaks.

**Standard practice.** An L-scan through (1 2 l) above and below T3D, as in [24], would show rod-like (2D) versus Bragg (3D) character directly.

**Strongest reading.** (1 2 0) is a magnetic Bragg reflection of the 3D order that can also collect 2D rod scattering where 3D order is absent.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 2(a) legend; C-008
- **Would settle it:** an L-scan through (1 2 l) at temperatures between 225 and 244 K.

### B-03: Two components in the (1 2 0) rocking curve

**Check.** Fig. 1(g) (110 K) and SM Fig. 4(a) show a clearly double-peaked ω profile, separated by ~0.1°, well fitted by two components. The observation is plain; its interpretation is judged in B-09.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-04: Pk2 disappears above 225 K

**Claim (verbatim).** "a low-angle peak (Pk2) that disappears above 225 K and the high-angle peak (Pk1) that survives to 240 K." (Sec. IV.A.1)

**Internal evidence.** Fig. 2(b) plots FWHM values labelled "[1 2 0] Pk 2" at about 210, 215, 220, 225, 230, 235 and 237 K and fits them with the power law that yields ν = 0.691, so the figure treats Pk2 as present up to ~237 K. The text also calls the 3D-associated FWHM points "green open squares", whereas the legend shows Pk2 as green circles and Pk1 as orange squares. The Pk2-associated 3D component in Fig. 2(a) is zero above 225 K. The paper does not reconcile the two.

**Literature.** Not applicable.

**Alternatives.** The labels in Fig. 2(b) could be swapped, or a broad component could have been fitted above 225 K under the Pk2 label; either way the text and figure disagree.

**Standard practice.** P-3, P-5.

**Strongest reading.** Two components exist at low temperature; which survives to which temperature is not consistently reported.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(b) legend and data points 210–237 K; Sec. IV.A.1 text
- **Would settle it:** the fitted Pk1 and Pk2 amplitudes versus temperature from the SM Fig. 4(a) rocking curves.

### B-05: TN ≈ 240 K and T3D ≈ 225 K from the composite fit

**Claim (verbatim).** "Fitting the (1 2 0) integrated intensity profile (Fig. 2(a)) via Eq. 3 accurately decouples the quasi-2D-like and 3D-like magnetic correlations of the bulk system [25], yielding TN ≈ 240 K and T3D ≈ 225 K." (Sec. IV.A.1)

**Internal evidence.** Eq. 3 has seven free parameters (C, A, B, TN, T3D, β1, β2) fitted to ~19 points (Fig. 2(a)); above 225 K only ~6 points constrain the "2D" term, and below 225 K the two terms are not separately visible in the data (the orange curve is nearly linear). Table I gives TN = 244 ± 0.8 K, not ≈ 240 K, and T3D uncertainties of ± 0.03 K, far below the ~3–5 K data spacing and the 1–3 K spread between the (1 2 0) and (3 2 4̄) values (225 vs 227 K). The fit uncertainty method, residuals and parameter correlations are not given (P-17, P-27). The intensities were background-referenced to the highest-temperature point, which sets the zero of the 2D term.

**Literature.** [25] does not perform such a decomposition; it fits one order parameter with TN = 226.8 K [C-002]. [24] and [18] report TN = 228.5 K and 224 K for their crystals [C-001, C-008]: the paper's T3D matches the usual TN, its TN ≈ 244 K is higher than these reports.

**Alternatives.** Two crystallites or regions with different TN (a spread of Tc, P-21) give the same two-onset curve.

**Standard practice.** P-20, P-27: fit range, parameter correlations, and sensitivity of TN and β to the range are needed for the quoted precision.

**Strongest reading.** The (1 2 0) intensity has a main onset near 225–227 K and a weaker tail extending to ~240–244 K.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a), Table I, Sec. IV.A.1; C-002; C-008
- **Would settle it:** the fit residuals and the change of TN, T3D, β1, β2 with fit range and with β fixed, reported with realistic uncertainties.

### B-06: β2 confirms 3D criticality

**Claim (verbatim).** "The critical exponent β2 extracted from this analysis falls within the standard limits of 3D XY (β ≈ 0.345), and 3D Heisenberg (β ≈ 0.365) behaviors, essentially confirming 3D criticality [30, 32]." (Sec. IV.A.1)

**Internal evidence.** β2 = 0.36 ± 0.08 (Table I). This interval also contains 3D Ising (0.33) and is ~1.4σ from 2D XY (0.23); it cannot "confirm" a class. The fit spans 100–250 K, far outside the asymptotic critical region (P-20).

**Literature.** For bulk Sr2IrO4 ordering at 224–227 K, neutron [18] and XRMS [25] studies report β = 0.18(1) and 0.195(4) [C-008, C-002], well below 0.36. The paper does not discuss this difference.

**Alternatives.** An effective exponent from a wide fit range; sample dependence.

**Standard practice.** P-15, P-20, P-36.

**Strongest reading.** The 3D-like component has an effective exponent larger than the 2D-like one, consistent with but not demonstrating 3D criticality.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; C-002; C-008
- **Would settle it:** a fit restricted to 1 − T/T3D < 0.1 with the range dependence of β2 shown.

### B-07: (3 2 4̄) exponent consistent with 3D XY

**Claim (verbatim).** "The temperature-dependent (3 2 4̄) integrated intensity (Fig. 2(a)-inset) yields a critical exponent consistent with the 3D XY universality class." (Sec. IV.A.1)

**Internal evidence.** β = 0.334 ± 0.007 from ~10 points between 100 and 227 K (Fig. 2(a) inset), one of which (~150 K) lies well off the curve. The quoted uncertainty puts 3D XY (0.345) 1.6σ away and 3D Ising (0.326) 1.1σ away; the uncertainty looks small for the scatter shown. The SM Fig. 4(b) rocking curves are spiky and shift in ω with temperature, so the integrated intensity depends on the integration window.

**Literature.** As in B-06, [18] and [25] report β ≈ 0.18–0.20 for the bulk 3D ordering [C-008, C-002].

**Alternatives.** Effective exponent from a wide range; integration-window effects.

**Standard practice.** P-17, P-20, P-36.

**Strongest reading.** The (3 2 4̄) intensity vanishes at ~227 K with an effective exponent near 1/3 over 100–227 K.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a) inset, Table I, SM Fig. 4(b); C-002; C-008
- **Would settle it:** a near-TN fit with range dependence and an uncertainty from the residual scatter.

### B-08: β1 ≈ 0.25 close to 2D XY

**Claim (verbatim).** "Remarkably, the (1 2 0) component (orange dashed fit in Fig 2(a)) that persists above T3D is well described by an exponent of β1 ≈ 0.25. This value is close to the 2D XY (β ≈ 0.26) universality class [24, 30, 33]." (Sec. IV.A.1)

**Internal evidence.** β1 = 0.25 ± 0.06 (Table I), constrained mainly by ~6 points between 225 and 244 K plus a nearly linear contribution below. The uncertainty spans 0.19–0.31, which includes the whole 2D XY h4 window and comes within ~1.3σ of 3D Ising/XY values. No residuals or range dependence.

**Literature.** The accepted finite-size 2D XY magnetization exponent is β ≈ 0.23 (3π²/128), not 0.26; 2D XY h4 systems fall between 0.125 and 0.23 [C-009]. Of the references cited, [24] reports isotropic 2D Heisenberg behaviour above TN and explicitly rejects an XY (BKT) form, and gives no β [C-001]; [33] is the Kosterlitz RG paper, not a source for 0.26 (not opened). [25] supports an XY h4-range β for Sr2IrO4, but for the single transition at ~227 K [C-002].

**Alternatives.** A minority region with a higher TN (strain, defects, oxygen content) would give a tail with some effective exponent; the value alone does not identify dimensionality (see B-09).

**Standard practice.** P-15, P-20, P-36: a class assignment needs an exponent whose uncertainty excludes neighbouring classes, from a fit near Tc.

**Strongest reading.** The high-temperature tail of the (1 2 0) intensity is compatible with an effective β ≈ 0.25 ± 0.06, a value in or near the 2D window but not exclusive to it.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 2(a); C-001; C-009
- **Would settle it:** a dense temperature scan of the Pk1 component alone between 225 and 245 K, fitted near TN with the range dependence of β shown.

### B-09: d = 2 with XY anisotropy near TN

**Claim (verbatim).** "Near TN ≈ 240 K, the observed 2D XY-like behavior indicates that the effective dimensionality of magnetic interactions is predominantly two-dimensional (d = 2), with pseudospins exhibiting easy-plane anisotropy (XY) within the IrO2 layers." (Sec. IV.A.1)

**Internal evidence.** The only evidence is β1 (B-08). No measurement of dimensionality is shown: no L-dependence (rod vs Bragg peak), no correlation length along c, no polarization analysis of moment direction. Fig. 2(b) shows the Pk1 width is temperature-independent and resolution-like, and its in-plane correlation length is 200–800 nm (Fig. 2(b) inset), which is what a well-ordered minority crystallite would give. The component carries 29 % of the intensity and persists to 100 K, i.e. well inside the 3D-ordered state.

**Literature.** [25] observed a sharp component in Sr2IrO4 near TN and attributed it to "extrinsic, defect mediated scattering" [C-002]; the paper cites this (Sec. IV.A.1) but keeps the intrinsic 2D XY reading. [24] found isotropic 2D Heisenberg, not XY, correlations above TN [C-001]. Easy-plane anisotropy in Sr2IrO4 is supported by [25], not by the present data.

**Alternatives.** (i) A second crystallite or twin domain with slightly different orientation (the ω-offset of ~0.1°) and higher TN; (ii) defect- or strain-stabilised regions [25]; (iii) surface-near layers sampled at the resonant penetration depth. None is tested; alternative (i) would be tested by a charge Bragg peak rocking curve showing the same two components.

**Standard practice.** P-7, P-9, P-21, P-22: an ordered component claimed as a distinct intrinsic phase needs evidence that it is not a separate region of the sample.

**Strongest reading.** A minority component orders ~15–20 K above the main 3D order and keeps a resolution-limited width; its dimensionality and anisotropy are not determined here.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a,b), Sec. IV.A.1; C-001; C-002
- **Would settle it:** L-scans through the Pk1 component between 225 and 244 K, plus a charge-Bragg rocking curve to test for a second crystallite.

### B-10: Crossover at 210 K

**Claim (verbatim).** "Our analysis identifies a crossover temperature (T2D−3D ≈ 210 K), below which enhanced interlayer magnetic coupling favors predominantly 3D correlations [14, 24]." (Sec. IV.A.1)

**Internal evidence.** In Fig. 2(a) the two fitted components cross near 210 K (dashed line), and in Fig. 2(b) the Pk2 FWHM jumps between 200 and 210 K. The crossing of two fitted curves is a property of the decomposition (B-05) rather than an independent observation; Table I gives "210 K" without uncertainty. The Pk2 jump (~0.35 to ~0.68) occurs between two consecutive points, which could equally reflect the two-peak fit changing solution.

**Literature.** [24] reports 2D→3D crossover just above its TN (228.5 K) [C-001], not 210 K; [14] is theory.

**Alternatives.** Fit instability between overlapping components.

**Standard practice.** P-20, P-27.

**Strongest reading.** Below ~210 K the 3D-assigned component dominates the (1 2 0) intensity in the paper's decomposition.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a,b), Table I; C-001
- **Would settle it:** the decomposition repeated with fixed peak positions and widths, showing whether the 210 K feature persists.

### B-11: ν ≈ 0.69 from the FWHM

**Claim (verbatim).** "The power-law critical exponent ν ≈ 0.69, extracted from the temperature-dependent FWHM of the fluctuating magnetic domains near the critical temperature TN (Fig. 2(b)), lies between the theoretical 3D XY (ν ≈ 0.67) and 3D Heisenberg (ν ≈ 0.71) values." (Sec. V)

**Internal evidence.** ν = 0.691 comes from ~6 Pk2 FWHM points between 210 and 237 K, with no uncertainty and the critical temperature apparently fixed at TN (~240 K), whereas Pk2 is the component said to vanish at 225 K (B-04). The FWHM is a rocking (ω) width below the ordering temperature; ν is defined from the correlation length of critical fluctuations, usually above Tc or with the Bragg peak removed. With six points and two or three free parameters, 0.67 and 0.71 (difference 0.04) cannot be distinguished.

**Literature.** Not checked; the claim fails on internal grounds.

**Alternatives.** Domain-size or mosaic changes; fit-component switching (B-10).

**Standard practice.** P-17, P-20, P-27.

**Strongest reading.** The width assigned to Pk2 grows on warming above ~210 K.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b); Sec. IV.A.1
- **Would settle it:** critical scattering widths measured above the ordering temperature with resolution correction, fitted with ν and Tc free and uncertainties reported.

## Group B summary

- Verdicts: 2 Supported, 6 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05 (C-09, B-06, B-08, B-10), B-08/B-09 (C-08, D-04)
- Registry changes made in this phase: none
