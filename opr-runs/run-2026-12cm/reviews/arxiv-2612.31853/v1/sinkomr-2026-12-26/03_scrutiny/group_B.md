# Scrutiny, group B: Real-space maps at 3.5 nm

### B-01: CLS calculation as LDOS

**Claim (verbatim).** "The LDOS of the whole lattice is evaluated by summing the squared amplitudes of all CLS wavefunctions" (p. 6, Eqs. 2, 3)

**Internal evidence.** The lattice of Fig. 1 has 7 hexagons and 30 sites, and exactly 7 independent NN flat-band states. Eq. 3 with cj = 0, 1 gives 127 non-zero combinations of those 7. A LDOS is the sum of |φn|² over orthonormal eigenstates: here the projector V(VᵀV)⁻¹Vᵀ on the hexagon states. The review computed both (Methods, Topic 3). Exact weights: inner sites 1.29, outer 0.82 (mean 1), ratio 1.57. The paper recipe gives 1.06 and 0.97 (ratio 1.09) with each combination normalized, and equal weight on all sites with one common constant.

**Literature.** Bergman et al. build the flat band from plaquette states and count the independent ones [C-001]; they do not state that intensities of all combinations give an LDOS. Summing over an overcomplete, non-orthogonal set is basis-dependent.

**Alternatives.** The recipe might be a visual guide only, and Figs. 2a and 4c look like its output; the paper calls it the LDOS and compares maps and a vacancy difference with it. Neither normalization reading gives the projector result.

**Standard practice.** P-17 not met. Tersoff-Hamann, cited as [29], was not opened; the orthonormality requirement is textbook quantum mechanics.

**Strongest reading.** The recipe gives an illustrative pattern with intensity on sites and nodes between them; it is not the LDOS of the model.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 2-3; paper: Fig. 2a; C-001
- **Would settle it:** Recompute Figs. 2a and 4b,c from the flat-band projector of the finite lattice.
- **Summary:** The combinations are non-orthogonal and overcomplete, so their summed intensities are not the flat-band LDOS; an exact calculation on the same 30-site lattice differs.

### B-02: calculated site pattern

**Claim (verbatim).** "At each lattice site, the distribution of LDOS is elongated toward the adjacent hexagonal plaquettes. This elongation is less pronounced at boundary sites, which are involved in a restricted set of CLSs." (p. 6, Fig. 2a)

**Internal evidence.** Alternating signs put a node or deep minimum between neighbouring sites of a hexagon, so intensity extends away from bonds. Fig. 2a shows drop-shaped spots, clipped by the colour scale. σ is not stated.

**Literature.** No outside source needed.

**Alternatives.** The uniform-phase map (Fig. 2b) is not a physical competitor state; it only shows that signs matter in the construction.

**Standard practice.** σ should be given (P-2).

**Strongest reading.** Calculated site spots are anisotropic.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Summary:** Follows from the sign structure of the states: nodes between like-hexagon neighbours push weight toward plaquettes; the same holds for the exact flat-band states.

### B-03: elongated spots only at -90 mV

**Claim (verbatim).** "the elongated bright spots at the lattice sites emerge only in the g N (𝒓, 𝑉𝐵 ) map at -90 mV" (p. 6, Fig. 2c,d)

**Internal evidence.** Fig. 2c shows large oval spots; 2d small spots on a connected network. The colour scale ends at 1.3 while the line profile reaches 1.87 at -90 mV, so the white areas are clipped and their outline depends on the chosen limit. No ellipticity or orientation is measured, and only two energies are shown.

**Literature.** None needed.

**Alternatives.** Contrast and clipping differences between energies could change apparent shapes; tip asymmetry would act at both energies and is less likely to explain the difference.

**Standard practice.** P-7, P-8.

**Strongest reading.** At -90 mV the lattice-site maxima are stronger than at -250 mV and look elongated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,d,e
- **Would settle it:** Unclipped maps with fitted ellipticity and axis at each site, compared across energies.
- **Summary:** Spots are larger and more elongated at -90 mV, but the 0.7-1.3 colour scale clips peaks of about 1.85, so the shape seen is a contour, with no shape measurement.

### B-04: lattice-bond contrast at -90 mV

**Claim (verbatim).** "g N (𝒓, −90 mV) exhibits higher intensity at the lattice sites and lower intensity at the bonding sites when compared with g N (𝒓, −250 mV)" (p. 6, Fig. 2e)

**Internal evidence.** Profiles: lattice 1.87 and 1.81, bond 0.95 at -90 mV; 1.28 and 1.26, bond 1.00 at -250 mV. Csite from these is 32 % and 12 %, consistent with Fig. 2f (32 % maximum; about 16 % average off resonance, six-site average).

**Literature.** None needed.

**Alternatives.** A constant-height or setpoint artefact would affect both energies; the contrast change with bias is in Fig. 2f at 15 bias values.

**Standard practice.** P-13: site average with standard errors.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2e,f
- **Summary:** Line profiles give 1.85/0.95 at -90 mV against 1.27/1.00 at -250 mV.

### B-05: Csite rises toward flat band

**Claim (verbatim).** "The Csite (𝑉𝐵 ) increases as the bias voltage approaches the flat-band energy." (p. 7, Fig. 2f)

**Internal evidence.** Flat at 16-18 % below -0.2 V, rising to 32 ± 1 % at -0.075 V, falling to 16 % at 0 V. The maximum is 15 mV above the marked -0.09 V, within the 25 mV sampling.

**Literature.** None needed.

**Alternatives.** Normalization by Cu cancels only position-independent factors, but Csite is a ratio at one bias, so it is insensitive to them.

**Standard practice.** Error bars are standard errors over sites (P-13).

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2f
- **Summary:** Fig. 2f shows a rise from about 16 % to 32 %, peaking within one 25 mV step of the marked energy.

### B-06: line-profile positions

**Claim (verbatim).** "Line profiles of g N (𝒓, 𝑉𝐵 ) at VB = -90 mV (black) and VB = -250 mV (orange), extracted along the lines of corresponding colors at (c) and (d)" (Fig. 2 caption, p. 5)

**Internal evidence.** On the embedded image the 3 nm bar is 66 px and the black line 65 px, so the line is 2.9 ± 0.2 nm. Fig. 2e spans -2.6 to +2.6 nm, a factor 1.8 longer. Site peaks are 3.8 nm apart at -90 mV and 3.2 nm at -250 mV; the NN distance for a 3.5 nm lattice is 1.75 nm. The scale bar agrees with the 3.5 nm lattice constant, so the axis is the likely error.

**Literature.** None needed.

**Alternatives.** A profile longer than the drawn line would contradict the caption; either the axis or the drawn line is wrong.

**Standard practice.** P-11 not met.

**Strongest reading.** The profiles compare a site-bond-site cut; their distance scale is wrong or unexplained.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c,d,e
- **Would settle it:** Corrected distance axis, with both profiles taken at identical positions.
- **Summary:** The distance axis of Fig. 2e spans 5.2 nm while the drawn lines measure about 2.9 nm against the scale bar.

### B-07: maps unveil CLSs

**Claim (verbatim).** "Site-resolved spatial distribution in conductance maps unveil compact localized states formed by destructive interference at the flat-band energies." (Abstract)

**Internal evidence.** At 3.5 nm (Figs. 2c,f, 3h,k) and 4.4 nm (3i,l) the flat-band maps peak on sites and dip on bonds. At 3.1 nm the contrast is a few percent (C-07). The comparison with theory is by eye, against a calculation that is not the model LDOS (B-01).

**Literature.** A finite flake has seven degenerate flat states [C-001]; an STS map at that energy sums their intensities, plus neighbours within a linewidth of about 90 mV, comparable to t.

**Alternatives.** A nearly-free-electron or muffin-tin calculation of the same CO array also predicts site maxima; that describes the same states and does not test compactness. Dispersive states at the flat-band energy (the flat band touches one at Γ) contribute within the broadening.

**Standard practice.** P-15: no calculated map at the dispersive energy; P-6 partly met. Demonstrating compactness would need a measurement or fit sensitive to spatial extent.

**Strongest reading.** Flat-band-energy maps have the sublattice intensity pattern expected of a kagome flat band realized by these CO arrays.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-001
- **Would settle it:** Measured maps fitted against finite-lattice LDOS maps (with broadening, NNN, overlap) with and without the flat-band states.
- **Summary:** Maps show site-peaked, bond-suppressed intensity consistent with flat-band states; they sum all degenerate states and do not resolve any single compact state or its phase.

### B-08: first-principles TB reproduces

**Claim (verbatim).** "surface atom-resolved tight-binding model, based on parameterizations derived from first principles, also reproduce these spatial features" (p. 7, Fig. S3)

**Internal evidence.** No description of the model or parameters in the main text; refs [37-41] are listed but not cited.

**Literature.** None.

**Alternatives.** Cannot be assessed.

**Standard practice.** P-2.

**Strongest reading.** None from the supplied material.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3 (not supplied)
- **Would settle it:** Supply Fig. S3 and the computational settings.
- **Summary:** The calculation is only in Fig. S3, and no settings or parameters are given.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
