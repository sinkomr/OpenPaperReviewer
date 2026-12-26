# Phase 3: Group A

### A-01: Reference films lack crystalline order

**Check.** Fig. 1(b) shows no film reflection besides the Pt(111) peak shared with the Pt reference, and the expected c-axis (0002) line at 37.4 deg is absent (recomputed from c = 4.81 Å with Cu Kα: 37.36 deg). Other Mn5Si3 lines could be weak or hidden by noise; the wording already allows nanocrystals. Film composition was not measured (P-8), and the film is 40 nm, not a 0.5-4.5 nm barrier.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(b)
- **Summary:** XRD shows no long-range order in the reference film.

### A-02: XRR confirms deposition rates

**Check.** Table S1 gives fitted against nominal thickness of 39.27/40 nm (Mn5Si3), 5.30/6 nm (Pt buffer, -12 %) and 2.90/4 nm (Pt cap, -28 %). The fit confirms the Mn5Si3 rate to 2 %, not the Pt rate (P-18). The fitted Mn5Si3 roughness, 0.48 nm, is about the thickness of the thinnest barrier.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1
- **Would settle it:** A statement of the Pt rate correction, or an XRR calibration film for Pt.
- **Summary:** XRR matches Mn5Si3 to 2 % but Pt layers differ by 12 % and 28 % from nominal.

### A-03: Reference films lack the compensated phase

**Claim (verbatim).** "reference films from the same deposition cycle are amorphous or nanocrystalline and do not show this compensated phase." (Abstract; IV, p. 6)

**Internal evidence.** M and AHE at 4.2 K are about 20 emu/cm3 and 0.3 µΩ cm with hysteresis, and both nearly vanish by 100 K (Figs. S1, S2), well below the reported 240 K. XRD shows no oriented crystalline Mn5Si3.

**Literature.** The compensated phase was identified in epitaxial films through a spontaneous AHE [C-017]. The preprint of that work remarks that in polycrystalline films the Hall resistivity can vanish by cancellation between domains of opposite Néel vector [C-017]. An absent AHE in a film without preferred orientation is therefore weak evidence of an absent phase.

**Alternatives.** Small ordered nanograins with random orientation would give no net AHE and no resolved XRD peak. Nothing in the paper excludes this. The fully amorphous alternative is compatible with the data.

**Standard practice.** A local probe of magnetic order (neutron scattering, XMCD/XMLD or NMR) or electron diffraction would be needed to show absence (P-8).

**Strongest reading.** The reference films show no signature of the compensated phase (no oriented D88 order, no AHE near 240 K).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b), Figs. S1-S2; C-017
- **Would settle it:** Cross-sectional TEM with nanobeam diffraction of a barrier, or a probe of local magnetic order.
- **Summary:** No signature is seen, but the AHE test cannot exclude the phase in a disordered film.

### A-04: In-plane resistivity

**Check.** Obtained from the sheet-conductance difference of 40 nm and 150 nm films with the same nominal Pt layers. The subtraction is standard; it assumes equal Pt conductance in both films, which is not shown. It agrees with the CPP slope (B-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: III, p. 2
- **Summary:** Standard two-film subtraction, consistent with the independent CPP slope.

### A-05: No significant net magnetization

**Claim (verbatim).** "The junctions display Airy-like diffraction patterns centered close to zero applied field, from which we conclude that the barriers carry no significant net magnetization." (I, p. 2; V, p. 7)

**Internal evidence.** Both displayed patterns are centred within about 1 mT and the mean offset over all junctions is 0.7 mT, described as thickness independent (data not shown). Calculation: an in-plane magnetization M in a barrier of thickness dF shifts the pattern by µ0ΔH = µ0 M dF/deff, with deff about 110 nm from Eq. 3. For M = 20 emu/cm3 (2e4 A/m, µ0M = 25 mT, the value of the reference film) the shift is 0.23 mT at dF = 1 nm, 0.47 mT at 2 nm and 1.0 mT at 4.5 nm. Over 1-3.5 nm the shift is 0.2-0.8 mT, comparable to the 0.7 mT offset.

**Literature.** The review describes centred, undistorted patterns for unmagnetized ferromagnetic barriers, which shift after magnetizing in a large field [C-003]. The fields used here are about ±20 mT and no magnetizing step is reported.

**Alternatives.** A multidomain or unsaturated magnetization gives a centred pattern. Trapped flux, the authors' explanation of the offset [C-024], can also hide a shift of similar size.

**Standard practice.** Patterns after large in-plane fields of both signs, and the offset plotted against thickness, would make the bound quantitative (P-20).

**Strongest reading.** No remanent in-plane flux larger than roughly that of a few tens of emu/cm3 is seen in the barriers as prepared.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(c,d), Eq. 3, Fig. 1(c); C-003
- **Would settle it:** Hshift against thickness after ± saturating in-plane fields.
- **Summary:** Centring is real, but its sensitivity is no better than the reference film's own magnetization.

### A-06: Airy fits describe the patterns

**Claim (verbatim).** "Fits of Eqs. 2 and 3 describe the measured interference patterns well" (II, p. 3; Fig. 2(c,d))

**Internal evidence.** Central lobes are fitted well. In Fig. 2(c) the first side lobe on the positive side reaches about 0.056 µV against about 0.036 µV on the fitted curve (reading ±0.003 µV), while the negative side agrees. The fitted width for this 2.0 nm junction is 7 µm against a nominal 3 µm, which the paper states is unexplained. The methods list diameters of both 3 and 6 µm, while the text calls 3 µm the nominal diameter of both junctions.

**Literature.** The Airy form for circular junctions is standard [C-003].

**Alternatives.** A nominal 6 µm device would not fit the resistance: from Fig. 2(b), RN is about 0.86 mΩ, and ARN = RN π(1.5 µm)^2 = 6.1 fΩ m2 matches Fig. 3 at 2 nm, whereas a 3 µm radius gives 24 fΩ m2 (calculation). Non-uniform current or flux focusing remain possible.

**Standard practice.** The paper discloses the width anomaly (P-5, P-20). It bears on area-dependent quantities (B-04), not on IcRN.

**Strongest reading.** The central lobes follow an Airy form; side lobes and one fitted width deviate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(c,d), II p. 3
- **Would settle it:** SEM measurement of the pillar sizes and a list of which junctions are 3 or 6 µm.
- **Summary:** Good central-lobe fits; an asymmetric side lobe and an unexplained 7 µm width.

## Group A summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
