# Group D: Amorphous layers

### D-01: Sub-angstrom lattice in all regions

**Check.** Fig. S9 marks 0.63, 0.63, 0.65, 0.75 A from the FFT of the central slice. This is lateral information transfer, not depth resolution.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S9
- **Summary:** Bragg spots to 0.63-0.75 A in central slices.

### D-02: Disordered surface at 2 kV

**Claim (verbatim).** "Notably, the region milled at the lowest voltage of 2 kV exhibits a distinctively disordered surface region in its outermost slices, showing the capability of ptychographic reconstruction to resolve the thin amorphous layer" (Sec. 3.2, p. 12; Fig. S10a)

**Internal evidence.** In Fig. S10a (cropped at 400 dpi) the slices at z = 0.6 and 23.9 nm show reduced contrast on a disordered background, with the Si periodicity still visible across the frame. The corresponding 5 and 8 kV outer slices show none. The 2 kV depth profiles (Figs. S6b, S13c) do not reach zero at either end.

**Literature.** Chen et al. measure error-function depth broadening of a few nm in MEP [C-009].

**Alternatives.** A thinner amorphous layer than 3.2 nm, or a rough one, seen through a depth response of several nm (10-90% transition width 7.6 nm in one 2 kV column, Fig. S6b) would give this mixed contrast.

**Standard practice.** The depth response should be compared with the layer thickness (P-12).

**Strongest reading.** Crystalline contrast is weakened in the outer few nm of the 2 kV reconstruction; a fully disordered layer is not shown there.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S10a, S6b
- **Would settle it:** Simulate a 0, 1 and 3 nm amorphous face on Si at the experimental conditions and compare the outer slices.
- **Summary:** Outer 2 kV slices are weaker and noisier but still show the periodic lattice; depth blur exceeds the layer.

### D-03: Amorphous to crystalline progression

**Check.** Fig. 5a shows no lattice, 5b partial columns, 5c a full lattice.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a-c, S10b-d
- **Summary:** Visible directly in the 5 kV slices and in 8 and 30 kV.

### D-04: Amorphous-layer thickness values

**Claim (verbatim).** "Regions milled at final voltages of 2, 5, 8, and 30 kV yielded amorphous-layer thicknesses of 3.2, 5.0, 7.0, and 26.4 nm, respectively" (Abstract; Sec. 3.2; Fig. 6; Table S4)

**Internal evidence.** The values match Table S4 and vary by at most 0.28 nm between four interface criteria. They rest on t_a = (t* - t_c)/2, so an error d in t* moves t_a by d/2 at fixed t_c. Calculation: if the EELS value for the 2 kV middle region (28.7 nm) were the true thickness instead of 24.5 nm and t_c were unchanged, t_a would be 3.2 + 2.1 = 5.3 nm. The fitted 10-90% transition width in one 2 kV column is 7.6 nm (Fig. S6b); the paper treats it as depth resolution, though it also contains any real gradient of the interface. Calculation: if it were all depth response, then for an error-function edge this is a Gaussian sigma of 76/2.563 = 30 A (FWHM 70 A), twice the 3.2 nm layer. Half-height positions are unbiased for a symmetric blur of a wide slab, but this has not been shown for a regularized multislice reconstruction with 12-22 A slices. Error bars are the column-to-column range inside one 2.3 x 2.3 nm2 area per voltage; they contain no t* or method systematic. At 30 kV, 16 of 102 columns are excluded and the profile in Fig. S13f has no plateau.

**Literature.** Aperture-limited optical sectioning at 200 kV and 30 mrad is 2*lambda/alpha^2 = 5.6 nm (calculation; formula as in [C-010]); MEP can do better; the paper's 2 kV widths are several nm.

**Alternatives.** "Non-crystalline" includes native oxide on air-exposed faces, carbon contamination and any empty length of the model box; nothing in the paper separates these from amorphized Si.

**The paper's reply.** Sec. 4 states that wrap-around can blur the surfaces that define t*, and Sec. 3.2 that the criterion may include some distorted crystal. The abstract and Sec. 5 quote t_a without carrying either into an uncertainty.

**Standard practice.** A known-truth test (simulation or cross-section of the same region) and a combined uncertainty (P-3, P-5, P-13).

**Strongest reading.** Under the stated half-height criterion, the non-crystalline length per face is 3.2, 5.0, 7.0 and 26.4 nm in one small area per voltage; the physical amorphous thickness is known less well than the plotted bars.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.6; Fig. S6b; Fig. 3d; Table S4
- **Would settle it:** Cross-section the same four regions, or simulate known amorphous faces and report the recovered t_a and its bias.
- **Summary:** The values are reproducible outputs of the stated analysis, but unvalidated as physical thicknesses and carry an uncounted systematic of order 2 nm.

### D-05: Monotonic increase with voltage

**Check.** Steps of 1.8, 2.0 and 19 nm exceed the 0.3 nm spread between fit criteria, and energy dependence of side-wall damage is established [C-004]. One region per voltage.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6, S12; C-004
- **Summary:** Order is clear in images and values and is the established energy dependence.

### D-06: Symmetry of the two layers

**Check.** Slice spacings are 1.23, 1.28, 1.46, 2.19 nm (Table S2). The per-column values are not shown; the bound is loose compared with a 3 nm layer.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2; Table S2
- **Summary:** All below slice spacings of 1.2-2.2 nm.

### D-07: Excluded columns

**Check.** 2/102 = 1.96%, 16/102 = 15.7%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S4
- **Summary:** 2/102, 0/102, 0/118, 16/102.

### D-08: Insensitivity to fit criterion

**Claim (verbatim).** "We also examined whether the amorphous-layer thickness depends on applying different fitting functions or a half-maximum criterion (Table S4), resulting in an approximately 0.2 nm difference at most across the four regions." (Sec. 3.2, p. 13; Table S4)

**Internal evidence.** Max minus min per region: 0.12, 0.14, 0.22, 0.28 nm.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** The comparison itself is sound (P-7). All four criteria are half-height definitions, so they do not test the definition of the interface.

**Strongest reading.** Differences are at most about 0.3 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Table S4
- **Would settle it:** Write 0.3 nm.
- **Summary:** The largest difference in Table S4 is 0.28 nm (30 kV), 0.22 nm at 8 kV.

### D-09: Interface roughness

**Claim (verbatim).** "The interface roughness, taken as the RMS deviation of the interface positions from a least-squares plane fitted to each interface and averaged over the two interfaces, was 0.58, 0.63, 0.68, and 0.79 nm at 2, 5, 8, and 30 kV, respectively." (Sec. 3.2, p. 12; Sec. 5; Fig. S11)

**Internal evidence.** The numbers are the plane-fit residuals of per-column half-heights. Nothing separates interface roughness from fit and reconstruction noise. The values at 2-8 kV (0.58-0.68 nm) are each about half a slice spacing (1.23-1.46 nm), and differ from one another by only 0.1 nm.

**Literature.** Karapetyan et al. extract roughness by MEP and support the capability with simulations [C-010].

**Alternatives.** Column-to-column fit noise; residual mistilt (removed only as far as a plane).

**Standard practice.** A noise floor from a flat interface in simulation, or repeat datasets (P-5, P-13).

**Strongest reading.** Upper bounds of about 0.6-0.8 nm on RMS roughness in a 2.3 nm window.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.6; Fig. S11
- **Would settle it:** Apply the pipeline to simulated flat interfaces and subtract the recovered RMS.
- **Summary:** These are RMS scatters of fitted positions, which include fit noise; no noise floor is given, yet Sec. 5 presents them as roughness.

### D-10: Agreement with cross-sectional literature

**Claim (verbatim).** "increasing monotonically with milling voltage and agreeing reasonably with previous cross-sectional measurements." (Abstract; Sec. 3.2; Fig. 6)

**Internal evidence.** Read from Fig. 6 (+/-0.5 nm). At 2 kV, against 3.2: amorphous-layer values of about 1, 1, 1 and 3 nm, and a total-damage value of 7 nm. At 5 kV, against 5.0: 2, 2.5, 4 and 6.5. At 8 kV, against 7.0: 7. At 30 kV, against 26.4: 20-22. Monotonicity is judged in D-05.

**Literature.** Kato et al. abstract gives about 20 nm at 30 keV and 10 nm at 10 keV, matching the plotted points [C-003]. Giannuzzi et al. abstract gives about 20 nm per side at 30 keV [C-014]. The values of [17], [22] and [24] could not be checked; the [22] abstract concerns steel and WC-Co serial sectioning [C-015].

**Alternatives.** The excess over most amorphous values at 2 kV is what depth blur or surface oxide would produce (D-04).

**Standard practice.** Compare like definitions (P-16); Sec. 3.2 discusses them.

**The paper's reply.** Sec. 3.2 says definitions differ, that the values "generally lie close to, or slightly above" the reported ones and that 30 kV deviates most; Fig. 6 shows the whole spread. The plotted studies differ among themselves by a factor of 3 or more at 2 and 5 kV, so "reasonably" holds as written.

**Strongest reading.** As written, as a qualitative statement. It is weakest at 2 kV (about three times three of the plotted amorphous values) and is not a validation of D-04.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; paper: Sec. 3.2; C-003; C-014
- **Summary:** Qualitative agreement holds within the literature's own spread; the 2 kV value is high against most plotted amorphous values, and several plotted sources are unchecked.

### D-11: Cause of the 30 kV deviation

**Claim (verbatim).** "This can be attributed to the fitted interface positions varying substantially from column to column even within the narrow analyzed region because of the steeper overall slope of the interfaces and to the structurally distorted region" (Sec. 3.2, p. 13)

**Internal evidence.** Fig. S11d shows a larger column-to-column variation. Scatter explains the width of this work's error bar, not the 4-6 nm offset of its mean or the spread of literature values. No measurement of a distorted zone is shown.

**Literature.** Not needed.

**Alternatives.** Depth blur on a 15 nm core (680 - 2*264 A, calculation) with no plateau (Fig. S13f); t* bias at 68 nm; exclusion of 16% of columns.

**Standard practice.** Test each candidate cause (P-6).

**Strongest reading.** Possible contributors, as hypotheses.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; Fig. S13f
- **Would settle it:** Simulated 30 kV-like stack with and without a distorted zone.
- **Summary:** Column scatter cannot shift a literature value, and the distorted region's extent is not measured.

## Group D summary

- Verdicts: 6 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
