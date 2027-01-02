# Phase 3: Group C, Symmetry analysis

### C-01: Analysis is structure-agnostic

**Claim (verbatim).** "The analysis depends solely on the space group and is agnostic to the specific crystal structure." (Introduction, p. 2)

**Assessment (internal evidence, literature, alternatives, standard practice).** The method is general, but its application uses the occupied orbits, the special in-plane coordinates of 2b and 2d/4f, and (for 6h, 12k) an assumption about free coordinates that depends on their actual values (C-04).

**Strongest reading.** The argument also uses which orbits are occupied and special coordinates.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6–7
- **Would settle it:** Wording: the formalism is general; its conclusions need the structure’s occupied sites and coordinates.
- **Summary:** The argument also uses which orbits are occupied and special coordinates.

### C-02: No h,k dependence from 2b displacements

**Check.** With x = y = 0 the phases contain only l; only the form factor varies with h, k. Eq. (2) and the 2b rows of Table I follow.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed: for sites at x = y = 0 the contrast cannot depend on h or k.

### C-03: Trigonal-bipyramidal displacements insufficient

**Claim (verbatim).** "We show that these displacements are insufficient to generate the observed pattern of the diffuse scattering" (Abstract; p. 7)

**Assessment (internal evidence, literature, alternatives, standard practice).** Exact for c displacements of the 2b/4e Ga. In-plane displacements at x = y = 0 would add phases smooth in (h,k), still without a mod-3 pattern. So another source of h−k contrast is required (another orbit, or interference with one).

**Strongest reading.** Sites on the c axis cannot give a modulation periodic in h−k modulo 3.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (2), Fig. 2d
- **Summary:** Sites on the c axis cannot give a modulation periodic in h−k modulo 3.

### C-04: 6h and 12k discounted

**Claim (verbatim).** "Because the in-plane coordinates of 6h and 12k are free parameters [26], they are unlikely to produce the h − k = 3n pattern." (p. 7)

**Assessment (internal evidence, literature, alternatives, standard practice).** Asserted without calculation. The free coordinate of the 12k Ga is near x = 1/6 (0.167 in the isostructural aluminate, C-001), where its phases depend on h+2k ≡ h−k (mod 3). Averaging |ΔF|² over symmetry equivalents for all ±1 c-displacement patterns at l = 15 gives a best (3n)/(3n±1) ratio of 4.4 for 12k Ga, 3.5 for 6h O and 4.0 for one 12k O (05_methods.md, script). Adding polar and antipolar Ga2 to one 12k Ga pattern keeping the l = 14 ratio between 0.8 and 1.25, gives at most 1.2 at l = 15 for Δz = 0.012 and 1.6 for Δz = 0.004, short of the observed factor of about three; this is one restricted coupling, not a fit. The paper’s statement is hedged (“unlikely”), but its stated reason, that the coordinates are free, does not support it, and the abstract’s “necessary” rests on it. So 6h/12k are not ruled out by the argument given, nor shown here to fit.

**Strongest reading.** On their own, 12k and 6h c displacements can give odd-l 3n contrast of 3.5 to 4.4; a fit together with Ga2 has not been shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 7; C-001
- **Would settle it:** A fit that includes 6h and 12k modes, with amplitudes bounded by the refined displacement parameters.
- **Summary:** Direct calculation: 12k and 6h c displacements alone can give odd-l 3n contrast of 3.5 to 4.4.

### C-05: 2d and 4f distortions necessary

**Claim (verbatim).** "distortions of the 2d and 4f sites are necessary." (Abstract)

**Assessment (internal evidence, literature, alternatives, standard practice).** Strongest reading: c displacements on 2d or 4f, combined with Ga2, can produce the odd-l h−k contrast. Necessity rests on the unexamined dismissal of 6h and 12k (C-04), and on considering only c displacements: in-plane modes, Mg/Zr substitution on other orbits, and Sr off-centring are not examined (P-4).

**Strongest reading.** 2d/4f can produce the pattern; that nothing else can is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: p. 7; C-001
- **Would settle it:** Show that no 6h/12k or in-plane model with admissible amplitudes fits the measured intensities.
- **Summary:** 2d/4f can produce the pattern; that nothing else can is not shown.

### C-06: 2d distortions consistent with data

**Claim (verbatim).** "we conclude that (1) structure factors computed from distortions of the 2d site are consistent with the data" (p. 7)

**Assessment (internal evidence, literature, alternatives, standard practice).** Table I gives |ΔF_AA|² = 0 for 2d at even l, h−k = 3n, and 12 at 3n±1. Fig. 2c shows halo intensity at 3n positions comparable to the others. So 2d antipolar distortions match the odd-l cut but predict the opposite contrast at even l unless another distortion fills it. The paper’s sentence is explicitly conditioned on the odd-l data (p. 7, “Because the data for odd l show…”), and its model always adds Ga2 (p. 9), whose polar states can fill the even-l zeros. What is needed is the caveat “at odd l”.

**Strongest reading.** Consistent at odd l only; antipolar 2d alone gives zero at even l, h−k = 3n.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I, Fig. 2c
- **Would settle it:** Fit odd- and even-l halo intensities together.
- **Summary:** Consistent at odd l, as the sentence’s context says; antipolar 2d alone gives zero at even l, h−k = 3n.

### C-07: Antipolar motifs dominate

**Claim (verbatim).** "(2) the antipolar-antipolar configurations are the dominant distortion motifs." (p. 7)

**Assessment (internal evidence, literature, alternatives, standard practice).** The inference uses only odd l. For 2d or 4f it is supported: antipolar changes are what favour 3n there. It does not extend to the cell as a whole: at even l, h−k = 3n both antipolar 2b (Table I) and antipolar 4f (Table A1) give exactly zero, while Fig. 2c shows intensity there. Within the Ga2 + 2d/4f model, Ga2 must change between polar and non-polar states. The narrower statement established is that the 2d/4f site pairs change mainly antipolarly.

**Strongest reading.** Holds for the 2d/4f contrast at odd l; even-l data require polar changes on Ga2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I, Table A1, Fig. 2c
- **Would settle it:** As for E-01.
- **Summary:** Holds for the 2d/4f contrast at odd l; even-l data require polar changes on Ga2.

### C-08: 4f antipolar contrast of four

**Check.** Recomputed from the four 4f positions for all four changes; the zeros and the ratio of four agree with Table A1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed numerically: antipolar changes give 16:4, polar changes vanish at 3n.

### C-09: Data do not fix inversion

**Check.** Follows from Table A1. Note that the polar-opposite row (++−−) also has zero net dipole, so zero dipole and antipolar pairs are not the same condition.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The two antipolar rows differ only by cos² against sin² of 2πlz.

### C-10: Weaker l = 14 intensity as evidence

**Claim (verbatim).** "The measured intensities at l = 14 are weaker than those at l = 15, further corroborating non-polar unit cells." (App. B)

**Assessment (internal evidence, literature, alternatives, standard practice).** Intensity at l = 14 and 15 differs through cos²/sin²(2πlz), interference between orbits and |Q| corrections, none of which is evaluated. Polar rows of Table A1 are nonzero at even l, so finite even-l intensity is if anything where polar changes appear.

**Strongest reading.** Two l values with different z-phase factors and corrections do not test cell polarity.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: App. B, Table A1
- **Would settle it:** A fit over many l with fixed state fractions, giving the polar fraction and its uncertainty.
- **Summary:** Two l values with different z-phase factors and corrections do not test cell polarity.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04, C-07
- Registry changes made in this phase: none
