# Group C: In-plane field angle

### C-01: Periodic angular oscillations

**Claim (verbatim).** "A rotating in-plane field yields periodic critical current oscillations" (Abstract)

**Internal evidence.** Colour-scale reading of Fig. 2c: maxima near 0, 60, 120, 180, 240, 300° (0.08–0.14 µA), minima near 30, 90, ... 330° (0.02–0.07 µA). Fig. 2a: strong maxima at 0 and 180° (0.25–0.27 µA), weak ones at 90 and 270° (about 0.09 µA), minima about 0.065 µA.

**Literature.** Not needed.

**Alternatives.** Field misalignment gives only 360°- or 180°-periodic terms and cannot make the six-fold pattern.

**Standard practice.** Adequate as an observation.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** Four-fold-like (square) and six-fold (super-honeycomb) modulation is clear.

### C-02: Maxima where the field is normal to a junction current

**Check.** Square junctions carry current at 0 and 90° and maxima fall every 90°; super-honeycomb junctions (read from the SEM) lie at 30, 90 and 150° and maxima fall every 60° from 0°. The 90° maxima of the square array are weak.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a–c, Fig. 2
- **Summary:** Maxima fall at the angles normal to the junction directions.

### C-03: Rashba origin of the oscillations

**Claim (verbatim).** "periodic critical current oscillations that reflect the Rashba spin-orbit coupling inherent to the InAs quantum well" (Abstract)

**Internal evidence.** The data tie the modulation to junction orientation. No measurement varies the spin-orbit coupling, and no calculation of Ic(θ) is shown.

**Literature.** The cited junction study [C-001] measures Ic always largest with the field normal to the current. Its numerics give a perpendicular maximum when Rashba exceeds Dresselhaus coupling, but a parallel one in the opposite case; the persistence of the perpendicular maximum, it says, has previously been attributed to flux focusing by the Al contacts and is not described by its model. The source therefore does not settle that Rashba coupling is the cause.

**Alternatives.** (1) Flux focusing or screening by the Al islands, raised in [C-001]; (2) orbital interference in the proximitised 2DEG under Al [C-006]; both depend on field direction relative to each junction and nothing excludes them.

**Standard practice.** P-5: vary the spin-orbit strength or the crystal axis.

**Strongest reading.** Ic is modulated with the angle between the field and the junction directions; spin-orbit coupling is a plausible contributor.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-001
- **Would settle it:** Angle dependence against gate voltage or a second crystal orientation, or a comparison with a device where orbital and flux-focusing effects are modelled.
- **Summary:** Geometry-locked periodicity is shown; nothing isolates Rashba coupling from other mechanisms.

### C-04: Single-junction precedent

**Check.** [C-001] states that measured critical currents are always largest with the field normal to the current.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** The source reports maxima with the field perpendicular.

### C-05: Spin-orbit length

**Claim (verbatim).** "with estimated length scale lSO ≈ 300nm [36], larger than the average length of a junction in the array (lJJ ≈ 80nm)" (p. 3)

**Internal evidence.** No measurement on this wafer.

**Literature.** The preprint of [36] quotes ℓso = ħ²/2m*α = 150 nm with α = 150 meV·Å [C-002], at densities above this device's 1.1e12 cm^-2. With the preprint's own m* = 0.04 me and α, ħ²/2m*α evaluates to about 64 nm and ħ²/m*α to 127 nm (calculation), so neither convention reproduces 150 nm or 300 nm. The published version was not opened.

**Alternatives.** Not applicable.

**Standard practice.** State the definition and density.

**Strongest reading.** The spin-orbit length is of order 100–300 nm, longer than the 80 nm junctions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002
- **Would settle it:** A weak-antilocalisation measurement on this wafer, with the definition of lSO stated.
- **Summary:** The preprint quotes 150 nm, not 300 nm, on other densities; with the quoted values the inequality still holds.

### C-06: Explanation of the 0°/90° asymmetry

**Claim (verbatim).** "This effectively creates large JJs in series with a contact width the size of the width of the array (≈ 5 µm), and thus a larger Ic" (p. 3)

**Internal evidence.** Only a verbal argument. It discusses coupling along 90–270° and does not treat the junctions along the current, for which a field along 90° is the favourable orientation.

**Literature.** InAs/Al work corrects the perpendicular component from sample–magnet misalignment explicitly [C-005]. This paper describes no such step.

**Alternatives.** A tilt about the current axis adds B⊥ = B∥ sin δ sin θ. From Fig. 1d, f = 0.1 already cuts the square array's Ic to about 0.38 of its peak; the observed 90°/0° ratio is about 0.37. At 220 mT this needs B⊥ ≈ 0.74 mT, δ ≈ 0.19° (calculation; assumes the f dependence is unchanged at 220 mT). The same term would deepen the super-honeycomb minima at 90 and 270°, as seen. It vanishes at θ = 0, so Fig. 3 does not test it.

**Standard practice.** P-2.

**Strongest reading.** Ic is larger with the field along the bias; the cause is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, p. 3; C-005; C-006
- **Would settle it:** Repeat the angle sweep with B⊥ re-zeroed (or re-tuned to f) at every angle using a vector magnet; an asymmetry that survives is intrinsic.
- **Summary:** Untested, and a field misalignment of about 0.2° would produce the same asymmetry.

### C-07: Where the angular effect is strongest

**Check.** Only f = 0 at 220 mT is shown; the other fillings and fields are in a supplement that the posting does not include.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3 (reference "S.??")
- **Would settle it:** The supplementary figures.
- **Summary:** The comparison data are not available.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
