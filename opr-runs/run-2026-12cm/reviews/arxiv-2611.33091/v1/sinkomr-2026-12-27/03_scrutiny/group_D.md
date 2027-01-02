# Group D: Contacts, forces and stress

### D-01: contacts are determined

**Claim (verbatim).** "to measure droplet coordinates and interdroplet contacts and forces by the use of a solvatochromic dye, nile red." (Sec. IV); this block judges the contacts.

**Internal evidence.** Figs. 4 and 5 show a bright signal between neighbouring droplets. Detection places a sphere at each weighted midpoint, applies Otsu thresholds and dilates four times (Sec. II D). No check separates touching from merely close droplets: droplet rims are themselves bright (Fig. 5) (P-5).

**Literature.** The earlier paper states its contact volume "is larger than the true contact area" [C-001]. Brujić et al. note that highlighted voxels occur when two interfaces are closer than the resolution, and that real deformation zones are resolved only above a minimum pressure [C-003].

**Alternatives.** Two rims within the point-spread function; dye-rich polymer or surfactant in a narrow gap.

**Standard practice.** A null: droplets brought close without load, or contact statistics against coordinate-only neighbours (P-3).

**Strongest reading.** Pairs closer than about the optical resolution (hundreds of nm) are identified; these include the touching pairs.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II D, Fig. 5; C-001; C-003
- **Would settle it:** contact-channel signal against measured separation, including a non-adhesive (no polymer) control.
- **Summary:** proximity is detected; physical contact is not established

### D-02: compressive forces are quantified

**Claim (verbatim).** "By mapping our system carefully to computer simulation, we quantify interdroplet forces and packing geometries in depletion gels" (Abstract); this block judges the forces.

**Internal evidence.** Forces come from Eq. 9, F = (γ/R̃)A, with A ∝ v_c^(2/3), "presumed" to hold. No calibration, force balance or comparison with geometric overlap is shown, and no experimental force is plotted: Fig. 6c,d show volumes normalised by their means.

**Size check (derivation).** In a resting gel a compressive contact force is balanced by the depletion attraction (a droplet's buoyant weight is about 10⁻¹⁵ N or less). For the paper's Morse mapping F_max = αε/2 = 0.5 pN (ε = 17.6 k_BT) to 1.1 pN (39). γ/R̃ = 9.2×10⁻³ N/m / 1.35×10⁻⁶ m = 6.8×10³ Pa. So A = F/(γ/R̃) = 0.8–1.7×10⁻¹⁶ m², a facet radius of 5–7 nm, far below confocal resolution (about 200 nm) and below STED (tens of nm). A resolved patch of radius 0.1 µm would mean 200 pN, 200–400 times the maximum attraction. Entropic and many-body loading in a network does not close a gap of this size. Other force laws do not either: the facet that depletion adhesion alone would form (Young–Dupré, adhesion energy from the paper's q and ideal-polymer pressure) has a radius of about 3–5 nm. The paper's own stress scale agrees: 500 k_BT d⁻³ in a box of side 1.5d with about ten contacts corresponds to forces below 1 pN.

**Literature.** Brujić et al. resolve contacts only for pressures above 0.1σ/r, about 700 Pa here, reached by centrifugation [C-003]; the paper's repulsive stresses, about 500 k_BT d⁻³, are 0.1 Pa. Jorjadze et al., source of γ, used droplets compressed at kPa pressures [C-002]. The earlier paper on this system reports only relative forces and says the true contacts are smaller than imaged [C-001].

**Alternatives.** v_c measures optical overlap of dye-rich rims within a processing mask. This also explains the sharp fall of Fig. 6c,d above about 1.4–1.6 times the mean for all samples: the mask bounds the volume (C-001 describes counting pixels within a spherical "blob"). A facet smaller than the resolution could in principle still be sensed through its intensity, but Sec. II D counts thresholded pixels, and no calibration of either is shown. The paper does not test this (P-5, P-11).

**Standard practice.** Calibrate signal against force, or show that the facets exceed the resolution (P-3, P-12). The exponent 2/3 also assumes a three-dimensional contact region; an unresolved flat facet gives v ∝ A.

**Strongest reply.** The abstract says forces are quantified by mapping to simulation, and the absolute experimental stresses (Figs. 9a, 13a) lie in the simulated range (Figs. 9b, 13b). The mapping (Sec. II E) uses only polymer concentration and the gel point; no contact measurement enters it, so it gives model forces, not measured ones. The paper does not say how voxel counts were put on an absolute scale (Fig. 6c,d are divided by means). Eq. 9 with any resolvable area gives stresses about a hundred times those plotted, so the scale was set some other way, and if it was set from simulation the agreement is not a test. The earlier paper used simulation to "verify and calibrate" relative data [C-001].

**Strongest reading.** A contact-channel volume per neighbouring pair is measured. Its relation to force is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Blocked by:** D-01
- **Confidence:** High
- **Basis:** paper: Sec. II D, II G, Fig. 6c,d; C-001; C-002; C-003
- **Would settle it:** v_c against a known load (centrifuged emulsion at controlled pressure) down to the gel's force scale.
- **Summary:** facets for pN forces are far below resolution; no calibration

### D-03: STED is the method used

**Claim (verbatim).** "Our method uses STED nanoscopy of an emulsion system" (Sec. IV)

**Internal evidence.** Sec. III A calls the Fig. 3 images "STED confocal". The methods and appendix describe a Leica SP8 confocal with a white-light laser; no depletion laser, resolution or STED settings appear. The abstract does not mention STED.

**Literature.** The earlier paper describes confocal imaging only [C-001].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II, III A, IV, App. A
- **Would settle it:** STED settings and measured resolution, per figure.
- **Summary:** STED named but never described

### D-04: improved local stress, directly comparable

**Claim (verbatim).** "we implement an improved measure of local stress in our experiments, which can be directly compared with the corresponding quantity in simulations" (Abstract)

**Internal evidence.** Eq. 11 is a box-averaged force-moment sum with the same 1.5d box and trace as in simulation; the earlier work used a per-particle unnormalised sum [C-001], so the definition is an improvement. Comparison is limited: Fig. 8 normalises by the mean, while Fig. 9a,b and Fig. 13 give absolute experimental values in k_BT d⁻³ without saying how the scale was set. Eq. 9 applied to resolvable areas gives values about two orders of magnitude larger (D-02), so a rescaling seems to have been applied, and is not described (P-14).

**Strongest reading.** The same tensor definition can be applied to both; only relative distributions are comparable.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Blocked by:** D-02
- **Confidence:** High
- **Basis:** paper: Eqs. 9–11, Figs. 8, 9, 13; C-001
- **Would settle it:** the conversion from voxel counts to k_BT d⁻³, step by step.
- **Summary:** consistent definition, unexplained absolute scale

### D-05: exponential stress distributions widening with c_p

**Check.** Fig. 7a shows roughly exponential two-sided tails in simulation, widest at 11.7 (5.3 and 6.7 are close), as reported for strands in [C-006]. Its axis reads σ_rep, but the negative values and the text show it is σ_full.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** shown in Fig. 7a; axis label is wrong

### D-06: repulsive-stress distributions very similar

**Claim (verbatim).** "the repulsive stress σrep distributions obtained from experiments and simulations are very similar when the same stress calculation method is applied" (Sec. III C)

**Internal evidence.** Fig. 8: curves of σ_rep/<σ_rep> overlap to within scatter below about 2; above that the simulation tail extends further (at 11: 3.7 against 3.1). The labels 5, 6, 11 differ from 5.3, 6.7, 11.7. Dividing by the mean removes the absolute scale, the quantity that would test the force calibration. Sample numbers are not given (P-10, P-14). Figs. 9a,b and 13 do show experiment and simulation on absolute axes over a similar range, but the paper does not say how the experimental scale was set (D-02, D-04), so this is not an independent test.

**Alternatives.** A box sum over several contacts tends to a broad single-peaked distribution whatever each term measures, especially when both use near neighbours, so agreement in shape does not show that v_c measures force.

**Strongest reading.** Normalised distributions agree in shape up to about twice the mean.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8
- **Would settle it:** absolute comparison, and a null with all contact volumes set equal (does agreement survive?).
- **Summary:** shapes agree after normalisation only

### D-07: excellent agreement in repulsive forces

**Claim (verbatim).** "excellent agreement in both the structural properties and the measured repulsive forces" (Sec. IV); force part.

**Internal evidence.** No force distribution from experiment is compared with one from simulation; Fig. 8 compares normalised box stresses (D-06).

**Strongest reading.** Normalised local repulsive stress agrees in shape.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Blocked by:** D-02
- **Confidence:** High
- **Basis:** paper: Figs. 6, 8
- **Would settle it:** contact-force distributions in physical units, both.
- **Summary:** forces themselves are never compared

### D-08: peaks broaden with polymer concentration

**Claim (verbatim).** "The peaks broaden with increasing polymer concentration, possibly because the contacts become larger" (Sec. III C)

**Internal evidence.** In Fig. 8 the experimental curves of a, b and c have the same width, ending at 2.6–3.1; the simulation tail grows mainly at 11. The normalised contact distributions (Fig. 6c,d) show no consistent ordering; absolute experimental widths are not shown.

**Strongest reading.** The simulated absolute widths grow (Fig. 7a).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 6, 8
- **Would settle it:** experimental widths in absolute units.
- **Summary:** no experimental broadening visible

### D-09: emerging high-stress shoulder

**Claim (verbatim).** "as the attraction strength increases, a shoulder associated with higher repulsive stresses emerges in the experimental distributions and is reproduced in the simulations" (Sec. IV)

**Internal evidence.** None of the three panels of Fig. 8, nor Fig. 13, shows a shoulder that appears with strength; the curves fall smoothly apart from single-bin dips and spikes near 2–2.5, present at all strengths. The results section mentions no shoulder.

**Strongest reading.** Distributions have a smooth high-stress tail.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8, Sec. III C
- **Would settle it:** show the shoulder, with uncertainties.
- **Summary:** Fig. 8 shows no emerging shoulder

### D-10: ensemble measurements of attractive forces

**Claim (verbatim).** "The simulations also provide ensemble measurements of the attractive part of the force between droplets and related quantities such as the stress tensor." (Abstract)

**Internal evidence.** The results show full stress (Figs. 7a, 9c, 10, 12), in which attraction and repulsion are summed. No attractive force, force distribution or attractive stress component is plotted or tabulated. Fig. 10 does give the joint distribution of σ_full and σ_rep, whose difference is the attractive part of the stress, so what is missing is a direct presentation.

**Alternatives.** The model could deliver them; they are not reported.

**Strongest reading.** Simulated full stress, including attraction, is reported.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III, Figs. 7, 9, 10, 12
- **Would settle it:** plot the attractive-force distribution per state point.
- **Summary:** attraction enters the full stress (Figs. 9c, 10) but is not shown separately

### D-11: high repulsive stress coincides with tensile stress

**Claim (verbatim).** "We observe a tendency for regions of high repulsive stress to coincide with regions of negative tensile stresses." (Sec. III C)

**Internal evidence.** Fig. 10 and r = +0.34 show σ_full rising on average with σ_rep; above σ_rep ≈ 1200 nearly all points have σ_full > 0. The next paragraph says high repulsive stress is frequently in compressive (positive) regions, while also asserting an association with negative stresses. No conditional distribution supports the tendency stated.

**Strongest reading.** Some regions have both large repulsion and net tension.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 10, Sec. III C
- **Would settle it:** the mean of σ_full conditional on σ_rep.
- **Summary:** correlation is positive

### D-12: Pearson coefficient 0.34

**Check.** A simulation statistic consistent with the tilt of Fig. 10; no uncertainty, and nothing depends on its second digit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** consistent with Fig. 10

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 2 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04
- Registry changes made in this phase: none
