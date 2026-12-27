# Group A: Samples, structure and magnetisation

Passages re-read: pp. 3–5 (methods, Sec. 3A), Fig. 1 (panels d–f cropped at 300 dpi), Fig. S2, Fig. S3.

### A-01: XRD (00l) "confirming the high quality"

**Claim (verbatim).** "XRD θ-2θ scan on a CrPS4 single crystal (Figure 1(d)) shows only the (00C) reflection, confirming the high quality of the grown crystal and its orientation." (p. 4, Fig. 1d)

**Internal evidence.** Fig. 1(d) shows (001), (002), (003) and nothing else, which shows c-axis orientation and no second phase visible in that geometry. A θ-2θ scan of a plate does not measure crystalline quality: no rocking curve (mosaic spread) or reflection width is given. Lattice parameters on p. 4 are quoted from [29], not refined from these data.

**Literature.** Not needed.

**Alternatives.** Any c-oriented plate, including a mosaic one, gives only (00l) in θ-2θ.

**Standard practice.** A rocking-curve width or a full-pattern refinement is the usual evidence of quality (P-5, P-15). Optional for the paper's conclusions.

**Strongest reading.** The crystal is c-oriented and shows no secondary phase in θ-2θ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(d), p. 4
- **Would settle it:** a rocking-curve (ω-scan) width of the (002) reflection.
- **Summary:** θ-2θ with only (00l) shows orientation and phase purity in that geometry, not crystal quality.

### A-02: STEM shows ordered structure

**Check.** Fig. 1(b,c) show atomically ordered lattices with an overlaid model that matches; EDS (Fig. S2) shows uniform Cr, P, S. The statement is limited to the imaged nm-scale areas, which is how it reads.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(b,c); Fig. S2
- **Summary:** STEM images show an ordered lattice matching the model in the regions imaged.

### A-03: TN near 40 K

**Check.** Fig. 1(f) shows a sharp feature at ≈ 37–38 K (read ± 1 K); "40 K" in the text and caption is a rounding. TN = 38 K in [24] (abstract, C-009), 36 K in [25] (C-011), 37 K in [59] (C-004). The abstract's "~38K" and the caption's "~40 K" differ by less than the feature width.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(f); C-009; C-011
- **Summary:** The χ anomaly at ≈ 38 K agrees with the established TN of CrPS₄.

### A-04: 1/χ departs from Curie–Weiss near 120 K

**Claim (verbatim).** "The fit deviates from experimentally observed 1/χ around T*~120 K" (p. 5, Fig. 1f inset; Fig. S3 inset)

**Internal evidence.** In the Fig. 1(f) inset the data leave the straight line gradually; a visible departure begins near 110–130 K (read ± 10 K). Fig. S3 (2 T) shows the same, with "T*" marked near 110 K. The fit range, C, θ_CW and μ_eff are not given. Read from the inset, the line meets zero at θ_CW ≈ +63 ± 10 K. Recomputed (Phase 5, M-4): 1/χ(300 K) ≈ 4.5 × 10⁵ g·Oe/emu gives C ≈ 5.3 × 10⁻⁴ emu·K/(g·Oe), i.e. μ_eff ≈ 0.9–1.0 μ_B per formula unit, against 3.87 μ_B for Cr³⁺ (S = 3/2). The absolute χ scale is therefore off by a factor ≈ 17, which points to a normalisation problem; a scale factor does not move the temperature at which 1/χ bends, so it does not affect this claim.

**Literature.** Where a departure appears depends on the chosen fit range; the cutoff "should be chosen based on where visible deviations from Curie-Weiss behavior are observed" [C-012], which is what the paper appears to do.

**Alternatives.** A temperature-independent χ₀ term or a background would curve 1/χ; it is not tested. The departure itself is not in doubt.

**Standard practice.** Report fit range, θ_CW, μ_eff and their uncertainties (P-3, P-24). The missing μ_eff check would have exposed the scale problem.

**Strongest reading.** 1/χ for H ⊥ c departs from a straight line below roughly 110–130 K at both 100 Oe and 2 T.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(f) inset; Fig. S3 inset
- **Summary:** Both field data sets bend away from the Curie–Weiss line below ≈ 110–130 K, as stated.

### A-05: Departure indicates the setting in of short-range order at T*

**Claim (verbatim).** "indicating setting in of short-range spin order." (p. 5)

**Internal evidence.** The only evidence is the departure in A-04, which is gradual and has no feature at a particular temperature. With θ_CW ≈ +63 K read from the inset, the departure sets in near 2θ_CW.

**Literature.** Departures from Curie–Weiss are expected as T approaches |θ_CW|, and low dimensionality broadens them [C-012]. Mean-field θ_CW from the measured exchanges of [25] (J1 = −2.96, J2 = −2.09, J3 = −0.51, Jc = +0.16 meV [C-011]) is ≈ +80–100 K (Calculation, Phase 5 M-4; coordination numbers assumed). Short-range FM intrachain correlations are present to at least 100 K and decay smoothly, with no onset reported near 120 K [C-004]; paramagnon scattering persists to 200 K [C-011].

**Alternatives.** Generic growth of short-range correlations as T approaches a few θ_CW produces the same bend with no characteristic onset. Nothing in the paper distinguishes a distinct onset at T* from this.

**Standard practice.** To place an onset one would show a feature (a kink in d(1/χ)/dT, a field dependence, or a correlation-length onset from scattering) rather than the point where a straight line stops fitting (P-8, P-24).

**Strongest reading.** Short-range magnetic correlations affect χ below ≈ 120 K, as is expected for a quasi-1D ferromagnetic-chain system with θ_CW of order 60–100 K; the data do not show that such order sets in at a distinct temperature T*.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(f) inset; C-012; C-004; C-011
- **Would settle it:** a measurement that resolves an onset, such as the temperature dependence of the magnetic correlation length (diffuse neutron scattering or mPDF) across 80–160 K.
- **Summary:** A Curie–Weiss departure near 2θ_CW shows short-range correlations, not a distinct onset at T*; the T* concept leans on it.

### A-06: The TN cusp is suppressed at 2 T

**Claim (verbatim).** "At that field, the cusp at TN was suppressed." (p. 5, Fig. S3)

**Internal evidence.** At 100 Oe (Fig. 1f) χ shows a sharp peak at ≈ 37 K followed by a dip and partial recovery. At 2 T (Fig. S3) χ still has a sharp maximum at ≈ 37 K (≈ 6.2 × 10⁻⁵ emu/(g·Oe)), then stays nearly flat below. The dip has gone; the maximum at TN has not.

**Strongest reading.** The low-field dip below TN is absent at 2 T; the maximum at TN remains.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(f); Fig. S3
- **Would settle it:** a statement of what "cusp" refers to, with both curves on one plot.
- **Summary:** At 2 T a clear maximum at TN remains; only the low-field dip below TN disappears.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04, A-05
- Registry changes made in this phase: none
