# Group A: Samples, structure and normal-state transport

### A-01: Composition is the same across thicknesses

**Check.** Methods (p. 13) name EDX, but no spectrum or value is shown here. The cited earlier paper (C-002) reports that EDS "confirmed their composition, with x = 3 ... and x = 2.5" for the two series, with series 2 covering 100 to 11 nm, so the statement is supported by that source for the series. It is not shown for the specific films measured here (P-16).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3, p. 13; C-002
- **Summary:** Composition x = 2.5 across the series is reported in the authors' earlier paper; no EDX shown here.

### A-02: Grain size 30 to 50 nm in the 11 to 13 nm films

**Claim (verbatim).** "nanocrystalline Nb2.5Sn thin films with thicknesses between 11 – 13 nm and small grain sizes (∼ 30 − 50 nm) exhibit reentrant behavior" (Summary, p. 13)

**Internal evidence.** The only image is the SEM of a 9 nm film (Fig. 1b inset), where grains measure about 25 to 75 nm against the 50 nm scale bar (reading ± 15 nm). The 11 to 13 nm SEM images (Fig. S1) are not supplied. The Methods describe grain size as the Scherrer domain size, which is a different quantity from a SEM grain width and cannot exceed the film thickness in the out-of-plane direction (11 to 13 nm).

**Literature.** Ref. [32] (C-002) reports Scherrer sizes of "36 – 9 nm" for series 2 over 100 to 11 nm, a smaller range than 30 to 50 nm for the thinnest films.

**Alternatives.** The number may be a SEM lateral size, a Scherrer size or both; the paper does not say which.

**Standard practice.** The quantity, the method and the film it belongs to should be stated (P-16, P-3).

**Strongest reading.** The 9 nm film has lateral grains of tens of nm; the size for 11 to 13 nm films is not shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b inset p. 4; p. 13; C-002
- **Would settle it:** SEM and XRD domain sizes for the 11, 12 and 13 nm films with the method stated.
- **Summary:** Grain size for the 11 to 13 nm films rests on an unsupplied supplementary figure.

### A-03: The films are thicker than the coherence length

**Claim (verbatim).** "nanocrystalline Nb2.5Sn thin films of thickness between 11 – 13 nm (> coherence length ~ 4 nm)" (Abstract, p. 1)

**Internal evidence.** No derivation or value of ξ is given in this paper; p. 3 quotes "~ 3 - 4 nm". Estimate from the paper's own fields (calculation): for a Ginzburg-Landau coherence length ξ = (Φ0 / 2π Bc2)^(1/2), with Φ0 = 2.068×10^-15 Wb, ξ = 4 nm corresponds to Bc2 = Φ0/(2π × 1.6×10^-17 m²) = 20.6 T. The 13 nm film in perpendicular field is insulating on cooling above about 3 T (Fig. 2c) and its crossing locus ends at 2.23 T (Fig. 3a). A scale of 2.5 to 3 T gives ξ = (2.068×10^-15 / (2π × 3))^(1/2) = 10.5 nm, and 2.46 T gives 11.6 nm. That is about 2.5 to 3 times the stated value and comparable to the 11 to 13 nm thickness. The caveat: for a granular film Bc2 defined by the crossing need not equal the GL pair-breaking field, so this is an inconsistency check on the stated ξ, not a measurement of ξ.

**Literature.** Ref. [32] (C-002) gives a 3D to 2D crossover analysis with ξ0 as a symbol; no numerical ξ was found in the text read. Its Fig. 4 shows perpendicular Hc2 (1 % criterion) near Tc: for 38 nm Nb2.5Sn about 7 T at T/Tc = 0.8 (linear extrapolation to T = 0: about 35 T, ξ ≈ 3.1 nm), but for 22 nm Nb2.5Sn about 2.2 T at T/Tc = 0.8 (about 11 T, ξ = (Φ0/2π·11 T)^(1/2) ≈ 5.5 nm; reading ± 0.3 T). So the 3 to 4 nm value can only come from thicker films, and ξ is already larger at 22 nm.

**Alternatives.** ξ may be defined differently (for example from the parallel critical field of thicker films). The paper does not say.

**Defence pass (Phase 7).** The authors' best reply: ξ ≈ 3 to 4 nm is taken from the Hc2 analysis of the earlier paper, and the crossing field is not Bc2, so a ξ from 2.5 T is not meaningful. Answer from the data: (i) in the earlier paper's own Fig. 4 the thinner Nb2.5Sn film already has ξ ≈ 5.5 nm; (ii) in this paper's Fig. 2c (13 nm, B⊥) the resistive downturn on cooling below about 4 K is gone at fields of about 2 T and above (the 2, 3, 4, 5, 6, 7 and 9 T curves rise or stay flat on cooling to 0.4 K), a scale of at most about 2 T for the superconducting response at 0.4 K, which gives ξ ≳ 12.8 nm by the same formula; the 12 K maximum does not move in 9 T (E-05) and is not a pair-breaking field. Both are readings of plots (± 15 %). The paper itself calls the regime "effective 2D" (Summary p. 13) and notes that 3D systems can show 2D-like scaling (p. 2), but the abstract still presents the films as "relatively thick" with ξ ≈ 4 nm. The objection stands in the narrower form: the films are thicker than a ξ of 4 nm only if ξ is 4 nm, and the evidence in both papers points to ξ of order the film thickness. Severity stays Major (headline framing narrowed).

**Standard practice.** A coherence length is derived from Bc2(T) with stated criterion; "thick" versus "2D" matters here because 2D exponents are used (P-15, P-17, P-3).

**Strongest reading.** The films are 11 to 13 nm thick (measured by stylus profilometer); that this exceeds the coherence length is not established, and a field-based estimate puts ξ near the thickness, in the dimensional-crossover regime. The paper itself later describes "an effective 2D regime" (p. 13).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 1, p. 3, Fig. 2c p. 7, Fig. 3a p. 9, p. 13
- **Would settle it:** Bc2⊥(T) and Bc2∥(T) for these films, the criterion used, and the derived ξ(0) with uncertainty.
- **Summary:** ξ ≈ 4 nm is asserted; the paper's own field scale implies ξ ≈ 10 to 12 nm, comparable to the thickness.

### A-04: Negative temperature coefficient of resistance in all films

**Check.** Fig. 1a shows Rsq rising on cooling from 100 K to about 12 K for every film (9 to 15 nm), which is the plotted behaviour.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1a shows Rsq increasing on cooling above about 12 K for all films.

### A-05: Rsq rises and Tc falls with decreasing thickness

**Check.** Fig. 1a: peak Rsq near 12 K is about 1.7, 5, 9.5, 17 and 24.5 kΩ for 15, 14, 13, 12 and 11 nm (± 0.5 kΩ), and the superconducting onset moves lower. Tc is not defined in the paper (P-3), which does not change the monotonic trend shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 1a shows increasing Rsq and falling zero-resistance temperature with decreasing thickness.

### A-06: Re-entrant behaviour for the thinner films (< 14 nm)

**Claim (verbatim).** "Notably, for the thinner films (< 14 nm), the temperature dependence of Rsq exhibits a re-entrant behavior." (p. 5)

**Internal evidence.** The paper defines re-entrance as a rise in Rsq on cooling after the first drop, then a "sharper drop" (p. 5). It is plotted for 12 nm (Fig. 1b, rise of (15.55 − 15.0)/15.0 ≈ 3.7 % ± 1 %; text says "~3 %") and for 11 nm (Fig. 4e: local maximum ≈ 25.5 kΩ at about 3 K after a minimum of about 21 kΩ at 8 K). For 13 nm, the film that carries Figs. 2 and 3, the zero-field curve in Fig. 2c shows a broad maximum near 10 to 12 K and a minimum near 6 to 7 K, then only a fall; in Fig. 2a and the Fig. 1a inset the 13 nm curve has a shoulder at 6 to 8 K and no rise on cooling. So the 13 nm film shows no re-entrance by the paper's own definition, though the claim says "< 14 nm" and the 13 nm film is the main one.

**Literature.** None needed.

**Alternatives.** A shoulder in a film with two superconducting regions or a distribution of Tc.

**Standard practice.** One should say which films show the feature (P-16, P-18).

**Strongest reading.** The 11 and 12 nm films show re-entrance; the 13 nm film shows a shoulder.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1a, 1b p. 4; Fig. 2a, 2c p. 7; Fig. 4e p. 10
- **Would settle it:** a zoom of the 13 nm R(T) at low field below 15 K and the same for 14 nm.
- **Summary:** Re-entrance is plotted for 11 and 12 nm; the 13 nm film shows a shoulder without a rise.

### A-07: No re-entrance in the 9 nm film; Rsq increases monotonically

**Claim (verbatim).** "this re-entrant behavior is not observed for thinner films (< 10 nm i.e., in the true 2D limit), wherein Rsq increases monotonically upon cooling" (p. 6)

**Internal evidence.** Fig. 1a, 9 nm curve, shows a local maximum of about 49 ± 1 kΩ near 12 K, a minimum of about 46 ± 1 kΩ at 8 to 9 K, then a steep rise: a 3 kΩ dip, about 3 times the reading uncertainty. This is the T_ON(local) and T′ structure the paper names for 12 nm. What is absent is a second drop at lower temperature (the "T_ON(global)" feature), so the narrower statement "no global-coherence drop" holds, but "increases monotonically upon cooling" does not.

**Literature.** None needed.

**Alternatives.** Not applicable; this is a reading of the plot.

**Standard practice.** A figure and the text describing it should agree (P-18).

**Strongest reading.** The 9 nm film shows the first (local) feature and no global-coherence drop.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a p. 4; p. 6
- **Would settle it:** a zoom of the 9 nm curve between 5 and 20 K.
- **Summary:** Fig. 1a shows a maximum near 12 K and a dip near 8 K in the 9 nm film, so Rsq is not monotonic.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-03 (B-02, D-04), A-04 (B-01), A-02 (D-04)
- Registry changes made in this phase: none
