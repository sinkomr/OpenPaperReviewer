# Phase 3: Group C, harmonic analysis and maps

### C-01: angular order from harmonic content

**Claim (verbatim).** "and the angular order from its harmonic content" (Abstract; p. 6)

**Internal evidence.** Fig. S3 shows that for lithographic lattices six maxima sharpen as order rises from 0.54 to 0.90. That establishes a response for those patterns. ⟨|ψ6|⟩ is an average of the modulus of a per-skyrmion quantity (S2), blind to grain orientation; C_n is the modulus of an average over the illuminated area.

**Literature.** Random crystallites have no global orientational order [C-002].

**Alternatives.** Derivation (kinematic, incoherent sum of N_g grains, grain g rotated by φ_g): I(θ) = Σ_g I1(θ - φ_g), so c_n = c_n,1 × (1/N_g) Σ_g exp(-inφ_g). For uniformly random φ_g the rms of c_n is |c_n,1|/√N_g: a random residual, not zero, whose size depends on grain number as well as local order, with large frame-to-frame scatter (a Rayleigh-distributed modulus has a standard deviation of about half its mean). With assumed grain diameters of 20, 50 and 200 µm in a 1 mm spot, N_g ≈ 2500, 400 and 25, so the rms amplitude is 0.02, 0.05 and 0.2 of one grain's. Grain sizes are not given; the size of the effect depends on them. At fixed grain number the residual still scales with |c_n,1|.

**Standard practice.** P-13.

**Strongest reading.** The harmonics measure the net sixfold anisotropy of the illuminated area. They follow local order only if grain number and preferred orientation stay fixed, or change with it, and with scatter when many grains are averaged. The paper names the multigrain problem (pp. 5-6, S3) but answers it only with higher harmonics, which average down in the same way.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: S3; derivation in block; C-002
- **Would settle it:** Diffraction and ⟨|ψ6|⟩ on patterns with equal local order but different grain sizes.
- **Summary:** Ring harmonics measure net anisotropy over the 1 mm spot, which depends on grain number and orientation as well as on local bond order.

### C-02: F6 is insensitive to grain splitting

**Claim (verbatim).** "Parameter F6 reports the hexagonal order even when the lattice is split into several orientations" (Results, p. 6; S3)

**Internal evidence.** S3 argues that 'Any ensemble of hexagonal grain deposits its power somewhere in this family'. Each grain does; in the sum the factor (1/N_g) Σ exp(-inφ_g) reduces every order n = 6, 12, 18 to a random residual of order 1/√N_g. F6 is a power ratio, so a reduction common to all orders would cancel; it moves toward a baseline only when the residual falls to the level of contributions that do not average down with grain number (camera noise, uneven illumination). Their level is not given. For a few orientations (for example two at 30°, where C12 survives) the statement holds.

**Literature.** A large system cooled from the liquid breaks into randomly oriented crystallites with no global orientational order [C-002].

**Alternatives.** If the film imposes a preferred orientation, the harmonics survive; the paper shows no evidence of one. The authors can answer that "several orientations" means a few; the paper does not say how many are in the 1 mm spot, and its own F6 map follows Kerr order only weakly (D-07).

**Standard practice.** P-13.

**Strongest reading.** F6 reports hexagonal order when a few orientations are present and the residual peaks stand above noise. That it does so for the number of grains in this spot is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: definitions in S3; derivation under C-01; C-002
- **Would settle it:** F6 of computed or lithographic polycrystals of fixed local order and increasing grain number.
- **Summary:** Holds for a few orientations; many random grains reduce all sixfold harmonics to a random residual, and whether F6 still reports order then is not shown.

### C-03: coefficients comparable across conditions and samples

**Claim (verbatim).** "The coefficients are dimensionless and independent of exposure and gain, so they can be compared directly between different fields, temperatures, and samples" (S3, p. 17)

**Internal evidence.** Dividing by ΣI cancels a common multiplicative factor. It does not cancel a residual offset, and a modulus of a noisy sum has a positive bias that depends on photon count and speckle. At -30 µT, 43 °C, Fig. 3a gives C6 ≈ 0.54 and C12 ≈ 0.14, while Figs. 4a and 4b read about 0.10 and 0.17 (sum) there. No rescaling is stated, and no single one would do: the ratio is about 5 for C6 (0.54/0.10) and about 2 for C12 (0.14/0.07).

**Literature.** Not applicable.

**Alternatives.** Fig. 3 bars may use another normalization (both figures say arb.u.), although S3 defines C_n as a dimensionless ratio.

**Standard practice.** P-14.

**Strongest reading.** The coefficients are independent of an overall intensity scale.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: S3, Fig. 3a against Fig. 4
- **Would settle it:** C_n of repeated frames against signal level, and the normalization used in Fig. 3.
- **Summary:** Ratio normalization removes a gain factor, not noise bias or offset; Figs. 3 and 4 also differ several-fold.

### C-04: maxima at one and at both polarities

**Claim (verbatim).** "The C6 map shows a single strong maximum at one field polarity. When C12 is included, maxima appear at both polarities." (Results, p. 8; Fig. 4)

**Internal evidence.** Digitized C6: maximum 0.14 at negative field, 0.12 at positive; mean over |B| ≥ 15 µT 0.056 negative, 0.070 positive. C6+C12: maxima 0.23 near -35 µT and 0.22 near +38 µT. So the C6 map has one highest spot, but its positive side is not weaker overall.

**Literature.** Not applicable.

**Alternatives.** Single-pixel maxima in a map this patchy may be noise; no repeat is shown.

**Standard practice.** P-12.

**Strongest reading.** The highest C6 value is at negative field; C6+C12 has comparable maxima at both.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4 (digitized)
- **Would settle it:** Repeat maps to show which maxima recur.
- **Summary:** One negative-field peak stands out in C6, but positive-field values are as high on average.

### C-05: twelvefold favoured at positive polarity

**Claim (verbatim).** "At the opposite polarity, a more pronounced twelvefold component must be present" (Results, p. 8; Fig. 4 caption)

**Internal evidence.** C12 = (Fig. 4b) - (Fig. 4a), read from the colour scales. The C6 peak is at negative field, so "opposite" means positive. Lobe means do not favour it: for B ≥ +15 µT C12 is 0.056, for B ≤ -15 µT 0.065; C12 exceeds C6 at 32% and 60% of points. The authors' best reply is that the sentence concerns the maxima: at the highest C6+C12 point C12 is 0.107 on the positive side against 0.084 on the negative, about two colour steps. Over the five or ten highest points of each side the two are nearly equal (0.097/0.093; 0.089/0.088). On neither side is C12 "dominant" at the maxima. The further inference that the positive side is more disordered is not seen in the Kerr map, where both lobes reach about 0.6 (Fig. 2a).

**Literature.** A grain rotated by 30° has the opposite sixfold phase [C-002], so two such grains cancel in the sixfold term; they add in the twelvefold one (exp(i12·30°) = 1). This does not show that such grains are present.

**Alternatives.** C6+C12 adds two positive noise-biased amplitudes, which by itself lifts both sides.

**Standard practice.** P-11. Colour readout error is about one colour step per map.

**Strongest reading.** At the single highest positive-field point, C12 is about equal to C6 and somewhat larger than at the negative-field peak.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Fig. 4b minus Fig. 4a (digitized)
- **Would settle it:** A map of C12 itself, with its noise floor, and grain orientations from Kerr images at both polarities.
- **Summary:** C12 is larger on the positive side only at the few highest points; averaged over the lobes it is smaller there (0.056 against 0.065).

### C-06: separation of sixfold and twelvefold symmetry

**Claim (verbatim).** "separates the sixfold and twelvefold symmetries that mark a multigrain, poly-hexatic lattice" (Abstract; conclusion p. 11)

**Internal evidence.** Fig. 3 shows C12 small in both states (0.14 and 0.07, against other orders up to 0.46). No ring with twelve maxima is shown, no Kerr grain-orientation map, and no poly-hexatic state is identified; the lattice is described as a liquid (p. 11).

**Literature.** Polyhexatic states have domains with coincident hexagon orientation [C-002]; a harmonic at 12 is not by itself their signature.

**Alternatives.** C12 at the observed level may be noise; narrow sixfold peaks also raise C12, as S3 says.

**Standard practice.** P-13, P-14.

**Strongest reading.** A Fourier projection returns sixfold and twelvefold coefficients separately, and an ideal pair of grains at 30° would show in the latter.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Figs. 3, 4; C-002
- **Would settle it:** A lithographic two-orientation (30°) reference and Kerr grain maps for the states claimed to be multigrain.
- **Summary:** C6 and C12 are computed separately, but no twelvefold pattern or multigrain state is demonstrated.

### C-07: polarity preference from magnetic history

**Claim (verbatim).** "We attribute the preference for one polarity to the magnetic history of the measurement." (Results, p. 8)

**Internal evidence.** Fig. S1 shows no clear loop asymmetry at the scale plotted. The asymmetry to be explained is itself weak (C-04, C-05).

**Literature.** Not applicable.

**Alternatives.** Residual field offset, sweep order, noise.

**Standard practice.** P-5.

**Strongest reading.** A history effect is possible.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-05
- **Basis:** paper: p. 8, Fig. S1
- **Would settle it:** Repeat the map after saturating at negative field.
- **Summary:** No sweep from negative saturation was made to test it.

### C-08: location of high F6

**Claim (verbatim).** "Higher values occur around fields of ±25 to ±30 microtesla and temperatures of 40 to 45°C." (Results, p. 6; Fig. 2b)

**Internal evidence.** Fig. 2b has hot spots at about (+25 µT, 40 °C), (-38, 43), (-50, 48), (-30, 48) and (+10, 48); the last lies in the hatched stripe region of Fig. 2a.

**Literature.** Not applicable.

**Alternatives.** Noise.

**Standard practice.** P-12.

**Strongest reading.** Some high values occur in the range named.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** Averaged maps with scatter.
- **Summary:** High values also occur at -40 to -50 µT, at 10 µT near 48 °C and elsewhere.

### C-09: prepared lattice persists across temperatures

**Claim (verbatim).** "an ordered lattice, once established, can persist across several temperatures" (Results, p. 6; p. 4)

**Internal evidence.** Stated twice; no data series. The maps are described as the evolution of single preparations.

**Literature.** Not applicable.

**Alternatives.** The lattice could rearrange or renucleate on heating.

**Standard practice.** P-8.

**Strongest reading.** Plausible for a pinned film; not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 4, 6
- **Would settle it:** Kerr image series of one preparation through the temperature scan.
- **Summary:** No images of one preparation followed in temperature are shown.

## Group C summary

- Verdicts: 0 Supported, 6 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
