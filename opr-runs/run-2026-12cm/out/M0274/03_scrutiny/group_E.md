# Group E: Micromagnetic simulation

### E-01: Simulation parameters come from the loops

**Check.** Ms matches the Fig. 5d moment divided by 0.283 cm^2 x 100 nm (197 uemu gives 69.6 kA/m; 154 gives 54.4). Ku1 = 29.8 and 16.1 kJ/m^3 with a perpendicular axis exceed mu0 Ms^2/2 = 3.1 and 1.9 kJ/m^3 by about a factor 9, so the model is strongly perpendicular. The loops (C-02) show the reverse. 2Ku/(mu0 Ms) = 8.5 kOe and 5.9 kOe, comparable to the out-of-plane saturation field, which would be a hard-axis field. Dbulk, alpha and pol are taken from ref. 34, not from Fig. 5; Aex is unexplained. D = 3 mJ/m^2 is about 4.6 times the threshold Dc = 4 sqrt(A K_eff)/pi = 0.66 mJ/m^2 [C-008] (x = 0.22), so the simulated stripes would be DMI spirals with period about 4 pi A / D = 42 nm (C-008 derives the threshold for interfacial DMI; applying the same form to the bulk DMI used here is this review's assumption). No DMI measurement or reason for bulk DMI in these films is given.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5a, 5b; C-008
- **Would settle it:** Re-run with K_eff from the measured loops, measured thickness and D = 0 (or a measured D).
- **Summary:** Positive (perpendicular) Ku is used although the loops show an in-plane easy axis.

### E-02: Films are about 100 nm thick

**Check.** No thickness measurement is reported. From Fig. 1b, -1.10 V passes about 1.2 mA for about 26 s: Q = 31 mC, n = Q/2F = 1.6e-7 mol of Co, mass 9.5 ug, volume 1.07e-6 cm^3, thickness 38 nm over 0.283 cm^2 at 100 % current efficiency. The other transients pass similar charge (about 30-35 mC), which even as Tb-Co metal gives at most about 40-70 nm of dense metal (porosity would add to the height). The TEM sections show dark film about 10-20 nm thick (read from scale bars; one region each, imaged film not identified). Hydroxide formed by precipitation would add thickness not counted by charge, but would not be the magnetic metal modelled.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, Fig. 3b,e,g
- **Would settle it:** Profilometry or cross-section thickness for each film.
- **Summary:** Deposition charge and the TEM sections indicate far thinner films than 100 nm.

### E-03: Simulated stripes meet at mound tops

**Check.** Fig. 7c shows two examples; no count of mounds with and without such junctions is given. It is a property of this model (E-01) on a 40 nm scale, an order of magnitude below the experimental domains, so it does not transfer to the films.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Fig. 7c, 7d
- **Would settle it:** Statistics over all mounds, for a model with parameters matched to the data.
- **Summary:** Shown for two hand-picked mounds of a model with unsupported parameters.

### E-04: Smoothed colour luminance approximates MFM

**Check.** The procedure converts the RGB colours of a rendered top view to 0.299R + 0.587G + 0.114B. The value then depends on the colour map, not on div M or the stray field at the lift height that MFM senses. MuMax3 can output stray fields directly. No test against a proper MFM calculation is given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III.D, luminance formula
- **Would settle it:** Compute the MFM phase from the simulated stray field at the 100 nm lift height.
- **Summary:** Luminance of a colour-coded magnetization image has no physical relation to stray-field gradient.

### E-05: Simulations reproduce and validate the experiment

**Claim (verbatim).** "it is evident that the coarse-grained domains obtained in the simulations share similar dimensions and overall morphological shapes as the experimental ones." (Sec. III.D, p.7-8; abstract "validated by")

**Internal evidence.** r = 0.14(4) (x = 0.28) and -0.06(5) (x = 0.22); the text calls this low or nonexistent and attributes it to a shift without showing that shifting fixes it. Visual similarity of blob size in Fig. 8 is set by the moving-average window, which is not stated.

**Reply considered.** The sentence speaks of dimensions and shapes, not pixel-by-pixel agreement, and the text blames a spatial shift for the low r. No shifted comparison is given, and in Fig. 8 itself the processed simulations (b, e) show elongated bands while the MFM crops (c, f) show compact blobs. That judgement is by eye, hence Medium confidence.

**Alternatives.** Any smoothed image of comparable blur would look as similar.

**Standard practice.** A stated metric against a null, with physical MFM computation (P-12).

**Strongest reading.** Smoothed renderings and MFM crops both show blobs; agreement is not demonstrated.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-01, E-04
- **Basis:** paper: Sec. III.D, r = 0.14(4) and -0.06(5); Fig. 8
- **Would settle it:** A comparison of computed MFM phase with data that beats a shuffled-topography null.
- **Summary:** r is 0.14 and -0.06, Fig. 8 shows bands against blobs, and the model inputs are unsupported.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05
- Registry changes made in this phase: none
