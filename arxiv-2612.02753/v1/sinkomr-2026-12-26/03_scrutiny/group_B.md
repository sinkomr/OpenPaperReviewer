# Phase 3: group B, size and voxel effects

### B-01: Bulk displacement independent of size

**Check.** Fig. 4d and e share a ±0.2 Å scale and look alike. This is what surface-stress elasticity predicts (displacement independent of size at fixed shape). Only a visual comparison of two sizes of one metal is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d,e
- **Summary:** The 25 and 170 nm maps look alike on one colour scale.

### B-02: Free-particle displacement depends only on shape

**Claim (verbatim).** "for a free standing particle, the 3D displacement field only depends on the NC shape, i.e. the distribution of the surface area between its different families of facets." (p.7, Supplementary Fig. 1)

**Internal evidence.** Fig. 4 varies size at fixed Au potential. Fig. 7b,c show that changing the Pt potential changes the field at fixed shape.

**Literature.** Continuum surface-stress elasticity gives displacement of order Δf/E (surface-stress differences over modulus), independent of size but not of material (recollection, not used for the verdict).

**Alternatives.** Edge and corner terms that do not scale could matter at few-nm sizes; not tested.

**Standard practice.** State the conditions of the scaling statement (checklist P-11).

**Strongest reading.** At fixed material and potential, well above atomic size, the field depends mainly on shape.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Fig. 7b,c
- **Would settle it:** Displacement fields at two or more sizes on normalised coordinates, with a difference map.
- **Summary:** It can hold only for fixed material and potential; the paper itself shows strong potential dependence.

### B-03: Bulk strain scaling with size

**Claim (verbatim).** "The strain being the derivative of the displacement, the bulk strain scales with the size of the NC." (p.7)

**Internal evidence.** If u(r) = U(r/L) with U independent of L, then ε = ∂u/∂x = (1/L) U'(r/L). Fig. 5's colour ranges fall from 2.7e-3 to 3.92e-4 as L rises from 31.8 to 159 nm.

**Literature.** The earlier paper's estimate <ε> = 4σ/(dE) is inverse in the diameter d [C-002].

**Alternatives.** "Scales with" may be meant as "scales inversely with".

**Standard practice.** Write the scaling law (checklist P-11).

**Strongest reading.** Strain scales inversely with size at fixed shape.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.7; Fig. 5 colour bars
- **Would settle it:** Corrected wording.
- **Summary:** With displacement independent of size, strain scales as 1/size, not with size.

### B-04: Surface strain scaling and the factor five

**Claim (verbatim).** "The strain extrema for the 160 nm NC are five times lower than in the 32 nm NC, this number corresponds to both the ratio between their size and voxel size." (p.7, Fig. 5b,d)

**Internal evidence.** Colour bars: 2.7e-3 / 3.92e-4 = 6.9; imposed strain 0.51/0.1 = 5.1; size 159/31.8 = 5.0; voxel 3.05/0.61 = 5.0. Extrema are not tabulated, so the colour ranges are the only values shown.

**Literature.** Not needed.

**Alternatives.** The colour ranges may not be the data extrema.

**Standard practice.** Quote the extrema (checklist P-6).

**Strongest reading.** Surface strain amplitudes fall roughly inversely with size in these runs, where size, voxel and imposed strain change together.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b,d
- **Would settle it:** Extrema of the three runs, and one run changing size alone.
- **Summary:** The colour ranges differ by 6.9, and the imposed strain also differs by 5.1 between the two runs.

### B-05: Voxel to size ratio held constant

**Claim (verbatim).** "This is also true to some extent for the surface strain as shown in Figures 5b-d, where the ratio between the voxel size and the NC size is kept constant and similar to the experimental one" (p.7, Fig. 5)

**Internal evidence.** 31.8/0.61 = 52; 79.5/1.22 = 65; 159/3.05 = 52; experiment 650/8.23 = 79.

**Literature.** Not needed.

**Alternatives.** Rounding cannot account for 52 versus 65.

**Standard practice.** Hold the ratio fixed or state it (checklist P-6).

**Strongest reading.** The first and third runs share a ratio, about two thirds of the experimental one.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5 caption
- **Would settle it:** Supplementary Table 1, or reruns at size/voxel = 79.
- **Summary:** Size/voxel is 52, 65 and 52 for the three runs and 79 for the experiment.

### B-06: Topmost-layer strain independent of size

**Claim (verbatim).** "However, the large strain on the topmost surface layers (typically on the order of few 10−2 ) is mostly independent of the NC size, implying that this is likely affected by the choice of the voxel size." (p.7)

**Internal evidence.** Figs. 5b-d show voxel-averaged values only; the atomic-layer values are not plotted against size.

**Literature.** Not needed.

**Alternatives.** A local bond relaxation independent of size is the ordinary expectation.

**Standard practice.** Plot the layer-resolved strain against size (checklist P-4).

**Strongest reading.** Cannot be judged from the main text.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.7
- **Would settle it:** Supplementary Figs. 7-8.
- **Summary:** No main figure shows atomic-layer strain at several sizes.

### B-07: Voxel size changes retrieved surface strain

**Check.** Fig. 6e reads about -3.7e-3 and -0.8e-3 (±0.3e-3), consistent with the text. The magnitude falls by about a factor of four.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6e
- **Summary:** Fig. 6e shows the drop, within reading precision.

### B-08: Bulk strain less sensitive to voxel

**Claim (verbatim).** "As the strain variations are smoother and more gradual away from the free surfaces, the bulk strain is significantly less sensitive to the voxel size." (p.9, Supplementary Fig. 11)

**Internal evidence.** No main figure compares bulk strain at several voxel sizes.

**Literature.** Not needed.

**Alternatives.** Expected for smooth fields.

**Standard practice.** Show it (checklist P-4).

**Strongest reading.** Plausible, not shown in the material read.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.9
- **Would settle it:** Supplementary Fig. 11.
- **Summary:** The only evidence cited is a supplementary figure.

### B-09: Scaling of the best interfacial strain

**Claim (verbatim).** "As shown in Fig. 5 and Supplementary Figure 2, the magnitude of the interfacial strain that yields the best agreement with the experimental data roughly scales with the size of the NC." (p.7, Fig. 5)

**Internal evidence.** -0.51 %, -0.26 %, -0.1 % at 31.8, 79.5, 159 nm; products strain × size are 16.2, 20.7, 15.9 %·nm, so strain ∝ 1/size to about ±15 %. The p.7 sentence says the magnitude "scales with the size".

**Literature.** Not needed.

**Alternatives.** Wording slip for "inversely".

**Standard practice.** State ε_int ∝ 1/L and its scatter (checklist P-5, P-11).

**Strongest reading.** The imposed strain needed for a visual match falls roughly as 1/size.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5 caption
- **Would settle it:** Corrected wording and the fit criterion.
- **Summary:** The listed values fall as size rises: the scaling is inverse.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-02, B-07, B-09
- Registry changes made in this phase: none
