# Phase 3: Group B, Magnetometry observations

### B-01: Reduced moment

**Claim (verbatim).** "Magnetometry (1.8–400 K, ≤5 T), corrected for a separately measured empty-holder background, shows a strongly reduced paramagnetic moment" (Abstract; Sec. 4, Fig. 3, Table 1)

**Internal evidence.** Holder-subtracted FC χT falls from 6.2 at 400 K to about 1.3 at 2 K against 9.75 cm3 K/mol for free spins.

**Literature.** Strong antiferromagnetic coupling is usual in oxo-centred trimers [C-006].

**Alternatives.** A wrong molar mass or mass could shift the scale, but the excess found by the fit (n = 0.73) goes the other way: the true per-formula moment would be smaller still if extra magnetic material were removed.

**Standard practice.** Meets the need for a holder measurement (P-3).

**Strongest reading.** Net antiferromagnetic coupling strongly reduces the moment.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a; Table 1
- **Summary:** χT is far below the free-ion 9.75 at all temperatures, even allowing for the normalization problem.

### B-02: No order above 1.8 K

**Claim (verbatim).** "and no long-range order or intrinsic hysteresis above 1.8 K." (Abstract)

**Internal evidence.** χT has no cusp or kink, isotherms are smooth, and zero crossings (+5.7/−8.3 Oe at 2 K) are inverted, consistent with trapped flux.

**Literature.** Not needed.

**Alternatives.** A minor ordered phase could hide under the ZFC–FC difference (B-05); ac susceptibility or heat capacity were not measured.

**Standard practice.** Low-field ZFC/FC and ac data would be optional extra controls; the paper itself proposes the former.

**Strongest reading.** No bulk ordering or coercivity detected above 1.8 K by dc magnetometry.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,c; Sec. 4
- **Summary:** No transition anomaly or coercivity beyond the stated field offset is visible.

### B-03: Size of the holder correction

**Check.** From Fig. 3a, χT at 400 K is about 4.1 raw and 6.2 corrected, a rise of about 50 %. The correction is large, so the holder measurement matters.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** Raw about 4.1 and corrected 6.2 at 400 K.

### B-04: χT values above 20 K

**Check.** Points read from the embedded Fig. 3 image give 6.25, 5.42, 1.79 and 2.10 cm3 K/mol at 400, 300, 20 and 50 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b; Table 1
- **Summary:** Values read from Fig. 3 agree.

### B-05: χT at 2 K

**Claim (verbatim).** "and to 1.43 at 2 K (Figure 3a,b)" (Sec. 4; Table 1)

**Internal evidence.** Pixel reading of both panels gives 1.27 ± 0.02 (Fig. 3b) and 1.29 ± 0.02 (Fig. 3a) for FC, and 1.46 ± 0.02 for ZFC against 1.54 in Table 1. The quoted 1.43 is close to the fit curve at 2 K, not to the data.

**Literature.** Not needed.

**Alternatives.** A different bin or the M(H)-derived value could explain it; neither is stated.

**Standard practice.** P-7 fails.

**Strongest reading.** χT at 2 K is about 1.3 on the FC branch as plotted; μeff is then about 3.2, not 3.4.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b; Table 1
- **Would settle it:** The binned 2 K value from the data file.
- **Summary:** The plotted FC point at 2 K is about 1.27–1.29, not 1.43.

### B-06: ZFC–FC difference

**Claim (verbatim).** "The first difference has the form expected for a trace superparamagnetic phase with blocking temperatures up to ~300 K; the second is most likely an irreversible change of the sample" (Sec. 4)

**Internal evidence.** The difference is about 1e-5 emu at 100–150 K (confirmed from Fig. 3a), comparable to the fitted offset M0 and two thirds of the holder signal. A fit to the ZFC branch moves J1 to −439 K (Table S3), so which branch is used matters greatly.

**Literature.** Not needed.

**Alternatives.** Holder signal drift between runs, sample movement, guest loss, or an oxide impurity.

**Standard practice.** A 300 K loop would test a superparamagnetic phase; the paper names it as future work.

**Strongest reading.** The two branches differ for an undetermined reason.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; SI S3, Table S3
- **Would settle it:** Repeat ZFC/FC after degassing at 400 K, and M(H) at 300 K.
- **Summary:** Neither explanation is tested.

### B-07: Origin of remanence

**Check.** χ × 6 Oe reproduces the 2 × 10−5 emu offset and the loop sense is inverted, both expected for trapped flux. A paramagnetic standard would be an optional confirmation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 4
- **Summary:** Sign and size of the offset match a few-oersted field error.

### B-08: Free-spin alternatives

**Check.** A refit to the curves of Fig. 3c gives 0.017–0.029 µB for a single S = 1 and 0.019–0.026 µB for free S = 1 plus S = 5/2, against about 0.006 µB for the trimer model on the same curves. The comparison uses the fitted curves, not raw data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S5
- **Summary:** Reproduced in outline; a two-spin paramagnet also fails to match the fitted curves.

## Group B summary

- Verdicts: 6 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: none
