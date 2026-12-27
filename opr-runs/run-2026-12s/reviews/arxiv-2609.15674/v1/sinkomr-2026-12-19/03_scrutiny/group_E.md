# Group E: Interpretation of shifts and broadening

### E-01: Broadening attributed to inhomogeneous strain

**Claim (verbatim).** "we attribute the broadening primarily to inhomogeneous strain in the thin device layer. This is supported by the difference between the two samples, as the linewidths are largest in sample B, where the device layer is suspended" (p. 3)

**Internal evidence.** The only evidence offered is that the lower limit of the component width is 140 µeV in B (suspended) and 120 µeV in C (not suspended) (SI p. 8). These are lower limits from fits with a shear degeneracy and no uncertainty (D-04), taken on a spectrum of B that was Fourier-filtered and of C that was not (F-01). The 20 µeV difference between the lower limits has no uncertainty attached. The plotted envelopes, re-measured in Phase 7, do differ: ≈370–390 µeV for B and ≈240–250 µeV for C (±40, Figs. 2b and 4), so B is about 1.5 times broader, as the authors say; this ratio is much larger than that of the component widths (1.17), so the two measures are not like for like. The ordering also counts against a dose-driven mechanism (damage, donor–donor interaction), which would make C, with ten times the dose, the broader. It does not separate strain gradients from the other geometry-dependent differences: B alone was notch-filtered (F-01), and a suspended membrane is thermally anchored only through the electrodes, so local heating or power broadening under the same laser spot would also be larger in B. C carries the larger hydrostatic strain in the paper's own model (D-03); a gradient need not scale with the magnitude, so this is a weak point against the authors. The paper's earlier work expects flat strain in suspended parts of an SOI film [C-002], the opposite of the argument here (a different electrode gap, 10 µm there versus 100 µm here). No strain gradient is calculated for these geometries. The paper's own conclusion says the origin of the broadening is still to be understood (p. 5: "Future work should focus on understanding and mitigating the linewidth broadening").

**Literature.** Ref 13 [C-002] reports strong sensitivity of line widths to impurities (O, C), doping and illumination in bulk; it reports above-gap light as important for signal quality and varies laser power. The present paper reports neither.

**Alternatives.** (i) Implantation damage and the dopant distribution (10^17–10^18 cm^-3 is close to where donor–donor interaction and Stark broadening from ionised impurities matter); (ii) residual impurities near interfaces (listed by the authors, p. 3); (iii) power or saturation broadening and local heating, larger in a suspended membrane (no power series, no illumination information); (iv) hole mixing and field gradients from the electrodes; (v) strain inhomogeneity. The B > C ordering argues against (i) as the dominant term but nothing in the paper separates (v) from (ii)–(iv).

**Standard practice.** A power series, and a dose series or an unimplanted-layer control, with the width read as an FWHM with uncertainty (P-7, P-22, P-24).

**Strongest reading.** The broadening in B and C is large (an order of magnitude over bulk) and is compatible with inhomogeneous strain; the B-versus-C ordering favours a geometry-dependent cause over a dose-dependent one but does not discriminate between strain gradients and heating, power or surface effects, so strain is a hypothesis, not a result.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: SI p. 8, Fig. 4, p. 5 conclusion; C-002
- **Would settle it:** a power series and a dose series (with an unimplanted control) at fixed geometry, plus a calculated or measured strain gradient for the suspended and supported films.
- **Summary:** Broadening is real and large; attributing it to strain gradients rests on B being broader than C, confounded by filtering and geometry-dependent heating, with no power series.

### E-02: Isotopic broadening excluded for B and C

**Claim (verbatim).** "Since the device layers of samples B and C are isotopically purified, isotope broadening cannot account for the observed linewidths" (p. 3)

**Check.** The layer has 29Si < 800 ppm (A-02, about 60 times less than the 4.7 % of natural Si), and the isotope contribution in natural bulk Si is already at most a few µeV (FZ widths of 5–8 µeV, Ref 13 [C-002]), so a contribution of that order cannot account for 120–140 µeV. The argument assumes the donors sit in the 28Si layer (the profile and anneal are not shown, A-01), but with the layer widths this large the conclusion holds even for some leakage.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Isotope disorder in <800 ppm 29Si is far below 120–140 µeV.

### E-03: SOI strain "expected to be significantly more severe"

**Claim (verbatim).** "In SOI, the strain environment is expected to be significantly more severe, consistent with the much larger shifts of order 1–3 meV observed in samples B and C" (p. 3)

**Check.** Refs 13, 14, 24, 25 are cited as the basis; Ref 13 [C-002] says that thin SOI layers can have increased strain, and Ref 14 [C-004] cites optical work on implantation damage in SOI. No estimate of the thermal-mismatch strain at 4 K for these stacks is given to compare with the fitted 6×10^-5 to 10^-4, and Ref 24 and the 2011 optical work (Ref 25, metadata only, unverified [C-006]) were not opened. Sample A (1 µm, unimplanted, no suspension) is ~10 times less strained than B and C in the paper's own numbers, which is consistent with a thickness or an implant effect, but implant damage and doping change in step (B-03, D-03). The claim reads as "consistent with", which it is, though it is also consistent with the alternatives.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. 2; C-002; C-004
- **Would settle it:** a calculation of the 4 K strain in the stacks used, and the shift of an unimplanted 300 nm layer.
- **Summary:** The shift is consistent with larger strain in thin SOI layers but the same shift fits damage and doping, and no strain estimate is given.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01 none
- Registry changes made in this phase: none
