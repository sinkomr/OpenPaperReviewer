# Group E: Coercivity and exchange bias

### E-01: coercivity peak at 4 nm

**Check.** Reading Fig. 6a at M = 0 gives −1.09 and +1.15 kOe for 4 nm, so H_C = 1.12 ± 0.03 kOe, and −0.41 and +0.42 kOe for 6 nm; both match the text.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The loops give the coercivities stated.

### E-02: grain size not the cause

**Check.** D rises steadily by about 30% while H_C at 175 K peaks at 4 nm and varies almost fivefold, so D alone cannot set H_C. The mix-up in Fig. 4 (A-06) does not matter here, because the argument uses D.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A steady 30% change in crystallite size cannot by itself produce a fivefold, non-monotonic coercivity.

### E-03: shift of the 4 nm loop

**Claim (verbatim).** "At 175 K, the loop of the 4 nm stacks are shifted by ∆HEB ≈ +50 Oe" (Sec. 3.2.3, p. 9)

**Internal evidence.** The crossings read from Fig. 6a give (1.15 − 1.09)/2 = +0.03 ± 0.03 kOe, compatible with the tabulated +48 Oe but limited by line width. The shift is 4% of H_C. Offsets at temperatures where the oxide is not ordered reach 18 Oe (E-05), so 48 Oe stands above them. No uncertainty is given.

**Literature.** Not needed.

**Alternatives.** Judged under E-06.

**Standard practice.** P-21: field step and error are missing.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 6a, 11
- **Summary:** The shift is visible in the loop and exceeds the instrumental offsets, though its uncertainty is not stated.

### E-04: shift of the 2 nm loop

**Claim (verbatim).** "The 2 nm stack shows about −55 Oe" (Sec. 3.2.3, p. 9)

**Internal evidence.** In Fig. 6a the descending branch of the 2 nm loop runs almost flat and noisy near M = 0, crossing it anywhere from about −0.45 to −0.7 kOe. The ascending branch is similar, between about +0.4 and +0.65 kOe. The crossing, and so the shift, is uncertain by about 100 Oe or more, larger than the value.

**Literature.** Not needed.

**Alternatives.** Noise, and the rule used to choose the crossing.

**Standard practice.** P-16, P-21.

**Strongest reading.** A shift of the 2 nm loop is not resolved. The paper leaves its origin open; the data leave its existence open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6a, p. 6
- **Would settle it:** Averaged loops with the crossing found by a fit.
- **Summary:** The noisy loop crosses zero over a range of more than 200 Oe on one branch, so a 55 Oe shift is not resolved.

### E-05: high-temperature offsets

**Claim (verbatim).** "Shifts of this size persist up to 380 K, above the Néel temperature of CoO, and are attributed to the remanent field of the superconducting magnet." (Sec. 3.2.3, p. 9)

**Internal evidence.** A remanent field should shift all loops at one temperature by the same amount if they share a field history. At 380 K the offsets are about +18, +9, 0 and 0 Oe for 2, 4, 6 and 10 nm (Fig. 11).

**Literature.** Remanent field of the magnet is a known artefact in this kind of measurement [C-006].

**Alternatives.** Uncertainty in the zero crossing; field lag. Either would make the offsets a measure of error.

**Standard practice.** P-23: a paramagnetic standard gives the field offset.

**Strongest reading.** The offsets are not exchange bias from CoO, and they set an error scale of about 20 Oe.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 11, p. 9
- **Would settle it:** A field calibration with a paramagnet under the same sweep.
- **Summary:** The offsets differ between samples at one temperature, which a common magnet remanence does not explain; no field calibration is shown.

### E-06: oxide pins the top Co

**Claim (verbatim).** "Below about 250 K, the antiferromagnetic oxide pins the metallic Co beneath it strongly when 1–2 nm remain (4 nm stack), giving coercivity above 1 kOe and loop shifts of about 50 Oe." (Abstract)

**Internal evidence.** The observations stand (E-01, E-03), and both fade by 250 K. The attribution conflicts with the paper's own layer model.

H_C and the shift are defined at M = 0 (p. 7). With two decoupled layers of unequal moment, M changes sign when the larger moment reverses. Table 1 gives the 4 nm stack 2.2 nm of magnetic Co on top and 3.3 nm at the bottom, so the bottom layer holds 60% of the moment. Once the bottom layer has reversed and the top has not, M = (2.2 − 3.3)/5.5 = −0.2 M_S, already past zero. If the top reverses first, M = +0.2 M_S and zero is reached only when the bottom reverses. Either way the crossing marks the bottom layer. That layer is separated from the oxide by 5 nm of Ir, and the paper uses this very point to argue that the 2 nm stack is not pinned (p. 10). A pinned top layer beside a free bottom layer would give a two-step loop with a small coercivity; Fig. 6a shows one smooth reversal around 1.1 kOe. Gradual, overlapping reversals do not change this: just before M = 0 half the moment (2.7 nm) is unreversed, more than the top layer holds.

The weak Néel coupling the paper allows (p. 4) would be about 10-70 Oe (estimate; assumed roughness 0.5-1 nm, period 10 nm), far below 1.1 kOe.

The way out is that the bottom layer has less magnetic Co than the top, through loss at Si. Then the asymmetry of C-06 is reversed.

Further gaps: the abstract gives 1–2 nm of remaining Co where Table 1 gives 2.2 nm; there are no loops below 175 K although M(T) went to 3 K; and the text calls the attribution tentative (p. 8), a word the abstract and conclusion drop.

**Literature.** For a Co film oxidized in air to 3 nm of CoO, exchange bias appears below about 130 K, and at 140 K the loop is symmetric with a coercivity of 100 Oe [C-008]. For 2.5 nm of CoO on Co the blocking temperature is 186 K [C-007]. Strong pinning at 175 K is thus near or above the range known for such oxides.

**Alternatives.** A thickness-dependent coercivity of the Co itself, set by growth, strain or intermixing; the paper cites a similar peak in Hf/Co/Hf (p. 7). Not tested.

**Standard practice.** P-24, P-7: loops after cooling in +H and −H, down to low temperature, and a capped control. The paper names the first as future work (p. 10).

**Strongest reading.** The 4 nm stack has a high coercivity and a small loop shift at 175 K that are gone by 250 K. Coupling to the oxide is a possible cause that the evidence does not establish.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Table 1; Fig. 6a; Sec. 3.2.3, pp. 9-10; C-007, C-008
- **Would settle it:** Loops of the 4 nm stack after cooling in +10 and −10 kOe to 10-200 K, beside a capped 4 nm stack.
- **Summary:** By the paper's own thicknesses, the coercivity and shift at M = 0 belong to the bottom layer, which 5 nm of Ir separates from the oxide; no field-cooled or capped control was measured.

### E-07: dilution estimate

**Claim (verbatim).** "The top layers of the 6 and 10 nm stacks are 3.5 and 7 times thicker than that of the 3 nm stack, so the same coupling would shift their loops by only about 14 and 7 Oe" (Sec. 3.2.3, pp. 9-10)

**Internal evidence.** The paper has no 3 nm stack. The biased stack is the 4 nm one. With its top layer of 2.15 nm the ratios are 4.15/2.15 = 1.9 and 8.15/2.15 = 3.8, and 48 Oe scales to 25 and 13 Oe. The measured values are +7 and −10 Oe. The 14 and 7 Oe that seem to match come from 48/3.5 and 48/7, which use the thickness of a stack that is not in the paper (3 − 1.85 = 1.15 nm).

**Literature.** Bias proportional to 1/t is confirmed for CoO/Co [C-007], so the scaling law is sound; the inputs are not.

**Alternatives.** With offsets of up to about 20 Oe (E-05), neither 25 nor 13 Oe can be told from the measured values.

**Standard practice.** P-3, P-25.

**Strongest reading.** 1/t scaling from the 4 nm stack predicts about 25 and 13 Oe, neither confirmed nor excluded by the data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1, p. 11; Sec. 2, p. 2; Fig. 11
- **Would settle it:** Redo the estimate with the 4 nm stack, and measure shifts at lower temperature where they are larger.
- **Summary:** The estimate uses a 3 nm stack the paper does not contain; with the 4 nm stack the predicted shifts are 25 and 13 Oe, against +7 and −10 Oe measured.

### E-08: bias set by remanence

**Check.** Ref. [71] says unidirectional anisotropy can be set after zero-field cooling when the ferromagnet has remanence from above T_N [C-006]. Ref. [70] reports the opposite case, bias from an unmagnetized state in a bulk alloy [C-005], and should not be cited here. Fig. 6a shows branches starting near +680 emu/cc at zero field, consistent with a remanent state.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 3.2.3, p. 9; C-005, C-006
- **Summary:** Reference [71] supports the mechanism; reference [70] concerns a different one.

### E-09: blocking temperature range

**Claim (verbatim).** "This range, 175-250 K, places the blocking temperature of the oxide below the bulk Néel temperature of CoO (291 K), as expected for a fine-grained oxide only about 2 nm thick" (Sec. 3.2.3, p. 9)

**Internal evidence.** The range is the gap between two measuring temperatures. It is a blocking temperature only if the shift is exchange bias (E-06).

**Literature.** The cited study shows the ordering temperature of thin CoO falling with thickness [C-004]. Reported blocking temperatures for thin CoO on or near Co are lower than most of this range: about 130 K for 3 nm of native oxide [C-008], about 160 K for 1.8 nm [C-009] and 186 K for 2.5 nm [C-007].

**Alternatives.** The changes between 175 and 250 K may be the ordinary temperature dependence of the Co coercivity.

**Standard practice.** P-24.

**Strongest reading.** If the shift is exchange bias, its blocking temperature lies between 175 and 250 K, somewhat above values reported for similar oxides.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-06
- **Basis:** paper: Fig. 11; C-004, C-007, C-008, C-009
- **Would settle it:** The shift traced in 10-20 K steps from 10 to 250 K after field cooling.
- **Summary:** A reduced blocking temperature is expected, but the range is only the gap between two measurements and depends on the shift being exchange bias.

## Group E summary

- Verdicts: 4 Supported, 1 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-03, E-06
- Registry changes made in this phase: none
