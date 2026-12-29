# Phase 3: Group D, Diffraction: strain and inversion symmetry

### D-01: superlattice peaks displaced

**Claim (verbatim).** "Relative to the expected (0k1) peak positions (dashed lines), the k = 1 (blue) and k = 2 (magenta) peaks shift in equal-and-opposite directions." (Results, p. 5; Fig. 3b)

**Internal evidence.** Fig. 3b shows opposite displacements, clear for I and small for III. The homography residual is 1.26 px; the shifts are not quoted in pixels or reciprocal units and have no error bars. Fig. S7e gives spread-based errors on the derived angle.

**Literature.** Not applicable.

**Alternatives.** Projector distortion is handled by referencing to host peaks.

**Standard practice.** Quote the shifts with uncertainties (P-3).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3b, S7e
- **Summary:** The displacement is plainly visible for Spot I, smaller for III.

### D-02: shifts show shear strain

**Claim (verbatim).** "the observed shifts are most consistent with a shear distortion of the intercalant supercell that locally drives the stacking toward the ABC registry, characterized on average by εyz." (Results, p. 5–6; Figs. 3b, S7)

**Internal evidence.** An affine distortion u maps a reflection G to G − (∇u)ᵀG. For εyz (u_y = γz) the change in l is −γk: k = 1 and k = 2 move the same way, k = 2 twice as far. Fig. 3b shows equal and opposite displacements, referenced to the expected positions. Fig. S7c draws the (011) and (021) planes tilting in opposite senses, which no uniform strain does. θ in SI 3.4 is formed from differences between neighbouring k columns, which hides this.

**Literature.** Refs. 20 and 21 [C-002, C-003] report coexisting stackings; ref. 20 gives the ABC phase a six-host-layer period.

**Alternatives.** Stacking faults. For intercalants on A, B and C sites at the layer heights, the 0k1 profiles of k = 1 and k = 2 are exact mirror images about l = 1, whatever the sequence, so any net shift is equal and opposite; a shift arises when one three-layer sense predominates (ideal ABC: l = 1 ∓ 1/3). A reviewer's kinematic calculation (60 gaps, 150 random sequences, site stepping ±1, three-layer = repeated step; peak maximum) gives ±0.048, ±0.108 and ±0.18 in l at three-layer fractions 0.19, 0.36 and 0.57 with one sense favoured, and nearly zero with both equal. The measured θ corresponds to about 0.09, 0.07 and 0.03 (I, II, III), taking θ = 15° as 1/3. A uniform shear γ = 0.05 gives −0.05 and −0.10.

**Possible reply.** 'Shear' may mean the average registry shift of a faulted stack (p. 5: 'continuous but incomplete transformation'). But the text assigns a strain εyz, a 'strained intermediate state' and strain gradients (SI 3.4), which faults without distortion do not provide.

**Standard practice.** Separate stacking disorder from strain before assigning strain (P-17).

**Strongest reading.** The intercalant reflections are displaced toward the three-layer positions, by different amounts in different spots. Mixed stacking with a predominant sense produces this; a shear strain of the sublattice is not shown.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3b, Fig. S7c, SI 3.4
- **Would settle it:** Fit the 0kl streak profiles with a stacking-fault model; check whether shifts scale with k (strain) or follow k mod 3 (faults).
- **Summary:** A homogeneous shear moves k = 2 the same way as k = 1 and twice as far; the data move them oppositely.

### D-03: accommodation by shear strains

**Claim (verbatim).** "The lateral stacking domains are accommodated by shear strains of the intercalant sublattices." (Introduction, p. 2)

**Internal evidence.** No real-space strain map, no displacement field across a domain boundary and no other strain measurement is given. 4D-STEM data that could map it were analysed for stacking only. The stated domains are stacked vertically (p. 4), not lateral.

**Literature.** None found in the cited works opened.

**Alternatives.** Stacking disorder alone explains the shifts (D-02).

**Standard practice.** Strain mapping from the 4D-STEM datasets.

**Strongest reading.** Not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: Fig. 3b, SI 3.4
- **Would settle it:** Atomic-column or EWPC strain maps across AB/ABC interfaces.
- **Summary:** The only evidence for shear strain is the peak shift, which does not show it.

### D-04: strain gradients in hotspots promote polar displacements

**Claim (verbatim).** "The spatial variation of these strain fields produces large strain gradients concentrated in the high-MOKE-response regions, which in turn promote c-axis polar displacements of the spin-bearing vanadium atoms in these areas." (Introduction, p. 2; SI 3.4)

**Internal evidence.** θ is one average per lamella. SI 3.4 infers gradients from differences between Spots I, II and III, tens of micrometres apart. Taking Δθ ≈ 2.8° = 0.049 rad over the I–III separation of about 74 µm (Fig. 1b) gives about 7×10² m⁻¹, a lower bound on an average that says nothing about local gradients and is not 'concentrated' anywhere. The same paper says high-response regions have reduced strain (p. 6), and III has the smallest θ.

**Literature.** No cited source measures it.

**Alternatives.** The Friedel asymmetry may come from stacking faults or tilt (D-07).

**Standard practice.** A spatial strain map and a test that asymmetry follows gradient.

**Strongest reading.** Average θ differs between lamellae; gradients within high-response regions and their effect are not measured.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: SI 3.4, Fig. S7e, Fig. 1b
- **Would settle it:** Nanoscale maps of strain and V displacement over the same field.
- **Summary:** No gradient is measured inside any region, and no causal step to polar displacement is tested.

### D-05: ideal structure shows no asymmetry

**Check.** Fig. S9b shows no difference signal at the three thicknesses for ideal P6322. It does not include mis-tilt or stacking faults (see D-06). The text's 'any experimentally relevant thickness' rests on three values.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S9b
- **Summary:** The simulation shown gives none at 25, 50 and 75 nm.

### D-06: asymmetry indicates local inversion breaking

**Claim (verbatim).** "The experimentally observed asymmetry therefore indicates local inversion-symmetry-breaking distortions of the vanadium coordination environment" (Results, p. 6; Figs. 3c, S8)

**Internal evidence.** SI 3.5 names mis-tilt as one of three sources but gives no tilt value or test. Fig. S8 shows strong asymmetry in the host-dominated 00l row in all three spots, a smooth left-to-right sign change in II, which the SI's own description assigns to tilt, and tilt-like split disks near the centre in I and III. The simulations compare the ideal crystal with two displaced-V models only; the AB/ABC faults that the paper images are not simulated, although a faulted stack need not have the symmetry that cancels the difference image.

**Literature.** Deb et al. [C-007] use Friedel contrast for polarity and note that specimen mis-tilt also produces asymmetric contrast in few-layer samples.

**Alternatives.** Specimen mis-tilt; stacking faults and AB/ABC interfaces; different lamella thickness.

**Standard practice.** Tilt series or tilt-matched patterns, a fault-containing simulation, and a control region (P-5, P-18).

**Strongest reading.** The patterns are not those of an untilted, unfaulted ideal crystal, and the alternating 02l contrast in III is a candidate sign of local inversion breaking.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI 3.5, Fig. S8; C-007
- **Would settle it:** Simulations with the measured stacking sequence and fitted tilt and thickness for each lamella.
- **Summary:** Friedel asymmetry is observed, but mis-tilt and the observed stacking faults are not excluded as causes.

### D-07: V displacements as the source

**Claim (verbatim).** "most likely small c-axis displacements of the vanadium intercalants within their sulfur octahedra that render each site locally polar" (Results, p. 6; SI 3.5)

**Internal evidence.** The displacement (0.25 Å in the polar model) is imposed, not fitted; simulated and measured contrast are compared by eye; the SI says neither model captures the data. HAADF images that could bound V displacements are not analysed for it. The claim is hedged ('most likely').

**Literature.** No direct support found.

**Alternatives.** As D-06.

**Standard practice.** Quantitative refinement or column-position measurement.

**Strongest reading.** V c-axis displacement is one hypothesis compatible with part of the contrast.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI 3.5, Fig. S9
- **Would settle it:** Picometre-precision column positions of V relative to S from HAADF or iDPC.
- **Summary:** Two constructed models each reproduce part of the pattern; no fit and no direct displacement measurement.

### D-08: P3_1 2 chiral model

**Claim (verbatim).** "lowering the symmetry to chiral P31 2." (SI 3.5, Fig. S9e)

**Internal evidence.** Fig. S9e doubles c, giving NbS2 layers spaced c′/4. A 3₁ axis along c requires a translation c′/3, which does not take those layers onto layers. The cell as drawn therefore cannot have space group P3₁2; the label, or the structure actually simulated, is wrong.

**Literature.** Crystallographic definition of a screw axis.

**Alternatives.** A mislabelled space group with a correct atom list.

**Standard practice.** Publish the structure file.

**Strongest reading.** A doubled cell with alternating V displacements was simulated; its symmetry is lower than stated or different.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S9e
- **Would settle it:** The CIF used for Fig. S9e.
- **Summary:** The doubled cell has host layers every c′/4, which a c′/3 screw translation cannot map onto each other.

### D-09: hotspot distortion is stronger

**Claim (verbatim).** "indicating stronger local distortion of the vanadium sites in the hotspot." (Results, p. 6; Fig. 3d)

**Internal evidence.** Fig. 3d shows a larger alternating 02l modulation for III than I. The normalization of the difference is not given, lamella thicknesses and tilts are not reported, and dynamical contrast depends on both; Fig. S9 shows it changing with thickness. One pattern per spot.

**Literature.** As D-06.

**Alternatives.** Thickness or tilt differences; different fault content.

**Standard practice.** Matched or fitted thickness and tilt, repeats (P-18, P-13).

**Strongest reading.** The measured Friedel asymmetry in the 02l row is larger in the III pattern than in the I pattern.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, S8
- **Would settle it:** Repeat on several areas with thickness from EELS and fitted tilt.
- **Summary:** The 02l contrast is larger in III than I; thickness and tilt are not matched.

### D-10: AB-rich regions have less disorder and strain and more distortion

**Claim (verbatim).** "These regions are characterized by reduced stacking disorder and strain, together with an enhanced geometric distortion of the vanadium sublattice." (Results, p. 6)

**Internal evidence.** III has the highest two-layer fraction, the smallest θ and the largest 02l contrast. θ measures peak displacement, which follows stacking content (D-02), so 'strain' is not independent of 'stacking disorder'. Distortion rests on D-06.

**Literature.** As C-06 and D-02.

**Alternatives.** As D-02 and D-06.

**Standard practice.** Independent strain and distortion measurements.

**Strongest reading.** The stronger-signal lamella III has more two-layer stacking, smaller superlattice peak shifts and larger Friedel contrast than I.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2f, S5d, S7e, 3d
- **Would settle it:** As D-02 and D-06.
- **Summary:** Higher two-layer content and smaller peak shifts are shown; strain and distortion are not.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04, D-06, D-07
- Registry changes made in this phase: none
