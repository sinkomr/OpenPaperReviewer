# Group A

### A-01: Field-resilient hard gap

**Check.** Reference 11 (C-014, full text) reports a hard gap with BCS peaks at 305 µeV and field resilience in-plane and out-of-plane; reference 32 (C-017, abstract) concerns grAl resonators, mainly in-plane. The data here reach 435 mT in-plane.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Reference 11 reports what is claimed; it is a preprint and was not re-measured here.

### A-02: Effective loop area

**Claim (verbatim).** "The resulting height difference gives the loop an effective area of 0.5 µm2 threaded by an in-plane magnetic field" (p. 2, Results, Fig. 1d)

**Internal evidence.** The claim is geometric (Fig. 1d). It can be tested with the paper's own data: a phase period of 2π corresponds to ΔBx = (h/2e)/A. For A = 0.5 µm², ΔBx = 2.07e-15 Wb / 0.5e-12 m² = 4.1 mT. In Fig. 4a the repeating features (crossings, jumps, extrema) are spaced by 6.3 ± 0.2 mT, and in Fig. 4b by 7.0 ± 0.2 mT, giving A ≈ 0.33 and 0.30 µm². Two periods of the zig-zag in Fig. 4b cannot be fitted with 4.1 mT.

**Literature.** No outside source needed.

**Alternatives.** A period of 2π in φext per 6-7 mT could differ from the geometric estimate through flux focusing, field misalignment or a different height step; any of these changes the effective area, which is the quantity quoted. The difference between panels a and b (about 10 %) is also not discussed.

**Standard practice.** P-5, P-15: the measured flux period should be stated; the paper says it is taken from the neighbouring even state but gives no value.

**Strongest reading.** A step in height gives an effective area that allows in-plane flux biasing; its measured size appears to be about 0.3 µm².

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b against p. 2
- **Would settle it:** State the measured Bx flux period and reconcile it with the quoted area.
- **Summary:** The Bx period in Fig. 4 corresponds to about 0.30-0.33 µm², not 0.5 µm².

### A-03: Gradiometric cancellation

**Check.** The cancellation of a uniform out-of-plane flux follows from the symmetric double loop (Fig. 1d). No out-of-plane sweep or noise measurement is shown, so the reduced flux-noise sensitivity is a design expectation (P-6).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, p. 2
- **Would settle it:** An out-of-plane field sweep showing the residual phase response.
- **Summary:** The geometry supports cancellation in principle; reduced flux noise is not measured.

### A-04: λ/4 resonator and impedance

**Check.** Z0 = √(l/c) = √(0.346e-9 / 0.136e-15) Ω ≈ 1.6 kΩ agrees with the text. 2Lp ≈ 13.8 nH per arm gives Lp = 6.9 nH and η = 6.9/42.9 = 0.16. The single-tone flux fits built on these values reproduce the peak-to-peak shifts of Fig. 2d-g through Eq. 1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The quoted circuit values are mutually consistent.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
