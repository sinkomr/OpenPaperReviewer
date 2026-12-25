# Group D: Quantum metric

### D-01: the Dirac-magnon formulas

**Claim (verbatim).** "g_n^{xx}(k) = [d̂_x(k)/|q|]², g_n^{yy}(k) = [d̂_y(k)/|q|]², and g_n^{xy}(k) = d̂_x(k)d̂_y(k)/|q|²" (p. 5)

**Internal evidence.** Apply Eq. (3) to the texture of Fig. 2, d̂ = ±(cos α, sin α, 0), α the polar angle of q from the (H,H) axis. With h along (H,H) and v along (K,−K): g^hh = sin²α/(4q²), g^vv = cos²α/(4q²), g^hv = −sin α cos α/(4q²). The paper does not define x and y. For x along (K,−K), y along (H,H), this gives g^xx = d̂x²/(4q²), g^yy = d̂y²/(4q²), g^xy = −d̂x d̂y/(4q²): the printed formulas lack the ¼ and have the opposite xy sign (P-10, P-11). Turning y round would repair that sign but then contradict Fig. 3c. In any axes, the product of the plotted Fig. 2 maps is positive in the upper right where Fig. 3c is negative. With x along (H,H), xx and yy would also be swapped.

**Literature.** Wu et al. use g = ¼∂d·∂d with d = (cos φ_q, sin φ_q, 0) [C-001].

**Alternatives.** Reversing d̂y in Fig. 2c (A-08) would remove the product mismatch.

**Standard practice.** Compare a closed form with the numerical derivative of the same data.

**Strongest reading.** g^ij is proportional to 1/q² with trace 1/(4q²). The angular patterns, and the large metric at K (p. 2), follow from Eq. (3), p. 3, and Figs. 2b,c without these formulas; the paper states no magnitude, so correcting them leaves its conclusions standing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (3); Fig. 2b,c; Fig. 3c; C-001
- **Would settle it:** Corrected formulas with the momentum axes defined.
- **Summary:** Eq. (3) gives a factor 1/4 the printed formulas lack, and their xy sign disagrees with Fig. 3c.

### D-02: the experimental metric maps

**Claim (verbatim).** "Figure 3a-c show the experimentally determined g_+^{xx}(k), g_+^{yy}(k), and g_+^{xy}(k), respectively." (p. 6)

**Internal evidence.** The main panels are built from d̂/q with the Dirac form of D-01, so the 1/q² dependence is inserted and only the angular dependence comes from data. The text says so (p. 6, "based on the gapless Dirac magnon"), but the Fig. 3 caption calls them experimentally determined and model independent. The angular patterns of Fig. 3a-c agree with Eq. (3) if x is along (K,−K) and y along (H,H), which the paper does not state; with x along the horizontal axis, a and b would be interchanged. Colour bars have no units, saturate over much of the map, and no uncertainty is given (P-3, P-7). Reviewer's check: finite differences of the digitized Fig. 2b,c maps reproduce these patterns (derivative along (H,H): top/bottom 15-17 against left/right 2-3, arbitrary units; mixed term negative upper right).

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Defined axes, units, unsaturated scale, errors.

**Strongest reading.** The narrower statement that is established: the angular dependence of the three components is measured; the radial law is assumed and magnitudes are not reported.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (3); Fig. 2b,c; Fig. 3a-c
- **Would settle it:** Maps recomputed from Eq. (3) with defined axes, units and uncertainties.
- **Summary:** Only the angular dependence comes from data; the 1/q² law is inserted and no units or errors are given.

### D-03: the model-free derivative route

**Claim (verbatim).** "The g_n(k) can also be derived without the knowledge of Dirac-magnon by applying the generic derivative operations described by Eqs. (3) and (4)." (p. 5)

**Internal evidence.** Eq. (3) needs only d̂, and Method 3 (p. 7) states the smoothing and the finite differences. The insets show a central spot elongated horizontally for xx, vertically for yy, and four lobes for xy with the signs of Fig. 3c. The reviewer's smoothed finite differences of the digitized Fig. 2b,c maps, with x along (K,−K), give the same elongations and signs. The insets have no axes or colour bar, the rotation from the (1,1), (1,−1) differences is not described, and no smoothing test is shown; central values are unreliable (B-03).

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Full-size maps with scales, and their dependence on the smoothing width.

**Strongest reading.** As claimed: the derivative can be applied to the measured maps. The claim does not say that the result matches the Dirac form quantitatively.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 insets; Method 3
- **Summary:** The derivative route works on these maps; the insets lack axes and a scale.

### D-04: agreement establishes the protocol

**Claim (verbatim).** "The overall agreement between different experimental approach and numerical simulation firmly establishes our experimental protocol to measure QGT." (p. 6)

**Internal evidence.** No difference map, cut or number compares them. The main experimental panels and the model both encode a gapless Dirac cone, so their agreement tests the angular texture only. The insets agree with them in elongation and xy signs, but show a central spot where the main panels have two lobes, and carry no scale.

**Literature.** The J1-J2-J3 model is that of Scheie et al. [C-002].

**Alternatives.** Any data with this winding, analysed with the cone form, would agree.

**Standard practice.** A quantitative comparison with uncertainties, ideally on a system where model and measurement could disagree (P-8, P-9).

**Strongest reading.** The measured angular texture is consistent with the Dirac-cone expectation (C-01).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** Cuts of measured (derivative) and model g^ij on one absolute scale.
- **Summary:** The comparison is by eye and largely tests the angular texture already assumed to be a Dirac cone.

### D-05: model-independent measurement

**Claim (verbatim).** "The remarkable agreements, including the azimuthal dependence and absence of y-mirror symmetry of g_+^{ij}, firmly establish a model independent measurement" (Fig. 3 caption)

**Internal evidence.** Panels a-c assume the Dirac-cone form, so they are not model-independent. Which mirror is meant is not defined, and no asymmetry is quantified in data or model. The model-free insets (D-03) carry no scale.

**Literature.** Reference 33 supplies the model [C-002].

**Alternatives.** Binning, coverage or symmetrization can also produce or remove small asymmetries.

**Standard practice.** Quantify the asymmetry with uncertainties.

**Strongest reading.** The narrower statement that is established: the azimuthal dependence of d̂ agrees with the model; neither model independence of panels a-c nor a mirror asymmetry is shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 and caption
- **Would settle it:** A model-free metric with a quantified asymmetry.
- **Summary:** The maps shown assume a model, and the mirror asymmetry is not quantified.

### D-06: nontrivial metric at K, trivial at Γ

**Claim (verbatim).** "reveal pronounced nontrivial quantum metric around the K point and trivial QGT near the G point" (p. 2; "G" denotes Γ)

**Internal evidence.** The winding texture with |d̂| = 1 (C-01) implies a trace of g of 1/(4q²) around K, whatever the component labels; a constant d̂ (C-06) implies none near Γ.

**Literature.** This is the expected geometry of a Dirac magnon cone [C-001].

**Alternatives.** None that removes the winding.

**Standard practice.** An integrated or radial value of the measured metric would quantify "pronounced" (P-8).

**Strongest reading.** As claimed, qualitatively.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; Eq. (3)
- **Summary:** It follows from the measured winding and the constant texture at Γ.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
