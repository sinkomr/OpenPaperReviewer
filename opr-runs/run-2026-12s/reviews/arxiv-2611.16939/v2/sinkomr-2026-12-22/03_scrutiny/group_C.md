# Group C: Knight shift and susceptibility

### C-01: 2 K shifts as chemical shift

**Claim (verbatim).** "the residual shifts at 2 K are solely attributable to the chemical shifts."

**Internal evidence.** Shifts are flat below about 30 K (Figs. 2c, 3c). Flatness shows that the spin shift stops changing, not that it is zero. K(2 K) = 0 is then built into every later quantity.

**Literature.** In-plane susceptibility in [C-001] also tends to about zero, which makes a small residual plausible.

**Alternatives.** A temperature-independent spin or Van Vleck contribution would be absorbed into the reference.

**Standard practice.** P-3: an independent chemical-shift determination.

**Strongest reading.** The T-dependent part of the Knight shift relative to 2 K is measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III C; C-001
- **Would settle it:** An independent chemical-shift tensor for BETS.
- **Summary:** The zero of the Knight shift is assumed.

### C-02: sinusoidal fit

**Claim (verbatim).** "The data exhibit clear sinusoidal behavior and are well fitted by the above expression."

**Internal evidence.** A and C fit closely. The B site departs from the curve by up to about 50 ppm, including negative values near −104° that the fit does not reach (Fig. 6). No uncertainties on Table I.

**Literature.** None.

**Alternatives.** Line assignment errors in overlapped spectra, or a non-uniaxial tensor (ET tensors are slightly non-uniaxial [C-002]).

**Standard practice.** P-2: fit uncertainties and residuals.

**Strongest reading.** A and C are well described; B only roughly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6, Table I
- **Would settle it:** A three-parameter (non-uniaxial) tensor fit with residuals.
- **Summary:** B-site residuals are large and no uncertainties are given.

### C-03: site-independent coupling

**Claim (verbatim).** "The ratios Kiso/Kaniso are nearly identical for all three sites, which suggests that the hyperfine coupling constants are approximately independent of the molecular sites."

**Internal evidence.** Equal Kaniso/Kiso means only that the anisotropy relative to the isotropic part is alike: a common factor on one site's coupling cancels in the ratio. It says nothing about equal magnitudes. The paper adds that the constant is set by the molecular orbital and is not largely site-dependent (Sec. III C); that is a reasonable first approximation, which [28] also used for its ab-plane analysis of ET [C-002], but it does not follow from the ratios.

**Literature.** In the ET salt the isotropic couplings are 3.54, 2.80 and 4.29 kOe/µB for A, B, C while being of similar anisotropic size [C-002, Table II]; [3] also uses site-specific constants [C-003].

**Alternatives.** Differences in Kiso between sites may come from coupling or from susceptibility; the data at one temperature cannot separate them.

**Standard practice.** P-11.

**Strongest reading.** The three sites have similar tensor shape, and equal couplings are an assumption. ET-like differences (about ±10 % at the angles used) would not remove the low B-site value or C above A at intermediate temperatures; what they do to the C–A order near room temperature is judged under C-08.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I; C-002
- **Would settle it:** Site-resolved K–χ analysis, or calculated coupling tensors for BETS.
- **Summary:** Equal ratios do not imply equal coupling constants.

### C-04: B-site axis offset

**Claim (verbatim).** "small but finite deviations are observed for the B site, suggesting the presence of additional contributions to the local hyperfine field"

**Internal evidence.** θ0 = −12° for B, from the fit that has the largest residuals (C-02). Exchange fields are proposed without estimate.

**Literature.** None.

**Alternatives.** Chemical-shift reference error, line mis-assignment, or a site tensor whose axes differ from molecular axes.

**Standard practice.** No uncertainty on θ0 (P-2).

**Strongest reading.** The B fit needs an offset.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, Table I
- **Would settle it:** Uncertainty on θ0 and a calculated B-site tensor.
- **Summary:** The proposed cause is not tested.

### C-05: hyperfine constants

**Claim (verbatim).** "The linear fits yield Aiso = 3.66 kOe/µB and Aaniso = 3.39 kOe/µB."

**Internal evidence.** The bulk χ in Fig. 7 has no stated field direction, mole definition or core/background correction. It is negative below about 130 K, has a minimum near 40 K and spans ≈7.5e-4 emu/mol. The slope converts to the quoted A only if the sum over the four molecules equals χ per mole; that is, if the paper's mole is the unit cell (two formula units); if it is one formula unit, A would be half (calculation: slope 0.65 mol/emu × N_AµB = 3.6 kOe/µB, or 1.8 kOe/µB if the sum equals 2χ).

**Literature.** [C-001] measured this compound by field direction: the in-plane (spin) curve falls monotonically to about zero with ≈2.8e-4 emu/mol at 300 K; the large negative values and the minimum are strongest for field along c, where they are attributed to orbital diamagnetism, and appear also in the powder curve. Taking the in-plane span as about 3e-4 emu per mole of formula unit (mole not defined there; values read by eye from Fig. 2a) gives Aiso ≈ 5 and Aaniso ≈ 4.7 kOe/µB (calculation: 530 and 495 ppm × 5585 / (2 × 3e-4)). The in-plane curve is also proportional to the measured shift (value at 100 K over value at 295 K about 0.5 for both).

**Alternatives.** The paper's curve may contain orbital diamagnetism or be a different sample form; nothing rules this out. A temperature-independent core term would shift the curve without changing the slope, so it does not by itself affect A. If the paper's mole is one formula unit, its curve spans more than twice any curve in [C-001], so the lower value of 1.8 is the less likely reading.

**Standard practice.** P-2, P-10.

**Strongest reading.** K(T) and the measured bulk curve are roughly linear in each other above 45 K; the absolute coupling constants are not fixed (published in-plane data would raise them by about 1.4).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; C-001; C-002
- **Would settle it:** The SQUID field direction, units and corrections, and a K–χ fit against the in-plane spin susceptibility.
- **Summary:** The calibration susceptibility is unspecified and disagrees with published data for the compound.

### C-06: comparison with ET couplings

**Claim (verbatim).** "While the isotropic component is similar between the two compounds, the anisotropic component is substantially reduced in α-(BETS)2I3."

**Internal evidence.** Compares C-05 with ET averages. Both BETS numbers scale with the unfixed calibration.

**Literature.** ET values match the averages of [28] Table II [C-002].

**Alternatives.** A factor in the BETS calibration would change both comparisons: with the in-plane data of [C-001] (C-05), Aaniso ≈ 4.7 is close to ET's 4.82 and Aiso ≈ 5 is well above 3.54, the reverse of the stated comparison.

**Standard practice.** P-10.

**Strongest reading.** The BETS ratio Aaniso/Aiso (≈0.93) is lower than the ET ratio (≈1.36).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Sec. III C; C-001; C-002
- **Would settle it:** Resolving C-05.
- **Summary:** The absolute comparison rests on an unfixed calibration.

### C-07: source of ET values

**Claim (verbatim).** "those reported for α-(ET)2I3, for which Aiso = 3.54 kOe/µB and Aaniso = 4.82 kOe/µB [6]."

**Internal evidence.** Asserted by citation.

**Literature.** The numbers equal the three-site averages of [28] Table II [C-002]. [6] is a review of transport; only its abstract was read [C-008].

**Alternatives.** None.

**Standard practice.** Cite the source of the numbers.

**Strongest reading.** The values are correct as ET averages from NMR.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-002; C-008
- **Would settle it:** The page of [6] that gives these values, or citing [28].
- **Summary:** Values trace to [28]; [6] appears to be the wrong reference.

### C-08: site ordering at all temperatures

**Claim (verbatim).** "The relation of χC > χA > χB is maintained from ambient temperature down to 2 K."

**Internal evidence.** Fig. 8(a): B is clearly lowest above 45 K; C/A ≈1.5 at 100 K and ≈1.08 at 295 K (4.3 vs 3.97). Below about 30 K all three are about zero, and Fig. 8(b) shows B slightly positive near 20–30 K, so no ordering is resolved there. No error bars. The ordering assumes common coupling constants (C-03); applying ET-like site factors (A 1.01, B 0.89, C 1.09 relative to the average at the angles used, calculation from [C-002] Table II) leaves C ≈ A at 295 K.

**Literature.** 77Se NMR reported the same ordering for this compound [C-005], which supports it independently of this calibration.

**Alternatives.** Site-dependent coupling could mimic part of the C–A difference.

**Standard practice.** P-2, P-11.

**Strongest reading.** χB is the smallest, and χC exceeds χA at intermediate temperatures; the ordering down to 2 K and the margin at room temperature are not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; C-002; C-005
- **Would settle it:** Error bars and site-specific coupling constants for BETS.
- **Summary:** Ordering holds at intermediate T; at 2 K all values are about zero.

### C-09: susceptibility approaches zero

**Claim (verbatim).** "All three susceptibilities gradually decrease upon cooling. ... all of them approach zero at low temperatures."

**Internal evidence.** The decrease is shown. The zero at low T follows from using 2 K as reference (C-01).

**Literature.** In-plane susceptibility in [C-001] falls to about zero, consistent.

**Alternatives.** A residual T-independent spin shift.

**Standard practice.** P-3.

**Strongest reading.** The spin shift falls strongly and is flat below about 30 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III C, Fig. 8; C-001
- **Would settle it:** An independent chemical-shift reference.
- **Summary:** The approach to zero is partly by construction.

### C-10: no negative B-site value

**Check.** Fig. 8(b): |χB| ≤ 0.03e-5 µB/kOe below 90 K, against ET's excursion to −0.13 near 40 K [C-003]. A non-monotonic dip of ET size would show despite the 2 K reference; the calibration factor cannot turn zero into −0.13.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No ET-like negative excursion relative to 2 K.

## Group C summary

- Verdicts: 1 Supported, 5 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-05, C-08, C-09, C-10
- Registry changes made in this phase: none
