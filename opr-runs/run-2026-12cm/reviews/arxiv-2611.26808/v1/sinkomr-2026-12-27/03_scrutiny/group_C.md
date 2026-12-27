# Group C

### C-01: Periodicity nearly constant

**Check.** Fig. 4(a): ROI 1 stays near 6.0 µm from about −0.1 to 0.15 kA/m; ROI 2 is 5.0 µm only within about ±0.08 and jumps to 13 µm between 0.08 and 0.19 kA/m. The plateaus take a few discrete values, as FFT bins do, and the 0.5–0.8 µm values in saturation are noise, not domains. The FFT field of view and peak finding are not described (P-8).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)
- **Would settle it:** Radial spectra with peak fits at each field.
- **Summary:** Constant near zero field only; one region jumps to 13 µm before saturation.

### C-02: Sharp-wall D

**Claim (verbatim).** "…the measured zero-field periodicity of 5.6 ± 0.2 µm yields a DMI magnitude of 0.95 ± 0.16 mJ/m2 ." (Sec. III B, p. 4)

**Internal evidence.** Recomputed: with a half-period of 2.8 µm, t = 0.397 nm and Ms = 1650 kA/m, σDW = 3.86 mJ/m2, σ0 = 4 sqrt(A Keff) = 6.84 mJ/m2, D = 0.95 mJ/m2. Agrees. Keff = 106.28 kJ/m3 comes from loops in which magnetization is per nominal 0.7 nm (Fig. 1(c),(d)), while A, Ms and t refer to the 0.397 nm live layer. Per live volume Keff would be 106.28 × 0.7/0.397 = 187 kJ/m3 and D = 1.66 mJ/m2. This assumes Keff was integrated from the Fig. 1 magnetization units; the paper does not say. A rough area from the digitized 0.3 nm IP loop, in those units, is about 130 kJ/m3, which fits that reading better than 106 being per live volume (that would put it near 230). The other consistent set (Ms = 936, t = 0.7 nm, Keff = 106) gives 1.53 here.

**Literature.** The dipolar constant matches [C-006].

**Alternatives.** The periods of the two regions (5.0, 6.0 µm) change D by under 0.05 mJ/m2.

**Standard practice.** Parameters should refer to one magnetic volume, with A and t uncertainty propagated (P-4, P-21).

**Strongest reading.** The formula gives 0.95 mJ/m2 for the inputs as entered.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III B, Figs. 1(c), 1(d), S2
- **Would settle it:** State the volume used for Keff and recompute all domain-based values with one convention.
- **Summary:** The arithmetic reproduces, but Keff appears to be per nominal volume and the other inputs per live volume; consistent inputs give about 1.5 to 1.7.

### C-03: Finite-wall-width D

**Claim (verbatim).** "Under these assumptions and using the bulk exchange stiffness of Aex = 27.5 pJ/m [35], we obtain a DMI magnitude of 1.60 ± 0.22 mJ/m2 ." (Sec. III B, p. 5, Eq. (2), Figs. S7)

**Internal evidence.** I re-implemented Eqs. S8–S10 and solved for the D that puts the energy minimum at 5.64 µm: 1.70 mJ/m2 with the wall width minimized (1.93 with Δ fixed at 9.6 nm), close to 1.60±0.22. With Keff per live volume (187 kJ/m3, see C-02) the same calculation gives 2.37 mJ/m2, and with Ms = 936 kA/m, t = 0.7 nm (the diluted-Ms reading) 1.91, against BLS 0.85 for that Ms. The printed Δ = 9.6 nm does not follow from Eq. (S5), which gives 15.1 nm with the stated values.

**Literature.** The model is Lemesh et al.'s [C-007], applied to DMI extraction by Agrawal et al. [C-008] (abstracts only). The cited 27.5 pJ/m "bulk" value [C-010, C-011] was not verified.

**Alternatives.** The value moves with A: Fig. 6(b) shows about 0.7 mJ/m2 at 10 pJ/m.

**Standard practice.** Uncertainty origin not stated; A not propagated (P-4).

**Strongest reading.** For A = 27.5 pJ/m and Keff = 106 kJ/m3 as entered, the model gives 1.6–1.7 mJ/m2.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III B, Eqs. S5, S8–S10, Fig. 6(b)
- **Would settle it:** Consistent-volume inputs and an independent A for this film.
- **Summary:** Reproduces only for the chosen A and a Keff that seems referred to the nominal volume.

## Group C summary

- Verdicts: 0 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03
- Registry changes made in this phase: none
