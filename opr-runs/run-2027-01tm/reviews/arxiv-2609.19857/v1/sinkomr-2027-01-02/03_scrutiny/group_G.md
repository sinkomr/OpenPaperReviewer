# Group G: Tight-binding model and orbital magnetism

### G-01: ingredients of the TB model

**Claim (verbatim).** "We find that three ingredients are essential to explaining these phenomena, namely, (1) rhombohedral stacking, (2) breathing distortion, and (3) SOC." (Sec. III, Fig. 6a-d)

**Assessment (internal evidence, literature, alternatives, practice; P-5).** Stacking flattens, breathing removes the twofold rotation, and out-of-plane SOC removes the mirror. The argument is coherent within the model; TB parameters are not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a-d
- **Summary:** The symmetry argument and model output support it within the model.

### G-02: in-plane SOC approximation

**Claim (verbatim).** "If the spins of the electrons lie within the kagome plane, they do not couple to this field, and Kane-Mele SOC is inactive [29]." (Sec. III)

**Assessment (internal evidence, literature, alternatives, practice; P-5).** Yin et al. state that an S_z-conserving term cannot gap the Dirac point for in-plane magnetization, then report in-plane-angle-dependent shifts and conclude the physics "lies beyond the Kane-Mele scenario" [C-003]. Fang et al. find smaller, nonzero gaps for in-plane moments [C-005]. Established: the statement for the model term only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003; C-005
- **Would settle it:** Note that other SOC terms act for in-plane moments.
- **Summary:** True of the Kane–Mele term; the cited work says real Fe3Sn2 goes beyond it.

### G-03: calculated orbital moments

**Claim (verbatim).** "we find that the lower subband at K̄′ has large negative mz(k) exceeding −5µB concentrated along its rim, whereas the higher subband at K̄ has smaller negative mz(k) of −2µB along its rim." (Sec. III, Fig. 6e)

**Assessment (internal evidence, literature, alternatives, practice; P-12).** The colour map agrees by eye with the stated rim values. Parameters and formula are not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6e
- **Summary:** Fig. 6e shows these rim values.

### G-04: predicted shift from moments

**Claim (verbatim).** "we anticipate both subbands with negative mz(k) to shift to positive energies, but the shift should be faster and more detectable for the lower subband at K̄′." (Sec. III)

**Assessment (internal evidence, literature, alternatives, practice; P-10).** In Fig. 6e the K̄′ disk is negative on the rim but weakly positive (pink) inside, where the band is flattest and weighs most in the DOS. The peak shift is a DOS-weighted average, which is not computed. The paper calls the picture qualitative. Established: rim states would move up.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6e
- **Would settle it:** Compute the DOS of the TB or DFT bands with −m(k)·B at the measured fields, plus spin Zeeman.
- **Summary:** The K̄′ interior has moments of the opposite sign; no shifted DOS is computed.

### G-05: shift attributed to orbital moments

**Claim (verbatim).** "as well as a persistent diamagnetic shift associated with orbital magnetic moments" (Abstract)

**Assessment (internal evidence, literature, alternatives, practice; P-10).** The flat band is minority spin, so aligned spins alone raise it by about µB per tesla: 0.058 meV/T, 0.52 meV at 9 T. The paper does not mention this. Averaging both polarities, the slope is 0.197 ± 0.03 meV/T from the 1 and 9 T points (0.22 meV/T by a straight-line fit to 1, 3, 6 and 9 T), an effective 3.4 to 3.7 µB, leaving about 2.4 to 2.7 µB not explained by spin, if E_F is fixed. That supports an orbital-size contribution. Linking it to this model rests on G-04, and the body says "This may explain". A similar upward shift (0.17 meV/T) was reported for a frustrated-kagome flat band in Co3Sn2S2 [C-001], so the shift does not single out a rhombohedral surface band. Established: a shift larger than spin Zeeman, compatible with an orbital moment.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III ("This may explain"); Fig. 4i; C-001
- **Would settle it:** Quantitative shifted-DOS calculation including spin Zeeman; moment compared with the measured slope.
- **Summary:** Part of the shift is spin Zeeman; the orbital share is likely but not quantified.

### G-06: calculations said to reproduce all

**Claim (verbatim).** "all reproduced by our calculations." (Abstract)

**Assessment (internal evidence, literature, alternatives, practice; P-5, P-6).** Fig. 5 reproduces two peaks qualitatively for fixed spin orientations, and on rotating the moments from a to c the summed main peak moves from −6 to −3 meV (Fig. 5g,h), which covers a change below saturation. No calculation addresses the shift that continues above 1 T: Fig. 6e gives moments only, and the text says "This may explain" and "our picture of shifting peaks is only qualitative". Established: the s and s* structure and a rotation-induced change are qualitatively reproduced; the persistent shift is not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III ("only qualitative"); Figs. 5, 6
- **Would settle it:** A calculation as a function of B that produces the measured shift above 1 T.
- **Summary:** No calculation shown produces the persistent shift above saturation.

### G-07: quantum geometry ratio

**Claim (verbatim).** "In Fig. 6(f), we demonstrate that for our rhombohedral kagome TB model, the ratio Tr[g(k)]/|Ω(k)| also approaches unity within the interior of the surface flat band." (Sec. III, Fig. 6f)

**Assessment (internal evidence, literature, alternatives, practice; P-6).** Fig. 6f plots the inverse ratio, |Ω|/Tr[g], which equals one where the stated ratio does; the label and text should agree. This is a model property only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6f
- **Summary:** The plotted ratio is close to one in the interior.

### G-08: bulk orbital signatures

**Claim (verbatim).** "signatures of orbital magnetism is manifested as a slightly larger saturation value for M⊥ compared to M∥ [48], as well as an anisotropic anomalous Hall resistivity [36]." (Sec. III)

**Assessment (internal evidence, literature, alternatives, practice; P-1).** Prodan et al. report 2.17 µB/Fe along c against 2.09 along a [C-004], matching the sign. Attribution to orbital motion rests on the absent supplement and on [36], not opened.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** Supply the Supplemental Material.
- **Summary:** The supplement is absent; the anisotropy exists but its orbital origin is not shown.

## Group G summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Registry changes made in this phase: none
