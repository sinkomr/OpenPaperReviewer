# Phase 3: Group A, Films and magnetotransport

### A-01: Film orientation

**Check.** The Ref. [17] preprint (v1) shows XRD, φ-scan and TEM for b-out-of-plane films with a = 4.524, b = 16.666, c = 4.308 Å [C-006]. It gives the in-plane relation as (010)[001]YbSb2 ∥ (001)[110]GaSb, whereas this paper writes [100]; see A-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 2; C-006
- **Summary:** Matches the structural data in the Ref. [17] preprint.

### A-02: Zero-field resistivities

**Check.** Fig. 1b reads ≈0.4 ± 0.1 µΩcm for both, consistent with the quoted 0.45 and 0.43. No geometry uncertainty is given. The Ref. [17] preprint reports ρ0 ≈ 1.8 µΩcm for a 23 nm film [C-006], so sample-to-sample spread is large; which film this is should be stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b
- **Summary:** Both zero-field curves end near 0.4 µΩcm.

### A-03: Hump near 120 K

**Check.** The ρaa curve has a visible shoulder and ρcc almost none. The arrow labelled T*DW in Fig. 1b sits at ≈147 ± 5 K on the temperature axis, while the text and caption say ≈120 K; Fig. 4 places T*DW near 120 K. State how the temperature is defined (for example from dρ/dT).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Would settle it:** Plot dρ/dT for both directions and mark the feature.
- **Summary:** A shoulder is visible, stronger in ρaa, but near 140–150 K in the plot.

### A-04: Hump read as density wave

**Claim (verbatim).** "suggestive of the density-wave instability" (p. 2)

**Internal evidence.** Only the shape of ρ(T) is offered. No gap, carrier-density change or hysteresis is shown; Hall data are given only at 2 and 80 K.

**Literature.** The authors' earlier preprint states that above 100 K transport in their films "is dominated by the thermally activated carriers from the narrow-gap semiconducting GaSb substrate", with ρ(T) peaking near 100 K [C-006]. Ref. [14] is a study of field-induced CDW effects in LaTe3; it says nothing about YbSb2 or its a and c directions [C-005].

**Alternatives.** Parallel conduction through GaSb. A parallel channel of conductance Gs changes the measured resistivity by roughly -ρ²Gs/t, so it bends the more resistive direction more: (ρaa/ρcc)² ≈ (11.5/7.8)² ≈ 2 near 130 K. Nothing in the paper excludes it. Phonon or interband scattering changes are also open.

**Standard practice.** A bare-substrate measurement or a two-channel subtraction, and Hall data through the feature (P-3).

**Strongest reading.** A shoulder in ρaa at high temperature whose origin is undetermined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; C-006; C-005
- **Would settle it:** Measure the GaSb buffer/substrate alone, or films on an insulating stack, and Hall coefficient from 2 to 200 K.
- **Summary:** An ordinary substrate channel is not excluded and Ref. [14] concerns LaTe3.

### A-05: Field-induced upturn

**Check.** At 9 T, ρaa has a minimum near 28 K (≈4.9 µΩcm) and rises to ≈6.5 µΩcm; ρcc only decreases. The absolute values conflict with Fig. 1c (see A-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b
- **Summary:** The 9 T ρaa curve turns up below about 28 K and ρcc does not.

### A-06: Upturn shift and saturation

**Check.** One non-zero field is plotted, so neither a shift nor saturation can be seen.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2
- **Would settle it:** Supply ρ(T) at a series of fields.
- **Summary:** Only 0 and 9 T are shown; the field series is in the missing Supplement.

### A-07: Anisotropic magnetoresistance

**Claim (verbatim).** "becomes strongly anisotropic upon cooling, evolving toward quasi-linear, nonsaturating behavior for J ∥ [100] and sub-linear near-saturation for J ∥ [001]." (p. 2, Fig. 1c)

**Internal evidence.** Fig. 1c shows the two shapes: 350 % (J∥[100]) and 123 % (J∥[001]) at 8.8 T, 2 K. Fig. 1b at 9 T and ≈6 K reads 6.5 µΩcm for J∥[100] against ≈0.41–0.45 at zero field, an MR of about 1300–1500 %; for J∥[001] ≈1.35 against ≈0.43, about 210 %. With ρ = 0.45 µΩcm, 350 % gives only 2.0 µΩcm. Even the 28 K minimum of the 9 T curve (4.9) is 2.5 times that.

**Literature.** The Ref. [17] preprint states that all its transport was measured with current along [001], on a 23 nm film, and reports "≈ 350% at 2 K" and ≈7 % at 80 K, both at 8.8 T [C-006]. Fig. 1c here shows those values for J∥[100] (80 K curve: 0.37/5 ≈ 7.4 %).

**Alternatives.** The two panels may come from different devices or films; an axis label may be exchanged; the crystal-axis convention may have changed between the papers. The paper does not say which.

**Standard practice.** One stated device and film per panel, independent determination of a and c on the measured piece, and a second device per direction (P-6, P-7).

**Strongest reading.** Two Hall bars show different MR shapes. Which crystal axis carries which curve, and the size of the MR, are not settled.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1b, Fig. 1c; C-006
- **Would settle it:** State device, film and thickness for every panel; reconcile Fig. 1b with Fig. 1c; confirm a versus c by XRD on the measured chip and explain the difference from Ref. [17].
- **Summary:** Fig. 1b and 1c disagree several-fold, and Ref. [17] gives the [100] curve for [001].

### A-08: Butterfly angular MR

**Claim (verbatim).** "develops a pronounced butterfly shape at low temperatures and high fields for J ∥ [100]" (p. 2, Fig. 1e)

**Internal evidence.** Fig. 1e shows a butterfly pattern that grows below ≈20 K. At 2 K, ρ is at its minimum near θ ≈ -35° but about 6 % above it near θ ≈ +35°. Fig. 1f is close to symmetric.

**Literature.** No source is needed for the symmetry: Cmcm has point group mmm. The mirror normal to a maps the axial field (Ba, 0, Bc) to (Ba, 0, -Bc) and leaves the diagonal component ρaa unchanged, so with J∥a, ρaa(θ) = ρaa(-θ) for B rotating in ac.

**Alternatives.** (i) Tilt of the rotation plane: a tilt β gives an out-of-plane component 9 T × sin β, 0.31 T at β = 2°. Fig. 1c shows an out-of-plane MR of hundreds of percent at 9 T, so a few tenths of a tesla can give percent-level changes comparable with the 7.5 % AMR (estimate, assumes MR of order 10 %/T at low field). (ii) Contact misalignment. (iii) A real lowering of symmetry, for example by an ordered state, which would be a result in itself but is not argued.

**Standard practice.** Alignment check with a tilt series or two-axis rotator, field reversal, a second device (P-8). Low-field data at 2 K are not shown, so the field onset rests on the Supplement.

**Strongest reading.** A low-temperature angular pattern appears in the [100] device; it is not shown to be intrinsic.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1e
- **Would settle it:** Repeat with in-situ alignment of the rotation plane and a second device; show whether the asymmetry survives.
- **Summary:** The pattern breaks the mirror symmetry the stated crystal and geometry require.

### A-09: Common 25 K scale

**Check.** The upturn minimum is near 28 K and the AMR distortion is clear at 15–20 K, so a scale of order 25 K is fair. A common temperature scale can also follow from mobility growth alone, which affects MR, upturn and AMR together; the paper shows no test separating that from a shared special mechanism.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1
- **Would settle it:** Kohler or multiband analysis of all three with one set of mobilities.
- **Summary:** The anomalies grow on cooling through tens of kelvin; shared origin is not tested.

### A-10: Nearly identical Hall response

**Check.** Fig. 1d shows overlapping ρxy(B) at both temperatures, as Onsager reciprocity requires. This is a useful consistency check of the two devices.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d
- **Summary:** The two Hall curves overlap at 2 and 80 K.

## Group A summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-07, A-08
- Registry changes made in this phase: splits or merges, or none: none
