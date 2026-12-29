# Phase 3: Group A, Contacts and data processing

### A-01: Two contact orientations

**Check.** Sec. 3 describes contacts on a cut edge (ab) and on a cleaved face (c), and Figs. 2 and 8 show one of each. Current spreading mixes directions, which the paper acknowledges (p. 13). (P-3)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 3; Figs. 2, 8
- **Summary:** Sec. 3 describes both geometries and data are shown for one contact of each.

### A-02: Material parameters

**Check.** Soto et al. give an in-plane mean free path of about 1830 Å from a resistance ratio of 43 [C-008]. It is a property of their crystal; the paper's crystals have a ratio of at least 30, and the paper says so.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-008
- **Summary:** The cited work reports an in-plane mean free path of about 1830 Å for a crystal with resistance ratio 43.

### A-03: Contact diameter

**Claim (verbatim).** "we find that the diameter of the point contact is on the order of 𝑑 ∼ 6.33 𝑛𝑚." (Sec. 4.1, p. 7, Eq. 2)

**Internal evidence.** Inputs: rho = 6.6e-6 Ω cm, rho*l = 85e-12 Ω cm², R = 1080 Ω. rho/2R = 6.6e-6/2160 = 3.1e-9 cm. 16·rho*l/(3πR) = 1.36e-9/1.018e4 = 1.336e-13 cm². Eq. 2 gives d = 3.1e-9 + sqrt((3.1e-9)² + 1.336e-13) = 3.69e-7 cm = 3.7 nm. With πR in place of 3πR the same sum gives 6.33 nm exactly. The area then is 10.7 nm², not 31.47 nm², and the 25 nm and 6.27 nm 'sandwich' lengths that follow from it scale down by a factor of about 3.

**Literature.** The same first author's earlier paper [C-001] applies the Sharvin term with the factor 3 and obtains 2-3.4 nm for a contact of this resistance using a smaller rho*l.

**Alternatives.** No alternative reading of Eq. 2 as printed gives 6.33 nm. A different rho*l (about 2.5e-10 Ω cm²) or resistance (about 360 Ω) would, but neither is quoted.

**Standard practice.** A derived size should follow from the printed formula and inputs (P-4).

**Strongest reading.** With the quoted inputs, d is about 3.7 nm. The statement that d is below or comparable to the in-plane coherence length (7.8 nm) still holds.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 2, p. 7
- **Would settle it:** A corrected evaluation of Eq. 2, or the inputs that give 6.33 nm.
- **Summary:** Eq. 2 with the quoted inputs gives 3.7 nm; 6.33 nm results only if the factor 3 in the denominator is omitted.

### A-04: Size against coherence length

**Check.** 3.7 nm (A-03 corrected) against ξ∥ = 7.8 nm and ξ⊥ = 2.6 nm is still the same order. The estimate assumes the bulk resistivity applies at the contact, which is an assumption.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 7
- **Summary:** With either 6.3 or 3.7 nm the diameter is within a factor of about two of the 7.8 nm in-plane coherence length.

### A-05: Hand-drawn initial segment

**Claim (verbatim).** "The superconducting background curve and the initial section of the curve complement each other to satisfy the sum rule; therefore, its shape does not affect the resulting EFV spectrum." (Sec. 4.1, p. 8; Fig. 2 caption)

**Internal evidence.** R(V) is the integral of the difference curve from 0 to V. If the total integral is forced to zero, then for V > 8 meV R(V) = minus the integral from V to the end, which does not involve the drawn part. That half of the claim is correct. For V < 8 meV, R(V) is the integral of the hand-drawn curve itself (Fig. 2 caption). This is the whole rise of the largest peak of Fig. 3 curve 1, which follows the phonon density of states (curve 2) closely from 0 to 10 meV. The raw data there are dominated by the gap structure.

**Literature.** The 2012 reconstruction from the same kind of contact [C-001] used a parabola only below about 6 mV and shows a separate peak near 4-5 meV followed by a deep minimum near 8 meV (its Figs. 3 and 4, 750 Ω and 1100 Ω). Neither feature is in the present curve.

**Alternatives.** The low-energy rise may reflect where the drawn segment was placed rather than the EPI; nothing in the paper excludes this.

**Standard practice.** Processing choices that create part of a spectrum need to be varied or the region masked (P-14, P-16).

**Strongest reading.** Above 8 meV the spectrum does not depend on the drawn shape, given the background and the imposed sum rule. Below 8 meV it is not a measurement.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b caption; Fig. 3; C-001
- **Would settle it:** Plot Fig. 3 with 0-8 meV masked, or with several drawn segments of equal area.
- **Summary:** Above 8 meV the integral is fixed by the data and background; from 0 to 8 meV the spectrum is whatever was drawn.

### A-06: Background dependence

**Claim (verbatim).** "the positions of the phonon features and their relative intensities depend only slightly on variations in the superconducting background." (Sec. 4.1, p. 8)

**Internal evidence.** The introduction says background variations are harmless 'provided that the curves are smooth and lack any structure'. The background in Fig. 2a has a clear maximum at 11 meV, about 13 ΩA⁻¹, comparable to or larger than the phonon features after subtraction (7-11 ΩA⁻¹ at 17-36 meV). No variation of the background is shown in this paper; it refers the reader to [20] and [21] (p. 8).

**Literature.** [C-001] (same as [20]) shows two resistances of one contact with different backgrounds; peak positions above 10 meV agree, the region below 10 meV differs from the present Fig. 3. [C-012], Figs. 12a and 14, shows the 1100 Ω contact with a background without the 11 meV maximum, again with a peak near 4 meV and a minimum near 8 meV, and a second 55 Ω NbSe2-NbSe2 contact whose peaks agree only approximately.

**Alternatives.** Intensity and shape near 8-20 meV can follow the chosen maximum of the background.

**Standard practice.** Show the result for several admissible backgrounds (P-16).

**Strongest reading.** Positions of the sharp peaks above about 15 meV are robust; relative intensities at low energy are not shown to be.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-001; C-012
- **Would settle it:** The difference curve and its integral for several backgrounds, including a monotonic one, on the same data.
- **Summary:** Sharp peak positions are stable in the earlier work, but the low-energy shape changes with processing and the background used here is itself strongly peaked.

### A-07: No correction curve needed

**Claim (verbatim).** "there is no selection effect characteristic of tantalum contacts, and there is no need to use a correction curve when determining the EPI spectrum." (Sec. 4.1, p. 8)

**Internal evidence.** The argument is that the small volume removes phonon selection and that backscattering is negligible. No normal-state spectrum of this contact is shown, although p. 8 says the background is subtracted 'from the difference between the second derivatives in the superconducting and normal states'.

**Literature.** [C-001] states that for these NbSe2 contacts the normal state has no structure in the phonon range.

**Alternatives.** Backscattering or non-spectral nonlinearity could be present; the absence of a normal-state trace here leaves it untested.

**Standard practice.** Normal and superconducting spectra of the same contact (P-19).

**Strongest reading.** Plausible for this contact class on the strength of the earlier report.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 8; C-001
- **Would settle it:** The normal-state d²V/dI² of the same contact.
- **Summary:** That only a background needs subtracting rests on there being no normal-state phonon structure, which was reported earlier but is not shown here.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-05, A-06
- Registry changes made in this phase: none
