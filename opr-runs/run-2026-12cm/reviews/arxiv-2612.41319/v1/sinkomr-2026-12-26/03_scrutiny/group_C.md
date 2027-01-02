# Group C: Optical model and simulation

### C-01: CP radial uniformity

**Claim (verbatim).** "In the CP geometry, the normalized intensity profiles collapse onto a single curve, showing radial uniformity of the imposed shear rate" (Results, p.8; Fig. 4g)

**Internal evidence.** p.8 gives δCP = 4πΔn·h(r)/λ with h = rα, so with uniform Δn the leakage cross term of Eq. 30 grows linearly with r. On the Fig. 4e simulated CP image the peak-to-peak on circles r/R = 0.25, 0.5, 0.95 is 54, 108, 204, proportional to r, so the modulation divided by local h does collapse. The plotted quantity, though, is labelled total intensity over h: its baseline, 9.02e-5 mm⁻¹ for an intensity near 2.0e-5, implies one height, 0.22 mm (rim of a 1° cone). Dividing the total by local h(r) would make the baseline diverge as 1/r.

**Literature.** Not needed.

**Alternatives.** The baseline was probably removed or normalised separately and a constant restored; the text does not say.

**Standard practice.** State the normalisation, e.g. (I − |a|²)/h(r).

**Strongest reading.** In the model the height-normalised modulation is radially invariant in CP, as uniform shear rate requires; the image intensity itself is not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e, p.8, Eq. 30
- **Would settle it:** State what was subtracted and divided in Fig. 4g.
- **Summary:** The height-normalised modulation collapses; the total intensity, as Fig. 4g labels it, would not.

### C-02: PP amplitude

**Check.** With constant gap and Δn increasing with local rate, the cross term of Eq. 30 grows with r and keeps the sin 2φ form, as plotted. It assumes a linear or monotonic Δn(rate).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** δ grows with r in PP for a rate-dependent Δn.

### C-03: two-fold pattern origin

**Claim (verbatim).** "The shift of the illumination from linear to elliptical polarization resulted in a change in the observed pattern from a typical maltese cross with four fold rotational symmetry, to a pattern with only two fold rotational symmetry." (Methods, p.12)

**Internal evidence.** Eq. 29 has a cross term in sin 2φ that dominates the sin² 2φ term when |a| exceeds |b|; Fig. 5 frames show the two-fold pattern. Algebra checked. |a| and χ are not measured.

**Literature.** Ref. 71 [C-012] not opened (unverified); the verdict does not rest on it.

**Alternatives.** Window or mirror birefringence would give a static offset, which normalisation by I0 reduces; it has the same effect of adding a coherent bias.

**Standard practice.** Measure the leakage with a blank cell (P-11).

**Strongest reading.** As claimed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. 27-30, Fig. 5
- **Summary:** A coherent leakage field gives a sin 2φ term that matches the observed symmetry.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other claims depend on: none
- Registry changes made in this phase: none
