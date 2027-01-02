# Phase 3: Group B, Bulk superconducting properties

### B-01: Bulk type-II superconductivity

**Check.** Zero resistance at 3.75 K onset, diamagnetic onset at 3.64 K and a specific-heat jump at 3.57 K, with an M–H loop typical of pinned type-II behaviour. The spread of Tc values is the usual one between probes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(c), 1(d), 1(f)
- **Summary:** Zero resistance, diamagnetism and a heat-capacity jump agree.

### B-02: Superconducting volume fraction

**Claim (verbatim).** "A strong diamagnetic transition in ZFCW below 3.64(1) K is shown in Fig. 1(d), having ∼ 100% superconducting volume fraction" (SM, Magnetization)

**Internal evidence.** With Z = 4, M = 404.1 g/mol and V = 179.89 Å³ the density is 14.92 g/cm³. M = −0.105 emu/g at 10 Oe gives χ = −0.105 × 14.92 / 10 = −0.157 emu cm⁻³ Oe⁻¹, so 4πχ = −1.97. Full shielding of an ellipsoid with demagnetizing factor N gives −1/(1−N), so the value needs N ≈ 0.49 (a sphere gives −1.5). The low-field inset of Fig. S1(b) also implies |4πχ| above 1.

**Alternatives.** A flat sample in a perpendicular field (large N), or a mass or field error. The paper gives neither geometry nor correction.

**Standard practice.** State the shape, apply the demagnetization correction and quote the corrected fraction.

**Strongest reading.** Shielding is consistent with a large superconducting fraction; the number 100 % is not derived. Bulk superconductivity rests also on the heat capacity (B-01).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(d), lattice constants p.14
- **Would settle it:** Sample dimensions, mass and field calibration with the corrected χ.
- **Summary:** The plotted signal is about twice full shielding with no demagnetization correction stated.

### B-03: Critical fields

**Claim (verbatim).** "The upper critical field Hc2 (0) was determined to be 1.18(1) T from resistivity and 0.90(1) T from magnetization" (Sec. II a, Fig. 1(e))

**Internal evidence.** Data extend down to T/Tc ≈ 0.5, and Hc2(0) is the extrapolation of Hc2(0)(1−t²)/(1+t²). The quoted ±0.01 T is the fit error of one chosen form and excludes the choice of form and of transition criterion (not stated). The 0.28 T difference between the two probes shows the size of that systematic.

**Alternatives.** Another interpolation form or criterion would move Hc2(0) by far more than 0.01 T.

**Standard practice.** State the criterion and an uncertainty that includes model choice (P-2).

**Strongest reading.** Hc2(0) is of order 1 T, between about 0.9 and 1.2 T by this extrapolation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(e); SM Eq. 7
- **Would settle it:** Hc2 data to lower temperature, with the criterion stated.
- **Summary:** Values are model extrapolations from T/Tc ≥ 0.5; ±0.01 T reflects the fit only.

### B-04: Orbital-limited upper critical field

**Claim (verbatim).** "the low Maki parameter (αm = 0.14(1)) indicates that the upper critical field is primarily governed by the orbital limiting effect rather than the Pauli limiting effect" (Sec. II a)

**Internal evidence.** HcP = 1.86 × 3.64 = 6.77 T, far above 0.9–1.2 T, so Pauli limiting is weak. The paper's orbital limit is 0.67(5) T, below both measured Hc2(0) values (0.90, 1.18 T), which is not discussed. With the fitted form (1−t²)/(1+t²) the slope at Tc is −Hc2(0)/Tc, so 0.693 × slope × Tc is 0.69 Hc2(0) by construction (0.62 T and 0.82 T).

**Alternatives.** Multiband or clean-limit behaviour, or an extrapolation form that overshoots.

**Standard practice.** Compare the orbital estimate with the measured value and explain any excess.

**Strongest reading.** Pauli pair breaking is not what limits Hc2. The orbital estimate used does not account for the measured value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM Eqs. 7–8
- **Would settle it:** Low-temperature Hc2(T) and a two-band or clean-limit analysis.
- **Summary:** Pauli limiting is weak, but the measured Hc2(0) exceeds the paper's own orbital limit.

### B-05: Characteristic lengths

**Claim (verbatim).** "These critical field values yield a GL coherence length ξGL of 19.03(1) nm and a penetration depth λGL of 198.81(1) nm" (Sec. II a)

**Internal evidence.** Φ0/(2πξ²) gives ξ = 19.12 nm for 0.90 T and 16.70 nm for 1.18 T, so only the magnetization value was used, unstated. Hc1 = 10.27 mT is recovered from λ = 198.81 nm and ξ = 19.03 nm. κ = 198.81/19.03 = 10.45 (printed 10.40). Uncertainties of 0.01 nm are not compatible with a 25 % spread in Hc2 between probes, and λµSR = 293 nm differs by 48 % (the paper notes this).

**Standard practice.** Say which Hc2 enters and propagate realistic errors (P-2).

**Strongest reading.** ξ is about 17–19 nm and λ about 200–300 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM p.15, Table S1
- **Would settle it:** A statement of inputs and propagated uncertainties.
- **Summary:** ξ follows from the magnetization Hc2 only, and the quoted uncertainties are far too small.

### B-06: Single isotropic gap from heat capacity

**Check.** The curve follows Cel from about 0.2 K to 3 K, with near-zero Cel at low temperature. The jump of the fitted curve, (51.8 − 22.5)/22.5 ≈ 1.30, agrees with the stated 1.29. The data near Tc are broadened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(f)
- **Summary:** The single-gap curve follows the data to low temperature; the jump matches.

### B-07: Sommerfeld coefficient

**Claim (verbatim).** "The obtained values corresponding to the coefficient are given as γn = 6.30(4) mJmol−1 K−2" (SM, Specific Heat)

**Internal evidence.** Read at 1000 dpi, the fitted line of the inset reaches T² = 0 at 6.8 ± 0.2 mJ mol⁻¹ K⁻² (ticks at 0 and 10 used). The text gives 6.30(4), about 8 % lower. β5 = 0.001(1) is also consistent with zero, so the quoted error on γn cannot include the choice of lattice terms.

**Alternatives.** A drawing offset, or a fit different from the one plotted.

**Standard practice.** The plotted fit and the quoted parameters agree (P-6).

**Strongest reading.** γn is about 6.3–6.8 mJ mol⁻¹ K⁻².

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(f) inset
- **Would settle it:** The fit range and parameters behind the plotted line.
- **Summary:** The plotted Debye fit meets T² = 0 near 6.8, not 6.30(4).

### B-08: Weak-coupling electron–phonon estimate

**Check.** With ΘD = 318 K, Tc = 3.64 K and µ* = 0.13, Eq. 9 gives 0.577. The value depends on the assumed µ*.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SM Eq. 9
- **Summary:** Recomputes to 0.58 for µ* = 0.13.

## Group B summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03, B-06, B-07
- Registry changes made in this phase: none
