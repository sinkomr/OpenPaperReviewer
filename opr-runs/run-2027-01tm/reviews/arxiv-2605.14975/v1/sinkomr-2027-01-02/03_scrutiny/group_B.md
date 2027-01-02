# Phase 3: Group B, MOKE measurement and its origin

### B-01: Linearity implies no heating

**Claim (verbatim).** "Both θK and ηK linearly increase with j, suggesting that effects due to current-induced heating is negligible." (p. 3; Fig. 3b,c)

**Internal evidence.** Fig. 3b,c: θK rises and ηK falls linearly up to j ≈ 0.28 × 10^4 A/cm^2.

**Literature.** Ref. 5 saw nonlinearity from Joule heating in Pt and V at higher currents [C-001].

**Alternatives.** Peltier or thermoelectric terms are odd in current; at the centre of a long wire they should be small.

**Standard practice.** Only a representative device is shown (P-17).

**Strongest reading.** Quadratic heating is not visible in the Bi data shown; the wording 'increase' for ηK should be 'vary'.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c
- **Would settle it:** j dependence for all compositions, and a second-harmonic or resistance-change check.
- **Summary:** Linearity is shown for one Bi device; ηK decreases with j, and linearity does not exclude heat effects that are themselves linear in current.

### B-02: Largest in Bi and falls with x

**Claim (verbatim).** "The MOKE signal is found to be the largest in pure Bi (x = 0), ... and decreases monotonically with increasing Sb concentration." (Abstract; Fig. 4a; summary)

**Internal evidence.** Fig. 4a shows two devices for each of four compositions with no overlap between compositions. The drop is about 30-fold, far larger than the device-to-device spread (up to 1.5×). Fig. 6 shows a flat signal across the Bi wire that vanishes off it, so it is tied to the current-carrying film.

**Literature.** No outside source is needed.

**Alternatives.** The Bi films have ρ about 3400–4600 µΩ cm; ref. 23 excluded sputtered pure Bi because island morphology could make current flow non-uniform [C-004]. These films are MBE-grown and no morphology is shown. Non-uniform flow would affect the value for Bi more than the ordering.

**Standard practice.** Composition is not measured and no error bars are drawn (P-21, P-28); neither changes a 30-fold trend.

**Strongest reading.** The per-current-density signal is largest in these Bi films and falls with x over x = 0–0.28.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** All eight devices follow the trend: about 13.5 and 8.9 for Bi down to 0.38 and 0.34 at x = 0.28 (10^-3 nrad cm^2/A).

### B-03: Four orders above transition metals

**Claim (verbatim).** "exceeding that of transition metals by nearly four orders of magnitude" (Abstract; summary)

**Internal evidence.** From read values, log10(Bi/Pt) = 4.25–4.43 and log10(Bi/V) = 3.78–3.96.

**Literature.** Ref. 5 Fig. 3 gives |θK+iηK|/j of about 0.25–0.5 for Pt and 0.5–1.5 for V in units of 10^-10 nrad/(A/m^2), i.e. 2.5–15 × 10^-7 nrad cm^2/A, matching the plotted points [C-001]. It used the same 633 nm, ~45° geometry. It notes that its Pt θK is smaller than in earlier reports.

**Alternatives.** Per unit applied electric field the ratio would be about 200 times smaller, because ρ differs that much; the claim is per current density as plotted.

**Standard practice.** Only Pt and V stand for 'transition metals'.

**Strongest reading.** Nearly four orders, relative to Pt and V as measured in ref. 5.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b; C-001
- **Summary:** Bi over Pt is about 10^4.3–10^4.4 and over thick-film V about 10^3.8–10^4.0 per unit current density.

### B-04: Negligible Oersted contribution

**Check.** Fig. 6b: θK ≈ 76 nrad and ηK ≈ −21 nrad are flat across the ~400 µm wire with no antisymmetric part at the edges.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6b
- **Summary:** An Oersted-field signal would be odd across the wire; the measured θK and ηK profiles are flat and even.

### B-05: s/p test of electro-optic effect

**Claim (verbatim).** "We find that the MOKE signal does not change its sign when we change the incident light polarization from s to p, which indicates that contribution from the intrinsic electro-optic effect is small" (pp. 5–6)

**Internal evidence.** No figure, value or device is given.

**Literature.** Ref. 47 calculates for Pt that the surface Pockels (intrinsic electro-optic) effect gives opposite θK for s and p, while the orbital Edelstein part gives similar values [C-008]. So equal signs indicate only that the opposite-sign part does not dominate; 'small' needs the magnitudes.

**Alternatives.** Extrinsic electro-optic terms remain, as the paper says (p. 6).

**Standard practice.** Showing the data is the minimum (P-25).

**Strongest reading.** As reported, the intrinsic electro-optic part does not dominate; this cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 5–6; C-008
- **Would settle it:** θK and ηK versus j for s and p incidence on the same devices, for at least Bi and one alloy.
- **Summary:** The s- and p-polarization data are not shown, so neither the sign nor the relative size can be checked; this is the only test offered against a non-spin origin.

### B-06: Signal is SHE spin accumulation

**Claim (verbatim).** "As current is passed along the Hall bar, spin Hall effect of Bi1−x Sbx induces spin accumulation at the film surface, which is detected" (Fig. 1 caption; p. 2)

**Internal evidence.** The signal is current-linear and uniform across the wire. Any current-induced optical effect of a conducting film would do the same.

**Literature.** Ref. 5 used thickness dependence to test the model and extract diffusion lengths, and needed adjusted ac conductivities [C-001]. Ref. 47 finds electro-optic and orbital terms of comparable size in Pt [C-008].

**Alternatives.** Orbital accumulation (the paper's own Appendix gives it comparable weight at x = 0), extrinsic electro-optic response (named open on p. 6).

**Standard practice.** Thickness dependence is the usual test (P-24).

**Strongest reading.** A current-induced Kerr signal is measured; spin Hall accumulation is a plausible but assumed source.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1, pp. 5–6; C-001; C-008
- **Would settle it:** A thickness series spanning the spin diffusion length, with s and p data, for Bi and one alloy.
- **Summary:** No measurement separates spin accumulation from orbital accumulation or electro-optic terms: no thickness series, magnetic-field test or shown polarization data.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-02, B-05
- Registry changes made in this phase: none
