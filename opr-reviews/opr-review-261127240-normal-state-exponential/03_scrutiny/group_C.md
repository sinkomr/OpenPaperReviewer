# Group C: Zero-field vs 80 mT relaxation

Re-read before this group: Sec. III.B, Fig. 3 (viewed at 100 dpi), Table I, Fig. 4 (80 mT curves), Fig. 5, Sec. IV.B.1 (ZF/TF amplitude argument), Sec. IV.C.

### C-01: Quantitatively similar exponential relaxation at 80 mT

**Claim (verbatim).** "More importantly, in transverse-field µSR measurements we find a quantitatively similar exponential relaxation in a field of 80 mT applied along the crystallographic c axis." (Abstract; Sec. III.B)

**Internal evidence.** Fig. 3 shows, for each of A, B and C, ΛTF,80mT rising on cooling from a plateau with the same shape as ΛZF. Onsets agree (C-02) and the amplitude is about two-thirds of the ZF amplitude (C-03). The 80 mT curves are the same data that appear in Figs. 4 and 5; within each figure the panels for different samples show visibly different data (P-6). The fit model for TF spectra (how a Gaussian nuclear term, background and the exponential are combined) is in the SI (P-26), so whether ΛTF is free of correlation with a Gaussian term cannot be checked.

**Literature.** No outside source bears on the observation.

**Alternatives.** Artefacts of a TF fit (trade-off between Gaussian and exponential terms as the line narrows or broadens) would not naturally reproduce the ZF onset temperature in three samples.

**Standard practice.** P-11: two geometries on the same samples; good practice.

**Strongest reading.** As stated, with "quantitatively similar" meaning the same onset and temperature dependence and an amplitude reduced by ~30%.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3, Table I

### C-02: Similar onset temperatures

**Check.** Table I: TΛZF vs TΛTF,80mT = 1.14(6) vs 1.15(7) (A), 1.04(6) vs 1.06(7) (B), 1.14(6) vs 1.07(6) (C). Differences 0.01, 0.02 and 0.07 K, all within the combined uncertainties (≈0.09 K). Both use the same fixed n (B-03), so a shift of TΛ with n would move both together; the comparison is robust to that choice.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-03: ΔΛZF/ΔΛTF,80mT ≈ 1.4-1.5

**Check.** Read from Fig. 3 (low-temperature fit value minus plateau): A, ZF 0.044-0.017 = 0.027, TF 0.033-0.0145 = 0.019, ratio ≈ 1.4; B, ZF 0.062-0.031 = 0.031, TF 0.041-0.019 = 0.022, ratio ≈ 1.4; C, ZF 0.053-0.012 = 0.041, TF 0.039-0.012 = 0.027, ratio ≈ 1.5. Agrees with the paper. Fit amplitudes and their errors are not tabulated (P-21), so the uncertainty of the ratio is unknown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-04: Λ finite above TΛ

**Check.** Fig. 3: plateaus of ≈0.012-0.031 µs^-1 (ZF) and ≈0.012-0.019 µs^-1 (TF 80 mT) above TΛ in all three samples. Directly visible.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-05: The finite relaxation above TΛ shows a pre-existing channel that is enhanced below TΛ

**Claim (verbatim).** "The presence of this finite relaxation above the apparent onset temperature indicates that the underlying relaxation channel is already present in the normal state. The increase below TΛ therefore reflects an enhancement or slowing down of a pre-existing channel, rather than the sudden appearance of a completely new contribution." (Sec. III.B, p. 5)

**Internal evidence.** A finite Λ0 above TΛ is present in every ZF-µSR data set on Sr2RuO4 (Fig. 1 sources fit it as Λ0). Its existence does not show that the enhancement below TΛ comes from the same channel: Λ0 could be a different, temperature-independent contribution (nuclear, or from muons near impurity phases) on which a new contribution appears below TΛ. Fig. 3 itself fits the data with Eq. (1), which has a sharp onset at TΛ and is constant above it, i.e. the paper's own fit describes the "sudden appearance" picture. The "weak but systematic decrease" of ΛTF above TΛ is visible as a slight downward drift in all three samples (e.g. sample A from ≈0.0165 µs^-1 at 1.2 K to ≈0.012-0.014 µs^-1 at 1.75-2 K), comparable to the point-to-point scatter and over less than a factor of two in temperature; ΛZF shows no such drift.

**Literature.** Ref. [22] [C-004] argues the opposite: that "the onset of enhanced muon spin relaxation is sharp; it is a transition rather than a crossover", distinguishing it from fluctuating weak ferromagnetism, where enhancement "fades gradually over an order-of-magnitude increase in temperature".

**Alternatives.** Two independent contributions, a constant Λ0 and a new low-temperature term. Nothing in the paper excludes this.

**Standard practice.** P-34: whether the onset is a transition or a crossover needs data well above TΛ (the paper's range stops at 2 K) and a comparison of the two descriptions.

**Strongest reading.** A finite relaxation exists above TΛ in ZF and at 80 mT; whether it is the same channel as the low-temperature enhancement is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Eq. (1); C-004
- **Would settle it:** ZF and 80 mT data from 2 K to ~20 K, with an analysis showing whether Λ evolves continuously from the high-temperature value or has a distinct onset.

### C-06: The characteristic relaxation persists in the normal state

**Claim (verbatim).** "This field exceeds the upper critical field of the crystals studied in transverse-field geometry and suppresses bulk superconductivity, demonstrating that the characteristic relaxation persists in the normal state." (Abstract)

**Internal evidence.** A-06 establishes that the samples are in the normal state at 80 mT. C-01 to C-03 establish that a relaxation enhancement with the same onset (within 0.07 K) and shape appears there, with ~2/3 of the ZF amplitude. That three samples give matching ZF and 80 mT onsets near 1.1 K is strong circumstantial evidence for one common source. Two features limit the identification. First, the 80 mT channel is field dependent: its onset moves above 2 K by 500 mT and its 2-K plateau rises from ≈0.014 to ≈0.036 µs^-1 (Fig. 5a). A field-tuned channel is not guaranteed to be the zero-field one; at most the paper can say TΛ(H) extrapolates to near TΛZF, and only two fields (80, 200 mT) bracket that extrapolation. Second, the ZF channel is never measured with superconductivity suppressed in zero field (for example in a sample whose Tc is below TΛ), so the identity remains an inference.

**Literature.** C-002 (Ref. [30] v2) independently suggests that clean samples with TBTRS ~1 K and large ΔΛ carry "a secondary magnetic-phase contribution unrelated to superconductivity", consistent with this claim for such samples.

**Alternatives.** (i) A field-induced normal-state process that coincides in onset with an unrelated ZF process: unlikely given the three-sample match, not excluded. (ii) Superconducting minority regions at 80 mT: the onset scale rises with field (Fig. 5), opposite to any superconducting onset, which argues against it.

**Standard practice.** P-7 asks for a comparison where the superconducting effect is absent; the 80 mT data are exactly that, a good control. P-10: the claim is tier 3, and the evidence is one indirect comparison in samples already atypical (TΛ < Tc).

**Strongest reading.** In these crystals, a relaxation channel with the same onset and temperature dependence as the ZF enhancement is present when bulk superconductivity is suppressed by a c-axis field, which makes a non-superconducting origin of the ZF enhancement the most economical reading for these samples.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 5, Table I; C-002
- **Would settle it:** ZF and TF data at a series of fields between 0 and 80 mT above Tc(H) (e.g. in a Tc-suppressed sample) showing TΛ(H) continuous to TΛZF, and the same 80 mT test on a crystal with TΛ ≈ Tc.

### C-07: A substantial part cannot be assigned uniquely to superconducting fields

**Claim (verbatim).** "Overall, the close correspondence between the ZF and 80 mT TF relaxation rates shows that a substantial part of the exponential relaxation cannot be assigned uniquely to spontaneous superconducting fields." (Sec. III.B, p. 5)

**Internal evidence.** The claim is worded as a limitation on attribution, not a positive identification. Given C-01 to C-03 and A-06, a ZF enhancement that has a normal-state counterpart of 2/3 its size, with the same onset, cannot be attributed uniquely to superconducting fields in these samples.

**Literature.** C-002 makes the same point for clean samples with TBTRS ~1 K.

**Alternatives.** Coincidence of onset, as in C-06; it would weaken but not remove the non-uniqueness.

**Standard practice.** P-12: stated no more strongly than the result.

**Strongest reading.** As stated, for these samples.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Table I; C-002

### C-08: The low-temperature increase originates from a normal-state mechanism

**Claim (verbatim).** "Instead, the data indicate that the low-temperature increase of Λ originates from a normal-state relaxation mechanism that persists when superconductivity is suppressed." (Sec. III.B, p. 5)

**Internal evidence.** Stronger than C-07: it assigns the whole increase to a normal-state mechanism. The ZF enhancement is ~1.4-1.5 times the 80 mT one; the paper attributes the difference to the geometry of TF vs ZF for static random fields (Sec. IV.B.1) but gives no calculation of the expected ratio (Q-11), so a superconducting contribution to the extra 30-35% is not excluded. Same identification limits as C-06.

**Literature.** As for C-06.

**Alternatives.** A mixed origin: a normal-state contribution plus a superconducting TRSB contribution in ZF.

**Standard practice.** P-10.

**Strongest reading.** As for C-06: most of the ZF increase in these samples has a normal-state counterpart; that all of it is normal-state is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Sec. IV.B.1
- **Would settle it:** a quantitative prediction of ΔΛZF/ΔΛTF for an isotropic static dilute field distribution, compared with 1.4-1.5, plus the tests named under C-06.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-06
- Registry changes made in this phase: none
