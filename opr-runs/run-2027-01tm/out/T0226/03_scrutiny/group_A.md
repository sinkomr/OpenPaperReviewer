# Group A

### A-01: p-type transport

**Check.** The A11 inset shows a positive Hall slope at every temperature shown (2–300 K), as stated. Flux-grown HfTe5 hole conduction is reported in [C-011].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Hall slope positive at all temperatures shown.

### A-02: SdH frequencies

**Check.** A4 peaks at 1/B ≈ 0.57, 1.41, 2.31 T^-1 give spacing 0.84–0.90 T^-1, i.e. F ≈ 1.15 T, and the fan diagrams of Figs. 2c and 2i are linear (P-9). The range over all samples rests on Fig. S2, not supplied, but Fig. 4a shows the same range. No uncertainties on F (P-3), which matters little for this claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Periodicity in 1/B visible where data are shown; full set is in the SI.

### A-03: carrier densities from an isotropic sphere

**Claim (verbatim).** "we estimate the hole density under the assumption of an isotropic Fermi surface … giving n ≈ 5.57×1015 to 1.38×1016 cm-3 across the samples" (p. 5)

**Internal evidence.** Arithmetic reproduces: kF = sqrt(2eF/ħ) = 5.48×10^7 m^-1 at F = 0.99 T, n = kF³/3π² = 5.57×10^15 cm^-3; 1.38×10^16 at 1.81 T (P-9). The assumption fails by the paper's own data (p. 7): F_a = 10.87, F_b = 0.99, F_c = 6.76 T. For an ellipsoid, k_a k_b k_c = (2e/ħ)^(3/2) sqrt(F_a F_b F_c), so n = k_a k_b k_c/3π² = 4.8×10^16 cm^-3 for A1, 8.7 times the quoted 5.57×10^15. F_b is the smallest frequency, so a sphere built on it must underestimate.

**Literature.** Ref. 35 uses the spherical formula, reports results close to its Hall values, and says the differences may come from neglecting anisotropy [C-007]. Galeski et al. build the Fermi surface of HfTe5 from all three frequencies [C-006].

**Alternatives.** A different anisotropy in other samples would change the factor; angular data are shown only for A1.

**Standard practice.** The ellipsoidal volume is standard when three frequencies are known (P-12). The paper says the estimate is meant to show variation (p. 5) and calls the surface anisotropic, but then uses these n for the critical density and Fig. 4c.

**Strongest reading.** The values index relative density changes (n ∝ F^1.5 if the shape is fixed). As absolute densities they are too low by a factor of about 9 for A1.

**Authors' reply considered (Phase 7).** The claim states its assumption, and p. 5 says the surface is anisotropic and the estimates "demonstrate the variation in carrier density". That narrower statement holds. The absolute values do not, and p. 9 quotes a critical density from them without the caveat (D-05). No conclusion in the Abstract or Discussion uses the absolute scale.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5; p. 7 (F_a, F_b, F_c); C-006
- **Would settle it:** Quote n from the ellipsoid volume for each sample, and compare with a Hall density.
- **Summary:** The paper's own three SdH frequencies give a density about 9 times the quoted one.

### A-04: density series exists

**Check.** F varies from 0.99 to 1.81 T among ten samples (Fig. 4a), so the Fermi surface cross-section varies by 1.8 times, and ρ(T) and MR differ (Fig. 1b–c). Tp tracks n only loosely (77, 66, 74 K for the three lowest). The samples differ between growths or crystals rather than being tuned in one crystal; disorder may vary with density.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** F differs by a factor 1.8 among crystals.

### A-05: no SdH in low-density samples

**Check.** B1, C1 and C2 in Fig. 1c show no clear oscillation series up to 2.3 T (C2 has a small kink near 0.7 T). The derivative or background-subtracted data are in Fig. S1, not supplied, and no density is given for these samples, so that they are "low-density" rests on ρ(T) alone.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 1c; Fig. S1 missing
- **Would settle it:** Supply Fig. S1 and Hall densities for B1, C1, C2.
- **Summary:** Evidence is in Fig. S1 and densities are not given.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03
- Registry changes made in this phase: none
