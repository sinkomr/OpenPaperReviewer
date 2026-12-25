# Group B: Spectroscopic ellipsometry

### B-01: Dielectric functions of the layers

**Claim (verbatim).** "Figure 1 shows the experimental real (top row) and imaginary (bottom row) parts of the dielectric function for all as grown and annealed (Ga,Mn)(As,P) layers and for the Ga(As,P) reference samples." (Sec. IV.A, p. 4; Fig. 1)

**Internal evidence.** The caption says "pseudo dielectric function" and the axes read <ε1>, <ε2>; the text calls them the dielectric function of the layers. Every curve, including x=0, y=0.15 (fitted E0 = 1.534 eV), has a weak feature at 1.40–1.46 eV, where the GaAs substrate gap lies; so the substrate contributes, at least below about 2 eV. Methods speaks of an "effective" dielectric function and a model that extracts layer parameters, but the layer model, thickness, oxide layer and fit residuals are only in the missing supplement.

**Literature.** Bulk GaAs values (Aspnes and Studna) would be the comparison; not opened [C-008].

**Alternatives.** Substrate reflection, thin-film interference and surface oxide can all shape <ε2> of a 30 nm film.

**Standard practice.** A layer-resolved inversion or point-by-point fit with model-versus-data curves is normal (P-15, P-16).

**Strongest reading.** These are effective spectra of the film/substrate/overlayer stack; differences between samples are real in Ψ, Δ. The paper itself calls them a pseudo dielectric function (Fig. 1 caption, p. 5) and an effective dielectric function (Sec. III, p. 3), and the Mn-free references share the substrate, so the wording needs correcting; what stack optics could do to particular features is judged in B-16 and D-05.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1 caption; paper: Sec. III
- **Would settle it:** Layer dielectric functions from a stated optical model, with measured and modelled Ψ, Δ.
- **Summary:** Fig. 1 shows pseudo-dielectric functions of the whole film-on-GaAs stack, not of the layers.

### B-02: Common spectral shape

**Check.** Visible in all panels of Fig. 1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in all panels of Fig. 1.

### B-03: Free-carrier weight at y=0.11

**Check.** Low-energy <ε2> exceeds the references and grows on annealing, as a Drude term should.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Low-energy <ε2> exceeds the references and grows on annealing, as a Drude term should.

### B-04: Free carriers weaken with P

**Check.** At 0.6 eV the annealed <ε2> falls from about 2.4 (y=0.11) to about 1.2 (y=0.26, 0.31).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** At 0.6 eV the annealed <ε2> falls from about 2.4 (y=0.11) to about 1.2 (y=0.26, 0.31).

### B-05: Reference gap rises with P

**Check.** 1.458±0.02 to 1.534±0.003 eV, the expected sign; the precision is questioned under B-09.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 1.458±0.02 to 1.534±0.003 eV, the expected sign; the precision is questioned under B-09.

### B-06: Mn layers have lower gap

**Claim (verbatim).** "For the (Ga,Mn)(As,P) layers, E0 is consistently lower in energy compared to Ga(As,P)" (Sec. IV.A, p. 6)

**Internal evidence.** Linear interpolation of the references gives 1.458 + 0.6×(1.534−1.458) = 1.504 eV at y=0.11, against 1.500±0.004 (as-grown) and 1.490±0.02 (annealed); the interpolated reference uncertainty there is about 0.008 (0.4×0.02 and 0.6×0.003 in quadrature), so neither difference (0.004, 0.014) is clearly resolved. At y=0.26 and 0.31 the reference is an extrapolation of a two-point line, where the gap is larger.

**Literature.** —

**Alternatives.** Substrate-dominated E0 (B-09).

**Standard practice.** Matched references would be needed for a quantitative offset (P-5).

**Strongest reading.** Lower than the extrapolated Ga(As,P) line at y=0.26 and 0.31; not distinguishable at y=0.11.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table II
- **Summary:** At y=0.11 the difference from the interpolated reference is within uncertainty; no reference exists above y=0.15.

### B-07: Upper bound on E0

**Claim (verbatim).** "and does not exceed 1.495 eV" (Sec. IV.A, p. 6)

**Internal evidence.** Table II: x=0.07, y=0.11 as-grown, E0 = 1.500±0.004 eV. The annealed values plotted in Fig. 2 do stay at or below 1.495.

**Literature.** —

**Alternatives.** The sentence may refer to annealed layers only; it does not say so.

**Standard practice.** —

**Strongest reading.** Annealed layers do not exceed 1.495 eV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table II
- **Would settle it:** Correct the number or restrict the sentence to annealed layers.
- **Summary:** Table II lists 1.500 ± 0.004 eV for the as-grown y=0.11 layer.

### B-08: Gap nearly constant

**Check.** Table II values span 1.466–1.500 eV, well inside the bound; see B-09 on what E0 measures.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Table II values span 1.466–1.500 eV, well inside the bound; see B-09 on what E0 measures.

### B-09: Fermi-level pinning

**Claim (verbatim).** "Our SE measurements also demonstrate a pinning of the Fermi level, causing E0 to be virtually independent of P content." (Sec. V, p. 11)

**Internal evidence.** E0 of the x=0.07 layers is flat within 0.035 eV. No band position or Fermi level is measured by SE. The weak E0 structure in Fig. 1 sits at 1.40–1.46 eV in all samples, references included, so it is at least partly the substrate; the E0 arrow in Fig. 1(d) is near 1.57 eV, unlike the tabulated 1.466/1.495. Calculation (assumed absorption coefficient 1e4 to 3e4 cm^-1 just above the gap): a 30 nm film absorbs only about 3–9 % per pass, so E0 rests on a small signal.

**Literature.** The flat line starts at y=0.11; the cited y=0 value for x=0.06 is 1.386 eV (B-13), about 0.1 eV lower, which would not be flat from y=0 [C-005].

**Alternatives.** Substrate-dominated fit; Moss–Burstein shift; compensation between gap increase and Fermi-level motion.

**Standard practice.** Needs the optical model, fit correlations and a gap measurement insensitive to the substrate, such as photoreflectance (P-15).

**Strongest reading.** Fitted E0 of the annealed and as-grown Mn layers shows no resolved trend between y=0.11 and 0.31.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; paper: Table II; C-005
- **Would settle it:** Modulation spectroscopy of the same layers, or a substrate-removed or thick-film measurement.
- **Summary:** A nearly constant fitted E0 does not locate the Fermi level, and the film gap is weakly constrained on a GaAs substrate.

### B-10: Hole concentrations from Drude fit

**Claim (verbatim).** "Using the Drude model, we derive the electrical properties and doping (hole) concentration of the material." (Sec. IV.A, p. 5; Table II)

**Internal evidence.** Table II: 6.03e20±1e21, 1.44e20±6e20, 3.20e20±3e20 cm^-3 are consistent with zero. 1.61e21±8e19 (y=0.11 annealed) is at or above the total Mn density: 4/(5.648 Å)^3 = 2.22e22 Ga sites cm^-3, ×0.07 = 1.55e21 cm^-3. Reaching it needs every Mn substitutional and no compensation. The effective mass used is not stated, and N scales with it. The Drude tail is fitted only above 0.6 eV.

**Literature.** —

**Alternatives.** Parameter correlation between Drude, Lorentz and substrate terms.

**Standard practice.** Electrical transport would check N (P-10, P-16).

**Strongest reading.** An order-of-magnitude free-carrier density near 1e21 cm^-3 at y=0.11.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table II; paper: Table I
- **Would settle it:** State m* and fit correlations; compare with Hall or electrochemical data.
- **Summary:** Several N values have uncertainties of 100 % or more, and m* is not given.

### B-11: Broad low-P features

**Claim (verbatim).** "Using spectroscopic ellipsometry, we observe broad optical absorption features between 2.0 and 2.8 eV in samples with low P concentration." (Abstract)

**Internal evidence.** Fig. 1(b,c) show a shoulder rising to about 2.8 eV that the Ga(As,P) curves in Fig. 1(a) lack. The features are in the pseudo-dielectric function (B-01).

**Literature.** —

**Alternatives.** Stack optics; the Mn-free references on the same substrate argue against a substrate-only origin.

**Standard practice.** Visual comparison; no subtraction or uncertainty given.

**Strongest reading.** The measured <ε2> of the Mn-doped low-P samples has extra broad weight in this range.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A broad shoulder between 2 and 2.8 eV is visible in y=0.11 and 0.26 and absent in the references.

### B-12: Weakening on annealing

**Claim (verbatim).** "These features weaken upon annealing" (Abstract)

**Internal evidence.** Seen directly in Fig. 1(b) and (c). One pair of curves per composition; no repeats.

**Literature.** —

**Alternatives.** Surface oxide change on annealing would also lower <ε2>; it affects the interpretation (D-03), not the observation.

**Standard practice.** Repeats would be good to have (P-13).

**Strongest reading.** Holds as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The annealed <ε2> is lower than as-grown from about 1.8 to 2.9 eV in both low-P samples.

### B-13: Literature points in Fig. 2

**Claim (verbatim).** "The E0 data for GaAs and (Ga0.94Mn0.06)As are taken from [35]." (Fig. 2 caption, p. 6)

**Internal evidence.** Read from the panel at 400 dpi (±0.003 eV): LT-GaAs 1.406, x=0.06 1.435 eV.

The panel also puts x=0.06 above LT-GaAs, whereas [35] reports a red shift.

**Literature.** [35], arXiv version, Table 2: LT-GaAs film E0 = 1.426 eV, Ga0.94Mn0.06As film E0 = 1.386 eV, "a substantial red shift of 40 meV" [C-005]. The journal version was not opened, so revised values there cannot be excluded.

**Alternatives.** Journal version differs; a different quantity from [35] was plotted.

**Standard practice.** Imported values should match their source (P-12).

**Strongest reading.** The x=0 and x=0.07 points of this work are unaffected. With 1.386 eV at y=0, E0 of Mn-doped layers would rise by about 0.1 eV from y=0 to 0.11. The paper states its near-constancy only for 0.11 < y < 0.31 (Sec. I, p. 2), from this work's own Table II values, so that conclusion is unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; paper: Fig. 2(a)
- **Would settle it:** State the values and table of [35] used, and replot.
- **Summary:** The plotted points (about 1.406 and 1.435 eV) do not match the arXiv version of [35] (1.426 and 1.386 eV).

### B-14: Fig. 2(b) strain axis

**Claim (verbatim).** "In Fig. 2(b) we plot E₀ with respect to the out-of-plane strain determined from X-ray diffraction." (Sec. IV.A, p. 6; Fig. 2(b))

**Internal evidence.** Read at 400 dpi (±0.0001): points at 0.0009, 0.0060, 0.0080 (x=0.07) and 0.0018, 0.0053 (x=0). Table I misfit: 0.088, 0.599, 0.796, 0.182, 0.531 %. Table I strain: 0.083, 0.545, 0.722, 0.168, 0.482 %. The points match misfit throughout.

**Literature.** —

**Alternatives.** None within the paper.

**Standard practice.** —

**Strongest reading.** E0 is plotted against lattice misfit; the qualitative trends do not change.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I; paper: Fig. 2(b)
- **Would settle it:** Replot against ε⊥ or relabel the axis.
- **Summary:** All five points of this work sit at the misfit values of Table I, not at the strain values.

### B-15: E_L versus P in Fig. 2(c)

**Claim (verbatim).** "The dependence of EL – the peak energy of the Lorentzian absorption – on P content is shown in Fig. 2(c)." (Sec. IV.A, p. 7)

**Internal evidence.** Table II as-grown/annealed: y=0.11 2.675/2.723; 0.26 2.684/2.600; 0.31 2.888/2.830 eV. Fig. 2(c) black (as-grown): 2.723, 2.600, 2.830; red (annealed): 2.675, 2.684, 2.888. One of the two has the labels swapped.

**Literature.** —

**Alternatives.** Table II rows, rather than the legend, may be swapped; then the annealing trends in Γ and N would need checking too.

**Standard practice.** —

**Strongest reading.** E_L lies between 2.6 and 2.89 eV in all samples.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table II; paper: Fig. 2(c)
- **Would settle it:** Correct whichever of the legend or the table is wrong.
- **Summary:** Fig. 2(c) has as-grown and annealed values exchanged relative to Table II at all three compositions.

### B-16: Sharp robust peak at high P

**Claim (verbatim).** "high P concentrations produce a sharp, annealing-resistant absorption peak between 2.6 and 2.9 eV" (Abstract)

**Internal evidence.** Fig. 1(d) shows a distinct maximum near 2.80 eV with a dip near 2.93 eV, present before and after annealing; that is the established part. But "high P concentrations" is one composition. Table II: Γ = 0.656±0.08 (as-grown y=0.31) against 0.339±0.5 (y=0.11) and 0.791±0.4 (y=0.26); after annealing 0.342±0.06. E_L moves from 2.888±0.03 to 2.830±0.02. The 2.6 eV end of the range is a low-P value in Table II.

**Literature.** —

**Alternatives.** E1 critical point of the film or substrate: the references in Fig. 1(a) have their E1 maxima at about 2.9–3.2 eV, and the dip between 2.8 and 3.1 eV could separate a shifted E1 from a shoulder; thin-film interference.

**Standard practice.** A second high-P layer and a fit shown against data would be expected (P-6, P-13, P-16).

**Strongest reading.** In the y=0.31 layer <ε2> has a resolved local maximum near 2.8 eV, as-grown and annealed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1(d); paper: Table II
- **Would settle it:** More high-P layers, thickness variation, and layer-resolved ε2 with the fitted components.
- **Summary:** One y=0.31 layer shows a local maximum near 2.8 eV that survives annealing; its fitted width is not smaller than at low P and halves on annealing.

### B-17: Broadening toward low P

**Claim (verbatim).** "As a result, the Lorentzian-shape peak is broadened as those levels acquire a dispersive character and it is nearly suppressed at y = 0.11 (Fig. 1(b), vs Fig. 1(d))." (Sec. IV.A, p. 7)

**Internal evidence.** Table II Γ: as-grown 0.339±0.5 (0.11), 0.791±0.4 (0.26), 0.656±0.08 (0.31); annealed 0.531±0.3, 0.449±0.3, 0.342±0.06. Only the annealed set trends down with y, and its differences (0.19±0.31) are within uncertainty. No amplitudes are given, so "nearly suppressed" cannot be checked. That the distinct maximum is absent at y=0.11 is visible.

**Literature.** —

**Alternatives.** The maximum may be hidden under other contributions; a different feature altogether may be present at y=0.31.

**Standard practice.** Amplitudes, areas and correlations of the fit components are needed (P-16).

**Strongest reading.** A distinct maximum is visible at y=0.31 and not at y=0.11 or 0.26.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table II
- **Would settle it:** Report Lorentzian strength and width with covariance for all samples.
- **Summary:** The fitted widths show no broadening toward low P; dispersive character is not measured.

### B-18: Level occupancy from annealing

**Claim (verbatim).** "upon annealing, this absorption is further suppressed for y = 0.11 and y = 0.26 suggesting that level occupancy partially dictates whether or not this transition is allowed" (Sec. IV.A, p. 7)

**Internal evidence.** Suppression is visible. No occupancy is measured, and the fitted N does not change consistently on annealing (up at y=0.11, unresolved otherwise).

**Literature.** —

**Alternatives.** Surface oxidation, interstitial removal, changed stack optics.

**Standard practice.** Controlled compensation or gating would test occupancy (P-6).

**Strongest reading.** The extra weight falls on annealing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table II; paper: Fig. 1(b,c)
- **Would settle it:** Vary hole density independently of annealing.
- **Summary:** The suppression is seen; no measurement links it to level occupancy.

## Group B summary

- Verdicts: 7 Supported, 4 Partially Supported, 3 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-09, B-11, B-12, B-16
- Registry changes made in this phase: none
