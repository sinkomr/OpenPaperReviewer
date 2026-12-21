# Group A: Samples, strain and model set-up

### A-01: Films are amorphous

**Claim (verbatim).** "The deposited CFA films are amorphous under the present deposition conditions." (p. 2; repeated in SM S1)

**Internal evidence.** Asserted. The main text points to "Detailed structural analysis ... in Fig. S4 and S5"; these are an SEM image, AFM images and an EDXS spectrum. No X-ray or electron diffraction appears in the paper or the SM.

**Literature.** None cited for it.

**Alternatives.** A nanocrystalline or partly ordered film is not excluded by anything shown. Room-temperature sputtering of such alloys often gives disordered films, so the statement is plausible.

**Standard practice.** A diffraction pattern (XRD or TEM) is the ordinary evidence (P-5). The claim matters because the title asserts a specific "local order", which an amorphous film leaves undetermined.

**Strongest reading.** The authors state the films are amorphous; no measurement is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2; SM S4, Figs. S4, S5 (no structural data)
- **Would settle it:** an XRD or TEM diffraction pattern of the PI/Ta/CFA/Cu stack.
- **Summary:** Amorphous structure is asserted; the cited SM figures hold SEM, AFM and EDXS only, no diffraction.

### A-02: Composition about 52 at.% Al

**Claim (verbatim).** "confirming an intentionally Al-rich composition (≈ 52 at.% Al)" (p. 2; SM S4, Fig. S5)

**Internal evidence.** Fig. S5 shows one EDXS spectrum with a table: Al 52.9, Fe 18.3, Co 28.8 at.% ("Al K", "Fe K", "Co K"). "Multiple regions" are stated, not shown; no spread or uncertainty is given. In the spectrum the largest peak is near 1.74 keV (unlabelled; the position of Si K and Ta M lines), the Al K peak near 1.49 keV is small and lies on its flank, and the Fe K and Co K peaks are barely above background. Beam energy, substrate and correction method are not stated. The SM says the target was "Al-rich"; its composition is not given.

Consistency with the magnetometry: the measured Ms at zero strain is 10.2 × 10^5 A/m (Fig. 4a). Using the paper's model cell (a = 5.69 Å, 46.06 Å^3 per formula unit), this is 10.22e5 × 46.06e-30 / 9.274e-24 = 5.08 µB per four atoms, the same as stoichiometric Co2FeAl (5 µB/f.u., Fig. 5a). With 47.1 at.% Co + Fe it is 2.69 µB per transition-metal atom, and 3.07 at −0.25% strain. The maximum of the Slater–Pauling curve for Fe–Co alloys is 2.45 µB/atom [C-006]. So an alloy that is 53 at.% Al and carries this magnetization would need a moment per magnetic atom above the largest known for Fe–Co, at a similar atomic density.

**Literature.** [C-006] for the Slater–Pauling maximum (full text opened).

**Alternatives.** (i) The film is less Al-rich than the table says (overlap or thin-film quantification error). (ii) The film volume used for Ms is too small. (iii) The atomic density is much higher than the model's. Nothing in the paper decides among these; (ii) is disfavoured if the field axis of Fig. S8 is in kOe (see B-01), since the out-of-plane saturation field then matches µ0Ms.

**Standard practice.** An uncertainty, the lines and beam energy used, and a second composition method (P-3, P-5, P-26).

**Strongest reading.** One EDXS spectrum was quantified as 52.9 at.% Al; the accuracy is unknown, and the film's own magnetization is hard to reconcile with that composition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM Fig. S5; Fig. 4(a); p. 2 (a = 5.69 Å); C-006
- **Would settle it:** composition by a second method with stated uncertainty (for example RBS, ICP or XPS depth profile), with the film thickness measured by X-ray reflectivity.
- **Summary:** One EDXS spectrum gives 52.9 at.% Al without uncertainty; the measured Ms equals that of stoichiometric Co2FeAl, which is hard to reconcile with 53 at.% Al.

### A-03: Strain by bending, 0–0.25%

**Check.** The SM gives ε = t/(2R + t) with the total thickness t; for t = 25 µm, ε = 0.25% needs R ≈ 5 mm and 0.03% needs R ≈ 42 mm, which are practical mold radii. The radii themselves are not listed, and the strain of the flattened pre-bent samples (Table S1, Method 2) is assumed, not measured (P-5). The method is standard and is the one used in the paper's reference [47] [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard bending method with a stated formula; implied mold radii (5–42 mm) are reasonable, though not listed.

### A-04: No cracks, delamination or buckling up to 0.25%

**Claim (verbatim).** "with no observable cracks, delamination, or strain-induced surface buckling up to the maximum applied strain of 0.25%" (p. 2; SM Fig. S4)

**Internal evidence.** Fig. S4(a) is one SEM image at +0.25% (tensile), about 60 µm wide, showing a continuous surface with particles. The AFM images are of unstrained films. No image under compressive strain, where buckling would occur, is shown.

**Literature.** None needed.

**Alternatives.** Buckling under compression or cracks outside the imaged area are not excluded.

**Standard practice.** Images at both signs of the maximum strain (P-9, P-20). This is a note; the magnetic results do not suggest cracking.

**Strongest reading.** No cracks are visible in one tensile image at +0.25%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM Fig. S4(a)
- **Would settle it:** SEM or optical images at −0.25% and after flattening of the pre-bent samples.
- **Summary:** Shown for one tensile SEM image only; no image under compressive strain, where buckling would appear.

### A-05: Results insensitive to U

**Claim (verbatim).** "It is seen that any change in the U parameters around these values does not impact the results significantly." (p. 2)

**Internal evidence.** Asserted; no calculation with other U values appears in the paper or SM. The statement matters here because the central DFT result is a change of magnetic solution (Co moment sign) between adjacent strain points (Table I), the kind of result that depends on U.

**Literature.** The paper's reference [48] reports for Co2XAl that the polycrystalline magnetostriction with PBE+U "is approximately 50% lower than the corresponding values without U" [C-002], an example of a strain-related magnetic property of this family that is sensitive to U.

**Alternatives.** Not applicable.

**Standard practice.** A table or figure of the key result for two or three U values (P-10, P-27).

**Strongest reading.** The authors report having checked; the check is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2 (no data); C-002
- **Would settle it:** Fig. 5(b) and Table I recomputed for U = 0 and for one other pair of U values.
- **Summary:** Insensitivity to U is stated without any data, for a result (a change of magnetic solution) of the kind that usually depends on U.

### A-06: Construction of the Al-rich model cell

**Check.** The four-atom cell in the inset of Fig. 5(b) and Table S2 (Co–Fe 2.86 Å ≈ a/2 = 2.845 Å; Co–Al and Fe–Al 2.47 Å ≈ √3a/4 = 2.464 Å for a = 5.69 Å) are consistent with an ordered Al2CoFe cell derived from the inverse-Heusler structure. Notes: SM S3 describes replacing "a pair of Co atoms" in a 16-atom cell of "8-Co, 4-Fe, and 4-Si", which would not give Al2CoFe (four Co would have to be replaced; "Si" is presumably Al); and the model's Co:Fe ratio is 1:1 while the EDXS table gives 28.8:18.3 (P-15). Whether this cell represents the film is judged under D-10.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The model cell described matches the distances in Table S2 and the inset of Fig. 5(b); SM wording of its construction is loose.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02 (D-10, C-03); A-03 (C-01); A-05, A-06 (D-04, D-06, D-08)
- Registry changes made in this phase: none
