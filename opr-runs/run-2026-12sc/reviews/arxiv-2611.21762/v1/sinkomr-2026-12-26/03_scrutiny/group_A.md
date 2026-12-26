# Phase 3: Group A, Devices, exposure and fluence

### A-01: Unirradiated controls

**Claim (verbatim).** "Two nominally identical unirradiated devices were characterized over the same time interval and used as controls to provide a reference for measurement variability." (Sec. I, p. 2; Sec. II-B)

**Internal evidence.** Controls were measured (Figs. 4c,d, 5). They are two devices, and Sec. II-B says the chip was diced into two halves of two devices each before two devices were put under the source, which suggests, without saying so, that one half was irradiated and the other kept. How halves and devices were assigned is not stated.

**Literature.** None cited.

**Alternatives.** A difference between the chip halves (handling, storage, film) cannot be told from irradiation.

**Standard practice.** A control was included, which is sound (P-6). Two per group gives little measure of spread (P-20); assignment is not described (P-7).

**Strongest reading.** Controls exist and give a rough, two-device indication of repeatability.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II-B
- **Would settle it:** Repeated cooldowns of several unirradiated devices, with controls drawn from the same chip half as irradiated devices.
- **Summary:** Controls exist but are only two, apparently from the other chip half; assignment is not described.

### A-02: Estimated fluence

**Claim (verbatim).** "Using the experimental parameters gives an estimated local alpha-particle fluence of Φα = 1.27 × 10^12 alpha/cm^2 at the sample." (Sec. II-B, p. 3)

**Internal evidence.** Recomputed with a 1 cm x 2 cm area, d = 0.85 cm, on-axis point: solid angle = 4 arctan(ab/(2d sqrt(4d^2+a^2+b^2))) = 1.587 sr, so f = solid angle/2π = 0.2525. A0/As = 1.85e7 Bq / 2 cm^2. Exposure integral for 200 h with T1/2 = 138.4 d: 7.05e5 s. Product: 1.65e12 cm^-2 before decay since calibration. The quoted 1.27e12 needs exp(-λ t_elapsed) = 0.77, t_elapsed about 52 d, which is not stated. Eq. (1) divides by 2π: it sends the whole nameplate activity into the forward hemisphere. A source of activity A0 emits into 4π; alphas emitted into the backing do not reach the sample, so the geometric factor is solid angle/4π unless the rating is a 2π surface emission, which the paper does not say. That halves the fluence. Self-absorption and the Au and Ag foils, which Sec. II-B says are not modelled, would reduce it further. The area is a visual estimate.

**Literature.** The source page [40] could not be opened [C-005].

**Alternatives.** The quoted value is right only if 500 µCi denotes forward (2π) surface emission at the calibration date; nothing in the paper shows that.

**Standard practice.** Dosimetry or a detector measurement of the flux at the sample position would be normal (P-24). No uncertainty is given (P-3).

**Strongest reading.** An order-of-magnitude upper estimate: of order 6e11 cm^-2 or less for an isotropic 500 µCi source with the stated t_elapsed implied.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II-B, Eq. (1)
- **Would settle it:** A measured alpha flux at 8.5 mm from this source (surface-barrier or PIPS detector), with the source certificate and calibration date.
- **Summary:** Forward-hemisphere normalization doubles the fluence of an isotropic source; area is a visual estimate and t_elapsed is unstated.

### A-03: Replacing the air gap by the mean surface energy changes little for a thin entrance layer.

**Check.** Stopping in a 5 nm entrance layer varies slowly with energy near 4.5 MeV, and the two codes' dose profiles agree near the surface (Fig. 3a). Oblique incidence, not modelled in either, is a separate matter (P-25).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; Sec. II-C
- **Summary:** Replacing the air gap by the mean surface energy changes little for a thin entrance layer.

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02
- Registry changes made in this phase: none
