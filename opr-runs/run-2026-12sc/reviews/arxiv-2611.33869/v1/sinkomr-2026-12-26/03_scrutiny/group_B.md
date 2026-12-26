# Group B: Optical characterization

### B-01: Polarization dependence

**Check.** The two curves differ by factors of 2 to 5 near 3500 and 5500 cm^-1, well above the noise.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a
- **Summary:** The two polarizations differ strongly over 1000-6000 cm^-1.

### B-02: Broad feature polarization

**Claim (verbatim).** "a broad feature around 3000–5000 cm−1 for E ∥ ab" (Sec. 3.1)

**Internal evidence.** In Fig. 1(a) the black curve, labelled E ⊥ ab, rises to R ≈ 0.29 near 3800 cm^-1. The red curve, labelled E // ab, has a broad minimum (R ≈ 0.08) in the same range. A minimum is also a feature, so the sentence can be read as true, but the broad maximum, which the comparison with a charge excitation suggests, is in the other polarization.

**Literature.** In Table I's axes ab is the conducting plane (A-04), where a mid-infrared dimer band would be expected, so the labels rather than the sentence may be swapped [C-001, C-002].

**Alternatives.** Swapped legend labels or a slip in the text. The paper does not give the measurement geometry, so neither can be excluded.

**Standard practice.** Polarized spectra need the face and axis stated (P-8).

**Strongest reading.** Both polarizations have broad structure at 3000-5000 cm^-1; for E ∥ ab it is a minimum, and the broad maximum is labelled E ⊥ ab.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a, labels E ⊥ ab and E // ab
- **Would settle it:** State the measured crystal face and polarizer angles, and correct the label or the sentence.
- **Summary:** E parallel to ab has only a broad minimum there; the broad maximum is labelled E perpendicular to ab.

### B-03: Dimer excitation in Ref. 10

**Claim (verbatim).** "close to the energy scale of the dimer charge excitation reported for λ-Ga [10]" (Sec. 3.1)

**Internal evidence.** Fig. 1(a) has a broad maximum near 3800 cm^-1 in one polarization.

**Literature.** Ref. [10] is a first-principles and RPA study of pairing. It gives the intradimer transfer integral tA = 233 meV and reports no charge excitation or optical data [C-002]. 2 tA = 466 meV = 3.8 x 10^3 cm^-1 (1 meV = 8.066 cm^-1), inside the 3000-5000 cm^-1 window.

**Alternatives.** None needed.

**Standard practice.** Attribution should match the source.

**Strongest reading.** The scale estimated from Ref. [10]'s tA (2tA) is consistent with the feature; no excitation is "reported" there.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** Cite an optical study of lambda-Ga, or state that the scale is estimated as 2tA.
- **Summary:** Ref. [10] is a band calculation reporting transfer integrals, not a dimer charge excitation.

### B-04: Reflectivity changes with time

**Check.** The 30-s film is close to 0.1-0.4 and the 2-, 5- and 20-min films 0.4-0.8 in the infrared (Fig. 1b). One film per time.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Summary:** The measured reflectivities of 30-s and 2-20-min films differ far beyond noise.

### B-05: KK conductivity of the films

**Claim (verbatim).** "Corresponding real optical conductivity σ1 obtained from KK transformation" (Fig. 1 caption)

**Internal evidence.** Sec. 2.1 describes KK with Drude and ω^-4 extrapolations and no substrate or thickness correction. Signs that σ1 is not a film property: the 30-s curve goes negative; a narrow 30-s feature sits at the SiO2 phonon near 1100 cm^-1; and σ1(60 cm^-1) = 1.09 x 10^3 Ω^-1 cm^-1 for all of 2, 5 and 20 min, set by the shared extrapolation below the 800 cm^-1 measurement limit but drawn as data.

**Literature.** For a thin film on a substrate the substrate contributes to the response when the penetration depth is comparable to or larger than the thickness, and has to be modelled [C-004]. Estimate: δ = sqrt(2/(μ0 σ ω)) = 0.29 μm for σ = 1 x 10^5 S/m at 1000 cm^-1 (ω = 1.9 x 10^14 s^-1), larger than the 0.11 μm quoted for 4 min [11].

**Alternatives.** The changes in σ1 could reflect thickness (more or less substrate seen) rather than material properties. Nothing excludes this.

**Standard practice.** Layered-medium analysis (P-12); measured range marked on σ1 (P-5).

**Strongest reading.** The curves are an effective (pseudo-) conductivity of the film-substrate stack, partly set by extrapolation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.1; Fig. 1b,c; C-004
- **Would settle it:** Fit R(omega) with a film/SiO2 layered model (KK-constrained), using measured thicknesses.
- **Summary:** A half-space KK transform of film-on-substrate reflectance does not give the film conductivity.

### B-06: P1 peak positions

**Claim (verbatim).** "The apparent P1 maximum occurs near 1163 cm−1 for the 5-min film and near 3526 cm−1 for the 2-min film" (Sec. 3.1)

**Internal evidence.** Fig. 1(c) is vector graphics, so the curves were read directly (calibration from the tick marks, about 1% in wavenumber). 5-min: σ1 rises from 2.06 x 10^3 at 1100 cm^-1 through 2.32 x 10^3 at 1163 to 2.44 x 10^3 near 1295; 1163 is on a rising flank. 2-min: 3.65 x 10^3 near 3410, 3.55 x 10^3 at 3526, 3.26 x 10^3 near 3610; 3526 is on a falling flank beside a noisy region. Both films have their largest maxima near 1.2 x 10^4 cm^-1. "P1" is not defined.

**Literature.** Not applicable.

**Alternatives.** The authors may have read from unsmoothed or differently processed data; the figure shows no such maxima.

**Standard practice.** A peak position needs a definition and a rule (P-5).

**Strongest reading.** The paper says "near" and "apparent". The 5-min film has a noisy broad top at about 1180-1340 cm^-1 (highest near 1280-1310) and the 2-min film one at about 2800-4000 cm^-1 (local top near 3400, higher near 3900). The quoted values fall in or close to these, but are not the maxima of the plotted curves.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c (vector curves)
- **Would settle it:** Define P1, state the peak-finding rule, and give positions that are maxima of the plotted data.
- **Summary:** Broad noisy structure exists near both values, but neither is a maximum of the plotted curve.

### B-07: 30-s spectrum excluded

**Check.** The curve falls to about -0.35 x 10^3 Ω^-1 cm^-1 near 9 x 10^3 cm^-1. The same cause (B-05) affects the other films.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Summary:** The negative values are visible and the paper says it does not use them.

### B-08: Film response evolves

**Check.** Established by Fig. 1(b) alone. These are films on SiO2 at times (30 s, 2, 5, 20 min) that mostly differ from the crystal series.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b
- **Summary:** Reflectivity changes with deposition time; the statement does not depend on the KK step.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
