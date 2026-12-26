# Group E: Photoluminescence

### E-01: Order-of-magnitude PL quenching

**Claim (verbatim).** "The integrated intensity decreases by more than an order of magnitude across different morphologies." (Results p.7; Fig. 5; Table S1)

**Internal evidence.** Table S1 sums: triangle 712.9, tricorn 130.0, star 49.1; ratio 14.5 between triangle and star under the same settings.

**Literature.** V incorporation quenches PL in films and monolayers [C-006, C-007].

**Alternatives.** Thickness, focus or spot position differences between single flakes could change intensity, but hardly all of a 15-fold trend given the literature.

**Standard practice.** One flake per morphology and one spectrum; replicates would give a spread (P-7).

**Strongest reading.** The three measured flakes differ by more than tenfold in PL area in the expected order.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S1; C-006, C-007
- **Summary:** Fitted areas total about 713, 130 and 49 (ratio 14.5), and V-induced quenching is reported elsewhere.

### E-02: B share increases

**Claim (verbatim).** "The A-exciton emission is more strongly affected, resulting in an increase in the relative contribution of the B-exciton to the overall PL emission" (Results p.7)

**Internal evidence.** BX/AX is 1.10 (triangle) and 1.89 (tricorn). The star was fitted with LX and BX only.

**Literature.** Zheng et al. report a large B/A increase with V [C-002].

**Alternatives.** Fit-model choice for the star.

**Standard practice.** Same model across samples.

**Strongest reading.** Relative B emission rises from the measured triangle to the measured tricorn.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1; C-002
- **Would settle it:** Fit the star with three components under stated constraints.
- **Summary:** Holds from triangle to tricorn; the star fit has no A component.

### E-03: LX blueshift and broadening

**Claim (verbatim).** "Increasing V content also leads to a progressive blueshift and a considerable broadening of the low-energy (LX) emission." (Results p.7; Fig. 5b,c)

**Internal evidence.** LX: 1.7473±0.0009, 1.770±0.011, 1.777±0.008 eV; FWHM 112.5±1.4, 202±17, 211±13 meV. The star's two-component fit lets LX absorb A-exciton weight.

**Literature.** Defect or localized emission broadening with V is plausible.

**Alternatives.** Fit decomposition of a nearly featureless, noisy spectrum (Fig. S4d).

**Standard practice.** Consistent fit model (P-4).

**Strongest reading.** The LX fit is higher and broader in the tricorn than in the triangle.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S1; Fig. S4
- **Would settle it:** Refit all three with the same three-component model and report the correlation between parameters.
- **Summary:** Clear from triangle to tricorn; the step to the star is within uncertainty and uses another fit model.

### E-04: Linear power law

**Check.** Fig. 6 gives k = 0.94-1.10 for one triangle at two wavelengths; 'consistent with' is the right strength.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Exponents of 0.94 to 1.10 over one decade of power.

### E-05: Tail energy and disorder

**Claim (verbatim).** "Etail increases from 35 meV in the triangular flake to approximately 70 meV in the tricorn and star-shaped flakes, indicating a considerable increase in energetic disorder with V incorporation." (Results p.8; Fig. 5e,f; Abstract)

**Internal evidence.** For a Gaussian band, d ln I/dE = (E0 - E)/σ². With Table S1 values at the window centre E = 1.675 eV and subtracting 2/E = 1.19 eV-1: triangle σ = 47.8 meV gives 30 eV-1 (Etail 33 meV); tricorn σ = 85.7 meV gives 11.7 eV-1 (85 meV); star σ = 89.5 meV gives 11.6 eV-1 (86 meV). The fits give 35±1, 73±12, 69±14, within about 1.2 standard errors. The 1.65-1.70 eV window lies 0.05-0.13 eV below the LX centre, on the side of the band, not in an exponential tail. There is no rise from tricorn to star.

**Literature.** The cited tail analyses concern exponential (Urbach-type) tails; the paper itself says Etail is not an absorption Urbach energy.

**Alternatives.** A Gaussian defect band, a second unresolved band, or noise (tricorn and star data scatter by a factor of about 2). The authors can reply that SI S3.3 defines Etail as broadening of the observed profile, not an Urbach energy; then it repeats the LX width and is not a second line of evidence.

**Standard practice.** Show that ln(I/E²) is linear over a range outside the peak, and that the value is stable to the window (P-4).

**Strongest reading.** The low-energy band is about twice as broad in the measured tricorn and star as in the triangle, which indicates more inhomogeneity. A doubling of a distinct tail energy, or a continuing increase with V, is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S1; Fig. 5e,f
- **Would settle it:** An absorption (PLE or reflectance) Urbach measurement, or tail fits below the LX band for several flakes per type.
- **Summary:** Etail is reproduced by the flank of the fitted LX Gaussian, so it is the LX width and position again, not independent evidence.

### E-06: Static origin of broadening

**Claim (verbatim).** "The measured broadening is therefore predominantly associated with static energetic disorder arising from variations in the local chemical and structural environment." (Results p.8)

**Internal evidence.** kBT at 4 K is 0.34 meV, far below the widths; the paper notes laser heating (Fig. 6).

**Literature.** Standard reasoning.

**Alternatives.** Several unresolved defect transitions, phonon sidebands, strong exciton-phonon coupling.

**Standard practice.** Temperature dependence would separate these.

**Strongest reading.** The width is not thermal; chemical inhomogeneity is a likely contributor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-05
- **Basis:** paper: p.8; Fig. 6d,h
- **Would settle it:** Temperature- and time-resolved PL.
- **Summary:** Thermal broadening is excluded; multiple overlapping transitions are not.

### E-07: PL spot size

**Claim (verbatim).** "providing an estimated laser spot diameter of approximately 1 µm for both 488 and 532 nm excitation wavelengths" (Methods p.16)

**Internal evidence.** SI S3.1 and S3.2 give 5 µm; Fig. 6 densities follow from 5 µm (0.052 mW / 19.6 µm² = 0.0027 mW/µm²). With 1 µm they would be 25 times higher.

**Literature.** Not applicable.

**Alternatives.** A defocused PL configuration may be meant.

**Standard practice.** One value per configuration (P-6).

**Strongest reading.** One of the two values is wrong or refers to another set-up.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI S3.1, S3.2, Eq. S1
- **Would settle it:** State the measured spot size and recompute power densities if needed.
- **Summary:** The SI gives 5 µm and uses it for the power densities.

## Group E summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-06
- Registry changes made in this phase: none
