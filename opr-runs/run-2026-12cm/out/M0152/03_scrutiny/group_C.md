# Group C: Scaling relation

### C-01: Π as a spreading cost

**Check.** Young: γcos θY = γSA − γSL, so Π = γSL + γ − γSA, which is −S, the negative spreading coefficient. At the equilibrium angle, a small contact-line advance of a cap costs zero to first order.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III A
- **Would settle it:** Restating Π as −S and dropping 'introduce' as a new quantity.
- **Summary:** Π equals minus the spreading coefficient, the cost of covering dry solid by a flat film; it is not the cost of advancing an equilibrium contact line.

### C-02: rΠ as the rough-surface energy

**Claim (verbatim).** "We then define the scaled quantity rΠ, yielding an effective capillary energy per unit area required to advance the droplet on a rough surface with roughness r." (Sec. III A, p. 5)

**Internal evidence.** No derivation is given. The text justifies r by 'increased solid-liquid interfacial area'.

**Literature.** The Wenzel relation is cos θW = r cos θY [C-001]: r multiplies cos θY alone.

**Alternatives.** Per unit projected area, covering a rough solid with a film whose free surface is flat costs r(γSL − γSA) + γ = γ(1 − r cos θY). Multiplying the whole of Π by r also multiplies the liquid–air term by r, which holds only if the free surface follows the wrinkles. For r = 1.14 and θY = 45°, rγ(1 − cos θY) = 0.33γ, against γ(1 − r cos θY) = 0.19γ.

**Standard practice.** P-13: the established form is not used.

**Strongest reading.** rΠ is a usable empirical axis, not an energy that follows from the surface geometry.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; paper: Sec. III A
- **Would settle it:** A derivation from the interfacial energies, or re-plotting against γ(1 − r cos θY).
- **Summary:** Roughness multiplies only the solid-interface terms, giving γ(1 − r cos θY), not rγ(1 − cos θY).

### C-03: αRΠ as the deformation energy

**Claim (verbatim).** "We further introduce the product αR Π, which is the capillary energy per unit area required to sustain the geometrically deformed droplet footprint" (Sec. III A, p. 5)

**Internal evidence.** The product is asserted to be an energy; no derivation, figure or reference supports it.

**Literature.** No source cited.

**Alternatives.** αR is a dimensionless shape ratio. The energy of an elongated drop depends on its areas, line pinning and volume, none of which enters.

**Standard practice.** A claimed energy should be derived (P-8).

**Strongest reading.** αRΠ is a plotting variable.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III A
- **Would settle it:** A free-energy calculation of an elongated drop on the wrinkles showing that αRΠ is its cost.
- **Summary:** No calculation links the footprint aspect ratio to an energy per area equal to αRΠ.

### C-04: The scaling relation

**Claim (verbatim).** "we obtain a simple scaling between droplet shape anisotropy and roughness, such that αR Π = rΠ + δ." (Abstract; Eq. 2)

**Internal evidence.** The text defines δ ≡ (αR − r)Π 'computed directly from the measured Π and αR at each data point'. Substituting it, αRΠ = rΠ + δ holds for any numbers whatever. The only content would be that δ is small compared with rΠ, which amounts to αR ≈ r.

**Authors' best reply.** The claim is only αRΠ ≈ rΠ; δ is openly a residual 'computed directly' from each point, αR = r + δ/Π is offered as a self-consistency check, and the text says αR is largest as rΠ → 0 (Sec. III A). This concedes the point: there αR is far from r.

**Literature.** No external source applies.

**Alternatives.** αR ≈ r is false in the paper's own data: at r = 1.14, αR ranges from about 1.1 to 2.2 (Fig. 2g); at r = 1.19, from about 1.1 to 2.4. The variation with θY is as large as the quantity itself and is all placed in δ. The parabola fitted to δ does not reproduce it (C-09).

**Standard practice.** A scaling claim needs a null test (P-6): none shows that r in the abscissa matters. Replacing r by 1 shifts points by at most (r − 1)Π ≤ 0.19 × 110 ≈ 20 mN/m on a 150 mN/m axis.

**Strongest reading.** For weakly wetting drops (large Π) on these surfaces αR is close to 1, and therefore within about 0.2 of r. That is near-isotropy, not a scaling of anisotropy with roughness. The collapse in Fig. 3 does not establish a relation that predicts αR.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eq. 2, Fig. 3, Fig. 2(g)
- **Would settle it:** A δ predicted independently of the αR being explained, or a test showing αR = r within ±0.1 across wettabilities (which Fig. 2(g) already contradicts).
- **Summary:** With δ defined as (αR − r)Π the equation is an identity; dividing by Π gives αR = r + δ/Π, and δ is not predicted.

### C-05: The collapse of all data

**Claim (verbatim).** "We find that a linear scaling between αR Π ≈ rΠ, approximately collapses all experimental data for distinct γ and θY , and surfaces of distinct roughness r." (Sec. IV, p. 8)

**Internal evidence.** Fig. 3 and S9 show points near the line αRΠ = rΠ.

**Literature.** No external source applies.

**Alternatives.** A common factor on both axes. Π runs from below 1 to about 110 mN/m while αR/r stays between about 0.9 and 2. Example from the data: θY ≈ 12°, γ = 20 mN/m gives Π = 0.44 mN/m; with αR = 2.2 and r = 1.14, the point is (0.50, 0.96) mN/m, visually on the line although αR is 1.9 times r.

**Standard practice.** P-6: Sec. II D notes that the isotropic baseline αRΠ = Π is a family of lines y = x/r, but none is drawn or tested; for r ≤ 1.19 they lie within 16% of the diagonal. No residual plot in αR.

**Strongest reading.** The plot shows that αR is of order 1. It does not show that r and Π determine it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3, Fig. 2(f,g)
- **Would settle it:** A plot of αR, or αR/r, against θY with residuals.
- **Summary:** Both axes are multiplied by the same Π spanning two orders of magnitude, which produces the alignment and hides factor-of-two errors at small Π.

### C-06: Trends of δ with r and wettability

**Claim (verbatim).** "As expected, deviation δ increase with r and decreasing γ and/or θY" (Abstract)

**Internal evidence.** δ = A(rΠ)[L − rΠ] peaks near rΠ = 60 mN/m and vanishes at 0, so δ decreases as γ or θY decrease below that point. Fig. S10(b) reads max δ ≈ 7.0, 7.5, 6.5, 10.2 and 10.9 ± 4.8 mN/m for r = 1.01, 1.02, 1.05, 1.14, 1.19.

**Literature.** No external source applies.

**Alternatives.** With ±0.1 on αR, δ carries ±0.1Π, up to about ±10 mN/m: comparable to the fitted peaks, so their ordering is weakly constrained.

**Standard practice.** P-3: the fit error bars do not include the αR uncertainty.

**Strongest reading.** The dimensionless excess αR − r = δ/Π does grow as θY and γ fall, and is larger on the rougher surfaces (Fig. 2g). That narrower statement is established; the statement about δ is not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S10(a,b), Fig. 2(g)
- **Would settle it:** Restating the claim for αR − r, with its uncertainties.
- **Summary:** The excess αR − r grows at low θY and larger r, but the paper's δ fit falls to zero as Π falls and its peak is not monotonic in r.

### C-07: Deviation stays near 10%

**Claim (verbatim).** "yet remain modest, up to ∼10% for moderate surface roughness and low surface tension (or contact angle)." (Abstract; Sec. IV)

**Internal evidence.** Fig. 2(g) and S10(c) at r = 1.14, the roughness the conclusion calls practically relevant (∼1.14), show αR up to 2.2.

**Literature.** No external source applies.

**Alternatives.** Relative to the claimed baseline αRΠ = rΠ, the deviation is δ/(rΠ) = αR/r − 1 = 2.2/1.14 − 1 = 0.93. At r = 1.05 (αR ≈ 2.0) it is 0.9. A percentage taken against the full axis range would be small only because Π is small. The kindest reading, the fitted curve at its peak (rΠ ≈ 60) for r = 1.05, gives 6.5/60 = 11%; it is not the low-surface-tension regime the claim names, and the r = 1.14 curve gives 17% there.

**Standard practice.** The text gives ≈20% for the same r (C-12).

**Strongest reading.** Deviations of about 10% or less hold for weakly wetting drops (θY near 90–110°), the opposite regime to the one the claim names.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2(g), Fig. S10(c)
- **Would settle it:** Residuals (αR − r)/r for every point, or a redefinition of the percentage with its regime.
- **Summary:** At r = 1.14 and low θY, αR ≈ 2.2 exceeds r by about 90%.

### C-08: Collapse at large rΠ

**Check.** At Π = 100, ±0.1 in αR is ±10 mN/m, while r − 1 ≤ 0.19 is at most 19 mN/m. Fig. S10(a) shows r = 1.19 points at about −5 and −8 mN/m, that is αR below r.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S10(a)
- **Would settle it:** αR with uncertainties at large θY for each r.
- **Summary:** Points lie within about ±10 mN/m of the baseline, a tolerance too wide to distinguish r = 1 from r = 1.19, and r = 1.19 points fall below it.

### C-09: Return to baseline at strong wetting

**Claim (verbatim).** "Since the parabolic-like profile of δ(rΠ) vanishes at both the low-and high-rΠ limits of the experimentally-accessible window, αR → r in both limits" (Sec. III A, p. 5)

**Internal evidence.** Fig. 2(f,g) show the largest αR at the smallest θY, as the same section states a few lines earlier.

**Literature.** No external source applies.

**Alternatives.** With δ = A x (L − x), x = rΠ, one has αR = r + δ/Π = r + A r (L − x), which tends to r(1 + AL) as x → 0, not r. With max δ = AL²/4 ≈ 10 mN/m and L ≈ 120 mN/m at r = 1.14, the limit is about 1.52. The data reach about 2.2, so the fit also misses the measurements there.

**Standard practice.** P-10: the limit was not checked against the data.

**Strongest reading.** αR approaches about 1 at large Π. At small Π it departs most from r.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(g), Fig. S10(a)
- **Would settle it:** Plotting αR − r against rΠ.
- **Summary:** δ → 0 does not imply δ/Π → 0, and the measured αR is largest, about twice r, at low rΠ.

### C-10: Monotonic peak height

**Check.** Read values: 7.0, 7.5, 6.5, 10.2, 10.9 ± 4.8 mN/m in order of r. The value at 1.05 is below those at 1.01 and 1.02. There is an overall rise, within large uncertainty.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S10(b)
- **Would settle it:** Peaks with full uncertainties.
- **Summary:** The plotted peaks fall from r = 1.02 to 1.05.

### C-11: Definition of δ

**Check.** (αR − 1)Π < 0 needs αR < 1. The r = 1.19 points near −8 mN/m at rΠ ≈ 115 correspond to αR ≈ 1.1 under (αR − r)Π.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. III A, Fig. S10
- **Would settle it:** Correcting the caption.
- **Summary:** The main text defines δ = (αR − r)Π, and negative points at r = 1.19 match that definition.

### C-12: Maximum deviation of 20%

**Claim (verbatim).** "At a significant surface roughness r=1.14, we find a maximum deviation from the linear relation of ≈ 20% at intermediate rΠ." (Sec. III A, p. 5)

**Internal evidence.** At r = 1.14, Fig. S10(a) has a point with δ ≈ 18 mN/m at rΠ ≈ 45 mN/m.

**Literature.** No external source applies.

**Alternatives.** δ/(rΠ) = 18/45 = 0.40 for that point. The fitted curve gives about 10/60 = 17% at its peak and about 33% as rΠ → 0. The figure 20% describes the fitted curve near its middle, not the data maximum. The authors could say the sentence refers to the dotted fit, but it says 'maximum deviation', and the fit's relative deviation is itself largest towards rΠ = 0.

**Standard practice.** Abstract (10%) and body (20%) disagree (P-9).

**Strongest reading.** The fitted curve departs by roughly 20% at intermediate rΠ.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S10(a), Fig. 2(g)
- **Would settle it:** One defined deviation measure, computed from the data.
- **Summary:** The points themselves deviate by about 40% at intermediate rΠ and about 90% at low rΠ; the abstract says 10%.

### C-13: Generality across fluid types

**Claim (verbatim).** "We establish an approximate scaling relation linking droplet footprint anisotropy to surface roughness r and intrinsic wettability, which holds for all fluid types investigated" (Sec. I, p. 2)

**Internal evidence.** Figs. 3 and S9.

**Literature.** No external source applies.

**Alternatives.** Alignment across fluids follows from the common factor Π for any liquid.

**Standard practice.** P-6.

**Strongest reading.** Fluids of different chemistry give αR values of similar size at similar θY (Fig. 2f).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: Fig. 3, Fig. S9
- **Would settle it:** The same tests as C-04.
- **Summary:** It inherits the identity and shared-factor problems of C-04 and C-05.

### C-14: Scatter at r = 1.19

**Check.** Fig. S1 shows drift mainly at low concentration; no r = 1.19 control is reported.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S10, Fig. S1
- **Would settle it:** Repeat r = 1.19 with simple liquids.
- **Summary:** No measurement separates surface-tension drift from other causes of the scatter.

## Group C summary

- Verdicts: 0 Supported, 3 Partially Supported, 5 Unsupported, 6 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
