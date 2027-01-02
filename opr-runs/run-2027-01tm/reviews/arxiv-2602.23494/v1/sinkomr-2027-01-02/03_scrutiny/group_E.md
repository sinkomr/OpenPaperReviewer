# Group E: MFM and its simulation

### E-01: response at boundaries

**Claim (verbatim).** "Magnetic force microscopy (MFM) measurements with out of plane field Hz confirm that the flexomagnetic response is localized to the boundaries between strain and unstrained regions, where strain gradients are maximized." (p. 5, Fig. 5)

**Internal evidence.** Periodic contrast with single lobes at the stripe edges, alternating in sign and growing with field, is clear (Fig. 5c-f, Fig. S8). It is measured at 20 K, not where the ferromagnetism is claimed (up to 318 K), and it is absent at 0 T although SQUID shows remanence over this range.

**Literature.** Susceptibility contrast growing with field is a known MFM mechanism, e.g. at antiferromagnetic domain walls [C-006]; MFM has known artefacts and is hard to quantify [C-017].

**Alternatives.** Topography and electrostatics: constant-height mode and a DC bias are used, but no non-magnetic tip or patterned non-magnetic reference is shown. Field-induced susceptibility difference (paramagnetic, not ferromagnetic) fits the linear growth and null at 0 T.

**Standard practice.** Imaging above TN at several temperatures, including above 318 K, and a reference sample (P-13).

**Strongest reading.** At 20 K, field-induced magnetic force contrast is localised near the stripe edges. That it is a flexomagnetic or ferromagnetic response is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b-f,i; C-014: Fig. S8; C-006
- **Would settle it:** MFM from 20 K to 350 K at several fields, and in zero field after saturation.
- **Summary:** Boundary contrast is shown at 20 K in field; flexomagnetic origin is not.

### E-02: alternating peaks and valleys

**Claim (verbatim).** "MFM signal ∆f (x) at high field (e.g. 7 Tesla) display alternating peaks and valleys at successive boundaries, where the magnitude of ∂εzz /∂x is largest and flips sign." (p. 6, Fig. 5f)

**Internal evidence.** Fig. 5f shows peaks near x = -10, 0, 10 um and valleys near -5 and 5 um, about +/-0.4 Hz at 7 T, coinciding with the shaded stripe edges; the images show the same over many periods.

**Literature.** None needed.

**Alternatives.** The strain stripes drawn behind the profile come from the topography of this area, not from diffraction on it.

**Standard practice.** One area of one film (P-10).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5c-f
- **Summary:** Clearly visible in the profiles and images.

### E-03: unlike steps and walls

**Claim (verbatim).** "This behavior differs from typical MFM responses observed at topographic step boundaries under external magnetic fields [36], where ∆f consists of antisymmetric up-down features localized at each step edge" (p. 6)

**Internal evidence.** The observed single lobes are indeed not antisymmetric pairs. A step in susceptibility would also give antisymmetric features, so the shape argues for a line-like excess or deficit at each edge.

**Literature.** The abstract of ref 36 concerns domain imaging in LuFe2O4 and does not mention step edges; full text was not available [C-009]. Ref 37 supports same-sign, field-dependent contrast at AFM domain walls [C-006].

**Alternatives.** Edge-localised residue or damage also gives line-like contrast, though alternation needs the two edge types to differ.

**Standard practice.** A topography-only reference (P-13).

**Strongest reading.** The profile shape is not that of a simple antisymmetric step response; artefacts of other kinds are not excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5f; C-009; C-006
- **Would settle it:** The same scan on a patterned non-magnetic film of equal step height.
- **Summary:** Shape argument is reasonable but no reference measurement is shown.

### E-04: linear field dependence

**Check.** The valley is close to linear. The peak is concave: about 0.06, 0.17, 0.30 and 0.46 Hz at 0, 1, 3 and 7 T, a slope near 0.1 Hz/T below 1 T and 0.04 Hz/T above. Fig. 5i's 7 T peak (0.46 Hz) also exceeds the value in Fig. 5f (about 0.39 Hz).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5f,i
- **Would settle it:** Fits with uncertainties and the extraction procedure for panel i.
- **Summary:** The valley is nearly linear; the peak is not.

### E-05: stripe interiors

**Check.** Mid-stripe values stay at about +0.13 and -0.04 Hz from 1 to 7 T, well below the boundary values. The zero of the frequency shift is a reference choice, as the paper says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5i
- **Summary:** Interior signals are small and flat above 1 T.

### E-06: broadening reproduced

**Check.** The experiment's lift is 300 nm, the simulation's 1 um, and the input magnetisation already has Gaussians of sigma = 0.5 um. The width of the output therefore follows from two chosen parameters; the text elsewhere says the mechanism is unclear.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods E p. 8, H p. 9
- **Would settle it:** A measured tip transfer function applied to a stated magnetisation width.
- **Summary:** Width is put in by hand, with a lift three times the real one.

### E-07: simulation validates origin

**Claim (verbatim).** "To further validate the flexomagnetic origin, we performed micromagnetic simulations of the MFM response" (p. 6, Fig. 5g, Eq. 12)

**Internal evidence.** Eq. 12 prescribes M_z with a positive Gaussian at one edge and a negative one at the other, i.e. the observed pattern. The output cannot test where that pattern comes from. The values are M0 = 2x10^6 A/m and extrema of 1 to 3x10^6 A/m. With a = 4.44 A and c = 7.44 A from the paper's XRD (2 Gd per cell, 1.58x10^28 m^-3), full Gd saturation is 7 mu_B x n = 1.02x10^6 A/m, so the input is 2 to 3 times the physical maximum. A uniform M0 has little effect on a force-gradient contrast, but the amplitude A alone equals full saturation. Only normalised output is shown, so no amplitude is compared.

**Literature.** [C-015] for 7 mu_B.

**Alternatives.** Any source of line-like alternating stray field gives the same profile.

**Standard practice.** A forward model from strain to moment, compared in Hz (P-5).

**Strongest reading.** An assumed alternating line moment would produce profiles like those seen.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Methods H, Eq. 12 p. 9; C-015
- **Would settle it:** A prediction of the MFM amplitude from an independently fixed coupling, compared in absolute units.
- **Summary:** The observed pattern is the simulation's input, at unphysical magnitude.

### E-08: spatial correlation

**Claim (verbatim).** "We spatially correlate the magnetic response with the regions of largest strain gradient, via magnetic force microscopy and nanobeam x-ray diffraction, respectively" (Abstract)

**Internal evidence.** The two maps are not shown to be of the same area or registered to each other; no temperature is stated for the diffraction, while MFM was at 20 K. The correlation is made through the common mask period and the MFM instrument's topography (Fig. 5a). Panel 5h's peaks sit 0.4 to 1.3 um from the MFM extrema (read from Fig. 5f,h).

**Literature.** None.

**Alternatives.** Any edge-related feature (residue, step, damage) correlates with the stripes equally well.

**Standard practice.** Co-registered maps using a marker (P-15); Cu markers were used only for drift.

**Strongest reading.** MFM extrema occur at the mask-defined stripe edges, where diffraction on the patterned film shows the strain to change.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3d,e, Fig. 5a,f,h, Methods D
- **Would settle it:** Both maps on one marked area, with an offset uncertainty.
- **Summary:** Correlation is by common period, not a co-registered measurement.

### E-09: flexomagnetism confirmed

**Claim (verbatim).** "to confirm the flexomagnetic response" (Abstract)

**Internal evidence.** The MFM pattern is odd from edge to edge, as a response odd in d eps_zz/dx would be. Against it: the paper's Eq. 4 and symmetry discussion say a linear chi_zz response to that gradient is forbidden in 6mm; contrast is absent at 0 T and does not saturate by 7 T, unlike a ferromagnet; only one gradient size is measured; nothing is reversed or scaled independently of the mask edges.

**Literature.** Normal-gradient terms in M_z are excluded by symmetry as the paper and its supplement (S5) state [C-014].

**Alternatives.** Shear-gradient susceptibility (allowed; see C-07), edge-localised defects or residue, lithography-induced differences between the two edges, measurement artefacts (E-01).

**Standard practice.** Dependence on gradient size and sign, controls, and a symmetry-allowed channel (P-5, P-7).

**Strongest reading.** A field-induced, edge-localised, alternating MFM contrast exists at 20 K; its flexomagnetic origin is a hypothesis.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Eq. 4 p. 6, pp. 6-7, Fig. 5b,f,i
- **Would settle it:** MFM on patterns with different doses (gradient size) and edge orientations relative to the crystal axes, with a processed control.
- **Summary:** Alternating contrast alone does not establish flexomagnetic coupling.

### E-10: linear odd contribution

**Claim (verbatim).** "these observations indicate that a linear, odd-in-strain-gradient magnetic contribution manifests primarily as a local modulation of the out-of-plane magnetization" (p. 6)

**Internal evidence.** Alternation suggests oddness with respect to edge type. Linearity in the gradient is untested: one gradient magnitude exists. Linearity in field is a different property, and holds only approximately (E-04). Page 7 then states that the correlation cannot be explained within linear paramagnetic susceptibility theory.

**Literature.** Paper's Eq. 4.

**Alternatives.** As for E-09.

**Standard practice.** At least two gradient magnitudes (P-5).

**Strongest reading.** The edge signal alternates between the two edge types.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5i, pp. 6-7
- **Would settle it:** Edge signal against dose at fixed geometry.
- **Summary:** Linearity in gradient was never varied or tested.

## Group E summary

- Verdicts: 2 Supported, 4 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-09
- Registry changes made in this phase: none
